# Working in the Curio Class repository

Read this first, whatever model you are. Curio Class is a free K-12 curriculum and tools site. Several workers
(Codex, Claude on more than one account, people) work in this one repository. The owner is Cory Lemay: the records
say "Cory" up to 2026-11-30 and "Lemay" from 2026-12-01, and both mean the same one person.

Working from a GitHub issue labeled `outside-ok`? Follow CONTRIBUTING.md, "Taking an issue", and the rules below
that bind every job; the rest of this page is for the lead and the course lanes.

**Gemini:** your work is Arts and Music, and only issues labeled `gemini: next`. When asked to "catch up to main and list
open issues", fetch main and list just those (docs/pipeline/briefs/gemini-arts.md, "How the work runs"). If none is
open, say so and stop, unless the owner names another job.

## The gate

One command checks a course: `python -X utf8 scripts/gate.py --course <course>`. It runs the plan, lesson, unit
plan, lint and ledger checks for that course plus the shared checks, prints the failing count per rule and every line
that is new against the baseline (`--verbose` prints all of them). Run it once before you change anything: on an
unchanged course it stores the baseline itself. Afterwards it exits 1 only when you added a failure, and exits 2 when
the course has changes but no baseline (it refuses `--baseline` then, so a broken course can never become the
baseline). `--changed` checks the courses your uncommitted files touch, and
`--all --site` is the whole repository (the lead runs it before and after each larger step). In CI a pull request
that touches only course homes, progressions and read records runs only the gates that can see it (`gate.py plan`,
"Pull requests" in its docstring), with the base commit gated beside it; anything else runs every gate, and so does a
push to main unless its pull request ran every gate on exactly the same files (`scripts/gate_reuse.py`). The chain lock and trusted final reads always run in full (Lemay, 2026-12-03). On a pull request from an
`outside/<issue>-<name>` branch or a fork, "Outside scope" (`scripts/outside_scope.py`, Lemay 2026-12-08) fails any
file the issue's "Files in scope" does not list, and always fails `.github/`, existing scripts, deploy, the rules and
non-chain curriculum; it replaces a person's collateral-damage review, so a clean outside pull request merges on the
gate alone. Write "Files in scope" on every `outside-ok` issue. Never run plan.py
check or lesson.py check unfiltered on your own: the gate does it.

## Who commits, and side by side work

How work runs now:

1. **Course-run jobs** (the current cadence, docs/COURSE-RUN.md stages 5 and 6). `scripts/coursegen.py` writes a
   run's job files from the kit (docs/pipeline/kit/). The lead launches each job (a Codex run, a Claude agent or a
   paste into a new chat) and the job does only what its file says. A job never runs git: no commit, push, pull,
   rebase, stash, reset or branch switch. It runs the gate for its course and reports. The lead re-runs the gate,
   then commits and pushes the job's files to the unit's branch (below).
2. **The lead session** (the Claude session Cory works with directly) and people. The lead commits and pushes its
   own work and its agents' work to a unit or lead branch, staging only its own paths, and only while nobody holds the turn
   (`turn.py status` says "Turn: free").
3. **The older turn queue** (`scripts/turn.py`, data/pipeline/jobs.csv) is a record kept for the pilot it belongs
   to. Its writing commands (start, end, add-unit, expand, release) are retired, since they pushed to main (L179);
   `status`, `next` and `brief` still read it.

**One agent per unit, merged by pull request (Cory, 2026-12-01).** A unit is owned by one agent at a time: its folders
courses/<course>/uNN-*/, its plans docs/courses/<course>/sNN.md and uNN-*.md, and its rows in data/plans/<course>/.

- **Claim.** The lead makes a branch `unit/<course>-uNN` from main and pushes it at once. That branch on origin is the
  claim: `git ls-remote --heads origin unit/<course>-uNN` prints it while the unit is taken. If it is there, pick
  another unit. Work that is not one unit (docs/, scripts/, data/plans/later.csv) goes on a `lead/<topic>` branch.
