# Contributing to 10x-operator

Thanks for wanting to help. This page explains how a change gets into the kit, which works a little differently from most open-source projects. Please read it before you open anything.

## The short version

- **Found a problem? Open an issue.** Say what is wrong. If you have a fix, put the patch or the corrected text in the issue. We apply it and credit you in the changelog.
- **Pull requests are open to collaborators only.** The reason is below.
- **Built a skill you want to share? Open an issue describing it.** A strong one can be adopted into a pack, with credit.

## Why pull requests are for collaborators only

This kit is taken from a private working system: the one Eric Lopez runs his own businesses on at Live Your Hobby. Changes to the core are made there first, tried in real work, and then published here with the business's own details taken out.

A pull request against this repo would change the published copy and not the source, and the next release would write over it. So the fix has to go in at the source. That is why pull requests are limited to collaborators, and why an issue is the way in for everyone else.

## How an outside fix gets in

1. Open an issue that says what is wrong.
2. If you have one, include the patch or the corrected text in the issue. A diff, a replacement paragraph or a fixed line all work.
3. We apply it at the source, publish it in the next release, and credit you in `CHANGELOG.md`.

You do not need a fix to open an issue. A clear report is enough.

## What makes a good report

- **What you ran.** The command, the skill, or what you asked for in plain words.
- **What you expected** to happen.
- **What happened instead.** Paste the error or the output.
- **Your tool and operating system.** For example: Claude Code on macOS, or another tool that reads `AGENTS.md` on Windows.
- **The output of `python3 scripts/kit.py verify`.** Run it from your copy's folder. It checks that the kit's files are in place, and its output tells us a lot about your copy.

## What not to post

Issues are public. Do not paste:

- Secrets, API keys, tokens or passwords. If one slips into an issue, change that key with its provider right away.
- Details of your clients, or anything from `business/` you would not want strangers to read. Describe the shape of the problem with made-up names instead.

A security problem goes through the private route in `SECURITY.md`, not an issue.

## Sharing a skill you built

A skill you built for your own business is yours. You do not need to send it anywhere.

If you want to share one, open an issue describing it: what it does, when you use it, and what it needs from the person's business. A strong one can be adopted into a pack, and you are credited in the changelog and in `ATTRIBUTIONS.md`.

## The checks every change must pass

Every change to the kit, from us or from a collaborator, passes the checks in `.github/workflows/ci.yml` on macOS, Linux and Windows. The scripts are in `scripts/ci/` and you can run them yourself:

- `scripts/ci/leak_check.py`: no private names, paths, email addresses or account IDs from the source system.
- `scripts/ci/frontmatter_check.py`: every skill and agent header uses keys the tools read.
- `scripts/ci/reference_check.py`: every path a page names exists.
- `scripts/ci/dash_check.py`: no long dash characters in any text file.
- `scripts/ci/image_check.py`: every image a page shows exists.
- `scripts/ci/injection_scan.py`: no text that tries to take over the assistant's instructions.
- `scripts/ci/audit_hook_references.py` and `scripts/ci/audit_save_paths.py`: hooks and skill outputs point at real places.
- `scripts/ci/test_ci_checks.py`: the checks themselves still catch what they should.

CI also checks that `docs/capabilities.md` matches the folder (`python3 scripts/capabilities.py --check`), runs `python3 scripts/kit.py verify --strict`, runs the tests in `tests/kit/` and `tests/hooks/`, and checks Markdown style and links.

## AI-assisted contributions

The kit is built with heavy AI help, and you are welcome to use it too. The line is understanding. A fix you send should be one you can explain line by line. An assistant's output you have not read closely is not ready to send.

## Code of conduct

Taking part in this project, including issues, is covered by the [Code of Conduct](CODE_OF_CONDUCT.md).
