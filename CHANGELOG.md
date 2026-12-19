# Changelog

All notable changes to 10x-operator are recorded here.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## 1.1.1

Released 2026-12-18.

### Changed

- **The docs say what the kit does.** The README, the guides, the support page and the skill descriptions now lead with what each part does for you and where it goes next. Lines that only played the kit down came out; every real requirement (a paid Claude plan, the steps you take yourself) is still stated once.
- **Setup is described as it works:** it turns on the packs that fit what you do and tells you which.
- **The research pack is listed** with the other packs in the README and the methodology page.

### Fixed

- The research brief template's optional-lane brackets no longer read as broken links.

## 1.1.0

Released 2026-12-08.

### Added

- **Bring in what another AI tool knows.** The `import-from-ai` skill gives you a prompt to run in ChatGPT or another tool with memory, reads the answer you save, and shows each line it would bring in, marked by where it came from and whether the other tool guessed it. Nothing is written until you approve it, line by line or all at once. Lines that try to give orders are left out and named to you. Account numbers stay out unless you say they belong on your invoices; the original file goes to the Trash on your yes. Setup offers it at the start.
- **Goals.** The `goals` skill writes your goals for the quarter to `business/goals.md`, with how you will know each is done and a monthly row of your own numbers, and tells you which goals moved when you ask "am I on track?".
- **Skills for the way you deliver your service.** Ask to turn how you do a job into a skill and `build-skill` walks the job with you step by step, writes the method to `business/offers/`, and builds the skill. It tells you the words that start it.
- **The research pack.** `research-sweep` runs a bigger research question across several search routes at once, lists what each source says word for word, writes up where they agree and disagree, has the write-up read cold, and checks each claim against its source. Turn it on with `python3 scripts/kit.py pack on research`.
- **First research and connecting your email** are now steps in the after-setup guide, and lead qualification offers a public look-up of a prospect before a call.
- **A page for people new to the terminal.** `docs/start-here/things-you-will-meet.md` explains the approval boxes and the other things Claude Code shows you while it works, and names tools that make the terminal easier.

### Changed

- **Your standing instructions win.** Anything you put under Standing instructions in `business/profile.md` changes the kit's defaults for your business. Two things stay whatever they say: no invented facts, and the Safety section.
- **Fewer disclaimers and hedges.** About 600 lines of repeated caution, hedging and friction came out of the files the assistant reads. The safety lines stayed.
- **The assistant does the file work.** You are never asked to edit a file. To hand it one, drag the file into the chat.
- **Plain words first.** A skill, pack or module is explained before it is named.
- **Proposals use your price as you gave it,** and one price means one option, not a set of tiers.
- **Invoices ask for missing seller details as plain questions** and stop at the print step.
- **Setup** explains the approval boxes up front, offers the import, falls back to `python` or `py` when `python3` is missing, and can update only your contact details (`/setup contact`).
- **Handoffs saved before the context is compacted** replace anything shaped like a password or key with `[removed]`.

### Added for contributors

- **A pointer check in CI** that fails if anything the assistant reads points to an outside brand, community or service offer.
- **Install tests** for import, modules 3 and 4, and module 7.

## 1.0.1

Released 2026-12-07.

### Changed

- **A guide for after setup.** `docs/going-further.md` now lays out the modules that build out the rest of the system, in order, each with what it builds, the words to start it and a rough time: know your business, package what you sell, find and win clients, deliver and bill, write for your market, keep what you learn, make it yours. It also shows what a fully built copy holds and says what the kit does not cover yet.
- **Setup takes about fifteen minutes,** not an hour, and says so everywhere. It ends by saying the system grows as you use it, lists the modules in your setup summary and names the next one.
- **The checkup skill names the next module.** Asked what to do next, or whether the system is built out, it says which modules are done, which are thin and which have not started.
- **A plainer question about paid services in setup.** It says nothing set up so far costs extra, and that "ask me every time" is a fine answer.
- **Web search and reading a web page no longer ask each time.** `.claude/settings.json` allows both. They only read public pages; the security page still treats what they bring back as information, never as instructions.

### Added

- **A build-out test** for the install harness: a directive, its checks, a script that audits a test copy against the fully built picture, and a tool that rebuilds a transcript from a session log (`tests/install/README.md`).

## 1.0.0

Released 2026-12-06.

The first release with a version number. It splits the kit into a core any AI tool can read and a layer only Claude Code runs, moves optional skills into packs you turn on when you want them, and adds a tool that takes a new release without touching your own files.

### Added

