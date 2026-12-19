# Shared pipeline files

Copied unchanged on 2026-12-17 from the cloud project's shared folder, so PC and cloud sessions both find them in
the repo. This folder is the home for them now: add new briefs, filing scripts and job packets here, not in the
project folder. Nothing here is read by the gate or the site.

**Cold readers never open this folder.** It holds earlier read reports and briefs. Where a brief says "the project's
shared files", it means this folder.

- [curriculum/](curriculum/): read briefs per layer and subject family (`<subject>-<layer>-reads/BRIEF.md`), the
  retrofit and re-green recipes and filers (`retrofit-reads/`, README first; `regreen-reads/`), the Codex night-read
  runner (`codex-night/night_reads.py`, queues and reports), the math grade 2 unit 1 teacher-review packets (PDF), and the day-shape plan (`day-shape-endstate/PLAN.md`).
- [curiosities/](curiosities/): build prompts for the Wrecking Yard and Chain Reaction curiosities.
- [tools-rethink/](tools-rethink/): the per-tool audit tables behind "Rethinking the tool collection" (2026-12-08).
- [reads-2026-12-01/](reads-2026-12-01/): science grade 3 key-read reports r35 to r40 and the Dec 1 read results and
  choices.
- [plan-docs/](plan-docs/): markdown exports of the plan docs (Claude Docs) that repo docs link to: the waterfall run
  plan, the post-session cost review, the DATA and packet design, the Dec 15 pool plan, L54, the tool rethink, the
  day-shape proposal and the Dec 8 close-out plan, plus two HTML pages (kept as HTML, with a markdown copy): the
  lesson-day research review and the lesson-day end state and roadmap. The docs at their links may change later;
  these are snapshots.
- [site-mockups/](site-mockups/): the source files of the "course-first mock-ups" design canvas (Main, Day, Homes).
  They render only inside the design artifact; read them as HTML source.
- [pc-sd-lanes/](pc-sd-lanes/): a copy of the PC's lane runbook folder `S:\CurioClass\_scratch\sd-lanes\` as of
  2026-12-17: README.md (start, stop, restart, conflict rule), END-STATE-20261216.md, the wrappers and the standing
  helper scripts.
  The PC copy is the one the tasks run; keep this one in step when the runbook changes. Left out: `.bak` files, a log
  and the exported task XMLs.
- [uploads/](uploads/): files the owner uploaded to the project: the independent review of 2026-12-12 and its
  evidence JSON, three research reports (PDF) behind the day shape and the sensitive-topics rules, and a grade 4 social
  studies key review.

Left out on purpose: Python bytecode (`__pycache__`), a git bundle used once to sync the PC (its commit is on main),
the zip itself (unpacked above), site preview screenshots and uploaded screenshots, and anything private (funding,
people, analytics, accounts).

Trimmed 2026-12-17 (Cory's go): the math grade 1 climb's job packets, the Dec 1 night-read snapshot, old night_reads
and RUN versions, and the one-off lane restart scripts moved to `S:\CurioClass-archive\pipeline-shared-trim-2026-12-17\`
on the PC (also in git history).
