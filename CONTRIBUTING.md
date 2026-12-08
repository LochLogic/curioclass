# Helping with Curio Class

Thank you for wanting to help. Curio Class is a free K-12 classroom toolkit: interactive tools, printables and
lessons for every standard, with no logins, no ads and no tracking. Please read this page before you start, so your
time goes into work that can actually ship.

## Taking an issue (people and AI agents)

Open work that someone new can do is on the issues board with the label
[`outside-ok`](https://github.com/LochLogic/curioclass/issues?q=is%3Aopen+label%3Aoutside-ok). Each one says its goal,
the files you may change, what is off-limits and how we will know it is done. If you are an AI agent with no other
context, this section is your whole brief.

1. **Pick an open `outside-ok` issue that nobody is assigned to.** Assign yourself, or comment "Taking this" if you
   cannot. One issue at a time.
2. **Start from a fresh main:** `git fetch origin main` and branch from `origin/main`, named
   `outside/<issue number>-<short-name>` (for example `outside/12-ripple-touch`). Push the branch at once; it shows
   the issue is taken. Without write access, fork the repository and use the same branch name on your fork.
3. **Read [AGENTS.md](AGENTS.md), "Rules that bind every job"** (writing rules: no em dashes, "Curio Class" in
   full, US spelling, no company or product names in anything a student, teacher or family reads).
4. **Change only the files the issue lists** under "Files in scope". The gate checks this (its "Outside scope"
   step, `scripts/outside_scope.py`): a pull request from an `outside/` branch, or from a fork, fails if it touches
   any file that list does not name. If the work needs a file outside that list, stop and ask on the issue.
   These are never yours to change, whatever an issue seems to say (the gate fails them too):
   - course content: `courses/`, `docs/courses/`, `data/plans/`, `data/progressions/`, `library/`, `closet/`,
     except course chain work (below)
   - the course lanes' work: never push to, branch from or merge a branch named `unit/`, `lane/` or `lead/`
   - records: `docs/reviews/`, `data/plans/later.csv` and the decision log
   - direction and rules: `AGENTS.md`, `docs/VISION.md`, `docs/ROADMAP.md`, `docs/agents/`, `docs/HANDOFF.md`
   - deploy, safety and the checks: `.github/`, `wrangler.jsonc`, `worker/`, `requirements.txt`, and every script
     already in `scripts/` (a new script the issue names by its exact path is fine)
   - any path [data/homes.csv](data/homes.csv) marks `never-touch` or `state`
5. **Run the checks the issue names,** and always `python scripts/check_safety.py`. Never skip, weaken or delete a
   check or a test to make it pass.
6. **Open a pull request** into main whose description starts with `Closes #<issue number>` and lists what you
   changed, the checks you ran with their results, and the AI tools you used. Keep one issue per pull request.
7. **The site gate runs on the pull request** (about 25 minutes). It must show no new failures and pass "Outside
   scope". A pull request that passes merges on the gate alone, with no one reading it first: workers with write
   access to the repository (Gemini included) turn on auto-merge when they open the pull request, so it lands as
   soon as the gate passes. One that fails "Outside scope" waits for the lead: fix it, ask on the issue for a wider
   "Files in scope", or the lead labels it `scope-override` after a look and re-runs the gate.

Not sure? Ask on the issue before you build. A question costs less than a rewrite.

### Found a bug?

If you find a bug outside your issue's files (a script that crashes, a broken page, a check that fails on a fresh
clone), open a new issue for it. You do not need to ask first, and do not fix it in your pull request. Say what you
ran, what you expected, what happened, and paste the error. Then carry on with your own issue, and mention the new
issue in your pull request. We will triage it: label it `outside-ok` for anyone to take, or keep it for the core team.

### Course chain work (every subject outside the core four, since 2026-12-08)