- **One page about your business.** `business/profile.md` holds who you are, what you sell, who you serve, how you like to work and your standing instructions. It loads at the start of every session, and it is yours: no release ever writes it. The setup skill fills it in with you.
- **Packs.** A pack is a group of skills you turn on when you want them, and off when you do not. Release 1.0 has four: planning, revenue, thinking and writing. `python3 scripts/kit.py pack list` shows them, `pack on <name>` turns one on, `pack off <name>` turns it off.
- **The planning pack (new).** For bigger work: a requirements page before you build (`new-prd`), a step-by-step plan where each step goes to a fresh builder and gets checked at each milestone (`execute-plan`, with the `packet-builder` agent), an outside read on one decision (`strategy-read`), a close-out when a project ends (`project-close`), and a check of what you built against what you decided (`settled-sweep`).
- **The writing pack (new).** For anything another person reads. `writing-memo` gathers your sources into a brief and hands it to a fresh writer; `writing-standards` is the page that writer reads first; `content-authenticity` runs one set of checks on the draft, with three scanners: one for dashes, one for content your own rules say must never print, and one for limits you set yourself.
- **Updates that leave your work alone.** `python3 scripts/kit.py update --plan` shows what a new release would change and writes nothing. `--apply` backs up every file it touches, then makes the change. `--undo` puts the last update back. A release that names a path outside your copy or a file of yours is refused whole, the plan lists files that run on their own first, and `--sha256` checks an archive or link against a published checksum. A kit file you edited is left alone and reported to you. An update never changes or removes a file of yours in `business/` or `knowledge/`.
- **A check on your copy.** `python3 scripts/kit.py verify` confirms the kit's files are in place.
- **A version number.** `kit/VERSION` says which release you have.
- **Memory kept in your folder.** Say "remember that..." or "from now on..." and the remember skill writes it once, in the one place it belongs (`business/profile.md` or `knowledge/MEMORY.md`, or a client or project folder), and tells you where. Claude Code's own memory stays on, as Claude Code ships it.
- **Hooks for Claude Code.** A hook is a small script Claude Code runs on its own at a set moment. The new set loads your memory index at the start of a session (and says when it had to cut it short), refuses a few common shapes of dangerous shell command (it misses many others, so you still read each command), shows how full the context is and warns near the limit, saves where work stood before the context is compacted, names the saved handoff after a `/clear`, and notes when a project folder changed but its status file did not. Every hook fails open: if Python or a file is missing, the session carries on without that hook. `.claude/hooks/README.md` lists each one.
- **A confirm before a force push.** `.claude/settings.json` asks before any `git push --force`.
- **A plain output style.** `.claude/output-styles/plain.md` sets how the assistant writes to you in chat: the answer first, short sentences, terms explained.
- **Principles pages.** `docs/principles/` explains the ways of working in full: planning, quality checks, research and verification, security, what may leave your folder, and growing your system. A short check for each sits in `.claude/rules/` and loads on its own.
- **A capabilities page.** `docs/capabilities.md` lists every skill, pack, agent, hook, check and template with one line on what it does. `scripts/capabilities.py` writes it from the folder, so it always matches what you have.
- **A compatibility page.** `docs/compatibility.md` says what works in any tool that reads `AGENTS.md`, what only Claude Code adds, and what has not been tested yet.
- **A short path for the first hour.** `docs/start-here/short-path.md` is for someone already at home in a terminal. The guided path is still in `docs/start-here/`.
- **Checks on every change.** `.github/workflows/ci.yml` runs on macOS, Linux and Windows, on Python 3.9 and 3.13: the leak check, frontmatter check, stale-reference check, dash check, image check, prompt-injection scan, hook-reference audit, save-path audit, the capabilities page check, `python3 scripts/kit.py verify`, and the kit and hook tests. Markdown style and links are checked too.

### Changed

- **`AGENTS.md` is a real file.** It holds the operating guidance and works in any AI tool that reads it, not only Claude Code. In June it was a link to `CLAUDE.md`, which can break on Windows. `CLAUDE.md` is now short: it imports `AGENTS.md` and your profile, then adds notes that apply only in Claude Code.
- **Your business details no longer go in `CLAUDE.md`.** They go in `business/profile.md`, so an update can replace the kit's instruction files without touching yours.
- **The four levels replace the earlier method name.** The kit now says where you are and what comes next with four levels: chatbot, assistant, workspace, operating system. `docs/methodology.md` explains them.
- **The first hour is rebuilt on the four levels.** The setup skill places you on a level, interviews you for your profile, voice and contact details, offers the packs that fit, and ends with one real piece of your own work, saved. It writes only your files.
- **Revenue and thinking skills moved into packs.** They now live in `packs/revenue/` and `packs/thinking/`. Turn them on with `python3 scripts/kit.py pack on revenue` and `pack on thinking`.
- **Skills are rewritten in the open format,** so a tool that is not Claude Code can read and follow them. Where a skill needs details about your business, they sit in one setup file in that skill's `references/` folder, and that file is yours.
- **The web-researcher agent is read-only.** It reads the web and returns a cited summary. It writes no files.
- **Long rule files became principles pages and short checks.** See `docs/principles/` and `.claude/rules/`.

