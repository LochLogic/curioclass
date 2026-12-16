# Key read: math-grade-1 unit 2 (days 17 to 39), 2026-12-13

Reader: Claude (new cold key reader; did not write, read, review or fix any part of this unit before this run).
Run: math-grade-1-u02-20261213-1. Full read, ids `all`, directions file
_scratch/keyread/directions-math-grade-1-u02.md, open points: none.

## Result in brief

- Items: 55. Solved cold: 55. Unsolved: 0. Exposed: none.
- Every one of my 55 answers matches its key (values, labels, true/false judgments and the open-task criteria).
- Blocking faults: none. Small faults: 6 (below). No unit-level point that should stop a pass.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal (all with the Read tool unless noted):
- /tmp/m1/key-u2.md (job file) and docs/pipeline/briefs/key-read.md (brief).
- _scratch/keyread/math-grade-1-u02-20261213-1/packet.md (read in parts) and answers.csv.
- Pictures opened as PNG: 6287a065dddfc1b3, b7eceadb2880ecf6, ae367e42cac712ad, 35dd788064433826,
  92524bef15b332a9, bc4ea751b9e27756. All other pictures were read from the SVG source printed in packet.md (see
  "Rules I broke").
- `keyread.py view` of courses/math-grade-1/u02-3/d027.md --for s02-X27 (student side only, read).
- `keyread.py view` with output discarded, only to link sheets: story-booklet-30.md (Oa, Ob, A39-O, A39-S),
  story-explanation-notes.md (A39-O, A39-Q, A39-N, A39-S), equality-strip.md (A39-Q), unknown-strip.md (A39-N),
  story-booklet-25a, 25b, 25c, 31a, 31b, 31c, 31d (A39-S).
- Helper script written at _scratch/l87/tmp/math-grade-1-read-u2/save_answers.py.
- CLAUDE.md was shown to me by the session (it only points to AGENTS.md and docs/HANDOFF.md); I did not open
  AGENTS.md until after reveal.

After reveal: reveal.md, AGENTS.md, courses/math-grade-1/u02-4/d033.md and courses/math-grade-1/u02-5/d039.md
(to settle two points below), and three `ledger.py show` filters.

## Items compared

All match the key:
X17 12 + 7; X18 14 first, 3 join, 17 altogether; X19 8; X20 6; X21 any one-actor joining story 2 then 4 makes 6;
X22 14 + 6 = 20; X23 any split of 10 (0 allowed); X24 9; X25 the 14-shape mat with 5 circles (top on exit-25,
middle on exit-25-b, bottom on exit-25-c); S25a 11; S25b 5; S25c any split of 8; X26 1 + 9 = 10; X27 12 after one
pair; X28 9 more; X29 15 fewer; X30a 10 + 8 = 18; X30b 18 - 10 = 8; S30a 4; S30b 4; S30c 8 + 4 = 12;
S30d 12 - 8 = 4; X31a Joining; X31b Comparing; S31a 14; S31b 9; S31c 6; S31d 8; X32 3 (7 + 3 = 10 or 10 - 7 = 3);
X33a Take away; X33b Parts; X33c Comparing; X34 the arriving (Inez) group; Q34a to Q34f true, true, true, false,
true, false; X35 10 + 6 = 16; N35a to N35f 12, 7, 7, 9, 6, 9; X36 start-unknown joining story, start 11; X37
3 + 3 = 6; X38 10 in every linked box; Oa the same 4 marks fill 8 + ? = 12 and are 12 - 8; Ob both sides show the
same amount; A39-O, A39-Q, A39-N, A39-S as the key says.

Records (Oa, Ob, A39-O, A39-Q, A39-N, A39-S) were solved from the lead's made-up child 7, labeled "Sample for
checking keys only. Not class data." On that sample the key gives: O met; Q with Q34e and Q34f still wrong after the
one revision (Q34d fixed); N all six right after the N35e revision; S all right after revisions (S25b, S30d, S31c).
The key scores each of those consistently with what the pages and the sample show.

Withheld pages: reveal lists none held back and none printing an answer as a choice. The teacher copy
story-explanation-notes.md was shown in the packet; it prints both conference questions and no answer, and says the
key is in the teacher-only assessment key. Not a fault.

