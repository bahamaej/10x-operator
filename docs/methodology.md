# P.H.A.: Personalization, Hub, Automation

This is how you run a business with an operating system instead of a chat window.

Most people use AI the same way every time. They open a blank prompt, re-explain who they are, paste in some context, get an answer, and close the tab. Nothing is kept. The next session starts from zero. The tool never learns the business, so the person does all the carrying.

An operating system flips that. You make the system yours, you give it one home for your work and everything it learns, and you hand it the repeatable parts so they run without you. P.H.A. names the three moves that get you there: Personalization, Hub, Automation.

There is a reason for the order. You personalize first, because a system that does not know you cannot be trusted with anything that matters. You centralize into a hub next, because scattered work cannot compound. You automate last, because automating something you have not yet made yours just produces generic output faster. Build in that order the first time. After that, all three keep deepening as you run: you keep teaching it, the hub keeps growing, and you keep handing off more.

---

## Personalization

**What it is for.** Making the system act like it works for you and not for a stranger. Who you are, how you sound, what you will and will not do, who you serve. This is the foundation everything else stands on. Get it right and every draft, every plan, every decision inherits it for free. Skip it and you spend the rest of your time correcting output that does not sound like you or does not respect your limits.

**What you do in it.** You teach the system the durable facts about your business that rarely change. Your identity and mission. Your voice in your own words, with real examples, not adjectives an AI guessed at. Your hard boundaries: what needs your approval, what data stays separated, what you never do. These live in two files you own and can edit by hand any time:

- `CLAUDE.md` carries your identity, mission, business context, and the few rules that apply to every session.
- `business/brand/voice.md` carries the full voice guide that every content workflow reads before it drafts a word.

The fastest way to fill both is the onboarding interview. Run `/setup` once on a fresh clone. It asks plain questions about your business and writes your answers into those two files, replacing the `[CUSTOMIZE]` markers. You are not locked into anything it produces. The point is that you own these files outright, so refine them whenever your thinking sharpens.

**Phase gate.** You are personalized when a fresh session can act on your behalf without you re-explaining yourself. A concrete test: ask the system to draft something short in your voice with no extra instructions. If it comes back sounding like you and respecting your boundaries, the personalization holds. If you find yourself correcting tone or re-stating a constraint you thought was obvious, that constraint is not on the page yet. Put it in `CLAUDE.md` or `voice.md`, then move on.

---

## Hub

**What it is for.** Giving your work, and everything the system learns, one home you own. Scattered work cannot compound: a decision made in a chat window you later close is gone, a lesson learned on one project never reaches the next, a draft lives in an app you have to go hunting for. The hub is the cure. It is one place that holds both the work and the knowledge, so the system starts each session ahead of where the last one ended instead of starting over.

**What you do in it.** You bring your work and your hard-won knowledge into the repository and let it accumulate. Your projects and client work live under `business/`. The knowledge that would otherwise evaporate lives under `knowledge/`, three folders of plain Markdown you own and can carry anywhere:

- `/capture-lesson` records something you learned the hard way: the mistake, its cause, and how to avoid it next time. The `learnings-researcher` skill surfaces these before similar work, so a lesson learned once is not learned twice.
- `/decide` records a choice and the reasoning behind it, so future-you and your agents do not re-litigate a call that is already settled.
- Session handoffs record where you left off. The `session-handoff` skill writes them and priming reads them at the start of the next session, so you do not re-explain the thread.

This is the part that makes the system compound instead of staying flat. The more your real work and real decisions live in the hub, the more every future session has to stand on.

**Phase gate.** You have a hub when you reach for the system first, not your inbox or a notes app or a closed chat. A concrete test: imagine opening a fresh session a month from now on related work. Would the decision you just made be findable? Would the lesson surface before you hit the same wall again? Would a handoff tell you where the thread was dropped? If yes, your work is compounding. If the only record is in your head or in a tool you have to go dig through, it is not in the hub yet.

---

## Automation

**What it is for.** Handing the repeatable, high-value work to the system so it runs consistently without you doing it by hand each time. Personalization makes the output yours. The hub makes it compound. Automation makes it efficient. This is where the time comes back. The work you do the same way every week becomes a skill or an agent you invoke, instead of a prompt you rebuild from scratch.

**What you do in it.** You move recurring work into the parts of the system built to carry it: skills (focused capabilities), agents (delegated workers with their own context), and commands (repeatable workflows). Draft content in your voice, score an inbound lead, run a structured decision, produce a weekly status report: each of these is something the system can do for you once it is set up, rather than something you reassemble in a fresh chat. You build new ones with `/build-skill` and `/new-agent` as new repeatable work shows up.

The discipline that matters here is the same one that matters everywhere: anything that reaches a client or goes public is checked against a primary source first, and anything outward-facing waits for your approval. Automation makes the work faster, not unsupervised.

**Phase gate.** You are automating when the parts you used to redo by hand now run through a skill, an agent, or a command. A concrete test: when a familiar task comes up, do you reach for a tool the system already has, or do you start typing the same instructions you typed last time? If you are still retyping, that task is waiting to be automated.

---

## The shape of it

Personalization, then Hub, then Automation. Build it in that order, then keep all three growing.

```
   Personalization  ─────►  Hub  ─────►  Automation
   (make it yours)       (one home for     (hand off the
                          work and what     repeatable work)
                          it learns)
          ▲                                      │
          └──────────────────────────────────────┘
            What you automate and capture shows you where
            your personalization is still thin, so the
            foundation keeps getting stronger as you run.
```

You will not always run all three in order. Once you are set up, a given week might be mostly Hub, capturing what you figured out, or mostly Automation, turning a recurring task into a skill. The order is how you build the system. The deepening is how you run it. The longer you run it, the more of your business lives in a system you own, and the less of it lives only in your head.
