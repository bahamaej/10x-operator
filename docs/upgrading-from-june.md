# Moving a June copy to release 1.0

This page is for you if you took a copy of the kit in June, before release 1.0. Your business files come with you. The kit's own files are replaced by the new ones.

There is no automatic update from a June copy. The update tool in 1.0 (you run it as `python3 scripts/kit.py update --plan --from <the new release>`, then again with `--apply`) tells your changes apart from the kit's by a list of the kit's files and a version number, both kept in the `kit/` folder. A June copy has neither, so the tool cannot tell which files are yours. The move is done by hand instead: take a fresh copy of 1.0, then bring your own files across. After that, every later release can arrive through the update tool, which never writes your files.

Your June folder stays exactly as it is through every step below. Keep it until the new copy is working; it is your backup.

## How long it takes

- **Minutes:** taking the fresh copy (step 1), copying your folders across (steps 2 and 3), turning packs on (step 6) and the checks (steps 7 and 8).
- **A careful half hour:** moving your business details out of the old `CLAUDE.md` (step 4) and sorting your own skills, agents and rules (step 5). Allow longer if you built many skills of your own or edited the kit's skills in June.

## What changed since June

Read this first, so the steps make sense.

- **Your business details have one home.** In June, setup wrote your name, mission, offer and customers into `CLAUDE.md`. In 1.0 they go in `business/profile.md`, a page that is yours and that no update writes. `CLAUDE.md` and `AGENTS.md` now belong to the kit, and every update replaces them.
- **`AGENTS.md` is a real file.** In June it was a link to `CLAUDE.md`. Now it holds the operating guidance for any AI tool, and `CLAUDE.md` loads it and your profile into Claude Code.
- **Memory you ask for goes in your folder.** In June, the guidance told the assistant to keep light preferences in Claude Code's own memory. In 1.0, "remember that..." runs the new remember skill, which writes the fact into `knowledge/` or your profile, in the one place it belongs. Claude Code's own memory stays on, as Claude Code ships it.
- **Optional skills moved into packs.** A pack is a group of skills that stays off until you turn it on. Step 6 lists which of your June skills went where.
- **More hooks.** A hook is a small script Claude Code runs on its own at a set moment. June's hooks loaded the memory index at the start and wrote a digest at the end. Release 1.0 adds hooks that refuse shell commands shaped like an attack, show how full the conversation is, and save where work stood before a long conversation is compacted. `.claude/hooks/README.md` lists them all.
- **The four levels.** The method name the June copy used is retired; the four levels (chatbot, assistant, workspace, operating system) in `docs/methodology.md` replace it.

These parts of the June copy were removed. Each row says what does the job now.

| Removed from the June copy | What does the job in 1.0 |
|---|---|
| The business-advisor agent | The `strategy-read` skill in the planning pack |
| The content-writer agent | The writing pack: `writing-memo` hands each piece to a fresh writer |
| The brief-generation and content-drafting skills | `writing-memo` and `writing-standards` in the writing pack |
| The old scoring in content-authenticity, and the separate authenticity checklist | The new `content-authenticity` in the writing pack, with its scanners |
| The request-from-backend skill | Nothing. The kit runs no data backend. Principle 8 in `AGENTS.md`, "Never invent", covers the part that mattered: say what the system cannot produce instead of making up a result |
| The HTML operator guide | `docs/start-here/`, `docs/capabilities.md`, `docs/compatibility.md` and the guide skill |
| The June rule files (planning lifecycle, quality gates, research first, batch operations, post-compact) | The pages in `docs/principles/` and the short checks in `.claude/rules/`. The after-compaction recap became a hook that saves a handoff before the conversation is compacted |
| The PRD template in the templates folder | `packs/planning/new-prd/assets/prd-template.md`, in the planning pack |
| The setup summary in the top folder | Setup now writes `knowledge/setup-summary.md` |
| The greeting for a copy set up by someone else and handed over | The session-start hook says when a copy is not set up yet and points to the setup skill |

## The steps

### 1. Take a fresh copy of 1.0

Put it in a new folder, beside the old one. Do not pull the new release into your June folder: you edited `CLAUDE.md` there, and the new kit replaces that file.

```
git clone https://github.com/bahamaej/10x-operator.git 10x-operator-1.0
```

Or download the zip from the green `Code` button on the project page and unzip it into a new folder. Check the version:

```
cd 10x-operator-1.0
python3 scripts/kit.py version
```