- **Work.** Jobs still never run git. The lead commits the unit's work to its branch only, never to main.
- **Merge.** The lead opens a pull request from the unit branch and merges it once the `gate` check on the pull
  request passes (0 new failing lines against main), then the branch is deleted, which frees the unit. Main's
  ruleset asks for a review: the lead merges its own pull requests with admin override (standing rule, Cory
  2026-12-01). New orphans (a piece no day leans on yet) are listed by the gate but never fail it, since section runs
  write pieces before their days. Switching a course live (course_pages.SHOWN_COURSES) or changing repository
  settings still needs Cory's word each time. Two units of one course share the course's CSVs, so their pull
  requests can conflict: keep side by side work to different courses where possible, and settle any conflict in the
  later pull request.
- **Lanes (since 2026-12-01, L179).** `scripts/codex_lane.py` (sections and days) pushes to `lane/<subject>`,
  `scripts/codex-night/unit_lanes.py` (unit plans, idle: the CurioUnits tasks are disabled) to `lane/units-<lane>` and
  the older `scripts/section_run.py` (retired) to `lane/sections-<subject>`, each after merging origin/main in; how the lanes trail each other is COURSE-RUN.md, "The
  waterfall"; `codex_lane.py lead-commit` pushes to
  `lead/lane-commits`. Nothing pushes to main. A lane is one agent working its units in order: before each job it
  waits while the job's unit is claimed by a `unit/` branch. Lanes open no pull requests:
  the lead merges finished sections into one combined pull request about every three hours (Lemay, 2026-12-26).

Agents may work side by side when each works in a different course. Two workers never write the same course, or
the same file, at once. Ledgers are per course and written through locked writes (scripts/rows.py), so separate
courses do not collide. Shared files (data/plans/later.csv, docs/, scripts/) are the lead's to change.
The open work is data/plans/later.csv and docs/HANDOFF.md "Next steps". The pipeline guide is docs/pipeline/README.md.

## Reads and stamps

- **Green means read (read stamps on since 2026-12-01, later.csv L182).** A unit plan, frame, scope and sequence,
  progression grade or day is green only while a passing read is stamped on its exact files (scripts/stamp.py,
  data/plans/stamps.csv, plus data/plans/stamps.d/ once it exists). Never stamp by hand: the lead files a passing report under docs/reviews/<course>/ and runs
  `stamp.py accept <report> --reader ...`, which refuses a report without its read-hashes footer or one whose files
  changed since the read. A section is green only with a key pass recorded by `scripts/keyread.py`.
- **Dashboard colors.** To do, being written (amber), waiting for a read (violet), read failed (red), triaged (wine),
  fix PR open (teal), fix merged and waiting for a re-read (indigo), changed since its read (orange), passed (green),
  on file from before (blue). Triaged, fix PR open and fix merged come from the triage files, open PRs and file hashes
  (`stamp.work()`); none of them is a pass.
- **Failed reads file themselves.** A committed runner report that says STATUS: FAIL shows red without `accept`: the
  work board at curioclass.org/ops records it in its build (`stamp.py sweep`), and `stamp.py sweep --write` files it
  in stamps.csv. A pass still needs `accept`.
- **Moved, not changed** (2026-12-03, Lemay). Renumbering days is fine: a day whose text, its `day:` line left out,
  matches what a read saw on any day of the same course keeps that read (stamps.csv `keys`, `stamp.moved()`). Any
  other edit to a moved day still waits for a re-read. `stamp.py keys --write` fills keys on older rows that still hold.
