# Ground, Gather, Grow

This is how you run a business with an operating system instead of a chat window.

Most people use AI the same way every time. They open a blank prompt, re-explain who they are, paste in some context, get an answer, and close the tab. Nothing is kept. The next session starts from zero. The tool never learns the business, so the person does all the carrying.

An operating system flips that. You build the context once, you bring in what each task needs, and you let the system keep what it figures out along the way. Over weeks, the work gets easier instead of staying flat, because the system knows more every time you sit down.

Ground, Gather, Grow names the three things you are always doing. They are not rigid steps you finish and leave behind. They are three modes you move between, often inside a single afternoon. But they have an order for a reason: you cannot gather well without ground to stand on, and you cannot grow a system that was never grounded. Read them in order the first time. After that, use whichever one the moment calls for.

---

## Ground

**What it is for.** Establishing the context the system needs to act like it works for you and not for a stranger. Who you are, how you sound, what you will and will not do, who you serve. This is the foundation every other piece of work stands on. Get it right and every draft, every plan, every decision inherits it for free. Skip it and you spend the rest of your time correcting output that does not sound like you or does not respect your limits.

**What you do in it.** You teach the system the durable facts about your business that rarely change. Your identity and mission. Your voice in your own words, with real examples, not adjectives an AI guessed at. Your hard boundaries: what needs your approval, what data stays separated, what you never do. These live in two files you own and can edit by hand any time:

- `CLAUDE.md` carries your identity, mission, business context, and the few rules that apply to every session.
- `business/brand/voice.md` carries the full voice guide that every content workflow reads before it drafts a word.

The fastest way to fill both is the onboarding interview. Run `/setup` once on a fresh clone. It asks plain questions about your business and writes your answers into those two files, replacing the `[CUSTOMIZE]` markers. You are not locked into anything it produces. The point of grounding is that you own these files outright, so refine them whenever your thinking sharpens.

**Phase gate.** You are grounded when a fresh session can act on your behalf without you re-explaining yourself. A concrete test: ask the system to draft something short in your voice with no extra instructions. If it comes back sounding like you and respecting your boundaries, your ground holds. If you find yourself correcting tone or re-stating a constraint you thought was obvious, that constraint is not on the page yet. Put it in `CLAUDE.md` or `voice.md`, then move on.

---

## Gather

**What it is for.** Bringing in what a specific piece of work needs that your ground does not already supply. Ground is the part that stays the same across every task. Gather is the part that changes per task: the research, the requirements, the inputs, the facts you have to be sure of before you commit. This is where you stop the system from guessing and make it work from what is actually true.

**What you do in it.** You pull in outside knowledge and pin down the shape of the work before you build it. Three tools do most of the gathering:

- The `web-researcher` agent reads and summarizes the public web when you need to know what is out there, check a claim, or understand a landscape. It reads and reports; it does not act on its own.
- `new-prd` runs a short interview to turn a one-line idea into a real specification, so the build does not drift from what you actually meant. Use it before anything with more than a few moving parts.
- `brief-generation` turns a topic into a structured brief that a draft can be built from cleanly, so the content comes out aligned to your goal regardless of who or what writes it.

The discipline that matters most here is verifying before you commit. Anything that will reach a client or go public gets checked against a primary source, not pulled from memory. Gather is where that check happens, while it is still cheap to be wrong.

**Phase gate.** You are done gathering when you can state, in plain terms, what you are about to make and what it has to be true to. For a piece of content, that is a brief you would hand to a writer without follow-up questions. For a build, that is a specification with no open unknowns that would change the shape of the result. If you cannot write that statement yet, you are still gathering. Trying to build through a gap you have not closed is how work gets redone.

---

## Grow

**What it is for.** Turning each piece of work into something the system keeps, so the next session starts ahead of where this one did. This is the part that makes a system compound instead of staying flat. Without it, every session is a fresh start and the tool never gets smarter about your business. With it, the decisions you have already made and the lessons you have already learned are waiting for you the next time they are relevant, so you stop re-deciding settled questions and stop repeating mistakes.

**What you do in it.** You capture what was worth keeping and leave the thread where the next session can pick it up. The accrual layer lives in `knowledge/`, three folders of plain Markdown you own and can carry anywhere:

- `/capture-lesson` records something you learned the hard way: the mistake, its cause, and how to avoid it next time. These surface automatically before similar work, through the `learnings-researcher` skill, so a lesson learned once is not learned twice.
- `/decide` records a choice and the reasoning behind it, so future-you and your agents do not re-litigate a call that is already settled.
- Session handoffs record where you left off: what was in progress, the key context, what comes next. The `session-handoff` skill writes these, and priming reads them at the start of the next session so you do not have to re-explain the thread.

Growing is also where your ground improves. A lesson about how a draft kept missing your tone is really a note that your `voice.md` was thin in one spot. When Grow surfaces a gap in your foundation, the move is to feed it back into Ground. That loop, work teaching the foundation, is the whole point of running a system instead of a sequence of disconnected chats.

**Phase gate.** You are done growing when the next session would genuinely start ahead. A concrete test: imagine opening a fresh session a month from now on related work. Would the decision you just made be findable? Would the lesson surface before you hit the same wall again? Would a handoff tell you where the thread was dropped? If yes, the work compounded. If the only record is in your head or in a closed chat, nothing was kept, and the next session pays the full cost again.

---

## The shape of it

Ground, then Gather, then Grow, then back to Ground a little stronger than before.

```
        Ground  ──────────►  Gather  ──────────►  Grow
   (establish context)   (bring in what's      (capture what's
                          needed for the         worth keeping)
                          task at hand)
          ▲                                          │
          └──────────────────────────────────────────┘
            Grow feeds gaps back into Ground, so the
            foundation gets stronger with every cycle.
```

You will not always run all three in order. A quick task might be pure Gather on top of ground you laid weeks ago. A messy session might be mostly Grow, cleaning up and capturing what you figured out. That is fine. The order is how you learn the system; the loop is how you run it. The longer you run it, the more of your business lives in files you own, and the less of it lives only in your head.
