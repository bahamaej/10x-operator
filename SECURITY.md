# Security Policy

10x-operator is a solo-maintained open-source project. Security reports are taken seriously, and this document explains how to send one and what to expect back.

## Reporting a vulnerability

**Please do not open a public issue for a security vulnerability.** Public disclosure before a fix puts every user at risk.

Report it privately through GitHub: on the repository's **Security** tab, choose **Report a vulnerability**. This opens a private advisory visible only to you and the maintainer.

Please include enough for the issue to be reproduced:

- What the vulnerability is and the kind of impact you think it has.
- Step-by-step instructions to reproduce it.
- Affected files, commands, skills, or configuration.
- Any proof-of-concept, logs, or screenshots that help.

## Scope

This project is a collection of configuration, prompts, skills, rules, agents, hooks, scripts, and documentation. It runs in Claude Code and in other AI tools that read `AGENTS.md`. The kinds of issues that are in scope:

- Prompt-injection paths that let untrusted content override the system's rules or boundaries.
- Skills, rules, hooks, or agent definitions that could cause data exfiltration, unsafe command execution, or cross-client data leakage.
- A way for a release given to `scripts/kit.py update` (a folder, archive or link) to write or remove a file outside the copy, a file in `business/` or `knowledge/`, or any other file the kit did not ship, or to lose a person's work during an update.
- Instructions or examples that would lead a user to expose credentials or secrets.
- Anything in this repository that weakens the security baseline the project documents.

Out of scope:

- Vulnerabilities in Claude Code, the Claude models, or other Anthropic products. Report those to Anthropic.
- Vulnerabilities in third-party tools, MCP servers, or dependencies you wire in yourself. Report those to their maintainers.
- Issues that require a user to paste in credentials or run commands the project tells them not to run.
- Findings that depend on a system you have already fully compromised.
- Updater findings that need someone who can already write inside the person's copy, for example by editing `kit/state.json` or a backup in `kit/backups/`, or by swapping folders while an update runs. Anyone who can do that can already change the person's files directly. The updater defends against a hostile release, not against a hostile local user.

## Response expectations

This is a single-maintainer project, so timelines are best-effort, not contractual:

- **Acknowledgement:** within about 5 business days.
- **Initial assessment:** within about 10 business days, including whether the report is accepted, needs more information, or is considered out of scope.
- **Fix and disclosure:** valid issues are fixed as fast as the severity warrants. Once a fix is available, a public advisory is published and you are credited unless you ask to remain anonymous.

Please give a reasonable window to address the issue before any public disclosure. Coordinated disclosure protects the people using the project.

## Safe harbor

Good-faith security research on this project is welcome. If you make a genuine effort to follow this policy, avoid privacy violations and data destruction, and do not degrade others' use of the project, the maintainer will not pursue action against you for your research.

Thank you for helping keep 10x-operator and its users safe.
