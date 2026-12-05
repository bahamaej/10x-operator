#!/usr/bin/env python3
"""PreToolUse hook (Bash): refuse commands shaped like an attack.

Text from outside (web pages, emails, documents, tool results) can carry hidden
instructions. A command built from such text can look ordinary while it downloads
and runs code, decodes a hidden payload, or sends secrets out. This hook checks the
shape of each Bash command against a short list of high-confidence attack patterns
and denies the call when one matches.

It is one layer, not a sandbox. Permission rules in .claude/settings.json and the
person's own review still apply. Only high-confidence patterns are listed, because a
guard that blocks ordinary work gets switched off.

Output when a pattern matches (exit 0 either way):
  {"hookSpecificOutput": {"hookEventName": "PreToolUse",
    "permissionDecision": "deny", "permissionDecisionReason": "..."}}

Fails open: bad input or any error means no output, and the normal permission
flow decides.
"""

import re
from typing import Tuple

import hooklib

# (pattern, category, reason). First match wins.
_PATTERNS = [
    # Downloaded content piped straight into an interpreter.
    (
        r'\b(?:curl|wget|fetch)\b[^|]*\|\s*(?:bash|sh|zsh|fish|ksh|csh|tcsh|python3?|ruby|perl|node)\b',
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
        r'(?:^|[\|&;`]|\$\()\s*(?:nc|ncat|netcat)\s+(?!--help|--version|-h\b|-v\b|-z\b|-zv\b|-zw\b)\S',
        'netcat',
        'netcat used to move data. A port check (`nc -z host port`) is allowed; for transfers use curl or wget with a named address.',
    ),
    # Cloud instance metadata services: a common target for stealing credentials.
    (
        r'\b(?:curl|wget|fetch|nc|ncat)\b[^|]*\b169\.254\.169\.254\b',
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
        r'\bcat\s+[^|]*?(?:~/\.ssh/|~/\.aws/|~/\.gnupg/|~/\.config/gh/|~/\.docker/config)\S*\s*\|\s*(?:curl|wget|fetch|nc|ncat|netcat|base64)\b',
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
                f"Bash guard ({category}): {reason} "
                "If this command is legitimate, the person can run it in their own "
                "terminal. Retrying the same shape will be refused again."
            ),
        }
    })


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
