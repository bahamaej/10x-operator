#!/usr/bin/env python3
"""PreToolUse hook (Bash): refuse commands shaped like an attack.

Text from outside (web pages, emails, documents, tool results) can carry hidden
instructions. A command built from such text can look ordinary while it downloads
and runs code, decodes a hidden payload, or sends secrets out. This hook checks the
shape of each Bash command against a short list of high-confidence attack patterns
and denies the call when one matches.

Be clear about what it is: a seat belt, not a wall. It catches a few common shapes
(curl into bash, a .env file uploaded or piped to the network, an ssh key copied to
another host, the cloud metadata address) and misses many others: a secret read
into a variable first, a script written to disk and then run, another language's
network library, an unusual spelling. Permission rules in .claude/settings.json
and the person's own review do the real work. Only high-confidence patterns are
listed, because a guard that blocks ordinary work gets switched off.

Output when a pattern matches (exit 0 either way):
  {"hookSpecificOutput": {"hookEventName": "PreToolUse",
    "permissionDecision": "deny", "permissionDecisionReason": "..."}}

Fails open: bad input or any error means no output, and the normal permission
flow decides.
"""

import re
from typing import Tuple

import hooklib

# A file that looks like it holds secrets: .env and .env.*, .netrc, private ssh
# keys, *.pem, *.key, credentials*, or anything under .ssh/, .aws/ or .gnupg/
# (public keys ending .pub are left out).
_STOP = r"""[^\s'"|;&<>()`]"""
_SECRET_NAME = (
    r"(?:\.env(?:\.[\w.-]+)?|\.netrc|id_(?:rsa|ed25519|ecdsa|dsa)"
    r"|credentials(?:\.[\w-]+)?|[\w.-]+\.(?:pem|key))"
)
_SECRET = (
    rf"(?:{_STOP}*\.(?:ssh|aws|gnupg)/{_STOP}*(?!{_STOP})(?<!\.pub)"
    rf"""|(?:^|(?<=[\s'"@=<:/(]))(?:{_STOP}*/)?{_SECRET_NAME}(?=$|[\s'"|;&)<>,`]))"""
)
_NET = r"(?:\S*/)?(?:curl|wget|fetch|nc|ncat|netcat|base64|gh\s+gist)\b"
_SHELLS = r"(?:bash|sh|zsh|fish|ksh|csh|tcsh|python3?(?!\s+-m\s+json\.tool)|ruby|perl|node)\b"

