# Answer key read: math-grade-1 unit 1 (2026-12-13)

Cold key read, full (`ids: all`), round 1 with the blocking bar. Reader: Claude (new cold reader; did not write,
read, review or fix any part of this unit before this run).

- Run: math-grade-1-u01-20261213-1
- Items: 46. Solved cold: 46. Unsolved: 0. Exposed: 0.
- Directions file: _scratch/keyread/directions-math-grade-1-u01.md (read inside the packet).
- Open points given: none.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: CLAUDE.md (shown to me by the session), the job file /tmp/m1/key-u1.md,
docs/pipeline/briefs/key-read.md, the run's packet.md and every picture it named, answers.csv, and
courses/math-grade-1/u01-4/survey-slips.md through `keyread.py view ... --for s01-D1` (and its picture). Helper
script: _scratch/l87/tmp/math-grade-1-read-u1/save_answers.py.

Opened after reveal: reveal.md, AGENTS.md, courses/math-grade-1/u01-4/d015.md (to settle how the D1 raw list
reaches the child), and three `ledger.py show` filters (kite, fish, drum).

## Result of the compare

Every one of my 46 answers matches its key: the counts, totals and differences, the accepted methods, and the open
items (X13a and X13b, D2q and D2r) as "any valid question, answer judged against the child's own question". The two
record items were checked with the lead's made-up samples (Sample for checking keys only. Not class data.):

- s01-C1a: the sample (eleven held, 12, 13, 14) meets the key's shown sample and full credit on the first try.
- s01-C1b: the sample first writes 16 after four up steps (the key's error B), and the second-color revision to 4
  meets full credit. The key keeps original, cue and revision together and scores after revision, as the
  directions say.
- s01-D1: the sample raw list gives animal 2: 5, animal 4: 6, animal 6: 4 (15, pretend slips counted because they
  are on the list). The key's "use exactly the group's raw list; every slip in exactly one category" gives the
  same. The child's first display (5, 5, 4) is error E; the revision (5, 6, 4) is right.

Each item and the items scored with it were checked as one set: X1a/X1b, X2a/X2b, X3a/X3b, X5a/X5b, X6a/X6b,
X7a/X7b (counts follow the child's own loops), X9a/X9b (list reread before X9b), X10a/X10b, X11a/X11b/X11c (Exit
box kept covered until the slip is face down), X12a/X12b, X13a/X13b (question error scored only in X13a),
X14a/X14b, X15a/X15b/X15c (display error scored only in X15a; later items accept the child's own counts), C1a/C1b,
D1, and D2a with its twelve D2q and D2r items (display error scored only in D2a, question error only in its D2q).
Nothing is scored twice that I could find; every right method I used earns credit in the steps; the listed wrong
answers cannot earn credit. No page was withheld, and no page shown prints an answer as a choice in a way that
marks it.

## Faults

No blocking fault.

Small faults:

1. **s01-X15c, wording in the steps (small).** The steps say "For the pictured slips, count five unmatched winged
   marks" and "A bare 5 for the pictured slips is enough", but the Exit box shows pictured animals, not slips.
   It cannot change a score, since the numbers are right. Suggested change: replace "pictured slips" with "pictured
   animals" both times. Stage: data (items.csv steps).
2. **Number reuse across grades, kites 6 (small, rule 4 report).** The ledger shows math-kindergarten u01-1/u01-4
   A1a "six-kite independent line count", and grade 1 D2 has kites 6 in its cloud creatures. The case, picture and
   task differ (a kindergarten line count against a mixed three-kind display), so this is the same object with the
   same count only. Suggested change: none needed unless the lead wants a different kite count; if so, change D2's
   kite count and every D2 key value with it. Stage: unit plan.

Notes that are not faults:

- The directions file says survey-record.md's "15 boxes are the group's raw list". d015.md says the group's raw list
  is the taped wall line of 15 numbered boxes, and the teacher copies it into one kept survey record after class;
  the child's own 15 boxes are not filled by the child. This does not change the item or its key, but the next
  directions file could say it the way d015.md does.
- X11c's Exit box uses the same turtles 2 and fish 5 as X11b. The key and d011 directions handle this (slip turned
  face down first, children do not go back), so nothing is given away.
- X1b and X3b both have 9 as the answer among the same choices 7, 8, 9, 10. On different days; not a fault.
- In the C1b sample, the teacher's cue is an arrow to the four dots. That cue was the lead's made-up sample, not
  course text; I did not check what d014 to d016 allow a cue to show.

## Own errors, unsolved items, what I did not check, rules broken

- Own errors: none found in the compare.
- Unsolved: none.
- Not checked: the day pages other than d015.md (whether any day prints a reserved case before its check: no
  page was held back by the tool, and I did not read d001 to d014 or d016); the ledger beyond the three terms kite,
  fish and drum (boat, plane, turtle, flag, hook, star, hopping and the survey animals not searched); sources: I
  opened none. Every fact the items rest on is invented ("Invented for practice") or arithmetic, which I judged
  myself; the only outside credit seen is the Illustrative Mathematics adaptation line in d015.md, which I did not
  open.
- Rule broken: at the very start I read the job file /tmp/m1/key-u1.md with `cat` in Bash, before I had read the
  brief's rule to open files with the Read tool only. It is a file the brief allows me to open; it exposed nothing.
  Every later file was opened with the Read tool.
