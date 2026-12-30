# The Review Desk page

desk.html is the page source of the Review Desk, the private claude.ai artifact where Cory answers question cards
and reads the plan flow (https://claude.ai/artifact/SVXBzgyS941dyqmEzQHgNC). It moved here from drafts/desk/ on
2026-11-24 (consolidation step 1). The Desk's data lives in the artifact's own database, not in this folder.

## What the Dashboard shows

Top to bottom (rebuilt 2026-11-25): "Curio Class, built so far" (a ring for every piece done, a ladder of the layers
from progressions to tools live, for the 52 core courses or every course, and a pace strip of files added per day);
"Every course, top to bottom" (one row per course, opened down to units, sections and days); "Health of the build"
(the 16 goal tests, known misses, Saved for later, debt, kit version, open questions), with a Quality part under it (open defects by kind and course from
data/plans/defects.csv, `ledger.py recheck` totals per subject, and pass marks per grade close from
data/plans/pass-marks.csv); then "Stage by stage" (the
seven-stage flow), Saved for later and the tool counts. All of it reads the stats/plan parts from plan_flow.py:
course keys, section splits (secs), health and history are in that export. Every part and sub-part folds (a chevron before its heading, with Open all and Fold all at the top): also each
subject in the course map, each stage, its subject groups and its "Core electives and other subjects" lanes, each
Quality card, the goal tests (not met, met) and Saved for later (Still needed, Done). Done items and met tests start
folded. Folds are remembered per viewer in localStorage: `rd-fold` holds the parts a viewer folded, `rd-fold-open`
the ones they opened among those that start folded. `Folds.make` in desk.html does it; a part drawn from live data
calls it on every redraw with the same key.

Cell colors, in workflow order (plan_flow.py states; since 2026-12-01, later.csv L182): to do (`.`), being written
(`a`, amber), written and waiting for a read (`w`, violet), its latest read failed (`f`, red), changed since its read
passed (`c`, orange), read passed on this exact text (`d`, green), on file from before the plan (`e`, blue). Counters
keep `a` as all work under way and `w`, `f`, `c` as its parts; `stateSegs()` splits them for the bars.

## The work board at curioclass.org/ops

Since 2026-12-02 the site workflow also publishes the Dashboard at curioclass.org/ops after every deploy:
`scripts/ops_board.py dist` runs `stamp.py sweep` (failed runner reports not filed yet show red), the four stats
scripts, and writes desk.html with a snap.json that says `ops: true`, so the Questions tab is hidden and no question
card leaves the Desk. noindex by meta tag and X-Robots-Tag, linked from nowhere. Open fix PRs come from the GitHub API
(`CURIO_OPEN_PRS`). After a failed read, a node shows t (triaged, a triage under docs/reviews/**/triage/ names its
report), p (an open PR names it in `<!-- nodes: ... -->` or its branch is lead/fix-<read name>) or r (its text changed
since the failed read, so a fix landed: waiting for a re-read). The pace strip adds reads filed, reads failed, triages
and fix PRs merged per day.

One cell is what one read stamps (2026-12-02): a core progression grade, a non-core course's progression slice (Arts
and Music: one art form, every grade, the chain's strand node; Health and PE: one band covers both files), a frame, a scope, a
unit, a section, a day. Any node with a read on record shows that read's state whatever its flow-status row says.
Day strips take their length from data/plans/<course>/days.csv, then frames.csv, then an estimate drawn dashed.

## Refreshing and publishing

1. Stats: `python -X utf8 scripts/plan_flow.py <out>.json` (writes `<out>.json.parts/plan-c0..c5.json`) and
   `python -X utf8 scripts/course_status.py <out>.json`; write them to the artifact's `stats` collection in one
   ArtifactData batch (`op: "set"`, with `if_version`).
2. Snapshot for viewers who are not signed in: list the artifact's `items` and `stats` collections into a scratch
   folder, then `python -X utf8 scripts/desk_snap.py <snap dir> <publish dir>`.
3. Publish: copy desk.html into the publish dir and publish it to the same artifact URL with
   `files: {"snap.json": ...}`.

snap.json is never committed (the repository is public and it copies the Desk's cards); it is git-ignored and rebuilt
on every refresh.
