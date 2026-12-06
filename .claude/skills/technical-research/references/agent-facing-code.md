# Agent-Facing Code: Extra Checks

Use these when the thing being evaluated runs inside the AI assistant's own loop: a tool server (MCP), a skill or plugin, an instruction file, or any package the assistant calls as a tool. Ordinary dependency review misses these risks because the text itself is the attack surface.

## What to check

- **Tool descriptions and schemas are an injection surface before anything is called.** A tool server's description strings enter the assistant's context as soon as it is connected, and can carry instructions. Read every tool description and schema, not just the code.
- **Where it runs sets the trust level.** A local server is someone else's program running with your computer's full permissions. A remote server is a live service with a standing channel into your sessions. Vet each accordingly.
- **Skills, plugins and instruction files are written in plain language, so nothing separates data from instruction.** Read the whole file the way you would read a stranger's code change. A pre-approved tool list in its header removes a human checkpoint. One plugin install can bring skills, tool servers, hooks and programs under a single consent.
- **Signed or attested packages are not automatically safe.** A valid signature proves who built it, not that the build was clean. Require an exact pinned version and lockfile integrity hashes. Assume code can run at install time beyond the obvious install scripts. Table stakes: a known-vulnerability scan (for example OSV), a behavior scan if one is available, a minimum package age, installing with scripts turned off, and a check for look-alike package names.
- **Size what it adds to every session.** A skill or plugin's loaded text becomes hidden context each time it runs. Estimate its size and count it as a per-use cost in the recommendation.

## What to do with a finding

A HIGH risk on any of these goes to the person before anything is installed. Do not install, run or connect the subject to test it.