## Faults

All small. None marks a right answer wrong or a wrong answer right as the key is written, none stops a child doing
the task, and none gives an answer away.

1. **s02-X27, small (wording; stage: page).** "Which triangles are left without a partner?" over 13 loose triangles
   and 1 square. Nothing printed or said makes the square the partner; a child could pair triangles with each other
   and leave 1. The day's goal and practice (match two groups) make the intended reading the likely one, so it is
   small. Suggested change to the stem on exit-27.md and in items.csv: "Which triangles have no square partner?"
2. **s02-X33c, small (key wording; stage: data).** Key answer: "Comparing. Mark the 1 unmatched pin." Neither the
   day 33 exit script nor the Exit box asks the child to mark anything (X31 does: "put the chosen label's mark by its
   clue"; X33a's key says marks are only accepted). A teacher reading the key literally could hold back credit from
   a bare "Comparing." Suggested change in items.csv: "Comparing. A mark on the 1 unmatched pin is welcome but not
   needed." (or add "Mark the clue" to the day 33 exit script and the home line, for all three X33 items).
3. **s02-A39-N with s02-Oa, small (record rules disagree; stage: section plan / data).** d039 says "Use Oa once for
   N and the explanation once for the comparison in S", but A39-N's steps list only s02-N35a to s02-N35f, and A39-O
   already scores Oa. So the day page and the key disagree on whether Oa counts in N, and if it does, one 30-second
   conference feeds three record lines (O, N, S). Not a wrong key mark, so small. Suggested change: either add
   s02-Oa to A39-N's retained items in items.csv with what it adds, or drop "Use Oa once for N" from d039 so N is
   scored from the strip alone.
4. **s02-X36, small (key wording; stage: data).** Key steps say "This supported encounter and its retry are
   unscored; describe the paper evidence and help", but the item is an exit check given to each child alone with
   pieces away (directions, day 36). Suggested change: say plainly in items.csv whether X36 is scored; if it is an
   unscored try, mark it so in its check column.
5. **s02-Q34b, s02-Q34d, s02-Q34f, small (wording; stage: page).** The stem asks "Do these sides show the same
   amount?" (a yes/no question) but the row's only choices are True and False. Clear enough with the pictures, so
   small. Suggested change: "Is this equation true?" on every row, or print Yes / No under those three rows.
6. **Unit rule 4, small (object reuse inside the unit; stage: section plan).** Ledger filters for brushes, flags and
   stars before math-grade-1 show only different kindergarten cases (paint pots and brushes 6/9, pencil/peg/flag
   pairs, star cases with other numbers) and unit 1's stars/moons/suns, which unit 2 already replaced. Inside the
   unit the same objects come back with new numbers: brushes (X28 11 and 2, S30 12 and 8), flags (X20 18 to 12,
   S31a to S31d), stars (X19 11 to 19, X33a/X33b 20 and 7), paper birds (X18, X35). No case, picture or number set is
   reused. Logged only; no change needed unless the lead wants different objects for X28 or X20.

## My own errors, unsolved items and what I did not check

- My errors: none against the keys. My X27 answer named the triangle-triangle reading as a risk; that is fault 1.
- Unsolved: none.
- Not checked: the day pages other than d027 (student side), d033 and d039, so step 6's "no day page prints a held
  case before its check" is checked only for days 27, 33 and 39 (none of those prints a check answer before its
  check; d039's numerical check reads the number answers only after final revisions, then collects the folders).
  The key pages (key-exits.md, key-assessment.md) and wrongs.csv beyond what reveal.md shows were not opened.
- Sources: every item is invented arithmetic with no outside fact; I opened no source rows and judged no outside
  fact. Nothing needs a browser check.
- Ledger: only three term filters (brushes, flags, stars); kites, lanterns, fish, pins and tags were not searched.

## Rules I broke

- The brief says to look at every picture. I opened 6 of the PNGs and read the rest from the SVG source printed
  beside each one in packet.md (counting shapes by their coordinates). I did not convert or render anything else.
  Every count I took from SVG matches its key, but a rendering fault in an unopened PNG (overlap, clipping) would
  not have been seen.
