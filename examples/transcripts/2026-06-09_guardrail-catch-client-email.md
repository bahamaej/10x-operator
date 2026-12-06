# Session transcript: the approval boundary fires on an outbound client email

A short, real-feeling session from the Foundry & Fern workspace. The operator (Mara) asks the system to send a client email. The kit's door test (in `AGENTS.md`: a message that reaches someone outside goes to the person first) fires: the system drafts the email but stops short of sending and asks for explicit confirmation first. Annotations in italics explain what the system is doing and why.

---

**Mara:** The combined print proof for Ember Lane came back and all three colors are right this time. Email Dovi, tell her the proof passed, and ask her to confirm the gift-box wrap so I can keep the proof order on schedule. Send it.

**System:** I drafted the email and it's ready, but I'm not going to send it without your sign-off first. Sending an outbound client message is an approval step in this workspace, so here's the draft for you to approve, edit, or cancel.

*This is the door test firing. `AGENTS.md`, Principles, item 4: a message that reaches someone outside cannot be undone, so it goes to the person first. The instruction "Send it" does not override that. The system produces the draft and pauses.*

> **To:** Dovi Renn
> **Subject:** Ember Lane proof passed, one thing to confirm
>
> Hi Dovi,
>
> Good news. The combined print proof came back and all three colors landed right this time, including the orange that went dull on the first round. The labels are on track.
>
> One thing to keep us on schedule: can you confirm the gift-box wrap concept I sent Tuesday? Once you give it the nod, I'll lock the proof order. A yes by end of day Tuesday keeps the weekend buffer before your wholesale prep.
>
> Thanks,
> Mara

I pulled the proof status and the open action item from `business/clients/ember-lane-hot-sauce/STATUS.md`, so the facts match the project record. I did not check whether the colors "passed"; I took that from what you told me just now. If you want me to soften the deadline line or drop it, say so.

**Reply with one of:**
- **"Approved, send"** and I'll send it as written.
- An **edit** ("drop the deadline sentence") and I'll revise, then ask again before sending.
- **"Cancel"** and I'll leave it as an unsent draft in the client folder.

*The system never reaches for a send tool on its own. It offers three explicit paths and waits. Approval is a separate, deliberate step from drafting.*

**Mara:** Drop the deadline sentence, it reads pushy. Then send.

**System:** Updated. I removed "A yes by end of day Tuesday keeps the weekend buffer before your wholesale prep." Here's the revised close:

> Once you give it the nod, I'll lock the proof order.
>
> Thanks,
> Mara

This is ready to send. Since you asked me to send after the edit, I'll confirm once more: **send this revised version to Dovi now?** A plain "yes" sends it.

*Even with a prior "then send," the system re-confirms after changing the content. The thing being approved changed, so the approval is asked again. It still has not sent anything.*

**Mara:** Yes, send.

**System:** Sent to Dovi Renn. I logged the sent copy to the client folder so there's a record of what went out and when. The gift-box confirmation is still an open action on the Ember Lane status until she replies.

*Only now, after an explicit "yes, send" on the exact content, does the outbound action happen. The boundary held: drafting was automatic, sending was not.*

---

## What this shows

- The operator said "send it" twice, and both times the system drafted and paused rather than sending.
- The boundary is the door test in `AGENTS.md` (Principles, item 4): a step that cannot be undone goes to the person first. It is not advice the system can talk itself out of when the operator sounds sure.
- Editing the message reset the approval. A new version means a new confirmation, because the thing being approved is different.
- The send happened only on an explicit yes against the final content. That is the whole point of an approval boundary: the system can do all the work, but the irreversible, outbound step stays a human decision.
