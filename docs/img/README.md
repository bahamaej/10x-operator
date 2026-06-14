# Screenshot manifest

This folder holds the screenshots referenced by the root `README.md`. They are captured later, during a tester pass, so they match what a real user actually sees on screen.

Each entry below lists the **filename** the README expects, **which surface** to capture it on, and **exactly what the image must show.** Capture at a normal window size with readable text, and scrub anything identifying: use a generic account, no real names or email addresses, no notification banners, and a generic username in any visible path.

When all images are added, every `![Screenshot: ...]` reference in the README will resolve. Until then, the surrounding text stands on its own.

## Manifest

| # | Filename | Surface | What it must show |
|---|----------|---------|-------------------|
| 1 | `hero-session.png` | Claude Code session inside this project | The hero shot: a real session doing something genuinely useful, not a splash screen. A good candidate is a skill mid-run producing a real result (e.g. the decision sparring partner returning a recommendation, or a content draft passing its authenticity check), with the project name visible and the work readable. It should make a stranger think "I want my work to look like that." Use only fictional or generic data; the Foundry & Fern example in `examples/` is safe source material. |

**Count: 1 screenshot.**

## Notes for the capture pass

- The hero shot carries the top of the README, so it is worth getting right. Favor a moment of real output over an empty prompt. If one frame cannot show both the input and the result clearly, prefer the frame that shows the result.
- Keep the terminal theme legible at README width. Light-on-dark is fine; just make sure the text survives downscaling.
- If the session UI or skill output format has changed by capture time, match the screenshot to what is live and adjust the surrounding README text in the same pass.
