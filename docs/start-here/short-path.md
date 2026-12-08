# The short path

For you if you already work in a terminal and have an AI coding tool installed. If you have never opened a terminal, take the [guided path](README.md) instead.

## 1. Get the files

Clone the repo, or download it as a zip from the green `Code` button on the project page and unzip it.

```
git clone https://github.com/bahamaej/10x-operator.git
cd 10x-operator
```

Your business will live in these files. If you later put your copy on GitHub or another host, make it a private repository.

## 2. Open your tool in the folder

```
claude
```

Claude Code reads `CLAUDE.md`, which loads `AGENTS.md` and your business profile. Another tool that reads `AGENTS.md` works from the same files; `docs/compatibility.md` says what works where.

## 3. Say "run the setup skill"

In Claude Code you can also type `/setup`. Setup:

1. Asks two or three questions to place you on the four levels (chatbot, assistant, workspace, operating system) and says where setup takes you. The levels are explained in `docs/methodology.md`.
2. Offers to read your website or a document about your business, so you confirm instead of typing it all in.
3. Interviews you for your profile: who you are, the business, who you serve, what you sell, how you like to work, a spending line, and standing instructions. Then a short pass on your voice and contact details.
4. Turns on the packs that fit what you said and tells you which, and why. Any pack can be turned off again.
5. Does one real piece of the work you said you need this week (an email, a proposal outline, a post, a client note) and saves it.

Packs can be listed and turned on by hand too. Python 3.9 or later is needed for this; on Windows, type `python` or `py` in place of `python3`.

```
python3 scripts/kit.py pack list
python3 scripts/kit.py pack on writing
```

## What you have after setup (about fifteen minutes)

- `business/profile.md`, filled in. It is read at the start of every session, so the system knows your business without being told again.
- `business/brand/voice.md` and `business/brand/contact.md`, so drafts sound like you and carry the right contact details.
- One finished piece of your own work, saved under `business/`.
- `knowledge/setup-summary.md`: what was written, which packs are on, and two or three next steps.

Setup writes only files in `business/` and `knowledge/`, plus the kit tool's own record of which packs are on (`kit/state.json`). It never edits `AGENTS.md`, `CLAUDE.md` or `.claude/settings.json`; those belong to the kit, and an update replaces them without touching your files.

## Stop and come back

Close the session whenever you like (`/exit` in Claude Code). Next time, open the tool in the same folder: your profile and memory load on their own in Claude Code. In another tool, start by saying "read my profile and the newest handoff".

## Next

Setup is the seed; the system grows as you use it. [`../going-further.md`](../going-further.md) has the modules that build out the rest, in order, with what each one builds and roughly how long it takes. Module 1 is the `personalize` skill: your canvas, customer profile, positioning, voice and bio. Any time, ask "what's next?" or run the `checkup` skill, and it names the next module for where you are.
