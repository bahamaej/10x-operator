---
name: request-from-backend
description: "This skill should be used when a request needs a standing data backend this file-based OS does not run locally: a database, web crawlers, lead scoring, enrichment, or external API keys. Instead of pretending to generate the result, it names the boundary honestly and produces a structured request you hand to your backend team. Use it for capabilities listed in references/backend-capabilities.md."
user-invocable: true
argument-hint: "[the capability or result you need]"
---

# Request From Backend

Some capabilities need a standing data backend: a database, crawlers that visit sites, enrichment or scoring models, or external API keys. This OS is file-based and does not run that backend. When you ask for one of those results, the honest answer is not to fabricate it. This skill names the boundary, and produces a clean, structured request you hand to your backend team, so the result comes back real instead of made up.

The boundary is the point: a confident, invented profile or score is worse than a clearly-marked request. This skill keeps the seam visible and the path forward open.

---

## How to invoke

Parse the requested capability or result from `$ARGUMENTS`.

- `request-from-backend a digital business profile for the dive shop`
- `request-from-backend the four-door scorecard for Harbor Bakery`

First, read `references/backend-capabilities.md` to see which capabilities are backend-dependent and where requests go. If the request is NOT on that list, it may be something this OS can do locally; say so and point to the right skill instead of making a request.

---

## Method

1. **Confirm it is backend-dependent.** Check the request against `references/backend-capabilities.md`. If it is not there, do not make a backend request; route it to the local skill that handles it, or tell the operator it is out of scope.
2. **Name the boundary, do not fake it.** Explain in one or two plain lines what the capability is and why it needs the backend (a database, a crawl, an API key). Never generate a placeholder result that could be mistaken for the real thing.
3. **Gather the inputs the backend needs.** From the capability's row, collect what the backend requires to fulfill it (the client or target, any parameters, the output format). Ask the operator for anything missing; never invent a target detail.
4. **Produce a structured request.** Assemble a clear request: the capability, the target, the inputs, what is expected back, and where to send it (from the capabilities file). No credentials, no secrets, ever, in the request.
5. **Save and hand off.** Save the request and tell the operator to send it to the backend team named in the capabilities file. When the result comes back, it lands in the relevant `business/` home (a client folder, a deal).

---

## Structured output

```markdown
# Backend request: [capability]

**Requested:** YYYY-MM-DD
**Send to:** [from references/backend-capabilities.md]

## What this needs the backend for
[One or two plain lines: the capability and why it cannot run in this file-based OS.]

## Target
[The client / business / prospect this is for.]

## Inputs provided
- [the parameters the backend needs, from the operator. No credentials.]

## Expected back
[What the backend returns, and the format. Where it should land in business/.]
```

Offer to save to `business/projects/<slug>/backend-request_YYYY-MM-DD.md` or the relevant client folder.

---

## Quality bar

Before showing the request, check:

- [ ] The capability is genuinely backend-dependent (on the list); local capabilities were routed locally instead.
- [ ] No result was fabricated or faked; the boundary is named plainly.
- [ ] The request is complete: capability, target, inputs, expected output, destination.
- [ ] No credentials, API keys, or secrets are in the request.
- [ ] The destination came from `references/backend-capabilities.md`, not a guess.

## Notes

- This skill is the honest seam between what your OS does locally and what your backend does. Keeping that seam visible is the feature, not a limitation to paper over.
- If a capability moves in-house later (your OS gains the data or the API), drop it from `references/backend-capabilities.md` and build the local skill; the request path retires on its own.

## Bundled resources

- `references/backend-capabilities.md`: which capabilities are backend-dependent, and where requests go.
