# Choosing your model

Claude Code can run on different Claude *models*. A model is the "brain" doing the work. They trade off the same three things every time, so once you understand the trade you can pick for yourself — and change your mind whenever you want.

This page does not tell you which one to use. It teaches you enough to choose, because the right answer depends on your plan, your budget, and what you're doing that day. Model names change over time (new ones come out, old ones retire), so this page talks about *kinds* of models, not specific names. To see the exact models available to you right now, type `/model` in a session — it lists what you can pick from today.

## The one trade-off

Every model choice is the same three-way trade:

- **Capability** — how good it is at hard, open-ended work (strategy, long writing, reasoning through something messy).
- **Speed** — how fast it answers.
- **Cost** — how much of your plan's usage it spends per task.

More capable models are slower and cost more per task. Faster models are lighter and cheaper but think less deeply. That's the whole picture.

## How models are grouped

When you run `/model`, you'll usually see a few tiers. Without naming specific models (they change), they tend to come in three flavors:

| Flavor | Best at | The cost |
|---|---|---|
| **Most capable** (the "heavy" one) | Hard thinking — strategy calls, long documents, working through something with no obvious answer | Slowest, spends the most usage |
| **Balanced** (the everyday one) | Most day-to-day work — drafting, organizing, answering questions, routine tasks | A good middle |
| **Fastest** (the "light" one) | Quick, simple, high-volume tasks where you just want a fast answer | Cheapest, thinks the least |

A simple way to choose: **use the balanced one as your default, reach for the most-capable one when you're stuck on something genuinely hard, and drop to the fastest one for quick throwaway tasks.**

## How usage and cost work

How much you can run depends on your plan, not just the model:

- **Subscription plans (Pro, Max):** you pay a flat monthly fee and get a usage allowance that refills on a schedule. Heavier models use up that allowance faster. If you run out, you wait for the refill or upgrade. The bigger plans give you more room to run the heavy model often.
- **Pay-as-you-go (API):** you're billed per use. Here the model choice is a direct dollar choice — the heavy model costs more per task than the light one.

Either way, the instinct is the same: **don't spend the heavy model on easy work.** Save it for the tasks that actually need the extra thinking.

## How to switch

- Type `/model` in any session to see your options and pick one. The change takes effect right away.
- You can switch as often as you like, even mid-project. A common rhythm: stay on the balanced model, switch up to the heavy one for a hard planning session, then switch back.
- Your choice is remembered for the session. If you're not sure which one you're on, run `/model` and it'll show you.

## A sensible starting point

- **If you're on a smaller plan or paying per use:** start on the **balanced** model. Only reach for the heavy one when a task is clearly hard and worth it. This keeps your costs predictable while you learn what each one feels like.
- **If you're on a larger plan with room to spare:** default to the **most capable** model so your everyday work gets the best thinking, and only drop to a lighter one if you want speed on something simple.

There's no wrong answer here, and nothing is permanent. Try one, do some real work, and switch if it feels too slow or too shallow. You'll develop a feel for it within a day.

## If something went wrong

- **`/model` shows names you don't recognize.** That's fine — names change as new models ship. The tiers (heavy / balanced / light) work the same way regardless of the names. Pick by where it sits in the list (more capable ones are usually listed as the premium option).
- **Everything feels slow.** You may be on the heaviest model for light work. Run `/model` and try the balanced one.
- **Answers feel shallow on hard tasks.** The opposite — switch up to the most capable model for that work.
- **You hit a usage limit.** You've spent your plan's allowance. Wait for the refill, switch to a lighter model to stretch what's left, or look at upgrading your plan. See [what Claude Code costs](01-what-is-claude-code.md).
