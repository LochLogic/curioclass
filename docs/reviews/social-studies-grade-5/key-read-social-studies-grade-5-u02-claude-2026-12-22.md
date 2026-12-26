# Blind key read: social-studies-grade-5 unit 2, changed items only

- Run: social-studies-grade-5-u02-20261222-1 (`pack --changed`), Claude, 2026-12-22
- Items: 9 (s02-R26a to s02-R26i, the day 26 fresh retries). Solved cold: 9. Exposed: 0. Unsolved: 0.
- Blocking faults: none.

## Exposure

None. The reader wrote no part of this unit. Opened before reveal: the job file, docs/pipeline/briefs/key-read.md, the
packet, answers.csv, and through `view` the student pages of days 16 to 26 except day 15, plus law-slips-16.md.
No directions file was given and none was needed: each retry carries its own case.

## Compare

| Item | Match | Line that taught it |
|---|---|---|
| s02-R26a | yes | Day 16, 1662 and 1667 law summaries; "Hereditary means passing from parent to child." |
| s02-R26b | yes | Day 17, "Actual voyages varied." |
| s02-R26c | yes | Day 18, presence versus how common; day 25, M2 gives a percentage of households |
| s02-R26d | yes | Day 19, Smith's family separated by sale; day 20, the paper symbol for a written request |
| s02-R26e | yes | Day 21, Smith paid from earnings while enslaved |
| s02-R26f | yes | Day 22, request versus deed; day 23, freedom delayed by law |
| s02-R26g | yes | Day 23, the 1780 act; the Vassall family and continuing discrimination |
| s02-R26h | yes | Day 24, one claim with two sources |
| s02-R26i | yes | No student line seen that teaches crediting unnamed makers; answerable by reasoning |

Every listed wrong answer is truly wrong and none matches a right method. No key asks a child to excuse harm. Slavery is
described as something enslavers did to people, and resistance includes unarmed action.

## Small faults (none blocks)

1. **s02-R26a (data).** The steps score "relevant clause and distinction", but the stem asks only which clause addresses
   status passing to children. The good sample passes without the distinction, so no right answer is marked wrong.
   Change the steps to "Relevant clause and why it fits". Also change "one clause follows maternal status" to "one clause
   makes a child's status follow the mother's".
2. **s02-R26d (data).** The slip never says the relatives are enslaved, so "resistance" rests on the unit around it.
   Change to "Made-up enslaved relatives request permission to remain together."
3. **s02-R26h (data).** The key says the letter "challenges exclusion"; the slip says only that it asks for equal work
   access. A child who writes "asks for fair access" is right. Add that wording to the answer.
4. **repair-cues-26.md, row B/J (page).** "Identify an undocumented later destination" sits close to the answer to
   s02-R26b, and children working alone may use the written cue just before it. The stem already says the later route is
   unknown, so little is given away. Change to "Read one completed teaching route; name what the source shows."

## Not checked

Source pages behind the history, printed layout, unchanged items and other units. Day 15's student page was not opened.

## Rules

One `git status` was run before the brief was read. It listed only world-geography file names and showed no answer.
Several `view` commands were run in one shell call, and shell commands were used to open files where the brief asks for
the Read tool. No course file was changed.
