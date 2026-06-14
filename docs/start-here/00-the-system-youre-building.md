# What you're about to build

Read this before you start. It is short, and it gives you the mental model for everything that follows. The five install steps after this get Claude Code running on your computer. This page is about what you are running, so the setup makes sense while you do it.

You are not installing an app with buttons and menus. You are setting up a set of files that turn Claude Code into an operating system for your work. Once it is personalized, it knows who you are, sounds like you, keeps your work in one place, and takes over the parts you do the same way every time. The more you use it, the more it already knows when you sit down.

## What the system is made of

The whole thing is a handful of part-types. You do not need to memorize these now. Read them once so the names are familiar when you meet them.

- **Agents** are teammates that each do a kind of work for you. Three ship with the system: `business-advisor` (thinks through strategy and hard calls with you), `content-writer` (drafts in your voice), and `web-researcher` (reads the public web and summarizes what it finds).
- **Skills** are repeatable capabilities the system reaches for when a task needs them. Examples that ship include `decision-toolkit` for making a hard call, an operator library like `problem-solver`, `offer-builder`, and `validate-it`, plus content skills (`content-drafting`, `brief-generation`) and research skills (`technical-research`). There are more; these are the flavor.
- **Commands** are things you run by name. You will use `/setup` to personalize the system, `/decide` to record a choice, `/interview` to be asked good questions about your work, `/capture-lesson` to save something you learned, and `/project-status` to check where your projects stand.
- **Rules** are the guardrails that keep the system safe and consistent. They make it ask before sending anything outside, research any external code before wiring it in, and keep each piece of work separate from the others. They apply on their own; you do not have to invoke them.
- **The knowledge layer** is the part that remembers. Decisions you capture, lessons you record, handoffs between sessions, and saved memory all live in plain files you own. This is what lets the system get smarter the more you use it, instead of starting cold every time.
- **The methodology** is the spine the whole thing is organized around: **P.H.A.**, for Personalization, Hub, Automation. You make the system yours, you give your work one home, then you hand off the repeatable parts. `docs/methodology.md` walks through all three.

## What you'll have once it's personalized

After you run `/setup` (a short interview, later in this guide), the system stops being generic and becomes yours. Concretely, you will have:

- A system that knows your business and your voice, so a fresh session can act for you without you re-explaining yourself.
- One home for your work and everything the system learns, so nothing scatters across closed chats and notes apps.
- A starting point for handing repeatable work to skills, agents, and commands, so you stop rebuilding the same prompts from scratch.

That is the destination. The five steps below get Claude Code installed and open so you can reach it.

When you are ready, go to **[step 1: What Claude Code is](01-what-is-claude-code.md)**.
