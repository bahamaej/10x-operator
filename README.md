# 10x-operator

**A real business operating system, extracted clean into a template you can run inside [Claude Code](https://claude.com/claude-code).**

This started as one person's actual machinery for running their work: the agents that draft and decide, the skills that do real operator jobs, the rules that keep it safe, and the file-based record that remembers what got decided and learned. It was generalized into a template and opened up so you can run the same system on your own work. It is not a toy, and it is not a tutorial that builds a fake app. It is the working setup, with the personal details lifted out and `[CUSTOMIZE]` markers left in their place.

![Screenshot: hero, a real Claude Code session inside this project doing useful work](docs/img/hero-session.png)

## What "10x-operator" means

The name marks a moment, not a magnitude.

It is the moment a knowledge worker realizes they no longer have to wait for someone to ship them the software they need. With AI inside a terminal that can read and write real files, you can build the system yourself: shape it to how you actually work, give it one home for your work and what it learns, and hand it the repeatable parts.

That shift, from waiting for tools to building your own, is the 10x. It is a change in what you are able to do, not a promise about how much faster you will type. There is no productivity multiplier being claimed here.

## What you can do day one

The system is organized around one methodology and stocked with capabilities that do real work, not demos.

**P.H.A. is the spine.** Personalization, Hub, Automation. You make the system yours, you make it the one place your work and its lessons live, then you automate the parts you do the same way every time. You build in that order and then keep all three deepening as you run. The full method is in [`docs/methodology.md`](docs/methodology.md), and it is the reason the pieces below hang together instead of being a pile of loose prompts.

**Skills and agents that do operator jobs.** These are not writing assistants bolted onto a chat box. They cover the actual work of running something:

- **Decide and prioritize** with a strategy sparring partner that steel-mans the case, then argues the other side before it recommends.
- **Build an offer** people want: find the real job a customer is hiring you for, turn features into value, and pressure-test the packaging.
- **Solve what is stuck** by chasing a problem to its root cause instead of treating the symptom.
- **Validate before you build** by finding the riskiest assumption and designing the cheapest test that could kill it.
- **Score inbound leads** against a weighted matrix so the call is consistent instead of a guess.
- **Draft content in your voice** and run it through an authenticity check that flags the tells of generic AI writing before anything goes out.

**A continuity spine so work compounds.** Most AI work evaporates when you close the tab. Here it does not. A file-based memory, session handoffs, and session intelligence mean each session starts ahead of where the last one ended. A decision you made last month is findable; a lesson you learned the hard way surfaces before you hit the same wall again.

**A worked example you can read end to end.** [`examples/`](examples/) is a fully populated fictional studio, Foundry & Fern. A real voice guide, a live client project, a content brief that became a draft that passed a real quality pass, and a knowledge layer that already knows two things the next session would otherwise relearn. Read it before you run `/setup` to see the system in daily use.

## A word on safety

This system reads and changes real files, and it can connect to real tools: your email, your notes, your calendar. That is the point. It is also why the project ships real gates instead of trusting good intentions.

- **External code is researched before it is wired in.** The `technical-research` skill checks any third-party repo, package, or MCP server for security, license, and maintenance health before you connect it, and writes down the risk first.
- **The system pauses for you before consequential actions.** It does not send communications, move money, or take irreversible steps without explicit approval.

Keep those gates on. They are what makes a system this capable safe to run. See [`SECURITY.md`](SECURITY.md) for the full baseline and how to report an issue.

## Get started

You do not need a coding background.

1. **[`docs/start-here/`](docs/start-here/)** is the zero-to-terminal path: from "I just heard about this" to a working session open on your own computer. Most people finish in about 30 to 45 minutes, most of it waiting for downloads.
2. **[`docs/integrations/first-integration.md`](docs/integrations/first-integration.md)** walks you through connecting your first real tool safely, built entirely around the two gates above.

Once you are in, run `/setup`. It interviews you about your work and fills in the `[CUSTOMIZE]` markers so the system acts like it works for you and not for a stranger.

## Community, and who is behind this

The system keeps growing in a free community, where the next pieces get built alongside other operators. That is where you learn the patterns, get help, and shape what gets built next. [`docs/going-further.md`](docs/going-further.md) explains what is there and the public roadmap you get to influence by joining.

**Who's behind it:** maintained by [`bahamaej`](https://github.com/bahamaej) on GitHub. `[CUSTOMIZE: how much to share about yourself, and a link to your site or writing. Keep it as light or as full as you want.]` The methodology is public on purpose; the thinking is the introduction.

## License and pointers

- **License:** MIT. See [`LICENSE`](LICENSE). Fork it and build your own thing; that is what the license is for.
- **[`CONTRIBUTING.md`](CONTRIBUTING.md)** explains how the project takes contributions (ideas from everyone, commits from collaborators).
- **[`CODE_OF_CONDUCT.md`](CODE_OF_CONDUCT.md)** covers participation.
- **[`ATTRIBUTIONS.md`](ATTRIBUTIONS.md)** credits the frameworks and prior thinking the skills draw on.
