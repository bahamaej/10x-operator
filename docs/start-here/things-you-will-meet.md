# Things you will meet in the terminal

A short list of what new terminal users run into, with one line on each. None of it is a problem. Skim it once and keep going.

## While Claude works

- **Code-looking text scrolling by.** That is Claude reading files and running the kit's scripts. You do not need to read it. The answer comes at the end, in plain words.
- **An approval box.** Claude Code asks before some commands. Read the one line it shows; if you are not sure, press `Esc` and ask "what does that do?" How often it asks is set by the mode at the bottom of the screen; `Shift+Tab` changes it.
- **A one-time box about auto mode.** The first time auto mode meets your setup, Claude Code may ask to learn about your environment. Say yes; it does not ask again.
- **To stop Claude mid-answer,** press `Esc`. Your files stay as they were at that moment, and you can say what you want instead.

## Files

- **A long file path in an answer,** such as `business/proposals/2026-12-07-harborline.md`. That is where the file is saved, inside your project folder. To open it, say "open it", or find it in Finder, File Explorer or VS Code.
- **Files ending in `.md`.** Plain text with light formatting (`#` for headings, `-` for lists). Any text editor opens them; VS Code shows them formatted.
- **You do not have to edit files yourself.** Ask for the change in plain words and Claude makes it.

## Words the kit uses

- **A skill** is a set of steps for one kind of job, such as a proposal or an invoice. Ask for the job in plain words and the right skill runs.
- **A pack** is a group of skills for one area (revenue, writing, planning, thinking, research). Setup turns on the ones that fit your business.

## Long conversations

- **The conversation gets long.** Claude Code summarizes the earlier part on its own and keeps going.
- **Starting fresh.** Type `/clear` for a clean conversation. Your files and your business profile stay; the next message starts with them loaded.
- **Coming back later.** `claude --continue` picks up the last conversation.

## Tools that make it easier

| Tool | What it gives you | Where |
|---|---|---|
| **VS Code** | Your files in a list beside the chat, and `.md` files shown formatted. Free, Mac and Windows. | [code.visualstudio.com](https://code.visualstudio.com/), then the [Claude Code extension](https://code.claude.com/docs/en/vs-code) |
| **cmux** | A Mac terminal app built for AI tools: tabs down the side, a notice when a session needs you, files open inside it. Free. | [cmux.com](https://cmux.com/) |
| **Claude desktop app** | Claude Code in a normal app window on its Code tab, with no terminal. | [code.claude.com/docs/en/desktop](https://code.claude.com/docs/en/desktop) |

More on each in [Ways to run this](how-to-run.md).
