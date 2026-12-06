<!-- Pull requests are open to collaborators only. Not a collaborator? Open an issue with your fix instead; see CONTRIBUTING.md. -->

## What this changes

Briefly describe the change and why.

## Checklist

- [ ] I am a collaborator. Pull requests are [collaborators-only](CONTRIBUTING.md); an outside fix goes in an issue, where we apply it at the source and credit you.
- [ ] I understand every line of this change and can explain why it is done this way (AI-assisted is fine; AI-generated-and-unread is not).
- [ ] **No-injection attestation:** I did not introduce any prompt-injection, instruction-override, or credential-exfiltration content into agent, skill, command, or rule files. Any injection patterns present are quoted examples or defensive descriptions.
- [ ] I matched the repo's voice: no long dashes, no spaced double hyphen as punctuation, no AI cliches.
- [ ] I ran the checks in `scripts/ci/` and `python3 scripts/kit.py verify --strict` locally, or expect CI to.