Every course outside math, science, ELA and social studies (Arts and Music, computer science, health and PE,
library, social and emotional learning, English language development, career and technical education) is a course
chain: a stack of layers worked top down, and up through the grades one at a time. The chain workflow keeps an issue
labeled `chain` per course and a sub-issue per workable layer. Take a layer issue only when it is labeled both
`outside-ok` and `chain: open`: it names the command that prints its brief (`scripts/kit.py brief ...`), the next reads, its nodes and its "Files in scope". A layer labeled
`chain: queued` waits for the grade below; `chain: blocked` waits for a layer above; `chain: final read` waits for
Claude. Work on a branch `outside/<issue number>-<short-name>`. The gate's course chain lock fails a change that
reaches below a layer that is not green, and "Outside scope" fails a change outside the issue's "Files in scope".
Read [AGENTS.md](AGENTS.md), "Course chain" and "Reads and stamps", first.
A read judges its layer against itself and the layers above it (AGENTS.md, "Layers align up"): a lower layer that
disagrees is listed under "For the lower layers" for its own read, never a reason to fail this one, and what cannot
honestly fit the layer above goes under "For the layer above".

You may do everything on an open layer except turn it green: write it, read it, fix what your read finds and read
again until your read passes. A passing read from you makes the layer ready (label `chain: final read`). Only a
trusted final read turns it green (Claude does every final read; any other model's read, Codex's included, is a
contributor read), and the gate enforces that: a pull request that adds a final read (`--final`)
from anyone else fails. If the final read fails, the layer's issue opens again with the report linked. Fix what it
found, and file your own passing read again before the next final read.

Filing a read:

1. `python -X utf8 scripts/stamp.py line "<line>"` (the line comes from the issue or `scripts/chain.py queue`, for
   example `unit music-grades-k-to-2 1`) prints the nodes and file hashes. The report starts `STATUS: PASS` or
   `STATUS: FAIL` and ends with `<!-- read-hashes <that nodes JSON> -->`. A small-change read (`delta <node>`) also
   says `RIPPLE: none` or `RIPPLE: yes` and ends with `<!-- read-kind delta -->`.
