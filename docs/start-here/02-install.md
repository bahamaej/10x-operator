# 2. Install Claude Code

This step puts Claude Code on your computer. Find your operating system below and follow only that section. You can ignore the other two.

> **One source of truth.** Install steps can change as new versions ship. The commands below are the common path, but the official install page is always correct if anything here looks different from what you see:
> [https://docs.anthropic.com/en/docs/claude-code/setup](https://docs.anthropic.com/en/docs/claude-code/setup)
> If a command below does not match that page, trust the page.

You will be typing into the terminal in the steps below. If you have never opened one, that is fine. This step tells you exactly what to type. Step 3 explains what the terminal is in full.

---

## macOS

1. Open the **Terminal** app. Press `Cmd` and the spacebar at the same time to open Spotlight search, type `Terminal`, and press `Return`.

   ![Screenshot: the macOS Terminal app open and ready](img/02-terminal-mac.png)

2. Copy the line below, paste it into the Terminal window, and press `Return`:

   ```
   curl -fsSL https://claude.ai/install.sh | bash
   ```

3. Wait. It downloads and sets up Claude Code. This can take a minute or two. When it finishes, it prints a message and gives you back a fresh line to type on.

4. Confirm it worked. Type this and press `Return`:

   ```
   claude --version
   ```

   If you see a version number, you are done. If you see "command not found," close the Terminal window completely, open a new one, and try `claude --version` again. (A new window picks up the change the install made.)

---

## Windows

1. Open **PowerShell**. Click the Start menu, type `PowerShell`, and click "Windows PowerShell" in the results.

   ![Screenshot: Windows PowerShell open and ready](img/02-powershell-windows.png)

2. Copy the line below, paste it into the PowerShell window (right-click pastes), and press `Enter`:

   ```
   irm https://claude.ai/install.ps1 | iex
   ```

3. Wait for it to download and set up. This can take a minute or two. When it finishes, it gives you back a fresh line to type on.

4. Confirm it worked. Close the PowerShell window, open a new one (Start menu, type `PowerShell`, click it), then type this and press `Enter`:

   ```
   claude --version
   ```

   If you see a version number, you are done. If you see an error about the command not being found, the official install page has a Windows troubleshooting section: [https://docs.anthropic.com/en/docs/claude-code/setup](https://docs.anthropic.com/en/docs/claude-code/setup).

---

## Linux

The Linux path is the same command as macOS. Open your terminal and run:

```
curl -fsSL https://claude.ai/install.sh | bash
```

Then close the terminal, open a new one, and confirm with:

```
claude --version
```

If `curl` is not installed, your distribution's package manager installs it (for example, `sudo apt install curl` on Debian or Ubuntu). The official setup page covers the details: [https://docs.anthropic.com/en/docs/claude-code/setup](https://docs.anthropic.com/en/docs/claude-code/setup).

---

## If something went wrong

- **"command not found" after installing.** Close every terminal window and open a brand new one. The install changes a setting that only new windows pick up. Then try `claude --version` again.
- **The download failed or stalled.** Check that you are connected to the internet, then run the install command again. Running it twice does no harm.
- **The command looks different from the official page.** Trust the official page: [https://docs.anthropic.com/en/docs/claude-code/setup](https://docs.anthropic.com/en/docs/claude-code/setup). It is kept current; this guide is a snapshot.
- **You are stuck.** Do not worry about understanding the command yet. Note the exact error message you see and move on to step 3 to get comfortable with the terminal. You can come back to this step.

When `claude --version` shows a version number, go to **[step 3: Terminal basics](03-terminal-basics.md)**.
