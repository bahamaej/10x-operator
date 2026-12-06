# 2. Open a terminal and install Claude Code

This step opens a terminal on your computer, installs Claude Code from its official page, and checks that it worked. Follow the part for your computer and skip the rest.

## Open a terminal

A terminal is a window where you type commands. Step 3 explains it properly; for now you only need it open.

**Mac**

1. Press `Cmd` and the spacebar together. A search box opens.
2. Type `Terminal` and press `Return`.
3. A window opens with a line of text ending in `%` or `$` and a blinking cursor. That is where you type.

**Windows**

1. Click the Start button, or press the Windows key.
2. Type `PowerShell` and click **Windows PowerShell** in the results. On newer Windows you may see **Terminal** instead; that works too.
3. A window opens with a line of text ending in `>` and a blinking cursor. That is where you type.
4. Check the line starts with `PS`, as in `PS C:\Users\you>`. That means you are in PowerShell. If it does not start with `PS`, you are in Command Prompt, a different program where the install command and later commands fail. Type `powershell` and press `Enter`, and the line will start with `PS`.

**Linux**

Open the app called **Terminal** from your applications, or press `Ctrl`, `Alt` and `T` together.

To paste into a terminal: on Mac, `Cmd` and `V`. On Windows, right-click inside the window, or `Ctrl` and `V`.

## Install Claude Code

Install steps change as new versions ship, so this guide does not copy them. Use the official page, which is kept current:

**[https://code.claude.com/docs/en/setup](https://code.claude.com/docs/en/setup)**

1. Open that page in your web browser.
2. Find the install command for your computer (Mac, Windows or Linux). On Windows, pick the one marked for PowerShell if you opened PowerShell.
3. Copy it, paste it into your terminal, and press `Return` (Mac) or `Enter` (Windows).
4. Wait. It can take a minute or two. When it is done, you get a fresh line to type on.
5. The page also lists anything else your computer needs, such as Git for Windows, which it recommends on Windows. It is recommended, not required. The kit's background steps (hooks) on Windows need Git for Windows or PowerShell 7 to run. Follow what the page says there.

## Check that it worked

Close the terminal window and open a new one (the same way as above). A new window picks up what the install changed. Then type this and press `Return` or `Enter`:

```
claude --version
```

A version number means it worked.

## Optional: check for Python

The kit uses Python, a free programming language, for two things: turning packs on and off, and some steps that run on their own in the background. Everything else works without it, and you can add it later.

To check, type this on Mac or Linux:

```
python3 --version
```

On Windows, type this instead:

```
py --version
```

If you see `Python 3.9` or any higher number, you are set. If you see an error, or a window offers to install developer tools on a Mac, you can install Python from the official page: **[https://www.python.org/downloads/](https://www.python.org/downloads/)**. On Windows, tick the box that adds Python to your path when the installer offers it.

## If something went wrong

- **"command not found" or "not recognized" after installing.** Close every terminal window and open a new one, then try `claude --version` again.
- **The download failed or stalled.** Check your internet connection and run the install command again. Running it twice does no harm.
- **Something on the official page does not match this guide.** Trust the official page. It has a troubleshooting section for each computer.
- **You are stuck.** Note the exact error message, then read step 3 to get more comfortable with the terminal. You can come back to this step.

When `claude --version` shows a version number, go to **[step 3: Terminal basics](03-terminal-basics.md)**.
