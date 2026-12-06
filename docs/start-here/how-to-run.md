# Ways to run this

The system is a folder of files. The AI tool you run on it can sit in a few different windows. They all work on the same folder, so a file the system writes shows up the same way in each. Pick whichever is most comfortable, and switch any time.

## The options

| Way | What it is like | Best if |
|---|---|---|
| **Terminal** | A plain text window. You type, it answers. | You want the simplest thing, with nothing extra to install. |
| **Claude desktop app** | The Claude app for Mac or Windows, on its Code tab, pointed at the project folder. | You already use the Claude app and want windows and menus, not a terminal. |
| **VS Code** | A free code editor with Claude Code in a side panel and your files in a list on the left. | You want to see your files while you work, and prefer menus to a bare window. |
| **Another terminal app** | A terminal built with extras for AI tools, such as tabs and notifications. | You will run several sessions at once and want them easier to keep track of. |
| **Another AI tool** | A different AI coding tool that reads `AGENTS.md`. | You already use one and want to stay with it. |

## Terminal

This is what the [guided path](README.md) walks you through. You open the terminal, go into the project folder, type `claude`, and you are in.

- **Good:** always there, nothing extra.
- **Less good:** a plain text window can feel bare at first.

## Claude desktop app

The Claude app for Mac and Windows has a Code tab that runs Claude Code on a folder on your computer. Open the app, go to the Code tab, choose the local environment, then pick the project folder with the folder control. Say "run the setup skill" as in the terminal. The official page: [https://code.claude.com/docs/en/desktop](https://code.claude.com/docs/en/desktop)

- **Good:** a normal app window, and no terminal to learn.
- **Less good:** the guided pages in this folder are written for the terminal, so a few steps look different.

## VS Code

VS Code is a free editor many people already have. With the Claude Code extension you get Claude in a panel and your project's files in a list beside it, so you can watch documents appear as the system writes them.

1. Install VS Code from its official site: [https://code.visualstudio.com/](https://code.visualstudio.com/)
2. Open the project folder in VS Code (**File**, then **Open Folder**, then pick the folder).
3. Add the Claude Code extension. The official page says how: [https://code.claude.com/docs/en/vs-code](https://code.claude.com/docs/en/vs-code)

The extension does not replace the install from step 2. The `claude` command still comes from that install.

- **Good:** you see your files; it looks like a normal app.
- **Less good:** one more thing to install and learn.

## Another terminal app

Some terminal apps are built around running AI coding tools, with tabs, side-by-side panes and a notice when a session needs you. Install one from its official site and open it in the project folder; then type `claude` as usual. Clicking a file link inside such an app does not always open the file. If one does not, open the file from Finder, File Explorer or VS Code. The file is in your folder either way.

## Another AI tool

The operating guidance is in `AGENTS.md`, a file other AI coding tools read too. Open your tool in the project folder and say "run the setup skill". `docs/compatibility.md` lists what works in which tool, since a few features (the steps that run on their own at the start and end of a session, for example) exist only in Claude Code. Where a tool lacks them, the system does the same steps when you ask.

## How to choose

- **Want it to work with nothing extra?** The terminal.
- **Want to see your files?** VS Code.
- **Running several sessions at once?** A terminal app built for AI tools.
- **Already use another AI coding tool?** Use it in the same folder.

Your files, your profile and everything the system has learned stay the same whichever window you use.
