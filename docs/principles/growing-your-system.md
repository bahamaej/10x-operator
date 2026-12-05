# Growing your system

This page is for the person who extends the kit: adds a skill, a page of guidance, a line in the profile, or a check of their own.

## The lesson under all the others

Every correction tends to become a new line of guidance. The lines pile up, and the pile makes the model worse: more cautious, more hedged, slower to do the plain thing. Removing the lines that carried the caution has fixed more bad output than adding a better-worded rule on top.

So subtract before you add. A line earns its place only if deleting it would cause a mistake that nothing else catches. When something misbehaves, first look for what to remove or loosen.

## Every line carries its reason

Write why a piece of guidance exists next to it: the mistake it prevents, the cause behind it. A line with its reason can be kept with confidence or deleted with confidence when the reason no longer holds. A line without one gets kept forever out of fear.

## The test before adding a line

Before adding a line to a guidance file, the profile or the memory index, ask:

1. Is it a passing state (this week's focus, a temporary workaround) rather than a lasting fact? Then it belongs in a project's `STATUS.md` or a handoff, not in guidance.
2. Does a page that owns this already exist (a skill, a principle page, a client's folder)? Then put it there.
3. Is it a one-time event? Then it is a note or a lesson (the capture-lesson skill), not guidance.
4. Is it already said somewhere? Then update that place instead.

Only when all four answers are no does a new line go in, with its reason.

## Encode the judgment, not a fence

When a correction comes in, the reflex is to fence: add a "never", an "only", a quota or a hard limit, to show the correction was heard. Fences pile up and fire in cases they were never meant for. Write instead the judgment the correction teaches: what the person cares about and why. If a fix you drafted contains "never", "only" or a count, look again.

## Numbers in instructions become targets

A model reads any number in its instructions as a goal to hit. A word count becomes the length; a "three examples" becomes always three. Keep measurement in scripts and checks, and keep the guidance itself in words. Use a number only where the number is the mechanism, such as the size of a first test batch.

## A new capability starts as a skill

A skill is a folder of steps the assistant follows when the work calls for it (the build-skill skill makes one). An agent is a helper with its own context and tools (the new-agent skill makes one). Start a new capability as a skill. Make it an agent only when it needs its own context, its own tools or its own model, and when it has actually run often enough to earn one. An agent role that has never run is dead weight.

## Check that a setting actually does something

Many tools ignore a settings field they do not recognise, without any warning. A misspelled key, a field from an older version or one copied from another tool looks like protection and does nothing. After adding a setting, a hook or a restriction, check that it took effect: start a fresh session and watch for the behaviour, or look for the line it should have logged. "No error" is not proof.

## Keep the always-on text small, and say why

Some text loads into every session: the operating guidance, the profile, the memory index and the short checks. Every word there is paid for in every session and competes for the model's attention. Keep detail that matters only during one kind of work in the page or skill for that work, and leave a one-line pointer behind.

Lists that load automatically often have a size limit, and what is past the limit silently stops loading. A memory index that grows too long loses its tail; a skill list that grows too long hides skills from the model, so they never trigger. Keep the memory index to one short line per entry, and keep skill descriptions short.

## Review old restrictions when things change

Guidance written for an older model or an older version of a tool can outlive its reason. When the model changes, or you change the system in a big way, reread the restrictions and delete the ones whose reason has gone. The checkup skill helps with a periodic look.
