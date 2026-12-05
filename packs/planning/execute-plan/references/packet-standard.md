# The packet standard

How a delegated step is handed to a builder, and where the checking happens. Read before writing the first packet of a run.

## Why this exists

An agent re-sends its whole context on every turn, so a step costs roughly (what the agent is carrying) x (how many turns it takes). Two measured build sessions showed it (the setup file, "Where the numbers came from", names them). In both, about half of every agent's tool calls went on finding its way around, about a third on editing, and about one in six on checking. Roughly half of each agent's cost was its starting load, re-sent each turn, before it had read anything about the job. The session that pointed agents at long documents, let them decide page content, and ran review rounds during the work produced a build the person stopped. The session that settled decisions first and handed builders packets shipped, for about a third less.

The cost was never the point. The person's corrections landed on a one-page document for a few thousand tokens, not on a finished build. That is what the order below protects.

## The order of work

1. **Decisions on one page.** Whatever the work is, the judgment gets settled in a short document before anyone builds: what each part is for, what it shows, what it leaves out. For a webpage this is a block contract. For a visual build it is the art direction as line items. For a data change it is the schema, the rule and the done test. The person reads it for look, words and page builds; for a data change the session settles it itself under the door test (the setup file, "Calls that stay the person's").
2. **The resolved spec.** The same decisions with no judgment left in them: the exact strings with a worked example of the whole thing, the exact sizes and tokens, the exact columns. For look, words and page builds the person reads it, so generate their review file and the builder's input from one source, and what was read is what gets built.
3. **A packet per delegated step**, written by the orchestrating session.
4. **The builder builds, runs its done test once, and reports.**
5. **An independent check**, by a checker agent working from a check packet, sized to the stakes (see Verification). The orchestrating session reads its short report.
6. **The person looks.**
7. **One judgment review, after the person's look**, on what changed. A cross-model review follows on large builds, where the setup file names one.

Decisions, contracts, strings and packets are written in the orchestrating session. A builder that is asked to decide content or design will decide it, and the person meets that decision for the first time in a finished build.

## What a packet carries

One self-contained file in the project's folder. The builder reads the packet and the files it edits.

- **Why**, in a few sentences, and the person's own words where they exist.
- **What is decided.** A short list the builder takes as settled and does not re-verify: the strings, the values, the naming, the approach. Standing rules tell every agent to check before it acts. Without this list a builder re-checks everything to be safe.
- **Values, not canon.** "H1 at the h1 size token, a 7 to 5 column split, reuse `.btn--secondary`" and not "follow the design system". "These fourteen strings, exact" and not "write the copy in the brand voice". If the builder would have to open a reference to interpret it, the interpreting belongs in step 1 or 2.
- **Exact targets**: files, and an anchor the builder can jump to (a function name, a selector, a heading), checked against the file as it is now. A stale line number costs more turns than no line number.
- **Hard limits**: what it must not touch, write to, run or submit, and what it must not read. Long source documents stay out of a builder's context; carry the needed lines into the packet.
- **No token estimate, cost figure or output budget in the packet**, or in any executing agent's prompt. Those figures serve the person's approval of the plan and stop there: an estimate an agent can see becomes a ceiling it works to, and a task cut short to fit it costs more than the estimate saved.
- **One done test**, as commands, run when the work is finished. If it fails, fix and run it again. No other checking: no rebuild after each edit, no re-reading a file just edited, no browser loop, no self-review.
- **The report**: files changed, the done test's output, what did not match the packet, what is unfinished.

A packet that needs a second page is usually two steps.

## Builders

- A fresh agent per step. A follow-up goes to a new agent with a new packet, because a used agent carries everything it has already read into every further turn.
- Two builders can share a repository only on files that do not overlap. Tell each which files the other owns.
- A small mechanical change (a text insert, a field list, a one-line fix after a builder reports) is cheaper done by script in the orchestrating session than handed to an agent, whose starting load alone outweighs the job.
- When a builder reports that the packet and the code disagree, the packet was wrong. Fix the packet or rule on it; do not let the builder guess.
- **Without subagents**, the orchestrating session plays the builder: it works from the packet and the files it names only, as a fresh builder would. The check still goes to a different context: a fresh session started with only the check packet.

## Verification

A builder's "build passes" is a report, not evidence, so someone other than the builder checks. That someone is a **checker agent**, not the orchestrating session: every turn in a long orchestrating session re-sends its whole context, which makes it the most expensive place to run a test or read a screenshot. The orchestrator writes the check packet and reads the report.

- **A check packet** is a packet with no change in it: the commands to run, the pages and widths to capture, the values to measure, what each should show, and a report of observed outputs. The checker reports what it saw and does not fix anything. `packet-builder` runs check packets; it starts light and has the tools a check needs.
- **Batch checks at a milestone**, after the steps that make one thing work, not after every step. A check per step pays an agent's starting load each time to confirm what the builder's own done test already showed.
- **Size the check to the stakes, and name it in the plan** the way model tiers are named. A mechanical change with a done test needs the batch check and nothing more. A surface an audience will see gets a judgment check against the contract and the resolved spec on a mid tier. A flagship, outward-facing or irreversible change gets the top-tier review and the cross-model pass, where one is set up. Judgment checks run once the person has looked, so they judge what the person has already steered.
- **A rendered surface has to be looked at.** A build gate and a headless browser cannot see one: a map once passed every gate while drawing a blank frame. The check packet for anything visual, and anything drawn on a canvas, says to open it in a visible browser at the widths that matter, save the screenshots, and report measured values (sizes, column widths, element heights) against the spec and against the sibling surface it should match. The orchestrator opens the saved screenshots only when the report or the person raises something.
- Checks against a shared live store read only. Never submit a form or re-run a write to check one.
- The orchestrating session still checks directly when the check needs what only it holds: the conversation with the person, or a one-line confirmation cheaper than writing a packet.

## The orchestrating session is a cost too

A long session is the most expensive agent in the run: in the measured shipping session the orchestrator alone cost more than all nine builders. The person's approval points (the decisions page, the resolved spec, the first look) are natural places to write a handoff and continue in a fresh session.

## What this replaces

The earlier loop spawned a reviewer agent after every step. A reviewer starts with the same load as a builder, re-reads the same files, and mostly confirms what a script can confirm. Its useful half, executing the verify criterion and reporting what was observed, moves to a light checker agent that runs once per milestone from a check packet. Its judgment half happens once, after the person has looked, when there is a whole thing to judge, at a tier the stakes call for.
