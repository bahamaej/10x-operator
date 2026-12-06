#!/usr/bin/env python3
"""Hook-reference audit.

Parses .claude/settings.json and confirms that every script a hook command
references actually exists on disk. A hook pointing at a missing script is the
Registration-vs-Resource-Scope failure described in
.claude/rules/quality-checks.md: the hook is registered but its resource is gone,
so a fresh clone breaks.

Exit 0 when every referenced script exists (or there are no hooks), 1 otherwise.
Stdlib only.

Usage:
  audit_hook_references.py [path/to/settings.json]
Defaults to .claude/settings.json at the repo root.
"""

import json
import os
import re
import subprocess
import sys

# Token that looks like a path to a script file we can verify exists.
SCRIPT_TOKEN = re.compile(r"[\w./\-]+\.(?:py|sh|js|mjs|cjs|ts|rb|bash)\b")


def repo_root():
    out = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        capture_output=True, text=True, check=True,
    )
    return out.stdout.strip()


def iter_commands(node):
    """Yield every hook command string found anywhere under the hooks tree."""
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "command" and isinstance(value, str):
                yield value
            else:
                yield from iter_commands(value)
    elif isinstance(node, list):
        for item in node:
            yield from iter_commands(item)


def referenced_scripts(command):
    """Extract candidate script paths from a hook command string, skipping the
    leading interpreter token (python3, bash, node, ...) which is resolved on
    PATH rather than relative to the repo."""
    found = []
    for m in SCRIPT_TOKEN.finditer(command):
        token = m.group(0)
        # Strip a leading interpreter name with no path component.
        if token in ("python3", "python", "bash", "sh", "node", "ruby"):
            continue
        found.append(token)
    return found


def expand_project_dir(command, root):
    """Expand $CLAUDE_PROJECT_DIR to the repo root.

    A hook command's working directory is NOT guaranteed to be the repo root
    (Claude Code docs), so the supported, portable way to reference a hook
    script is "$CLAUDE_PROJECT_DIR/.claude/hooks/foo.py". Expanding it here lets
    those (correct) commands resolve against the repo like a relative path
    would. Scripts under CLAUDE_PLUGIN_ROOT live outside this repo and are
    skipped by the caller.
    """
    return (
        command
        .replace("${CLAUDE_PROJECT_DIR}", root)
        .replace("$CLAUDE_PROJECT_DIR", root)
    )


def resolve(root, token):
    if os.path.isabs(token):
        return token
    return os.path.normpath(os.path.join(root, token))


def main():
    root = repo_root()
    settings_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
        root, ".claude", "settings.json"
    )

    if not os.path.exists(settings_path):
        print(f"audit_hook_references: no settings file at {settings_path}; nothing to check.")
        return 0

    try:
        with open(settings_path, "r", encoding="utf-8") as fh:
            settings = json.load(fh)
    except (json.JSONDecodeError, OSError) as exc:
        print(f"audit_hook_references: cannot parse {settings_path}: {exc}")
        return 1

    hooks = settings.get("hooks") or {}
    commands = list(iter_commands(hooks))

    missing = []
    checked = 0
    for command in commands:
        # Plugin-shipped scripts resolve against CLAUDE_PLUGIN_ROOT, which lives
        # outside this repo; verifying them is out of scope for a repo audit.
        if "CLAUDE_PLUGIN_ROOT" in command:
            continue
        expanded = expand_project_dir(command, root)
        for token in referenced_scripts(expanded):
            checked += 1
            path = resolve(root, token)
            if not os.path.exists(path):
                missing.append((command, token, path))

    if missing:
        print("HOOK REFERENCE(S) POINT AT MISSING SCRIPT(S):\n")
        for command, token, path in missing:
            print(f"  hook command: {command}")
            print(f"      references: {token}")
            print(f"      resolved:   {path}  <-- NOT FOUND")
        print(
            f"\n{len(missing)} missing reference(s). A hook that points at a script "
            "not in the repo breaks a fresh clone. Fix the path or ship the script."
        )
        return 1

    print(
        f"audit_hook_references: GREEN ({len(commands)} hook command(s), "
        f"{checked} script reference(s) checked, all present)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