On Windows the command may be `python` instead of `python3`.

You can do steps 2, 3 and 5 by hand, or open Claude Code in the new folder, give it the path of your old folder and this page, and ask it to do them. Copying is safe to get wrong, because the old folder is untouched. Check its work against the lists below either way.

### 2. Copy your `knowledge/` folder across

Copy these from the old `knowledge/` into the new one: `decisions/`, `lessons/`, `handoffs/`, `research/`, `summaries/`, and any file or folder you made yourself.

Two files need a little care:

- **The memory index.** The new `knowledge/MEMORY.md` has a shorter top part that matches how 1.0 works. Keep it. Copy your own entries (the lines under the two lists in your old index) into the matching lists in the new one: standing facts under "Standing facts", decisions and pointers under "Decisions, lessons and pointers". Leave the old index's long top part behind. It points facts to `CLAUDE.md` files, which 1.0 no longer uses for your details.
- **The README.** Leave the old `knowledge/README.md` behind unless you wrote in it. The new one describes 1.0.

If your old top folder has the summary setup wrote in June, copy it into `knowledge/` with a name of its own, such as `setup-summary-june.md`, so it does not clash with the one 1.0 setup writes.

**Claude Code's own memory.** A few preferences may live there and nowhere in your files. Claude Code ties that memory to a folder's path, so it loads in sessions in the old folder, not the new one. Open Claude Code in the old folder and ask: "List everything in your built-in memory for this project." For each item worth keeping, decide its home: a rule about the business goes in step 4 with your other standing instructions; a rule about how you work goes into `knowledge/MEMORY.md` as one dated line.

### 3. Copy your `business/` folder across

Copy these from the old `business/` into the new one, replacing the starter files of the same name:

- `brand/voice.md`, `brand/contact.md` and `brand/billing.md`
- `offers/`, all of it
- `crm/pipeline.md`, `crm/contacts/` and `crm/deals/`
- each client's folder inside `clients/`, and each project's folder inside `projects/`, whole, including any notes file you kept in one
- everything you made in `content/`
- any other file or folder you made under `business/`

Leave these behind:

- The `AGENTS.md` and `CLAUDE.md` that sit directly in `business/clients/` and in `business/projects/`. In 1.0 those four files belong to the kit. If you added lines to them in June, move a rule that covers all clients to your profile's standing instructions in step 4, and a fact about one client into that client's folder.
- The `README.md` files, unless you wrote in them. The new ones describe 1.0.

Your new `business/profile.md` has no June counterpart, so nothing replaces it. Step 4 fills it in.

If you keep keys in a `.env` file in the old top folder, copy it into the new top folder too.

### 4. Move your business details into `business/profile.md`

This is the careful part. Your June `CLAUDE.md` holds your business details among the kit's own text. Only your details move. The kit's text stays behind, because the new `AGENTS.md` carries the current version of it.

You have two ways to do it.

**Run the setup skill and give it the old file.** Copy your old `CLAUDE.md` into the new `business/` folder under another name, such as `business/june-claude.md`. Use another name so that no tool mistakes it for live instructions. Then open Claude Code in the new folder and say: "run the setup skill, and read `business/june-claude.md` first." Setup reads it, shows you what it picked up, and fills in the profile with you. It also reads the voice and contact files you copied in step 3, so you confirm them rather than start again. When the profile is done, delete the copy or move it into `knowledge/` as a record.

**Or move it by hand.** Open the old `CLAUDE.md` beside the new `business/profile.md` and move each part:

| In your June `CLAUDE.md` | Where it goes in 1.0 |
|---|---|
| The identity line: your business name, your name and role | "Who I am" and "The business" in the profile |
| The mission line | "The business" |
| "What we do" under Business Context | "What we sell" |
| "Who we serve" | "Who we serve" |
| "Voice", the three words | Check they are in `business/brand/voice.md`; setup wrote them there too |
| Lines you added to "Key constraints" | "Standing instructions", one line each, with the reason |
| Rows you added to the agent routing table, for agents of your own | The `description` line at the top of that agent's file (step 5) |
| Any other line you or the assistant added. The June guidance told the assistant to put lasting facts about the business in `CLAUDE.md`, so read the whole file | A rule about the business goes in "Standing instructions". A rule about how you work goes in `knowledge/MEMORY.md` as one dated line |

The shipped constraints (no message sent without approval, nothing made up, each client kept apart) are already in the new `AGENTS.md`. Move only the ones you added.

