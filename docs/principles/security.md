# Security

How outside text and secrets are treated is in the Safety section of `AGENTS.md`. This page holds the working detail.

## Scripts that call a model

A script that puts outside text into a prompt (scraped pages, emails, items from a feed) wraps that text in `<pasted_content>` tags before the call, so the model can tell material from instructions. A job that runs unattended and reads outside text should run with only the tools it needs.

## Handoffs and saved state

A handoff note or any file that saves where work stood:

- Never includes a credential: no keys, passwords, tokens or account IDs used for access.
- Never includes server access details: no addresses, user names for logins, or key file locations.
- Says where a credential lives ("the email service key in `.env`"), never its value.
- Is kept out of any folder whose contents get sent to a customer.

## Secrets

- **Adding a new key.** Copy it with the vendor page's own copy button and put it straight into `.env` without displaying it. If you must confirm it, show only its length and last few characters.
- **On screen.** Before a screenshot of a page that shows a key, hide the key first.
- **Using a key.** Scripts read it from `.env` and mask it in anything they print.
- **Record the name, not the value.** Note what the key is for and why it was added in the project's `progress.md`.
