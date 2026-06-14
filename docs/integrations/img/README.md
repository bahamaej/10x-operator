# Screenshot manifest

This folder holds the screenshots referenced by the Integrations guides. They are captured later, during a tester pass, so they match what a real user actually sees on screen.

Each entry below lists the **filename** the guide expects, **which guide** references it, **which operating system or surface** to capture it on, and **exactly what the image must show.** Capture at a normal window size with readable text, and scrub anything identifying: use a generic account, no real names or email addresses, no notification banners, and a generic username in any visible path.

When all images are added, every `![Screenshot: ...]` reference in the guide will resolve. Until then, the surrounding text stands on its own.

## Manifest

| # | Filename | Guide | Surface | What it must show |
|---|----------|-------|---------|-------------------|
| 1 | `first-integration-research-gate.png` | first-integration (Gate 1) | Claude Code session | The research-gate result in the session: the tool being vetted on the five checks (security, license, maintenance, fit, known vulnerabilities) and a clear GO verdict at the end. No real account data. |
| 2 | `first-integration-permission-prompt.png` | first-integration (Gate 2a) | Claude Code session | The permission prompt firing before the Gmail connection begins, showing the action being requested ("Gmail / authenticate") and the Yes / don't-ask-again / No options. |
| 3 | `first-integration-oauth-consent.png` | first-integration (Gate 2b) | Browser (Google sign-in) | Google's own account access screen during the OAuth handshake, with the address bar showing `accounts.google.com` and the specific permissions being granted clearly visible. Use a generic/test Google account; no real personal data. |

**Count: 3 screenshots.**

## Notes for the capture pass

- Capture the GO verdict (#1) and, if practical, also keep a NO-GO example on hand; the guide describes both, and a NO-GO shot could be added later as a fourth image if useful.
- For #3, the Notion variant of this flow uses Notion's own access screen on `notion.so`. If a Notion walkthrough later needs its own shot, add it here as a separate entry rather than reusing the Google one.
- If a vendor sign-in screen or the permission-prompt layout has changed by capture time, match the screenshot to what is live and adjust the surrounding guide text in the same pass.
