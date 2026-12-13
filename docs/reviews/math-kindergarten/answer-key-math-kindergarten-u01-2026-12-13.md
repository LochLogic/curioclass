# Key read: math-kindergarten unit 1 (2026-12-13)

Cold key reader: Claude (a subagent with no earlier part in this unit). I did not write, read, review or fix any part
of this unit before this run.

- Run: math-kindergarten-u01-20261213-1
- Items: 20 (s01-X1 to s01-X17, s01-A1a, s01-A1b, s01-A1c), a full read (`all`), no directions file, no open points.
- Solved cold: 20 of 20. A1c (spoken) was solved from a made-up sample labeled "Sample for checking keys only. Not
  class data."
- Result: every answer matched its key. No blocking fault found.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: docs/pipeline/briefs/key-read.md, the job file (/tmp/mk/key-u1.md), packet.md and
every picture it named, answers.csv, and these pages through `keyread.py view`:
- courses/math-kindergarten/u01-4/crayon-pieces.md (--for s01-X13)
- courses/math-kindergarten/u01-4/kite-pieces.md (--for s01-A1a)
- courses/math-kindergarten/u01-4/boat-pieces.md (--for s01-A1b,s01-A1c)
- courses/math-kindergarten/u01-5/block-pieces.md (--for s01-X17)
- courses/math-kindergarten/u01-3/napkin-pieces.md (--for s01-X11)
- courses/math-kindergarten/u01-5/d017.md (--for s01-X17; the view showed only its student page)
- courses/math-kindergarten/u01-1/counter-pieces.md (--for s01-X3)
- courses/math-kindergarten/u01-1/paper-tools.md (--for none)
- courses/math-kindergarten/u01-3/cup-pieces.md (first --for none, then again --for s01-X10)

The repository's CLAUDE.md was shown to me by the session itself (it only points to AGENTS.md and HANDOFF.md). I
read AGENTS.md after reveal. My helper script is in _scratch/l87/tmp/math-kindergarten-read-u1/.

## Item by item

| Item | My answer | Key | Match |
|---|---|---|---|
| X1 | 4 buttons moved, one word per move | four moves, one through four | yes |
| X2 | 4 crayons on either slip | one through four on either form | yes |
| X3 | 4 counters in 4 boxes | four counters, one per box | yes |
| X4 | 4 cars | one through four | yes |
| X5 | middle tray (one leaf per section) | the tray with four separate visible leaves | yes |
| X6 | middle card (2 leaves) | the two-leaf card | yes |
| X7 | left tray (3 pots) | ring the three-pot tray, dot each pot | yes (see note) |
| X8 | join to the group of 4 buttons | middle group of four | yes |
| X9 | 3 marks on the back | three distinct marks | yes |
| X10 | not every hat: 4 hats, 3 cups, one hat waits | three pairs, mark the waiting hat | yes |
| X11 | 4 of the 8 napkins, one per plate | four of eight, four unused | yes |
| X12 | 7 spoons | one through seven | yes |
| X13 | 8 crayons moved to the done pile | one through eight | yes |
| X14 | 8 corks | one through eight, eight is how many | yes |
| X15 | 8 acorns, each marked once or one mark each in the box | marks or route separate counted from uncounted; no total needed | yes |
| A1a | 6 kites | one through six | yes |
| A1b | 9 boats with a tracking way | one through nine | yes |
| A1c | sample: "I put each boat in the box when I said its number" | explanation matches the observed action | yes |
| X16 | 6 marks | six distinct marks | yes |
| X17 | 8 blocks stacked, one word each | eight placements, one through eight | yes |

Each set was checked as one: A1a, A1b and A1c together (A1c says "Never charge a previous count error again", so an
A1b slip is not scored twice), and each exit with its steps, samples and wrong answers. Every listed wrong answer
earns no credit under its key, and the right methods I could think of (touching, moving, lining up, marking, directing
an adult) earn credit. Every key scores only what the stem or the read-aloud teacher direction asks.

Points I settled by opening the day page after reveal:
- X1: before reveal I noted that the buttons are printed on the slip and no button piece sheet exists. d001 settles
  it: the teacher cuts the buttons off exit-1.md and scatters them above the tray. Not a fault (my concern only).
- X7: the key asks for a ring and a dot per pot, which the stem does not say. d007 settles it: the teacher says "Our
  group mark is a ring around a tray with a dot on each thing inside" before reading the stem, and the ring and dots
  are recorded separately. Not a fault.
- X10: the key wants a mark on the waiting hat and no yes or no. d010 settles it: the teacher says "A mark shows a hat
  still waiting for a partner" before the stem, and the cups come cut from cup-pieces.md with the slip's supply strip
  trimmed off. Not a fault.

Withheld pages: reveal listed none, and none were held.

## Faults

No blocking faults.

Small faults and notes (none affects a score, gives an answer away or stops a child):

1. **s01-A1a, s01-A1b, s01-A1c: two printed forms.** The three asks print both in
   courses/math-kindergarten/u01-1/assessment.md and on the student page of courses/math-kindergarten/u01-5/d018.md.
   The two are the same words and pictures, so no child is affected, but the brief asks that only one printed form be
   used. Suggested change: keep one (assessment.md) and have d018 point to it instead of reprinting, or confirm in the
   day's print line which one is handed out. Stage: page.
2. **s01-A1a to A1c: the day field says 18, but the conference runs days 15 to 18.** The ledger says the check is
   first collected on day 15 (eight children a day on days 15 to 17, six on day 18), and the pieces live in u01-4. The
   key text is right either way. Suggested change: none to the items; note the collection days where the item's day
   is shown, if the format allows. Stage: data. (Observation only.)
3. **Same objects used twice inside the unit (rule 4 note).** Crayons (X2: 4, X13: 8), leaves (X5: 4, X6: 2) and
   buttons (X1: 4, X8: groups of 2, 4, 8) each appear in two exits. Numbers, layouts and pictures differ, and no whole
   case or story repeats, so I do not count it as reuse under rule 4. Listed so the lead can decide. Stage: section
   plan.

## Step 6 (full read) checks

- Rule 4 reuse: `ledger.py show math --before math-kindergarten --term "kite"` and `--term "boat"`. Kindergarten is
  the first math course, so nothing comes before it. The only hits outside unit 1 are later units (u04, u05) with
  different numbers and stories; those are their own units' concern. I did not search other terms.
- Sources: the items rest on no outside fact (they are counting tasks on invented pictures, each page says "Invented
  for practice."). The day pages I opened credit Illustrative Mathematics (CC BY 4.0). I opened no source page.
- Held cases before their check: the ledger says the kite and boat pieces are first used on day 15 as the check
  itself, kept private until each child's turn. I did not open d012 to d016 to confirm that no earlier day uses them.

## My own errors, unsolved items and what I did not check

- No unsolved items. No answer changed after reveal.
- My X1 note (no movable buttons) was wrong: d001 has the teacher cut them.
- I assumed the whole piece sheet is handed out for X13 (8 crayons), X17 (8 blocks), A1a (6 kites) and A1b (9
  boats); the keys agree.
- Not checked: days other than d001, d007, d010 (and d017's student page), teacher record sheets, key-s01.md, the
  print of practice pages, and ledger terms other than kite and boat.
- Rules broken: none that I know of.