- **Read lines** come from `stamp.py queue`. The Codex read runner (scripts/codex-night/night_reads.py, v6 since
  2026-12-03) runs two pools, `--only progression` and `--only other`, skips the tags in hold.txt and starts only after
  scripts/codex-night/pc_sync.py has set local edits aside and fast-forwarded the PC checkout to origin/main.
  Cross-grade `progx` reads are advisory and are never stamped. When a fix PR merges, the progression pool queues
  that slice's re-read itself once its sync holds the merge (scripts/codex-night/rereads.py), never for a slice that
  passed on the same text, and flags a slice that has failed three reads instead of reading it again.
  That re-read is a delta read (scripts/codex-night/delta.py) when the fixes changed at most 15% of the slice's
  words: the changed rows, the earlier findings, and one hop along `assumes` and `hands_on` both ways, ending
  RIPPLE: none or yes; otherwise it is a full read. Claude's final read is always full.
- **Late leans go into ELD and library reads** (Lemay, 2026-12-07). Every read of an English language development or
  library course carries `python -X utf8 scripts/school_year.py pack <course>` (codex_read.py and night_reads.py
  append it; a Claude brief runs it too), and the report answers each in a "Late leans" section. A lean ruled to
  stand goes in data/plans/lean-rulings.csv. Other courses' flags are background at curioclass.org/ops/year/.
- **Only Claude turns a layer green, in every subject** (Lemay, 2026-12-03). Codex, Gemini and any other model read
  as contributors. In every chain subject (all subjects outside the core four, since 2026-12-08) the gate enforces it
  ("Trusted final reads", below). In math, science, ELA and social studies Claude files the final read with
  `stamp.py accept` and the gate does not check who signed it. How final reads run, file and cost:
  docs/pipeline/FINAL-READS.md.
- **What a read fails on.** FIRM is a hard fault only: unsafe, wrong content or key, a part that cannot run in its
  minutes, a claim the ledger or source does not support, files of the layer read that contradict each other or
  the layer above, or a ladder gap. A weaker exit, an exit passable by pointing, or taste is SOFT and never fails a
  read (Cory, 2026-12-01). An answer given away is FIRM in a page read too, as in a key read (Lemay, 2026-12-08), but
  only when the child can copy the answer to that same question: it was just said, or it is printed in the stem, the
  scene line or something the child holds. On a daily check that uses a new example or situation, notes, a class model
  or a definition in view is SOFT and never blocks a grade: being asked what was just taught is normal. On a unit or
  course check, notes, models and definitions are away unless the page says otherwise (Cory, 2026-12-23). This never
  reopens a page or key that has passed. Reading a picture, retelling or acting out is the skill itself and passes. The final reader lists each
  scored question with where it is taught and where they looked for its answer.
- **Layers align up** (Lemay, 2026-12-03). The progression is the top; frame, scope and sequence, unit plans and days
  align up to it in that order. A read of a layer may consider the layers below but never fails it for disagreeing
  with them: that disagreement is the lower page's fault, listed for its own read, and a fix changes the lower page,
  never the higher one. A progression read fails only on a hard fault in its own rows.
  Evidence still flows up: a read that finds it cannot honestly fit the layer above (unreachable in the minutes, beyond
  the grade, a false fact) lists it under "For the layer above", and triage turns it into an owner call on the higher
  layer. Nothing below bends quietly to fit, and nothing above is edited from below.
- **Progressions** sit above everything else: get Cory's OK before changing a progression row, then re-read that line.
  Notes on a row (citations, wording, a fact) may be fixed during a run with a delta read and listed; what a row
  requires (limits, standards, links) stays the owner's call (Lemay, 2026-12-03).
