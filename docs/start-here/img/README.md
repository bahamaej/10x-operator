# Screenshot manifest

This folder holds the screenshots referenced by the Start Here guide. They are captured later, during the clean-install tester pass, on a fresh machine so they match what a brand-new user actually sees.

Each entry below lists the **filename** the guide expects, **which guide step** references it, **which operating system** to capture it on, and **exactly what the image must show.** Capture them at a normal window size, readable text, no personal data on screen (no real names, email addresses, file paths with a real username if avoidable, or account details).

When all images are added, every `![Screenshot: ...]` reference in the guide will resolve. Until then, the surrounding text stands on its own.

## Manifest

| # | Filename | Step | OS | What it must show |
|---|----------|------|-----|-------------------|
| 1 | `02-terminal-mac.png` | 02-install | macOS | The macOS Terminal app freshly opened, showing the prompt and a blinking cursor, nothing typed yet. |
| 2 | `02-powershell-windows.png` | 02-install | Windows | Windows PowerShell freshly opened, showing the prompt and cursor, nothing typed yet. |
| 3 | `03-prompt-labeled.png` | 03-terminal-basics | macOS or Windows | A terminal window with the prompt symbol (`$`, `%`, or `>`) clearly visible, with a simple annotation or arrow labeling "the prompt" where you type. |
| 4 | `04-code-button.png` | 04-get-the-repo | Any (web browser) | The project's GitHub page with the green **`< > Code`** button clicked and its dropdown open, showing the **Download ZIP** option. |
| 5 | `05-drag-folder-to-terminal.png` | 05-first-session | macOS | Mid-action: the project folder being dragged from Finder onto a terminal window that has `cd ` typed, so the path is being filled in. |
| 6 | `05-ls-in-project.png` | 05-first-session | macOS or Windows | The output of `ls` run inside the project folder, showing `CLAUDE.md`, `README.md`, `business`, `docs`, and `knowledge` in the listing. |
| 7 | `05-claude-code-welcome.png` | 05-first-session | macOS or Windows | Claude Code started inside the project folder, showing its welcome screen and the input line waiting for a message. Sign-in already completed; no account details visible. |

**Count: 7 screenshots.**

## Notes for the capture pass

- Capture on a clean install where possible, so the experience matches a first-time user.
- Keep window sizes modest so text stays legible when the image is scaled down in the docs.
- Scrub anything identifying: use a generic account, a generic username in any visible file path, and no notification banners.
- If the GitHub layout or the Claude Code welcome screen has changed by capture time, match the screenshot to what is live and, if needed, adjust the surrounding guide text in the same pass.
