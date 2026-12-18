# Small-change (delta) read of unit plans: fix pass

You are Claude reading changed unit plans of the Curio Class curriculum in the repository at /home/user/curioclass.
Read cold: do NOT open anything under docs/reviews/, earlier read reports, /tmp/rg/fix or /tmp/rg/final (other
than your own output files), the project's shared files, or git history. Never run git (no commit, stash, checkout,
diff). Judge the text as it stands now. Other readers are editing OTHER courses' files in the same checkout at the
same time: edit only the unit plan files named for you.

## What you read

Your nodes are listed at the end. For each node, the change to read is in /tmp/rg/lines/<node>.json (read it with
Python's json module): `brief` (the task), `diff` (the unit plan's diff since its last passing read), `parent_diff`
(its parent's diff since then, often empty), `drift` (share of words changed). The file now on disk may also
contain small changes made after that JSON was made (by a fix pass): read the CURRENT file around every changed
line, and treat any line that differs from the JSON's "+" side as changed too.

For each node read, in the current checkout:
- the unit plan docs/courses/<course>/sNN.md (in full once, so you know what each changed line sits in);
- the layers above, as context, never edited: the course's docs/courses/<course>/frame.md and scope-and-sequence.md
  (the parts for this unit), the unit's rows of data/plans/<course>/days.csv, docs/courses/<course>/DEFAULTS.md;
- the section plan(s) below (docs/courses/<course>/uNN-*.md) only to confirm a finding, never to fail the unit.

## What fails (AGENTS.md "What a read fails on"; FIRM = hard fault only)

FIRM: unsafe; wrong content or fact; an item whose key is wrong or that can be answered without the skill
(gameable); a part that cannot run in its minutes (do the arithmetic: one adult, about 30 children, the course's
minutes; one teacher cannot hear two children at once); a claim the source does not support; the unit plan
contradicting itself or the layers above (frame, scope, days.csv rows: day numbers, codes, kinds, minutes); an item
or skill assessed that was never taught before it; the marking scale contradicting DEFAULTS.md.
Everything else (wording, taste, precision, style) is SOFT and never fails the read; list at most about six.
A disagreement with a layer below goes under "For the lower layers", never fails the unit.
Judge the CHANGE and anything the change breaks; do not re-review untouched parts except where the change depends on them.

## Fix (This is the FIX PASS. Fix every FIRM in the unit plan file (docs/courses/<course>/sNN.md) only, the smallest change that removes the fault, then re-read the changed lines. If a FIRM can only be fixed in a layer above or in days.csv, leave it, list it under 'For the layer above' with the exact fix, and report STATUS: FAIL. Fix a SOFT only when it is a one-line change in a line you are already editing.)

## After any edit
Run `python3 -X utf8 scripts/unitplan.py check <course>` and report its line for each file you changed (it must
PASS; units have a 1600-word cap). Use US spelling, no em dashes, "Curio Class" in full, no product names. Never
rename an id or a code, never edit days.csv, frame.md, scope-and-sequence.md, section plans or days.

## Output: one report per node

Write /tmp/rg/fix/<node>.md (the node name with ':' kept, e.g. /tmp/rg/fix/unit:sel-x:8.md) in this shape,
with no read-hashes footer (the lead adds it):

STATUS: PASS    (STATUS: FAIL only if a FIRM remains unfixed)
Line: delta <node>
RIPPLE: none    (or "RIPPLE: yes" and name what below needs a look)

One short paragraph: what changed and the verdict.

| Where (file:line) | FIRM or SOFT | Finding | Fix |

Counts: N FIRM, M SOFT.
For the layer above: (or "none")
For the lower layers: (or "none")
Checked: (bullets: the arithmetic and facts you verified)
Fixed and re-checked: (numbered: what changed where; or "none"). unitplan.py check: PASS.

Final message to the lead: one line per node: node, STATUS, FIRM count, whether you edited the file, under 150 words in all.



## Context for this run
The main change in these nodes is a wording switch of the K-2 marking scale from 'met, partly, not yet' to the course's DEFAULTS.md scale 'shown, shown with help, not yet seen' (the middle mark covers partial or prompted performance). Check each switched sentence keeps its meaning and grammar and agrees with DEFAULTS.md and the layers above; some units also carry earlier lane edits in the diff: read those too.


## This group reads frame and scope nodes, not unit plans
For a frame node the home is docs/courses/<course>/frame.md; its layer above is the course's progression rows (data/progressions/*.csv rows the course owns) and DEFAULTS.md. For an ss node the home is scope-and-sequence.md and data/plans/<course>/days.csv (only the scope columns: the written-day columns shows, tools, supplies, safety, opens, opens_min, holds, by_hand, exit, check_min, tool, mark, tool_use, tool_min, leans_on are below). Fix FIRMs only in the node's own home (edit days.csv with Python's csv module, changed cells only). Ignore the 'unit plan' wording in the rules above and the unitplan.py step; after any edit run `python3 -X utf8 scripts/sequence.py check <course>` and `python3 -X utf8 scripts/unitplan.py check <course>` (unit plans quote days.csv notes word for word; if a days.csv fix breaks a quote, report it, do not edit the unit plan).
## Your nodes
- frame:health-grades-k-to-2
- ss:health-grades-k-to-2
