---
name: checkup
description: "Checks how set up this operating system is for the person's business, says where they stand on the four levels, and recommends the next best step. Use when the person asks 'what should I do next', 'is my setup done', 'what is left', or comes back after time away and wants the state of their own system."
license: MIT
---

# Checkup

A friendly status of the person's own system: what is filled in, what is still a placeholder, which level they are working at, and the single best next step. It reads the folder and reports plainly, then points at one action.

Any tool that reads this file can run it: the person may have typed `/checkup` or said "run the checkup skill" or "what is left to set up?". It needs no other input.

## When to use

- The person asks "what should I do next?" or "is my setup finished?"
- They come back after a break and want to know where things stand.
- After setup or a builder, to confirm it landed and suggest what is next.

## When not to use

- To set the system up, use the setup skill.
- To learn what the parts are, use the guide skill.

## Instructions

**Tone:** encouraging and plain. A checkup, not a test. Name what is done, name what is thin without making it feel like failure, and end with one clear step.

### Step 1: Read the state

Check each and note whether it is done, partial, or not started. This step only reads; it changes nothing.

1. **Setup:** is the first line of `business/profile.md` still the comment `kit:not-set-up-yet`? If yes, setup has not run. If the marker is gone, check each section (Who I am, The business, Who we serve, What we sell, How I like to work, Spending line, Standing instructions) for a real answer versus the italic placeholder line it shipped with.
2. **Voice and contact:** do `business/brand/voice.md` and `business/brand/contact.md` still hold bracketed placeholders that start with the word CUSTOMIZE? Count how many remain in each.
3. **The business in depth:** which of these exist: `business/canvas.md`, `business/customer-profile.md`, `business/positioning.md`, `business/founder-bio.md` (each made by the builder skill of the same name), and anything in `business/offers/`?
4. **Work saved:** any real files in `business/content/`, `business/clients/` or `business/projects/` (beyond their README and guidance files)? Any contact or deal files in `business/crm/contacts/` and `business/crm/deals/`, and any row in `business/crm/pipeline.md`? Any `.qc.md` check file in `business/content/`, or a `PRD.md` in a project folder?
5. **Their own skills:** any folder under `.claude/skills/` that the kit did not ship (not listed in `kit/owned.json` and not a pack's skill)?
6. **Memory:** any real entries in `knowledge/decisions/`, `knowledge/lessons/` or `knowledge/handoffs/`, and any lines in `knowledge/MEMORY.md` beyond its starter text?
7. **Packs:** run `python3 scripts/kit.py pack list` (on Windows, `python` or `py` in place of `python3`) to see which are on. If you cannot run commands, read `kit/state.json` if it exists; if it does not, no pack has been turned on.

### Step 2: Place them on the four levels

From what Step 1 found (`docs/methodology.md` has the full page):

- Setup not run: the folder is installed but does not know them yet. They are working at whatever level they were before, often chatbot or assistant.
- Profile filled in and some work saved under `business/`: **workspace**, level 3.
- Using skills for repeat work, packs on, decisions and lessons being kept in `knowledge/`: **operating system**, level 4.

Say it in one line, with what would move them up.

### Step 3: Report plainly

- A one-line headline, for example: "Your profile and voice are set; your customer profile and positioning are still empty."
- A short list of what is done.
- A short list of what is not done or still a placeholder, in plain words, with the file each lives in.

### Step 4: Recommend one next step

Pick the single most useful next action and offer to start it:

- Profile marker still there: "Run the setup skill first. It takes about fifteen minutes and ends with a real piece of your work done."
- Otherwise, follow the module order in `docs/going-further.md` (0 Setup, 1 Know your business, 2 Package what you sell, 3 Find and win clients, 4 Deliver and bill, 5 Write for your market, 6 Keep what you learn, 7 Make it yours). Say which modules are done, which are partly done and which have not started, and recommend the first one not done, with the words to start it and its rough time from that page. Modules 3 and 4 fill in as leads and clients arrive: when the person has a lead or a client in hand now, that comes first. When they have none yet, say so and recommend the next module that does not wait on one.
- When the person asks whether their system is built out, answer from the modules: name the ones not yet used, not only the facts they still have to supply. "Built out" means every module has run at least once, not that every file is perfect.

## Examples

**Request:** `/checkup` on a fresh copy
**Expected:** "Your system is installed but does not know your business yet." Nothing listed as done; recommends the setup skill and offers to start it.

**Request:** "what is left to set up?" after setup
**Expected:** Profile, voice and contact confirmed; canvas and positioning named as empty; level 3 named; recommends the personalize skill.

**Request:** `/checkup` on a copy in steady use
**Expected:** Confirms what is done, names one thin spot (for example no decisions kept yet), places them at level 4 or says what would, and recommends one skill or pack.