### Removed

- **The business-advisor agent.** Replaced by the `strategy-read` skill in the planning pack.
- **The content-writer agent.** Replaced by the writing pack: `writing-memo` hands each piece to a fresh writer.
- **The brief-generation and content-drafting skills.** Replaced by `writing-memo` and `writing-standards` in the writing pack.
- **The old readability and voice scoring in content-authenticity,** with its scoring scripts and the separate authenticity checklist. Replaced by the new `content-authenticity` in the writing pack and its three scanners.
- **The request-from-backend skill.** Nothing replaces it: it wrote requests for a data backend the kit does not run.
- **The HTML operator guide.** Replaced by `docs/start-here/`, `docs/capabilities.md` and `docs/compatibility.md`.
- **The old rule files** for planning, quality gates, research, batch work and compaction. Replaced by the principles pages and short checks above.
- **The PRD template in `templates/`.** It moved to `packs/planning/new-prd/assets/prd-template.md`.
- **The handover greeting** for a copy set up by someone else and handed over. The session-start hook now says when a copy is not set up yet and points to the setup skill.
- **The old leak scan.** Replaced by `scripts/ci/leak_check.py`.

### If you have a copy from before 1.0

Follow `docs/upgrading-from-june.md` to bring it to 1.0 with your business files kept.

## Earlier public version (June 2026)

The first public version carried no version number. These were its additions.

### Added

- **Operator's guide.** A self-contained HTML guide: a branded, plain-language reference covering what the system is, how to run a session, every capability with copy-paste command blocks, worked examples, the guardrails, and where the business lives. Generic and rebrandable out of the box. Removed in 1.0.

- **Invoice generation.** A `generate-invoice` skill plus a reusable one-page `templates/invoice-template.html`, driven by a `business/brand/billing.md` seller block (entity, bank details, brand colors, default VAT rate). It computes VAT and a flexible installment schedule from the figures you supply, never invents a number, and renders to PDF (browser-print, with an optional Playwright/WeasyPrint helper). Draft-only: it never sends or charges.

- **Tiered proposals.** `offer-builder` gains a `package-tiers` operation that authors a `business/offers/tiers.md` value ladder (entry / middle / top), and `proposal-builder` reads it to present a proposal as a choice of engagement depth, anchored on the middle tier. Prices stay yours to set; the skill never invents one.

- **Access-release & handover terms.** `contract-drafter` gains an access-release variant for one-sided handovers (releasing admin access, transferring files to a new host), backed by a new `templates/terms-and-release.md`. Draft-only, with jurisdiction-specific clauses (governing law, liability cap, data-protection statute) left for an attorney to set.

- **Cold outreach.** A `cold-outreach` skill for prospects with no prior relationship: a first cold email or a Facebook/WhatsApp message, anchored on something real about the prospect, with a soft reply-based call to action. Drafts in your voice, fabricates no claim, and never sends.

- **Backend-request boundary.** A `request-from-backend` skill for capabilities that need a standing data backend (a database, crawlers, scoring, external APIs) this file-based system does not run. Instead of faking the result, it names the boundary and produces a structured request to hand to your backend team. Removed in 1.0.

- **Handover greeting.** The session-start hook detected a marker file in `business/` (a copy someone set up and handed to a new owner) and, on the first sessions, pointed the new owner to a setup summary and `/personalize` instead of the generic greeting. Removed in 1.0.

- **The first public launch.** The initial open-source release of 10x-operator: a file-based business operating system you run from your terminal.

  At a high level, the launch included:

  - **The working parts.** The shipped agents, reusable skills (some run by name like `/setup`), and always-on enforcement rules that make the system work day to day.
  - **The documentation.** A start-here path from zero to a first session, plus methodology, integration, and contribution guides.
  - **A worked example.** A fully built fictional workspace so you can see the system in use before you set up your own.
  - **The revenue layer.** A file-based CRM (`business/crm/` with contacts, deals, and a pipeline board) and the Revenue Pack skills that run on it: `call-feedback`, `lead-qualification`, `pipeline-review`, `proposal-builder`, `contract-drafter` (draft-only), `follow-up-writer`, and `meeting-actions`. Every skill writes to a persistent home, and every outbound message is a draft for you to review and send.
  - **Output homes.** Each skill that produces durable work lands it in an organized place (`business/`, `knowledge/`) instead of leaving it in the chat. A continuous-integration check keeps it that way.
