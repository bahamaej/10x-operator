# Choosing your model

Claude Code can run on different Claude *models*. A model is the "brain" doing the work. They trade off the same three things every time, so once you understand the trade you can pick for yourself, and change your mind whenever you want.

This page does not tell you which one to use. It teaches you enough to choose, because the right answer depends on your plan, your budget and what you are doing that day. Model names change over time (new ones come out, old ones retire), so this page talks about *kinds* of models, not specific names. To see the exact models available to you right now, type `/model` in a session. It lists what you can pick from today.

## The one trade-off

Every model choice is the same three-way trade:

- **Capability:** how good it is at hard, open-ended work (strategy, long writing, reasoning through something messy).
- **Speed:** how fast it answers.
- **Cost:** how much of your plan's usage it spends per task.

More capable models are slower and cost more per task. Faster models are lighter and cheaper but think less deeply. That is the whole picture.

## How models are grouped

When you run `/model`, you will usually see a few tiers. They tend to come in three flavors:

| Flavor | Best at | The cost |
|---|---|---|
| **Most capable** (the "heavy" one) | Hard thinking: strategy calls, long documents, working through something with no obvious answer | Slowest, spends the most usage |
| **Balanced** (the everyday one) | Most day-to-day work: drafting, organizing, answering questions, routine tasks | A good middle |
| **Fastest** (the "light" one) | Quick, simple, high-volume tasks where you just want a fast answer | Cheapest, thinks the least |

A simple way to choose: **use the balanced one as your default, reach for the most capable one when you are stuck on something genuinely hard, and drop to the fastest one for quick throwaway tasks.**

## Which model for which part of a job

A big job has different kinds of work inside it, and they do not all need the same brain.

- **Gathering and reading** (finding files, collecting facts, summarizing what a document says) goes to a cheaper model. It needs care, not deep judgment.
- **Judging and deciding** (choosing between options, writing the final version, deciding whether something is good enough) goes to the strongest model you have.
- **Name the model when you start a helper.** The assistant can start a helper, a second assistant that does one part of the job in its own space and reports back. When the quality of that part matters, say which model the helper should use. Otherwise it may run on a lighter model than the work needs.
- **Redo a weak result once, a step up.** If a result from a cheaper model falls short, run that part again on a stronger model. Do it once. If the stronger model also falls short, the problem is usually the instructions or the inputs, not the model, so fix those instead of climbing further.
- **A second opinion from a different family.** When you have access to a model from another company, it makes a good second reviewer on important work, because it tends to miss different things. This is optional. Everything else on this page works with one subscription.

## How usage and cost work

How much you can run depends on your plan, not just the model:

- **Subscription plans:** you pay a flat monthly fee and get a usage allowance that refills on a schedule. Heavier models use up that allowance faster. If you run out, you wait for the refill or move to a bigger plan, which gives you more room to run the heavy model often.
- **Pay-as-you-go:** you are billed per use. Here the model choice is a direct money choice: the heavy model costs more per task than the light one.

Either way, the instinct is the same: **don't spend the heavy model on easy work.** Save it for the tasks that actually need the extra thinking.

## How to switch

- Type `/model` in any session to see your options and pick one. The change takes effect right away.
- You can switch as often as you like, even mid-project. A common rhythm: stay on the balanced model, switch up to the heavy one for a hard planning session, then switch back.
- Your choice is remembered for the session. If you are not sure which one you are on, run `/model` and it will show you.

## A sensible starting point

- **If you are on a smaller plan or paying per use:** start on the **balanced** model. Reach for the heavy one only when a task is clearly hard and worth it. This keeps your costs predictable while you learn what each one feels like.
- **If you are on a larger plan with room to spare:** default to the **most capable** model so your everyday work gets the best thinking, and drop to a lighter one when you want speed on something simple.

There is no wrong answer here, and nothing is permanent. Try one, do some real work, and switch if it feels too slow or too shallow. You will develop a feel for it within a day.

## If something went wrong

- **`/model` shows names you don't recognize.** That is fine. Names change as new models ship. The tiers (heavy, balanced, light) work the same way whatever the names. Pick by where a model sits in the list; the more capable ones are usually listed as the premium option.
- **Everything feels slow.** You may be on the heaviest model for light work. Run `/model` and try the balanced one.
- **Answers feel shallow on hard tasks.** The opposite: switch up to the most capable model for that work.
- **You hit a usage limit.** You have spent your plan's allowance. Wait for the refill, switch to a lighter model to stretch what is left, or look at a bigger plan. See [what Claude Code costs](01-what-is-claude-code.md).