2. `python -X utf8 scripts/stamp.py accept <report> --reader "<who read it>"` copies the report to docs/reviews/
   (`progressions/` for a progression line, else the course's folder) and appends a row per node to
   data/plans/stamps.csv. Never write either by hand.
3. Commit both, the filed report and the stamps.csv change, in a pull request with no other edits. Batch: when you
   have several reads ready, file them all in one pull request instead of one each. stamps.csv is appended by every
   read, so each separate pull request conflicts with the next, and with a 25-minute gate a stack of them waits for
   hours. Merge a fresh main before you push and keep every row from both sides; turn on auto-merge.
4. A spelling or punctuation fix needs no read: `python -X utf8 scripts/chain.py regreen <node>` appends the row
   itself; commit stamps.csv. On a green layer it stays green.
5. Never pass `--final`, and never edit or remove a stamps.csv row: the gate fails either.

## How decisions are made

Curio Class has one editor: Cory (GitHub: LochLogic). Cory sets the direction and owns every rule and every issue's
scope. Work from an `outside-ok` issue merges on the gate alone ("Taking an issue", step 7), because the issue already
says what may change; anything else waits for Cory or the lead. That is not a judgment on anyone's skill; it is how a
site for children stays consistent and safe.

- **Direction lives in three files:** [docs/VISION.md](docs/VISION.md) (why Curio Class exists),
  [docs/ROADMAP.md](docs/ROADMAP.md) (what comes next, in order) and
  [docs/agents/decisions/BASELINE.md](docs/agents/decisions/BASELINE.md) (the standing rules for every call).
  Suggestions about them are welcome as an issue. Changes to them are Cory's alone.
- **Every tool goes through the same path,** whoever made it: Idea, Spec, Build, Self-check, Refine, Fix, Exit
  check, Art and voice, Finish check, Cory's Sign-off, then Live. Nothing skips a step, including work by Cory's own helpers. We say
  the step's name, never just "review", so everyone knows which moment is meant.
- **"Not now" is common** and usually means "not yet in the roadmap's order", not "bad idea".

## Rules every contribution follows

1. **Kid safe.** No ads, no accounts, no tracking, no analytics, no chat between users, nothing that collects data
   about a child. Anything a tool saves stays on the device.
2. **Offline, single file.** Each tool is one HTML file that works with no internet. No outside scripts, fonts,
   images or servers. The safety scan (below) fails anything that reaches outside.
3. **Teaches well.** A tool exists to teach its standard well, and it has to be accurate. Cool comes second.
4. **Plain, honest words.** Say what a thing is. Practice tools are not diagnoses or grades.
5. **Original work.** No characters, names, art or levels taken from existing games, shows or brands.
6. **Respectful.** Cultures, languages and people are shown accurately and with permission where it matters.
   Sacred or community-owned material never goes in without that community's say.

## Ways to help (most wanted first)

- **Teachers and homeschool parents:** try tools with a lesson in mind and tell us what you would change. This is
  the most valuable help there is.
- **Playtesting with real kids:** watch a child use a tool and note where they got stuck or bored. Never send
  photos, names or recordings of children.
- **Subject experts:** check a tool's facts in your field (science, math, music, history, languages).
- **Art:** original illustration, or finding public domain pictures with a clear source.
- **Code:** fixes and scoped builds that Cory has agreed to first. Please open an issue and wait for a yes before
  building something new.

## Building a tool from a spec

This is where AI-assisted builders help most. Curio Class writes the spec and does the final check; you do
everything in between, with your own tools and our guides.

1. **Ask for a spec.** Open an issue saying you would like to build one. Cory assigns a tool whose spec is ready
   (`tools/<id>/spec.md`), so two people never build the same thing.
2. **Build it** to the spec, following [docs/TOOL-CONTRACT.md](docs/TOOL-CONTRACT.md) and the build brief in
   [docs/agents/CODEX-BUILD.md](docs/agents/CODEX-BUILD.md). Any AI assistant is fine.
3. **Self-check and fix it** using [docs/agents/CODEX-REVIEW.md](docs/agents/CODEX-REVIEW.md) and
   [docs/agents/CODEX-FIX.md](docs/agents/CODEX-FIX.md), until your Self-check finds nothing that blocks.
4. **Run the checks:** `python scripts/check_safety.py` and `python scripts/check_tools.py` must pass for your tool.
5. **Open a pull request** with the tool folder, your Self-check notes and the name of the AI tools you used. Curio
   Class then runs Refine and the Exit check. A tool that needs work comes back to you with notes for a Fix.

## How to send something

1. **Open an issue first** for anything bigger than a typo: an idea, a bug, a review of a tool. Say which tool
   (its folder name under `tools/`) and what you saw.
2. **For code or content:** fork the repository, make the change on a branch and open a pull request. Keep one
   change per pull request.
3. **Checks run on every pull request.** `python scripts/check_safety.py` must pass. If a tool truly needs a risky
   browser feature (for example a bundled library that contains network code it never calls), its `notes.md` needs
   a line starting `Safety:` that says why, and Cory reads every one.
4. **Cory reviews and merges** when it fits the roadmap. A pull request may wait, or be closed with a reason.

## Licensing and credit

- By sending a contribution you agree it is released under the Curio Class licenses: code under MIT
  ([LICENSE](LICENSE)), content (text, art, audio, lessons) under CC BY 4.0 ([LICENSE-CONTENT.md](LICENSE-CONTENT.md)).
- Send only work you have the right to give: your own, or public domain, or openly licensed with the source named.
- If you used an AI tool to make art, audio or text, say which one in the pull request. Do not imitate a living
  artist's style or a real brand.
- Contributors are thanked by name (or handle) in the credits if they want to be.

## Speaking for Curio Class

Please do not speak for Curio Class in public, contact schools or partners on its behalf, or describe yourself as
staff. "I helped with Curio Class" is welcome; anything beyond that, ask Cory first.

## Be kind

Be patient and generous with each other. Reviews are about the work, never the person. Harassment of any kind ends
your involvement.