The profile has one section June did not have: "Spending line", the most a single paid run may cost before the assistant asks you. Fill it in, or leave it empty and every paid call waits for you.

When the profile is filled in, delete its first line, the comment that says `kit:not-set-up-yet`. Setup removes it for you; by hand, you remove it.

### 5. Bring your own skills, agents and rules

Anything you built yourself copies across unchanged: a skill folder you made into the new `.claude/skills/`, an agent file into `.claude/agents/`, a rule file into `.claude/rules/`. Anything the kit did not ship is yours, and no update writes it.

Two checks first:

- **Name clashes.** If one of yours has the same folder or file name as one of the kit's, rename yours. For a skill, change the folder name and the `name:` line at the top of its `SKILL.md` to match each other. The kit's skill names are all in `docs/capabilities.md`. Its agents are `web-researcher` and, from the planning pack, `packet-builder`. Its rules are the files in `.claude/rules/`. If you skip this, turning a pack on refuses and tells you which folder is in the way.
- **Tool lists in your agents.** The June agent builder wrote an `allowed_tools:` line. Claude Code does not read that key, so an agent written that way gets every tool. In each agent of your own, change `allowed_tools:` to `tools:` and list the tools on one line, the way `.claude/agents/web-researcher.md` does.

Do not copy the kit's own June skills, agents or rules. The new copy has the current versions, and the removed ones are in the table above. If you want to keep a removed agent, such as business-advisor, copy it as your own and fix its tool list as above.

If you edited one of the kit's skills in June, carry your change into its 1.0 home, not the old file. A detail about your business goes in your profile, or in the skill's setup file if it has one (`references/<name>-setup.md` inside the skill's folder). A change to how the skill works goes in a skill of your own with a new name. If you took the June copy with `git`, `git status` and `git diff` in the old folder show the files you changed and have not committed.

Three more things of yours, if you have them:

- **Templates you edited.** The files in `templates/` belong to the kit. Put your own version in `business/`.
- **Personal settings.** If you changed the June `.claude/settings.json`, put those changes in `.claude/settings.local.json` in the new copy. The kit's settings file is replaced by updates; the local one is yours.
- **Scripts or other files you added** anywhere else. Copy them across.

### 6. Turn on the packs you used

In June, every skill was always on. In 1.0 these June skills live in packs. Turn on the packs whose skills you use.

| Pack | Your June skills now in it | Added in 1.0 |
|---|---|---|
| revenue | call-feedback, cold-outreach, contract-drafter, follow-up-writer, generate-invoice, lead-qualification, lead-scoring, meeting-actions, meeting-capture, offer-builder, pipeline-review, proposal-builder, status-reporting | |
| thinking | bias-check, decision-toolkit, focus-system, learn-it, negotiate-it, persuade-it, problem-solver, systems-thinker, validate-it | |
| planning | new-prd | execute-plan, project-close, settled-sweep, strategy-read, and the packet-builder agent |
| writing | content-authenticity (rewritten) | writing-memo, writing-standards |

Every other June skill that was not removed is still always on.

```
python3 scripts/kit.py pack list
python3 scripts/kit.py pack on revenue
python3 scripts/kit.py pack on thinking
```

Each `pack on` lists the skills it added and ends with "The pack ... is on." Turn one off any time with `python3 scripts/kit.py pack off <name>`.

### 7. Check the copy

```
python3 scripts/kit.py verify
```

It should end with "Verify passed". On the way it prints a line for each file it noticed:

- **"Treated as yours"** names a file of yours outside `business/` and `knowledge/`, such as your own skills. That is expected.
- **"You changed the kit file ..."** means a kit file differs from the one shipped. If you did not mean to change it, you probably copied a June file over it in step 3 or 5. Put the new one back from a fresh download.

### 8. Start a session and check

Open Claude Code in the new folder and ask: "What does my business sell?" The answer should come from your profile. Then ask it to remember one small thing, and find the new dated line in `knowledge/MEMORY.md`. If both work, the move is done. Keep the June folder a while longer, then archive it.

From here on, a new release arrives through the update tool. Run `python3 scripts/kit.py update --plan --from <the new release>` to see what it would change, then `python3 scripts/kit.py update --apply --from <the new release>`. It shows its plan before writing anything and never changes or removes a file of yours in `business/` or `knowledge/`. `docs/keeping-current.md` explains how.

If something in the move does not match this page, open an issue on the repo's GitHub page and say what you saw.
