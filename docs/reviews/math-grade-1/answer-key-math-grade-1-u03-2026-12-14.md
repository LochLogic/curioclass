# Key read: math-grade-1 unit 3 (days 40 to 68), 2026-12-14

Reader: Claude (new cold reader; did not write, read, review or fix any part of this unit before this run).

- Run: math-grade-1-u03-20261214-1
- Items: 73, all read (`--ids all`), with the directions file _scratch/keyread/directions-math-grade-1-u03.md
- Solved cold: 73 of 73. Unsolved: none.
- Round: first round, blocking bar applied (key-read.md step 5).

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: CLAUDE.md (loaded into my context on its own when the session began), the job
file /tmp/m1/key2-u3.md, docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv, and three pages
through `keyread.py view`: courses/math-grade-1/u03-6/unknown-equation-sheet.md (--for s03-N65a to s03-N65f),
courses/math-grade-1/u03-3/m1-paper-panels.md (--for s03-M1a to s03-M1f) and courses/math-grade-1/u03-6/m3-paper-panels.md
(--for s03-M3a to s03-M3f). I wrote one helper, _scratch/l87/tmp/math-grade-1-read-u3/save.py, which filled answers.csv.

After reveal I opened reveal.md, AGENTS.md and courses/math-grade-1/u03-6/d067.md (to settle P67, S67-story and X67),
and ran `ledger.py show math --before math-grade-1` for the terms kite, shell and cups.

## Results

My answers agreed with the key's value for all 73 items. The differences are in what the key asks for full credit
on three open or drawn items, below.

## Blocking faults

1. **s03-P67** (Ring two groups that make ten). Blocking: the key can mark a right answer wrong. The stem asks only for
   the two groups that make ten to be ringed. The key's answer is "The two fives: (5 + 5) + 6 = 16, nothing lost", and
   its error D is "Rings the two fives, says ten and stops, the six dropped". A child who rings the two fives and says
   "ten" has done all that was asked, but error D could be given. The total was already asked and scored in S67, so it
   would also be scored twice. Suggested change: make the key "The two fives ringed" and drop error D from P67. If the
   total is meant to be scored, add "Then say how many in all." to the stem and page. (The d067 At home line expects
   "the two fives, then six more", so the plan wants the total, but the child is never asked for it.) Stage: section
   plan (key), then data.
2. **s03-S67-story** (Tell a new story with five, six and five things and a question). Blocking: the key's answer
   needs "joined by one actor", but neither the stem nor the look-fors the key itself gives (all three quantities, the
   unknown total, a matching question) ask for one. A story like "Five apples, six pears and five plums are in a bowl.
   How many fruits?" meets the stem but has no actor, so the key could mark it short. Suggested change: drop "joined by
   one actor" from the answer, so it reads "Three groups of 5, 6 and 5 things put together, and a how-many question."
   Stage: section plan (key), then data.
3. **s03-X67** (Draw a story for three plus six plus seven). Blocking, for the same reason: the key's full credit is
   "Three groups of 3, 6 and 7 things and one actor". The stem asks only for a drawn story. A drawing of 3 cats, 6 dogs
   and 7 birds in one scene meets the stem but has no actor. Suggested change: "Three groups of 3, 6 and 7 things in
   one scene; a word label if the child can. The total, 16, is not required." Stage: section plan (key), then data.

## Small faults

1. **s03-S63**: the S63 strip prints five empty boxes after 12 for a three-step count on. "Write each number you say in
   a box" with five boxes invites 13 to 17. The key covers only 12 to 14 (error A), not a strip that is overfilled.
   It is small because the stem says "twelve plus three" and a child can stop at 15. Suggested change: print three
   boxes, or add to the key "13, 14, 15 then more numbers: note it as not yet seen, no letter". Stage: page.
   (X63b and S64c also print five boxes, but their stems name where to stop, so they are fine.)
2. **s03-N65a to s03-N65f**: each key's steps say "printed one at a time", but the Unknown-equation sheet prints all
   six equations at once. Only the teacher reads them one at a time. Suggested change: "read one at a time". Stage: data.
3. **Packet "printed on" lists** (tool or data, not a page fault): s03-X61b is listed as printing on exit-63.md and
   reach-ten-closing-slip.md as well as exit-61.md, and s03-X54b on p55-slip.md as well as exit-54.md. This is
   because the stem wording also appears on those pages. A later change to those pages could send these items back
   for no reason. Suggested change: tie each item to its own page in the item records.
4. **Ledger row for E45 is out of date**: math-grade-1 u03-2 (planned) "E45 Ada's cups on a shelf" says "Ada adds 3, 8
   now; start 5. Adding to 11 is K". The printed item and key say 8 more, 10 now, start 2, K = 18. Suggested change:
   update the ledger row to match. Stage: data (ledger).
5. **Reuse check (UNIT-PLAN.md rule 4)**: E65b uses seventeen kites. math-grade-1 u02-3 day 29 practice used "17 kites
   and 5 strings". The object and number are the same, but the story is different (that one compared or joined;
   this one has kites blowing away). Small: no whole case or picture is reused. X52's "shells roll away" is a
   familiar frame (u02-4 day 34 practice "Tom's shells ... 19 and 5 roll away"), but the numbers are different
   (17, 4 and 13 here). Stage: unit plan.

## Other notes (not faults)

- X40a to X40d and X46b have no wrong answer, and the key says so. X45 and X65a are marked "supported and unscored".
- X42 uses error letter J for two different wrong cards. That is allowed, since both are the same error.
- The d067 teacher page's "Before class" names day 66's error answers. That is a teacher page, so it is fine.

## Your own errors, unsolved items, what was not checked, rules

- Own errors: none found. Unsolved: none.
- Sources: every fact these items rest on is arithmetic within 20, which I checked by solving. I opened no source
  rows, and there are no browser checks.
- Not checked: I did not open day pages other than d067, so I did not check that no day page prints or reads a held
  case before its check, except for d067 and the reveal's empty held-pages list. My ledger search covered three
  terms (kite, shell, cups), not every object or number in the unit. I did not check the key pages (key-exits.md,
  key-assessments.md) beyond what reveal.md shows.
- Rules: The job file said to open files with the Read tool, but I opened the job file itself with cat in Bash. No
  other rule was broken. I edited nothing in courses/, data/ or scripts/, and ran no git and no gate.
