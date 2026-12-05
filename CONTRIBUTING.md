# Contributing to 10x-operator

Thanks for your interest in 10x-operator. This document explains how the project takes contributions, which is probably different from what you expect from an open-source repo, so please read it before opening anything.

## The short version

- **Code contributions are collaborators-only.** Outside pull requests are not the path in. If you open a PR without being a collaborator, it will most likely be closed with a pointer back to this file. This is not personal; it is how the project is run.
- **Ideas, feature requests, bug reports, and questions go through [GitHub Discussions](../../discussions).** That is the front door for everyone.
- **AI-assisted work is welcome. AI-generated code you do not understand is not.** More on this below.

## Why code is collaborators-only

10x-operator is a small, opinionated system maintained by a tiny team. The skills, rules, and agents are tightly coupled to one way of working (the four levels, see `docs/methodology.md`) and to a consistent voice. Merging unsolicited code from people who are not steeped in those conventions creates more review and rework than it saves. So the project keeps the commit bar high and the idea bar low: anyone can shape the direction through Discussions, and a small set of collaborators turn agreed-on ideas into code.

If that model does not fit how you want to contribute, you are very welcome to fork. The MIT license (see `LICENSE`) exists precisely so you can take the code and build your own thing.

## How to propose an idea

This is the path that is open to everyone, and it is the one we actually want you to use.

1. Search [Discussions](../../discussions) first to see if your idea is already being talked about.
2. If not, open a new Discussion in the most fitting category (Ideas, Q&A, or Show and tell).
3. Describe the problem before the solution. What are you trying to do? Where does the current system get in your way? A concrete example beats an abstract request.
4. If it is a bug, include what you did, what you expected, and what happened, plus your environment.

Good Discussions are how features get prioritized. A clear, well-argued idea has real influence on what gets built, even though you are not the one writing the code.

## How someone becomes a collaborator

There is no application form. Collaborators are added by the maintainer when a pattern shows up over time:

- You have been active and constructive in Discussions.
- Your ideas have been sound and your bug reports have been accurate.
- You understand the methodology and the voice well enough that your judgment can be trusted on a commit.

In practice this means: show up, engage, be helpful, and be right often enough that the maintainer wants you closer to the code. At that point you will be invited. Collaborators get write access and follow the internal review conventions, which are shared at that time.

## AI-assisted contributions

This project is built with heavy AI assistance and has no problem with you using it too. The line is understanding, not authorship.

- **Welcome:** code or prose you wrote with an AI assistant, where you can explain every line, defend the design choices, and would have been able to write it yourself with more time.
- **Not welcome:** code an assistant produced that you have not read closely, cannot explain, or are submitting on faith that it works.

If a collaborator cannot answer "why is it done this way?" about their own change, it does not go in. Treat AI like a strong drafting partner whose output you are fully responsible for, not an oracle whose output you forward unread.

## Standards

Whatever you contribute as a collaborator, match the repo's existing conventions:

- Plain, anti-hype voice. No marketing gloss.
- No em-dashes in prose, and no ` -- ` used as punctuation.
- Avoid AI clichés (delve, tapestry, realm, unleash, seamless, robust, leverage, harness, game-changer, elevate, dive in).
- Read the surrounding files before you change them, and match their structure.

## Code of conduct

Participation in this project, including Discussions, is covered by our [Code of Conduct](CODE_OF_CONDUCT.md). Be the kind of person others want to build with.