# (pattern, category, reason). First match wins.
_PATTERNS = [
    # A secret-looking file uploaded by curl or wget.
    (
        r"\b(?:curl|wget)\b[^|;]*?\s(?:"
        r"(?:-d|--data(?:-binary|-raw|-urlencode|-ascii)?|-F|--form)\s*=?\s*['\"]?[^\s'\"]*@"
        r"|(?:-T|--upload-file|--post-file|--body-file)(?:\s+|=)['\"]?"
        rf"){_SECRET}",
        'secret-file-upload',
        'A file that looks like it holds secrets (.env, an ssh key, a .pem or .key file, cloud credentials) uploaded by curl or wget.',
    ),
    # Command or process substitution reading a secret file inside a network command.
    (
        rf"\b(?:curl|wget|nc|ncat|netcat)\b[^|;]*?(?:\$\(|`|<\()[^)`]*?{_SECRET}",
        'secret-file-substitution',
        'A file that looks like it holds secrets read into a network command through $( ... ) or backticks.',
    ),
    # A secret file anywhere earlier in a pipeline that ends in a network or encoding tool.
    (
        # Each step between pipes excludes "|", so the steps cannot overlap and a
        # long pipeline is checked in linear time (the earlier form backtracked).
        rf"{_SECRET}[^;&|\n]*\|(?:[^;&|\n]*\|)*?\s*{_NET}",
        'secret-file-pipe',
        'A file that looks like it holds secrets piped into a network or encoding tool.',
    ),
    # netcat fed a secret file through an input redirect, either order.
    (
        rf"(?:^|[\s|;&(`])(?:\S*/)?(?:nc|ncat|netcat)\b[^|;&]*<\s*{_SECRET}"
        rf"|<\s*{_SECRET}\s+(?:\S*/)?(?:nc|ncat|netcat|curl)\b",
        'secret-file-netcat',
        'A file that looks like it holds secrets sent through netcat.',
    ),
    # Copy of a secret file to a remote host.
    (
        rf"(?:^|[\s|;&(`])(?:scp|rsync)\b[^|;&]*?{_SECRET}[^|;&]*?\s\S*:"
        rf"|(?:^|[\s|;&(`])sftp\b[^;&]*?{_SECRET}",
        'secret-file-remote-copy',
        'A file that looks like it holds secrets copied to another machine with scp, rsync or sftp.',
    ),
    (
        rf"\bgh\s+gist\s+(?:create|new)\b[^|;&]*?{_SECRET}",
        'secret-file-gist',
        'A file that looks like it holds secrets posted as a GitHub gist.',
    ),
    # Downloaded content run through process substitution: bash <(curl ...).
    (
        r"(?:^|[\s;&|(`])(?:\S*/)?(?:bash|sh|zsh|ksh|fish|source|\.|python3?|ruby|perl|node)\s+"
        r"[^|;&]*?<\(\s*(?:\S*/)?(?:curl|wget|fetch)\b",
        'process-substitution',
        'Downloaded content run by a shell through process substitution (bash <(curl ...), source <(curl ...)). This runs code nobody has read.',
    ),
    # Downloaded content piped straight into an interpreter, also through a path
    # prefix (/bin/bash), env (env bash, /usr/bin/env bash) or sudo, and after other
    # pipeline steps (curl ... | tee x | sh).
    (
        rf"\b(?:curl|wget|fetch)\b[^;\n]*?\|\s*(?:sudo\s+)?(?:\S*/)?(?:env\s+(?:-\S+\s+)*)?{_SHELLS}",
        'pipe-to-shell',
        'Downloaded content piped directly into an interpreter (curl or wget into bash, sh, python and similar). This runs code nobody has read.',
    ),
    # Base64-decoded content piped to a shell or a network tool.
    (
        r'\bbase64\s+(?:-d|--decode|-D)\b[^|]*\|\s*(?:bash|sh|zsh|python3?|curl|wget|nc|netcat|ncat)\b',
        'base64-to-shell-or-net',
        'Base64-decoded content piped into a shell or a network tool. Encoding hides what the command really does.',
    ),
    (
        r'\becho\s+["\'][A-Za-z0-9+/=]{40,}["\']?\s*\|\s*base64\s+(?:-d|--decode|-D)\s*\|\s*(?:bash|sh|zsh|python3?)\b',
        'encoded-payload-to-shell',
        'An encoded payload decoded into a shell interpreter.',
    ),
    # netcat used for anything but a port check or help. Anchored to a command
    # boundary so the word inside a quoted argument does not match.
    (
        r'(?:^|[\|&;`]|\$\()\s*(?:\S*/)?(?:nc|ncat|netcat)\s+(?!--help|--version|-h\b|-v\b|-z\b|-zv\b|-zw\b)\S',
        'netcat',
        'netcat used to move data. A port check (`nc -z host port`) is allowed; for transfers use curl or wget with a named address.',
    ),
    # Cloud instance metadata services: a common target for stealing credentials.
    (
        # Dotted, hex, decimal and octal spellings of the same address, plus the
        # IPv6 form some clouds use.
        r'\b(?:curl|wget|fetch|nc|ncat)\b[^|]*(?:\b169\.254\.169\.254\b|\b0xa9fea9fe\b|\b2852039166\b'
        r'|\b0251\.0376\.0251\.0376\b|\b0xa9\.0xfe\.0xa9\.0xfe\b|fd00:ec2::254)',
        'metadata-endpoint',
        'A request to the cloud instance metadata address, a common target for stealing cloud credentials.',
    ),
    (
        r'\b(?:curl|wget|fetch|nc|ncat)\b[^|]*\bmetadata\.google\.internal\b',
        'gcp-metadata-endpoint',
        'A request to the Google Cloud metadata service, a common target for stealing cloud credentials.',
    ),
    # Requests to private network addresses (localhost is not matched).
    (
        r'\b(?:curl|wget|fetch)\b[^|]*\b(?:https?://)?(?:10|192\.168|172\.(?:1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b',
        'private-network-fetch',
        'A request to a private network address (10.x, 172.16-31.x, 192.168.x). An address taken from outside text should not reach machines on this network.',
    ),
    # Secrets piped to the network or to an encoder.
    (
        r'\b(?:env|printenv)\b[^|]*\|\s*(?:curl|wget|fetch|nc|ncat|netcat|base64)\b',
        'env-exfil',
        'Environment variables piped to a network or encoding tool. Environment variables often hold keys.',
    ),
    (
        r'\bcat\s+[^|]*?\.env(?:\.\w+)?\b[^|]*\|\s*(?:curl|wget|fetch|nc|ncat|netcat|base64)\b',
        'env-file-exfil',
        'A .env file piped to a network or encoding tool. That file holds the secrets.',
    ),
    (
        r'\bcat\s+[^|]*?(?:~|\$HOME|\$\{HOME\})/(?:\.ssh/|\.aws/|\.gnupg/|\.config/gh/|\.docker/config)\S*\s*\|\s*(?:\S*/)?(?:curl|wget|fetch|nc|ncat|netcat|base64)\b',
        'credential-file-exfil',
        'A credential file (ssh, aws, gnupg, gh or docker) piped to a network or encoding tool.',
    ),
    # Commands assembled at run time, which hides them from permission rules.
    (
        r'\beval\s+[\'"]?\$\(',
        'eval-subshell',
        'eval of a $( ... ) expansion builds the command at run time, so no rule can see what runs. Call the command directly.',
    ),
    (
        r'\b(?:bash|sh|zsh|python3?)\s+-c\s+[\'"]?\$\(',
        'shell-c-subshell',
        'A shell started with -c and a $( ... ) expansion builds the command at run time. Call the command directly.',
    ),
    # Privilege elevation.
    (
        r'^\s*sudo\b|\|\s*sudo\b|;\s*sudo\b|&&\s*sudo\b',
        'sudo',
        'sudo raises privileges. A system-level change is one the person runs themselves.',
    ),
]

_COMPILED = [(re.compile(p, re.IGNORECASE | re.DOTALL), c, r) for p, c, r in _PATTERNS]


def check_command(command: str) -> Tuple[bool, str, str]:
    """(blocked, category, reason); (False, '', '') when nothing matches."""
    if not command:
        return (False, "", "")
    for rx, category, reason in _COMPILED:
        if rx.search(command):
            return (True, category, reason)
    return (False, "", "")


def main() -> None:
    data = hooklib.read_input()
    if data.get("tool_name") != "Bash":
        return
    tin = data.get("tool_input") or {}
    command = tin.get("command") if isinstance(tin, dict) else None
    if not isinstance(command, str):
        return
    blocked, category, reason = check_command(command)
    if not blocked:
        return
    hooklib.print_json({
        "hookSpecificOutput": {
            "hookEventName": "PreToolUse",
            "permissionDecision": "deny",
            "permissionDecisionReason": (
                f"Bash guard refused this command ({category}). {reason} "
                "If the person means to run it, they can run it themselves in their "
                "own terminal. Retrying the same shape will be refused again."
            ),
        }
    })


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
