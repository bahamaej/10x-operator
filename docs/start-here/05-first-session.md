# 5. Your first session

The last step. You open the terminal inside the project folder, start Claude Code, and run setup. Setup takes about fifteen minutes and ends with one real piece of your own work done. That is the seed: the system grows as you use it, and [`../going-further.md`](../going-further.md) has the modules that build out the rest.

## Open the terminal inside the project folder

Claude Code works on the folder your terminal is in (the idea from step 3). So first, get the terminal inside the project folder.

### If you used git

You are probably there already. Type `pwd`. If the path ends in `10x-operator`, go to "Start Claude Code" below. If not, `cd` into it.

### If you downloaded the zip, on a Mac

1. Open Terminal.
2. Type `cd` and one space. Do not press `Return` yet.
3. In Finder, drag the project folder onto the Terminal window and let go. Terminal types the folder's full path for you.
4. Press `Return`.

### If you downloaded the zip, on Windows

1. Open the project folder in File Explorer.
2. Click once in the address bar at the top (where the folder's path shows), type `powershell`, and press `Enter`. A PowerShell window opens already inside that folder.

On newer Windows you can also right-click inside the folder and choose **Open in Terminal**.

### Check you are in the right place

Type:

```
ls
```

You should see names such as `AGENTS.md`, `CLAUDE.md`, `README.md`, `business`, `docs` and `knowledge`. If you do not, you are probably one folder too high: run `ls`, find the folder with the project's name, `cd` into it, and run `ls` again.

## Start Claude Code

Type:

```
claude
```

**The first time only,** Claude Code asks you to sign in. It opens your web browser to connect your account. Follow the steps there, then come back to the terminal. After the first time it remembers you. The account needs a plan that includes Claude Code; see [step 1](01-what-is-claude-code.md) if sign-in does not let you in. If no browser opens, copy the long link the terminal shows, open it in your browser yourself, sign in, and paste the code the last page gives you back into the terminal.

It may also ask whether you trust the files in this folder, with a warning that the folder has hooks that run commands without asking. Hooks are small scripts the kit runs at set moments, such as loading your notes when a session starts; each one is listed in [the capabilities page](../capabilities.md). This is your own copy of the project, so pick **Yes, I trust this folder**. The first choice, **No, exit**, closes Claude Code.

When it is ready, you see Claude Code's welcome and a line waiting for your message.

**One thing to know before you start: the approval boxes.** Claude Code stops and asks before it runs a command or does something new. You will see a box with the command and a few choices. These boxes are Claude Code looking out for you, and you will see several in your first session.

- **Most are routine.** Reading or writing files in this folder, or running one of the kit's own scripts, is the kit doing its job. Yes is fine.
- **Stop and read when it would** send something, spend money, delete something, or touch files outside this folder.
- **Not sure? Ask.** Pick No (or press Esc) and type "what does that command do?" It explains in plain words, then you decide.
- **The middle choice** ("Yes, and don't ask again" for that kind of command) means you will not be asked about that kind again in this folder. Use it once you are comfortable with it.
- **You set how often it asks.** Shift+Tab switches between modes, shown at the bottom of the screen. The kit leaves your mode as you have it. Ask less as you get comfortable; that is your call.

The kit adds a few protections of its own: Claude Code asks before it edits the kit's scripts, it does not read your `.env` file, and a hook refuses a few dangerous shapes of shell command. Every file it changes is in this folder, where you can read it, and if you use git you can see each change with `git diff`.

## Run setup

Type this and press the run key:

```
run the setup skill
```

You can also type `/setup`. Both start the same thing.

Setup is a conversation. It:

1. Asks two or three questions about how you use AI today, and tells you which of the four levels you are on and where setup takes you.
2. Offers to read your website or a document about your business, so you confirm what it found instead of typing it all.
3. Interviews you about your business: who you are, what you sell, who you serve, how you like to work, and anything that is always or never true. Then a few questions on how you sound.
4. Asks what you need to get done this week.
5. Offers the packs of skills that fit what you said, and turns on none unless you say yes.
6. Does one piece of that work with you, such as an email, a proposal outline, a post or a note to a client, and saves it in your folder.

Answer in your own words. Nothing is locked in: every file it writes is yours to change later, by hand or by asking.

## What you have at the end

- Your business profile, `business/profile.md`, read at the start of every session from now on.
- Your voice and contact details, in `business/brand/`.
- One finished piece of your own work, saved under `business/`, with its location shown to you.
- A summary of what was set up, `knowledge/setup-summary.md`, with two or three next steps.

## How to stop and come back

You can stop at any point, in the middle of setup too.

- **To stop:** type `/exit` and press the run key, or press `Ctrl` and `C` twice. You are back at the plain terminal prompt. Everything saved so far stays in your folder.
- **To come back:** open the terminal, go into the project folder the same way as above, and type `claude`. You do not install or sign in again.
- **To pick up the last conversation where it stopped:** type `claude --continue` instead of `claude`.
- **To pick up setup:** say "run the setup skill" again. It reads what is already filled in and carries on from there.

From then on, each new session starts already knowing your business.

## If something went wrong

- **`claude` says "command not found" or "not recognized".** Close every terminal window, open a new one, go back into the project folder, and try again. If it still fails, go back to [step 2](02-install.md).
- **`ls` does not show `AGENTS.md`.** You are not inside the project folder. Use `ls` and `cd` to find it, as above.
- **Sign-in did not finish.** Make sure a browser window opened and you finished signing in there. If nothing opened, copy the web address Claude Code printed and paste it into your browser.
- **A step in setup needs a command you cannot run.** Setup shows you the command. Copy it into a second terminal window opened in the same folder, or ask it to skip that step for now.
- **You want to check your billing.** Signing in connects your account; your plan and usage are on Anthropic's site, linked from [step 1](01-what-is-claude-code.md).

## You are set up

You installed Claude Code, learned the few terminal commands you need, got the project onto your computer, and ran setup. From here, ask in plain words. "What should I do next?" runs a checkup. "Explain how this works" runs the guide.
