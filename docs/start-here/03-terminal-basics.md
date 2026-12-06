# 3. Terminal basics

You opened a terminal in step 2. This step explains what it is, what a folder path is, and the few commands you need. You are not learning to code. You are learning to find your way around.

## What a terminal is

A terminal is a window where you type commands instead of clicking buttons. You type a line, press the key to run it (`Return` on Mac, `Enter` on Windows), and the computer does it and prints a result.

A button hides the command behind a picture. The terminal shows you the command. Anything you can do by clicking, you can do by typing.

You will hear three names for roughly the same thing: **terminal**, **command line** and **shell**. Treat them as the same.

## The prompt

When the terminal opens, the last line ends in a symbol such as `%`, `$` or `>`, with the cursor blinking after it. That line is the **prompt**. It means the terminal is waiting for you. You type after the symbol, never before it. The text before the symbol often shows which folder you are in.

## What a folder path is

Every file and folder on your computer has an address, called its **path**. A path lists the folders you go through to reach it, from the top down, with a separator between each folder.

- **On a Mac**, folders are separated by `/`. Your project might be at `~/Documents/10x-operator`. The `~` is short for your home folder, the one with your user name that holds Documents, Downloads and Desktop.
- **On Windows**, folders are separated by `\` and the path starts with a drive letter. Your project might be at `C:\Users\yourname\Documents\10x-operator`.

You rarely type a full path by hand. Step 5 shows a way to have the computer fill it in for you.

## Where you are

At every moment, the terminal is "inside" one folder. Commands you type act on that folder. So it helps to know which folder you are in and what is in it. Think of it like a Finder or File Explorer window, except you ask about the folder by typing instead of looking.

## The commands you need

These work the same way on Mac, Windows PowerShell and Linux. Command Prompt on Windows is different, and these commands may fail there. If your Windows prompt does not start with `PS`, see the `PS` check in step 2.

### `pwd`: where am I?

```
pwd
```

Prints the path of the folder you are in. Use it whenever you are unsure.

### `ls`: what is in here?

```
ls
```

Lists the files and folders inside the folder you are in. Use it to check that what you expect is there.

### `cd`: go into a folder

Type `cd`, a space, and the name of a folder inside the one you are in:

```
cd Documents
```

Now `pwd` shows you are inside `Documents`. To go back up one level, type two dots:

```
cd ..
```

If a folder name has a space in it, put the name in quotes: `cd "My Projects"`.

### Running a tool

Some commands run a tool instead of moving you around. You did this in step 2 with `claude --version`: the tool's name, then extra words that adjust what it does. Extra words that start with two dashes, like `--version`, are called **flags**. They are normal and safe.

### `claude`: start Claude Code

```
claude
```

Starts Claude Code in the folder you are in. You will use this in step 5, inside the project folder. Do not run it yet.

## Habits that help

- **Type names exactly.** `Documents` and `documents` can be different. Copy and paste when you can.
- **Press Tab to finish a name.** Type the first few letters of a folder and press `Tab`. The terminal often fills in the rest.
- **The up arrow brings back the last command**, so you can run it again or fix a typo.
- **No output usually means it worked.** Many commands say nothing when they succeed. An error prints a message, often with "error" or "not found" in it.
- **These commands cannot harm your computer.** `pwd`, `ls` and `cd` only look around and move you. They change nothing.

## Practice for two minutes

Type each line, press the run key, and watch what changes:

```
pwd
ls
cd Documents
pwd
ls
cd ..
pwd
```

Once you see `pwd` change as you go into a folder and back out, you know enough.

## If something went wrong

- **"No such file or directory" or "cannot find path" after `cd`.** The name was typed differently, or the folder is not inside the one you are in. Run `ls` to see the exact names, then `cd` into one of them.
- **Nothing happens when you type.** Click inside the terminal window first so it has focus.
- **You feel lost.** Run `pwd`. It always tells you where you are.

When `pwd`, `ls` and `cd` make sense, go to **[step 4: Get the project files](04-get-the-repo.md)**.
