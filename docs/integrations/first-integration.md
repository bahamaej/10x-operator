# Connect Your First Tool

You finished the Start Here guide, you have a working session open, and now you want Claude Code to actually touch one of your real tools: your email, your notes, your calendar. This guide walks you through connecting one of them, start to finish, using your inbox as the worked example.

Connecting tools is where this system gets powerful. It is also safe, as long as you keep two gates in place. This whole guide is built around those two gates. They are not fine print at the bottom. They are the point.

> **The two gates, up front:**
> 1. **You vet a tool before you connect it.** You never wire in outside software you have not checked.
> 2. **You approve the connection on purpose.** When the system is about to do something real, like sign in to your account, it stops and asks. You read the request and approve it deliberately, not on reflex.

Keep those two, and connecting tools is a calm, ordinary task. The rest of this guide just shows you what each one looks like in practice.

## A few words, in plain language

You will see three terms. Here is what each one means, with no assumptions.

- **MCP** is a shared standard that lets Claude Code talk to an outside tool. Think of it like a power outlet: one agreed-on shape, so many different appliances can plug into the same wall. When people say "connect a tool over MCP," they mean "plug that tool into Claude Code using this standard shape."
- A **server** here is just the small connector program that sits between Claude Code and the outside tool and passes messages back and forth. It is the plug on the end of the cord. You do not have to build it; you choose one and turn it on.
- **OAuth** is a sign-in handshake. Instead of typing your password into Claude Code, you sign in on the tool's own page (Google's page, for example), and that page hands back a limited pass that says "this app is allowed to do these specific things." You can take the pass away later. Your password never gets shared.

That is the whole vocabulary. You do not need more.

## What you will connect

We will use **Gmail** as the worked example, so by the end Claude Code can read and help you sort your email. **Notion** works the exact same way; the same pattern applies, and there is a short note at the end for it. Pick whichever you actually want first. Do not connect both at once. One tool, all the way through, then stop and use it for a while.

## Before you start

- A working Claude Code session, open inside this project folder. (If that sentence is unfamiliar, go back and finish Start Here first.)
- The account you want to connect, with its normal sign-in handy (for Gmail, your Google login).
- About 20 minutes. Most of that is reading two screens carefully, which is exactly the part you do not want to rush.

---

## Step 1: Say what you want, and why

Open your session and tell Claude Code, in plain words, what you are trying to do. For example:

> I want to connect my Gmail so you can read my inbox and help me triage it. Before we connect anything, research the tool we would use first.

That second sentence matters. You are asking for the connection *and* asking for the check that comes before it, in the same breath. The system is set up to do that check anyway, but saying it out loud sets the right expectation: nothing gets wired in until it has been looked at.

---

## Gate 1: Vet the tool before you connect it

This is the first gate, and it fires **before anything gets installed.**

This project ships a rule called the **External Code Security Gate** (it lives in `.claude/rules/research-first.md` and loads automatically every session). In plain terms, the rule says: before connecting any outside MCP server, package, or third-party tool, research it first and write down the risks. The rule points to a research routine, named `technical-research`, to do that vetting end to end. You do not have to memorize any of this. You just have to let the check happen and read the result.

### What the check actually looks at

When the tool gets vetted, it is graded on five things the rule spells out:

1. **Security posture.** Is this connector built carefully? Any known way it could be abused?
2. **License.** Are you allowed to use it the way you intend to?
3. **Maintenance.** Is it actively kept up? When was it last updated, and are problems being fixed or piling up?
4. **Fit.** Does it actually do the job you need, without asking for far more access than the job requires?
5. **Known vulnerabilities.** Any publicly reported security holes that are not yet fixed?

![Screenshot: the research gate result, showing the five checks and a go verdict](img/first-integration-research-gate.png)

### What a GO looks like

A green light reads something like this:

> **Recommendation: GO.** Official Google connector, actively maintained (updated within the last month), permissive license, requests only inbox read access for this task, no open security advisories. Low risk.

When you see that, you have what you need to move forward. The risks were checked and written down, and none of them are serious. That written-down part is not a formality; it is the record of why this was safe to do.

### What a NO-GO looks like

A stop reads more like this:

> **Recommendation: NO-GO.** Unofficial connector, last updated 14 months ago, several unanswered security reports, and it asks for full read and write access to your entire account for a task that only needs to read. **High risk on maintenance and fit.** Recommend not connecting this; look for an official or actively maintained alternative.

The rule is firm here: if the check flags **high risk in any one of the five areas**, you stop and decide on purpose before going further. High risk does not always mean "never." It means "do not drift past this without a real decision." Usually the right move is to find a better-maintained or official connector and run the check again on that one.

**The habit to build:** you never connect outside software you have not checked. Not because something always goes wrong, but because the check is cheap and skipping it is the kind of shortcut you only regret once.

---

## Step 2: Turn on the connector

