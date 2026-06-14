# 5. Your first session

This is the last step. You will open the terminal inside the project folder, start Claude Code, and type your first thing. After this, you are set up.

## Step one: open the terminal inside the project folder

Claude Code works on whatever folder your terminal is currently "inside" (the idea from step 3). So the trick is to get your terminal inside the project folder before you start it.

Pick whichever matches what you did in step 4:

### If you used git (Option B)

You are likely already inside the folder. Confirm it by typing:

```
pwd
```

If the path ends in `10x-operator`, you are in the right place. If not, `cd` into it. Then skip to "Step two" below.

### If you downloaded the zip (Option A)

You need to point the terminal at the folder. The easiest way is the `cd` plus drag trick:

1. Open your terminal (step 3 reminds you how).
2. Type `cd` followed by a single space. Do not press the run key yet:

   ```
   cd 
   ```

3. Now drag the project folder from your file window (Finder or File Explorer) and drop it onto the terminal window. The terminal fills in the folder's full location for you. No typing the path by hand.

   ![Screenshot: dragging the project folder onto the terminal to fill in its path](img/05-drag-folder-to-terminal.png)

4. Now press the run key (`Return` or `Enter`). You are now inside the project folder.

5. Confirm you are in the right place. Type:

   ```
   ls
   ```

   You should see names like `CLAUDE.md`, `README.md`, `business`, `docs`, and `knowledge` in the list. If you see those, you are exactly where you need to be.

   ![Screenshot: the result of ls inside the project folder showing CLAUDE.md and the main folders](img/05-ls-in-project.png)

   If you do not see those names, you are in the wrong folder. You may be one level too high. Run `ls` to see what is around, then `cd` into the folder that has the project name, and run `ls` again.

## Step two: start Claude Code

Now type the one word that starts it:

```
claude
```

Press the run key.

**The first time only,** Claude Code asks you to sign in. It walks you through connecting your Anthropic account in your web browser. Follow its prompts. This is also where the account you set up for billing (step 1) gets connected. After the first time, it remembers you and skips this.

When it is ready, the terminal changes. Instead of the plain prompt, you see Claude Code's own welcome and an input line waiting for you to type a message to it.

![Screenshot: Claude Code started inside the project, showing its welcome and input line](img/05-claude-code-welcome.png)

## Step three: type your first thing

You are now talking to Claude Code, inside this project. It can already see the project's files. Type this and press the run key:

```
What is this project and what should I do first?
```

It will read the project's own guidance and answer in plain language, pointing you to your real starting point. That answer is the handoff from this setup guide to the rest of the system.

A good natural second move is to run the project's setup interview, which personalizes the system to you. When you are ready, type:

```
/setup
```

That starts a friendly interview that fills in who you are and how you work. You do not have to do it this minute, but it is the recommended next step once you are comfortable.

## How to stop and how to come back

- **To leave Claude Code:** type `/exit` and press the run key, or press `Ctrl` and `C` twice. That returns you to the plain terminal prompt.
- **To come back later:** open your terminal, `cd` into the project folder again (the drag trick still works), and type `claude`. You do not repeat the install or the sign-in.

## If something went wrong

- **`claude` says "command not found."** The install from step 2 did not finish, or you have not opened a new terminal window since installing. Close every terminal window, open a fresh one, `cd` back into the project folder, and try again. If it still fails, revisit [step 2](02-install.md).
- **`ls` does not show `CLAUDE.md`.** You are not inside the project folder. You are probably one level up. Run `ls`, find the folder with the project's name, `cd` into it, and check again.
- **Sign-in did not complete.** Make sure a browser window opened and you finished signing in there, then return to the terminal. If nothing opened, copy any web address Claude Code printed and paste it into your browser by hand.
- **You want to confirm billing is set.** Sign-in connects the account; review your plan or usage settings on Anthropic's site. The [pricing pages from step 1](01-what-is-claude-code.md) link to the right place.

## You are set up

That is the whole path. You installed Claude Code, learned the handful of terminal commands you need, got the project onto your computer, and started a session inside it. From here, let Claude Code itself guide you. Ask it questions in plain language, and run `/setup` when you are ready to make the system yours.
