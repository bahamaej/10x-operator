# After the first hour

You have a profile, a voice file and one real piece of your own work saved in your folder. This page is what to do next. None of it has to happen this week. Pick the part that matches the work in front of you.

## Move up from where you are

Start by asking "where do I stand?" or running the `checkup` skill. It reads your files, says which of the four levels you are on (chatbot, assistant, workspace, operating system) and what is still thin, and ends with one next step. [`methodology.md`](methodology.md) explains the levels.

**If you are building the workspace (level 3),** the job is to get your business into the folder and keep it there.

- Let work land in `business/`. Each time the assistant makes something for you, it saves it and tells you where. Client work goes in that client's folder under `business/clients/`.
- Say "remember" when something should stick. The `remember` skill writes it in one place: a rule about the business goes in your profile under Standing instructions, and a rule about how you work goes in `knowledge/MEMORY.md` as one dated line.
- Run the `personalize` skill. It builds your business canvas, customer profile, positioning, voice and bio in order, so every draft after it starts from more of what is true about you.

**If you are moving toward an operating system (level 4),** the job is to hand the repeat work to saved steps and keep what you learn.

- Notice the work you do the same way each time, and make it a skill (see below).
- When a problem takes several tries to solve, say "capture this as a lesson". The `capture-lesson` skill writes it to `knowledge/lessons/`, and the `learnings-researcher` skill finds it the next time the problem comes up.
- When you make a real decision, ask for it to be written to `knowledge/decisions/` with the reasoning. Next month, "what did we decide about this?" has an answer.
- At the end of a session, ask for a handoff. The `session-handoff` skill writes where the work stopped to `knowledge/handoffs/`, so the next session picks up there. In Claude Code, a hook saves a short one on its own before the context is compacted. After a `/clear`, another hook points the new conversation at the handoff the old one saved.

## Turn on a pack when the work calls for it

A pack is a group of skills that stays off until you turn it on. Take your cue from the work, not the list:

- You are drafting something another person will read: turn on `writing`.
- A lead came in, a proposal is due or an invoice needs to go out: turn on `revenue`.
- You keep circling a decision or a problem that keeps coming back: turn on `thinking`.
- A build has several parts and will run over several sessions: turn on `planning`.

```
python3 scripts/kit.py pack list
python3 scripts/kit.py pack on revenue
python3 scripts/kit.py pack off revenue
```

On Windows, type `python` or `py` in place of `python3`. Turning a pack off removes its skills, except any file in them you changed: that one stays, and it is yours from then on. [`capabilities.md`](capabilities.md) lists every skill in every pack with what it does.

A pack you never use is just more to read, so turn one on when you have a use for it.

## Make a skill of your own

When the same kind of job keeps coming up, say "build me a skill that..." or type `/build-skill` in Claude Code. The `build-skill` skill interviews you about the job and the times you would use it, then creates a folder under `.claude/skills/` with a `SKILL.md`: the steps, in plain words, that the assistant follows each time. It uses the open skill format, so the same folder works in any tool that reads skills.

Your skill is yours. The kit did not ship it, so no update ever writes it.

Keep your business detail out of the steps. Names, prices, accounts and preferences go in one setup file in the skill's `references/` folder, named after what it holds in the form `<noun>-setup.md`. The kit's own skills work the same way: `.claude/skills/capture-lesson/references/lesson-setup.md` is where you tell the lesson skill how your lessons work, and it is yours to edit. Updates never overwrite a setup file. To change how a kit skill behaves for your business, edit its setup file or your profile, or make a skill of your own with a new name. Editing a kit skill's steps in place works too, but an update then leaves your edited file as it is, so that file stops getting the kit's improvements.

## Keep your copy current

When a new release comes out, download it (a folder, a `.zip` or a `.tar.gz`, or use its https link) and ask the kit tool what it would change:

```
python3 scripts/kit.py update --plan --from <the new release>
```

The plan lists each kit file it would add, update or remove, and writes nothing. Your files in `business/` and `knowledge/`, your own skills and every setup file are never written. If you edited a kit file, the plan says it will keep your version and where that change belongs. When the plan looks right:

```
python3 scripts/kit.py update --apply --from <the new release>
```

This backs up every file it will touch, then makes the changes. If anything looks wrong afterwards, `python3 scripts/kit.py update --undo` puts the last update back. `python3 scripts/kit.py verify` checks your copy against the kit's file list at any time, and `kit/VERSION` holds the version you have.

## What comes later

Later releases are planned to add more packs, each one taken from the working system after it has held up in real use.

## Ask or report

Open an issue at [github.com/bahamaej/10x-operator/issues](https://github.com/bahamaej/10x-operator/issues). For a problem, say what you ran, what you expected and what happened. For a security problem, use the private route in [`SECURITY.md`](../SECURITY.md) instead.
