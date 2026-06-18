# Memory index

This is your system's memory index. It is a lean list of pointers, NOT a place to paste content. Every session start, your operating system reads this file so it knows what you already decided, learned, and left off, then pulls the full entry only when it is relevant.

## How this memory works (read me first)

Your memory lives in two places, and that split is on purpose:

- **This index (`knowledge/MEMORY.md`)** auto-loads at the top of every session. Keep it SHORT. It holds one-line pointers to the things worth remembering across the whole business, plus the safety facts that must never be lost. Pointers, not paragraphs.
- **The full entries** live as their own files in `knowledge/{decisions,lessons,handoffs,summaries,research}/`. They load only when relevant. Write the detail there; write a one-line pointer here.
- **Area-specific facts** belong in a `CLAUDE.md` inside the folder they govern (for example `business/clients/CLAUDE.md` for a rule about how you handle clients). Those load automatically only when you work in that folder, so they never clog this index.

**Why lean matters:** your operating system loads this index in full at session start. If it grows into hundreds of lines, the start of every session gets heavier and the truly important facts can get crowded out. So: cross-cutting and safety-critical facts go here as one-liners; everything else gets a pointer or lives in its folder. When in doubt, write the detail in a `knowledge/` file and leave a single line here.

**Point, do not mirror.** If a fact already lives in a skill, a rule, or a doc, link to it here rather than copying it. A second copy drifts out of date and starts contradicting the first. Capture only what is not already written down somewhere authoritative.

## Safety and standing facts (keep these at the top)

_Facts that must survive even if this file grows. Add the few that protect you or your clients: privacy lines you never cross, claims you never make without proof, people or details that never go in public content. One line each._

- _(none yet. Your operating system, and the `/setup` interview, will add entries here as you work.)_

## Decisions, lessons, and where you left off

_One pointer per durable entry. The SessionEnd digest and the capture skills append here as you go; you can also add lines by hand._

- _(none yet. As you make decisions (`decision-toolkit`), capture lessons (`/capture-lesson`), and end work sessions, pointers land here automatically.)_

---

_This index is yours. Edit it, prune it, reorder it. The only rule that keeps it useful is: keep it lean, and let the full detail live in the files it points to._
