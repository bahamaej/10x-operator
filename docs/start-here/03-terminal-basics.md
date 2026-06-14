# 3. Terminal basics

You used the terminal in step 2 by copying and pasting. This step explains what it actually is and teaches you the five commands you need. That is all you need to run this project. You are not learning to code. You are learning to find your way around.

## What a terminal is

A terminal is a window where you type commands instead of clicking buttons. You type a line, press the key to run it (`Return` on Mac, `Enter` on Windows), and the computer does the thing and prints a result.

That is the whole idea. A button hides the command behind a picture. The terminal just shows you the command. Anything you can do by clicking, you can do by typing, and some things are faster to type.

You will hear three names for roughly the same thing: **terminal**, **command line**, and **shell**. Treat them as the same for now.

## How to open it

- **macOS:** Press `Cmd` and the spacebar together, type `Terminal`, press `Return`.
- **Windows:** Click Start, type `PowerShell`, click "Windows PowerShell."
- **Linux:** Look for an app called **Terminal** in your applications, or press `Ctrl` `Alt` `T`.

When it opens, you see a line ending in a symbol like `$` or `%` or `>`, with the cursor blinking after it. That symbol is the **prompt.** It means the terminal is waiting for you to type. You type after the prompt, never before it.

![Screenshot: a terminal window with the prompt labeled](img/03-prompt-labeled.png)

## The idea of "where you are"

This is the one concept worth slowing down for. At every moment, the terminal is "inside" one folder on your computer. Commands you type act on that folder. So before you do anything, it helps to know which folder you are in and what is inside it.

Think of it like a file window (Finder on Mac, File Explorer on Windows), except instead of seeing the folder, you ask about it by typing.

## The five commands you need

You only need these five to get through this guide. Type each one and press the run key.

### 1. `pwd`: "where am I?"

Type:

```
pwd
```

It prints the full path of the folder you are currently in, like `/Users/yourname`. "pwd" stands for "print working directory." Use it any time you are unsure where you are.

### 2. `ls`: "what is in here?"

Type:

```
ls
```

It lists the files and folders inside your current folder. "ls" is short for "list." Use it to check that the thing you expect is actually there.

### 3. `cd`: "go into a folder"

Type `cd` followed by a space and the name of a folder you want to enter:

```
cd Downloads
```

That moves you into the `Downloads` folder. Now `pwd` would show you are inside it, and `ls` would show what is in `Downloads`. "cd" stands for "change directory" (directory is another word for folder).

To go back up to the folder above the one you are in, type two dots:

```
cd ..
```

The two dots mean "the folder one level up." This is how you back out.

### 4. Running a command

Some things you type are not navigation, they are a tool you run. You already did this in step 2 with `claude --version`. The pattern is always the same: type the name of the tool, sometimes followed by extra words that adjust what it does, then press the run key. The extra words that start with two dashes, like `--version` or `--help`, are called **flags.** They are normal and safe.

### 5. `claude`: "start Claude Code"

Typing this one word starts Claude Code in whatever folder you are currently in:

```
claude
```

You will use this in step 5, after you have moved into the project folder. Do not run it yet.

## A few habits that save you

- **Type names exactly.** Computers are picky. `Downloads` and `downloads` can be treated as different. Copy and paste when you can.
- **Use Tab to autocomplete.** Start typing a folder name and press the `Tab` key. The terminal often finishes the name for you. This prevents typos.
- **Up arrow repeats the last command.** Press the up arrow key to bring back the last thing you typed, so you can run it again or fix a small mistake.
- **A command with no output usually worked.** Many commands say nothing when they succeed. Silence is not an error. An error prints a message, often with the word "error" or "not found" in it.
- **You cannot break your computer by typing the commands in this guide.** `pwd`, `ls`, and `cd` only look around and move you. They change nothing.

## Practice for two minutes

Try this sequence to get the feel. Type each line, press the run key, and notice what changes:

```
pwd
ls
cd Downloads
pwd
ls
cd ..
pwd
```

Watch how `pwd` changes when you `cd` into a folder and back out. Once that makes sense, you know enough.

## If something went wrong

- **"No such file or directory" after `cd`.** The folder name was typed wrong, or it is not in your current folder. Run `ls` to see the exact names available, then `cd` into one of those.
- **Nothing happens when you type.** Make sure you clicked inside the terminal window first so it has focus, then type.
- **You feel lost about where you are.** Run `pwd`. It always tells you. There is no way to get truly lost.

When `pwd`, `ls`, and `cd` make sense, go to **[step 4: Get the project files](04-get-the-repo.md)**.