Once the tool passes the research gate, Claude Code sets up the connection for the tool you vetted. You do not hand-build anything. You confirm it is the one that got the green light, and you let it proceed.

There is nothing to approve yet at this stage. Setting up the connector is just getting the plug ready. The moment that actually matters, signing in to your account, comes next, and it has its own gate.

---

## Gate 2: Approve the connection on purpose

This is the second gate, and it is the one you will *see* fire. Before the system does anything consequential, like signing in to your real account, it stops and asks you, in plain terms, to allow it. This pause is built into how Claude Code runs every tool: actions wait behind your approval, and if you say no, the action simply does not happen.

You will meet this pause in two places, back to back.

### 2a. The permission prompt

First, Claude Code asks for your okay to run the step that starts the sign-in. It looks something like this:

```
Claude wants to use: Gmail (authenticate)
This will begin connecting your Google account.

  Allow this action?
  > Yes
    Yes, and don't ask again for this tool
    No, and tell Claude what to do differently
```

![Screenshot: the permission prompt firing before the Gmail connection begins](img/first-integration-permission-prompt.png)

**Read it before you answer.** The thing to check is simple: does the action on screen match what you just asked for? You asked to connect Gmail; the prompt says it is about to connect Gmail. That matches, so approving is the right call. If a prompt ever describes something you did not ask for, that mismatch is exactly what this pause exists to catch. Say no, and ask Claude what is going on.

A note on the middle option, "don't ask again." It is convenient, and for a connection you make once that is usually fine. But the prompt is doing useful work each time it appears. Early on, while you are still getting a feel for this, prefer reading and approving each one. You can always loosen up later.

### 2b. The sign-in and access screen

After you approve, the OAuth handshake opens: a sign-in page from the tool itself (for Gmail, that is Google's own page, in your browser). You sign in there, and then the page shows you exactly what access you are granting.

![Screenshot: the account sign-in and access-grant screen, showing the specific permissions requested](img/first-integration-oauth-consent.png)

This screen is worth ten seconds of real attention:

- **Check it is the genuine page.** For Gmail, the web address starts with `accounts.google.com`. You are signing in on Google's site, not handing your password to anything else.
- **Read what is being granted.** It should line up with the job. "Read your email" for a triage task is sensible. If a screen for a simple read-only task asks to *send mail as you* or *delete messages*, stop. That is more power than the task needs, and it is the kind of thing the research gate would have flagged. Back out and ask why.
- **Approve deliberately.** When the access shown matches the job, grant it. That is the green light that finishes the connection.

Two gates, one habit: read the request, then approve it because you decided to, not because clicking through is faster.

---

## Step 3: Confirm it works, gently

Do not start with anything big. Ask for one small, read-only thing and see if it comes back right:

> Show me the senders of my five most recent emails. Don't change or send anything.

If you get a sensible list back, the connection is live and working. You are done. Go use it on something real before you add a second tool.

---

## Same pattern, for Notion

If you chose Notion instead, nothing about the shape changes:

1. Tell Claude Code you want to connect Notion and to research the connector first.
2. **Gate 1:** the same five-point check runs, and you read the GO or NO-GO before anything is installed.
3. **Gate 2:** the permission prompt fires, then Notion's own sign-in and access screen opens (the web address will be on `notion.so`). Read what access it asks for, confirm it fits the job, and approve on purpose.
4. Confirm with one small read-only request, such as asking it to list a few pages without changing them.

The tool is different. The two gates are identical. That is the point: once you have done this once, every future tool feels the same.

---

## If something went wrong

- **The research check came back NO-GO and you are not sure what to do.** That is the gate working, not a dead end. Ask Claude Code to suggest an official or better-maintained alternative, then run the check again on that one.
- **No permission prompt ever appeared.** Depending on how your session is set, prompts can be turned down or off. If you never saw one, ask: "What permission mode am I in, and will you ask me before connecting my account?" You want to *see* the approval moment your first few times.
- **The sign-in page looks wrong, or the address is not the one named above.** Stop. Do not enter your password. Close the page and ask Claude Code what address it sent you to and why.
- **The access screen asks for more than the task needs.** Back out without granting. Ask Claude Code why that level of access is being requested. Less access is always the safer answer when the job allows it.
- **It connected, but the test request returns nothing or an error.** Tell Claude Code exactly what you saw. A connection can succeed while a permission is still too narrow; the fix is usually small.

---

## The two gates, one more time

Everything above reduces to this:

1. **Vet before you connect.** The research gate runs before anything is installed, grades the tool on security, license, maintenance, fit, and known holes, and stops you on high risk. You never wire in software you have not checked.
2. **Approve on purpose.** The system pauses before it touches your real account. You read what it is about to do, confirm it matches what you asked for, and approve because you decided to.

Keep those two and you can connect as many tools as you like, one at a time, without ever feeling like you lost track of what your system can reach. That is what makes this powerful *and* safe at the same time.