- **Serially up through the grades, always** (Lemay, 2026-12-08). Layer work in a family of courses (a subject, an
  arts strand, health or PE) goes lowest grade or band first; the next grade starts that layer only once the grade
  below has finished it (green, or waiting only for Claude's final read). Lessons from each grade go into the kit
  before the next. The chain issues show it (`chain: queued`).
- **Fixes never align down.** A fix makes the lower page fit the higher one. Before a fix changes what an item, day or
  plan line tests, quote the days.csv goal and the plan line above it; if the fix would make it test less, change how
  it is printed instead or stop and list it for the lead (key reads, social studies grades 2 to 4).
- **Keys before new units** (Lemay, 2026-12-22). A stream finishes the units it has started, then brings its written
  units to a key pass before it starts another. A unit is started once it has a day page, or a writer on one.
  `scripts/keyread.py count` lists the written units by key status. A grade may land with keys still open, but nobody
  calls a unit, grade or course done or finished until its keys pass; the pull request names the ones that do not.
  Exception, in the Codex pushes of 2026-12-25 and 2026-12-31: lanes write ahead and the keys follow, but no unit is
  published before its key read passes.
- **Before a train opens** (the lead, 2026-12-22): a key fix is finished only when each page it edited has its small-change
  read filed, and every written day in the train has its own read on file (a section's read does not count for its days).
  Rewording a question also makes its day's read mark out of date: check that the picture notes still match the question, have
  the day read, then refresh that day's mark only. Run `scripts/index.py --reports` on the whole train; course gates miss this.
- **Marking after class** is about 15 minutes on an ordinary day for thirty children. Scored long writing may take more:
  spread it over evenings and say the minutes on the page. Never cut what a check shows to save marking.
  On a heavy day (Lemay, 2026-12-28, every course) the page names the key questions to mark closely, says how the
  rest is sorted or spot-checked, gives the days the marking is spread over, and prints the honest total.
- **Key reads** (the blind solve of every check item, scripts/keyread.py) run as a loop per unit, recipe in
  COURSE-RUN.md stage 5: prep checks first (printday, keypages, keyprep), round 1 reads every item with the blocking
  bar, fixes go through a page delta read before the blind reread of only the changed items, a unit still failing
  after round 3 gets a lead review (a tripwire, not a cap), and the plans above are re-greened once at the end.
  Per-item stamps keep an item's read when only other text on its page changes. Measures and lessons per grade:
  docs/reviews/key-read-efficiency.md.
- **Scale reads only as fast as fixes land** (the Codex run of 2026-12-02: a week's tokens in a day, little turned
  green). Run fixes beside reads from the start, size reader pools to what fixes and re-reads can absorb, and sync the
  PC to main often so re-reads see the fixes. Long runs live in scheduled tasks, never in a session that can end, and
  each Codex run gets its own temp folder. Raise this before any scale-up.

- **Rendered images are reviewed at the end** (Lemay, 2026-12-19). Every image a page renders (SVG figures, pictures,
  diagrams) gets one curriculum-wide quality review at the end, as its own effort, so the drawing can be done well in
  one pass. Until then a read does not judge how a figure looks and does not redraw one: crude art is not a FIRM and
  does not block a pass. An image that is wrong in fact, or that contradicts its key or the day, is still a content
  FIRM, as before.

## Course chain (every subject outside the core four, since 2026-12-08)

- **Each chain course is a tree of layers,** worked top down: its progression node, frame, scope and sequence (with
  days.csv), unit plans, sections (plan and pieces), days. `scripts/chain.py status <course>` shows it. `chain.ON`
  names the subjects that run as chains: Arts and Music since 2026-12-02 (the test), and since 2026-12-08 every
  subject outside math, science, ELA and social studies (Lemay: the open issue workflow covers all work outside the
  core four; world languages stay shelved). An arts course hangs from the rows placed in
  it (data/progressions/arts-courses.csv, from arts.csv; the arts were rebuilt 2026-12-29, docs/courses/arts/PROGRAM.md); any other course hangs from its grade's progression node (prog:<subject>:<grade>), or a
  band node over several grades, green only while every grade in it is. Switching a subject on is the owner's call;
  Claude's final reads on file are then carried as final (`chain.py carry`). A frame or scope
  read before the switch is carried only when git shows the read saw its parent's text as it stands; the rest wait
  for a read (2026-12-08: the frames and scopes of health K to 2, PE K to 2 and SEL 3 to 5).
  Since the push of 2026-12-25 every section in every subject gets Claude's final read before it is signed. Before it,
  in the side subjects (not arts), a Codex pass was accepted for landing (Lemay, 2026-12-22): `chain.py carry --codex --course <course>` writes a final row of kind `codex` whose reader line says
  "Codex pass counted as final, not a Claude read", so it is never shown as Claude's; a Claude read on file that was
  never marked final is carried the same way as kind `carried`. 
- **The lock.** A layer may change only while every layer above it is green in the chain: stamped (above) and read
  against the parent's text as it stands. The gate's "Course chain lock" step fails a pull request (or a push to main)
  that reaches below a layer that is not green. The label `chain-override` turns that into a report: the owner's
  call, for a safety fix. Writing upstream is never blocked. A layer above that the same pull request turns green with its own new passing final read
  counts as green for the layers below it (Lemay, 2026-12-15: section and days read in one batch land together). So does a layer green at head
  whose passing final read of that head text is already on main (a lane's text read on a branch and filed first).
- **Turning green again.** `chain.py queue` gives the cheapest read for each open node. `regreen <node>` (spelling,
  punctuation, case, generated tables only; never a number, an id or a word that carries meaning) re-stamps with no
  read, and the layers below stay green. `delta <node>` is a small-change read of the diff (at most 15 percent of the
  words since the last full read); its report says RIPPLE: none (the layers below stay green) or RIPPLE: yes (the
  layers below need a read). Anything larger is a full read. File reads with `stamp.py accept` as usual.
  Outside the chains (2026-12-07) every course node, frame down, of every subject may take a delta read too
  (`stamp.py line "delta <node>"`): it gives the node's diff since its last full read and its parent's diff since
  then. There it only saves reading: RIPPLE is recorded but nothing below is locked or turned green by it.
- **Trusted final reads (Lemay, 2026-12-03).** Anyone working from an open issue (Gemini, outside contributors) may
  write, read and fix a node, but their passing read only makes it ready (chain state `ready`, the Dashboard's q,
  layer label `chain: final read`). Green needs a final read filed with `stamp.py accept <report> --reader ... --final`,
  which refuses a node whose latest record is not a contributor's passing read of that same text. The gate's "Trusted
  final reads" step (`chain.py trust`) enforces it in git, not by name: every final pass row a pull request adds must
  come from a commit GitHub verifies as signed by a `chain.TRUSTED_LOGINS` account, today only `claude` (Claude's cloud
  sessions), or a commit signed with a key in data/trust/allowed_signers as that file stands on the base (Claude on
  the owner's PC). Cloud or PC makes no difference (Cory, 2026-12-16): on the PC, Claude files final reads from the
  `S:\CurioClass\_work\claude` worktree, whose per-worktree git config signs every commit with
  the signing key kept on the owner's PC. Only that worktree signs; the lanes and the main checkout never do.
  A mechanical `regreen` of a final read keeps it final, and stamp rows on file are never edited or removed.
  `chain.py queue --final` lists the final reads that are ready. A final read that fails is filed with `--final` too:
  the node shows red, its layer issue reopens with the report linked, and the next final read waits until the
  contributor's own read passes again, so a final reader never pays twice for one mistake. Claude does every final read and
  orchestrates; every other model (Gemini, Codex, any other) works blind and its reads count only as contributor
  reads, so a Codex runner never passes `--final` (Lemay, 2026-12-03). `chain.py carry`
  (the owner's call) counts a read on file as final with no new read: it carried 19 of the 20 Arts and Music
  progression slices read before this rule, and on 2026-12-08 the progression grades, frames and scopes of the six
  subjects then switched on (139 nodes, all Claude's final reads).
- **Issues** (the open issue workflow, Lemay 2026-12-08). The chain workflow (.github/workflows/chain.yml,
  `chain.py issues`) keeps one issue per course and a sub-issue per layer, rewritten after each push to main; never
  edit them by hand. They are made lazily, so the tree never floods: a course issue appears when the course has a
  workable layer, a layer issue when its layer does. Only the highest layer that is not green is workable (`chain:
  open`, or `chain: final read` once contributor reads passed); layers below are `chain: blocked`, and an open layer
  whose grade below in its family has not finished it is `chain: queued`. Every layer issue lists its "Files in
  scope". A layer issue carries `outside-ok`, so outside workers may take it (CONTRIBUTING.md), only while it is open,
  the kit is ready for its layer (`scripts/kit.py ready <subject> <layer>`) and the subject's pilot course has
  finished that layer; otherwise the lead does it. Pilots: Visual Art grade 1 for Arts and Music (since
  2026-12-29; no arts layer is open to outside work yet), library and
  research skills K for every generic subject (computer science, health, PE, library, SEL, ELD, CTE).
- **Kits come from profiles (Lemay, 2026-12-08).** Each subject has one row in data/kits/subjects.csv: its files,
  read slots, skeleton lines, named unitplan.py checks and pilot. `scripts/unit_skeleton.py` and `unitplan.py` read
  it (adapter core, arts or generic); briefs render from docs/pipeline/kits/ with
  `python -X utf8 scripts/kit.py brief unit <write|read|final> <course> <units>`. A new subject is a profile row, not
  new code. Pilot lessons go into the shared templates, never one subject's brief. The core subjects' skeletons are a
  regression baseline: a kit change must leave them byte for byte the same (rebuild and compare before merging).
  Section, day and key kits stay in docs/pipeline/kit/ until the social studies kit lock lifts.
  A reader's name in a stamp is information only (Lemay, 2026-12-02): trust comes from the signed commit.

## Deferred is not locked

- **Deferred** means not a focus now. Deferred files (the old tool catalog, now a parts bin, the Word Wall, the worksheets and topic pages
  under data/closet/) are editable when a plan or Cory needs it; nothing gates them. "Frozen" is retired as a policy
  word (Cory, 2026-12-02: "hold off" meant not now, never locked).
- **Locks that stay, each for a technical reason:**
  - The kit (briefs, templates, gates) does not change while a stage's or grade's jobs run (COURSE-RUN.md), so every
    job in a run is judged by the same rules. Change it between stages or grades.
  - Files a running lane writes are that lane's until it finishes ("Who commits", above).
  - data/modules.csv is built by scripts/build_db.py from data/modules/*.txt; never hand-edit it (the gate's
    `build_db.py --check` fails on drift). The old "do not rerun build_db.py" lock was lifted 2026-12-02 (L95 done).
  - Social studies output of unit_skeleton.py is a regression baseline; changing it breaks the comparison.
  - Recorded voices in voices/ (voicebank.py) are fixed so a tool never needs Gemini again.
  - A folder a Codex reader is reading (S:\CurioClass during a read run) is not edited until the run ends.
  - never-touch, state and blind rows in data/homes.csv (private, credential, script-owned or blind files).

## Rules that bind every job

- Never use em dashes (use a comma, a colon, a period or "to"). Write "Curio Class" in full, never "Curio" alone.
- Use US spelling (behavior, color, practice as verb and noun, analyze). The nine most common UK words were swept by
  scripts/us_spelling.py (Cory, 2026-11-25); fix any other UK spelling in a page when it is next edited.
- A student 18 or over (some grade 12 students) gets the family note themselves and makes their own leave-out or
  consent choice, in every subject; the school's own rules still apply (Cory, 2026-11-22, Desk q-prog-sel-1).
- No company or product names in anything a student, teacher or family reads. No claim that anything was reviewed,
  approved or endorsed by anyone, and no claim that it meets a rubric.
- Use the locked words in docs/GLOSSARY.md (unit, section, scope and sequence, end-of-unit assessment, exit ticket,
  topic). Ids, folders and CSV columns keep older names on purpose (`stretch` means unit, `unit` means section).
- Base texts and references (S:\CurioClass-sources\, record in docs/sources/BASE-TEXTS.md): a base text (CC BY,
  e.g. Illustrative Mathematics) may be adapted into our days, molded to our voice and format, and its source goes
  in the day's credit. Anything under `reference-only-do-not-copy\` is for checking ideas, sequence, models and
  pacing only: never copy its problems, wording or images into a Curio Class page.
- A source page that refuses automated reads (a 403, a bot wall) is never fetched another way: try one other solid
  source, and if none opens, keep the fact with the url and status "browser check" and list it in your report. The
  lead opens those pages in Claude in Chrome (standing rule, 2026-11-22), or a local Claude session on the PC when the
  cloud cannot. Whenever the cloud blocks work (a host, a refused command), try it locally on the PC first (Lemay,
  2026-12-07).
- **Tools are named from the instrument list** (Lemay, 2026-12-09). A days.csv `tools` cell, a unit plan's field 8
  or a section plan names a tool by its id in data/instruments.csv; most days need none. A tool the work needs that
  the list lacks is never dropped and never bent around: name it with a new id and add one row to
  data/plans/<course>/tool-asks.csv (docs/pipeline/kit/common.txt, "Tools"). The gate's `instruments` step reads
  that row as part of the list and only notes it; the lead adds it to the list with one command, `python -X utf8
  scripts/instruments.py adopt <course> <instrument>`. Only a name in neither file fails. The old tool catalog is a
  parts bin a brief pulls from, never a build queue (FOUNDATION 6).
- **Ids are stable once published** (Lemay, 2026-12-04). A published id (skill, unit, section, day, item, error
  letter) is never renamed or reused: retire it and mint a new one.
- **Facts live in CSV rows, not only in prose** (Lemay, 2026-12-04). Prose may explain a fact; a CSV row must hold it.
  Course facts live in data/plans/<course>/ as CSV. Plan tables between `<!-- gen:... -->` markers are generated by
  `python -X utf8 scripts/plan.py tables <course>`; never edit them by hand. Log defects with `plan.py defect`.
- The gate is `python -X utf8 scripts/gate.py --course <course>` (see The gate, above); build pages with
  `python -X utf8 scripts/lesson.py build --pdf` (build/ is local output, git-ignored since 2026-11-24).
- Where every kind of file lives, who writes it and what is never touched: data/homes.csv
  (`python -X utf8 scripts/homes.py kind <path>` answers for one path). Never touch a path it marks never-touch
  (docs/Return/ is Cory's private folder, .claude/ is Claude Code's) or state (changed only by its script); never
  hand-edit a generated one; put nothing in a course home that is not one of its kinds of file.
- **Work files stay in S:\CurioClass** (Lemay, 2026-12-17). Temporary files (backups before an edit, one-off
  scripts, reports, keyread drafts) go in `_scratch/<task>-<date>/` (git-ignored), never in a system temp folder or
  a session scratchpad. When the task ends, move anything worth keeping into the repository and delete the rest.
  `_scratch/` folders older than 14 days are deleted at any cleanup. Delete files that are surely not needed; when
  unsure, ask. S:\CurioClass-archive is for things kept on purpose, not a holding bin for deletes.
- Questions of scope, money, people or audience belong to Cory: put them in your last message, never decide them.
  Item-level choices (a number, a wording, a key) you decide and say so.
- A decision changes the doc that holds the rule, in place, and adds one line to
  docs/agents/decisions/DESK-ANSWERS.md, the decision log (who decided what, when and why). Never add a new dated
  paragraph under an old rule. Living docs state each rule once, as it stands now; dated reports under docs/reviews/
  are records and are never rewritten.
- Work directly: read what you need, write, run the gates, stop. Your token use is measured.
