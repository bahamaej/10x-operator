# Connect your browser

Your AI tool can read the open web on its own. It cannot read pages you have to sign in to, such as your LinkedIn profile, your booking system or your email, because it is not signed in as you. Connecting your own browser fixes that: the tool opens tabs in your browser, where you are already signed in, and reads or works on those pages there.

This is optional. Without it, copy the text from a page and paste it into the conversation.

## Claude Code: Claude in Chrome

You need Google Chrome, Microsoft Edge, or another Chromium browser (Brave, Arc, Vivaldi, Opera), and Claude Code signed in with your Claude account. It does not work when Claude Code runs on an API key.

1. Install the **Claude in Chrome** extension from the Chrome Web Store, in the browser profile where you are signed in to your sites, and sign in to it with the same Claude account as Claude Code.
2. Start Claude Code with the browser connected: `claude --chrome`. Or type `/chrome` inside a session and turn it on by default.
3. Ask for something on a signed-in page, for example "open my LinkedIn profile and read my About section". The first time on each site, Claude Code asks before acting there. Allow it.

If Claude needs your browser and the extension is missing, Claude Code offers to install it for you. `/chrome` shows whether it is connected and reconnects it. The official page, with fixes for common problems: [https://code.claude.com/docs/en/chrome](https://code.claude.com/docs/en/chrome)

## Codex: the ChatGPT browser extension

OpenAI connects your browser through the ChatGPT desktop app. Its pages describe this for the desktop app's Codex chats; they do not say it works in the Codex command-line tool.

1. In the ChatGPT desktop app, open **Settings**, then **Computer Use**, pick your browser and select **Install**. Add the extension from the store page that opens, in the browser profile where you are signed in.
2. Back in **Computer Use**, check that your browser shows **Manage**.
3. In a Codex chat, type `@` and pick your browser, then ask, for example "@Chrome open my LinkedIn profile and read my About section".

The official page: [https://learn.chatgpt.com/docs/chrome-extension](https://learn.chatgpt.com/docs/chrome-extension)

## Before you connect it

A connected browser acts as you, on every site you are signed in to. The same rule as everywhere in this system applies: the assistant reads freely, and anything that sends, posts, buys or deletes waits for your yes. Watch the first few tasks, and allow a site only when you mean to.
