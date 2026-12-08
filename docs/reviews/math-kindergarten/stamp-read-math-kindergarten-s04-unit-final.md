STATUS: PASS
Line: unit math-kindergarten 04 (trusted final read)

Read docs/courses/math-kindergarten/s04.md in full, cold, against the frame (unit 4 row, course-level checks, models, safety), the scope and sequence (unit 4 section, the major-work table and course-level checks), the days.csv rows for days 64 to 86, and the progression rows mk-add-sub-meaning, mk-story-problems and mk-add-sub-expressions. Day span, sections, kinds, codes, assessed days, the day 83 same-day response, the day 79 to 82 paper and conference timing (3 x 45-second-pair turns, 10 children in 30 of 35 minutes) and every worked number, key and error example are right and within ten. As found, the read failed on two FIRMs: the Focus line's reserved minutes (80, giving 1,060 and 1,040) contradicted the scope's unit 4 allocation (125 reserved, 1,015 instructional, 995 major), and errors F and G cited a 2019 Progressions edition that the plan's own sources line and the ledger (sources.csv s04-progression) say was not the source used. Both are fixed; the unit plan now passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/s04.md:29 | FIRM | contradicts layer above | Focus subtracts 80 embedded assessment minutes (1,060 instructional, 1,040 major, 98.1 percent); scope's unit 4 row reserves day 79's 20 paper minutes plus 3 x 35 conference minutes = 125, giving 1,015 and 995. | Replaced with "subtract 125 embedded assessment minutes (day 79's 20-minute paper record and the 35-minute conference blocks of days 80 to 82): 1,015 instructional minutes. Twenty serve unit 3 response; 995 are major work, 98.0 percent." (995 / 1,015 = 98.03) |
| docs/courses/math-kindergarten/s04.md:95-96 | FIRM | source claim not supported | F and G cite "Progressions 2019 edition, OA K to 5, PDF page 25"; field 10 says "The 2011 draft is the Progression used", and the ledger row s04-progression records the 2011 draft page 10 as the support for adding zero and one. | Both cells now cite "Counting and Operations Progression, PDF page 10", matching D and field 10. |
| docs/courses/math-kindergarten/s04.md:95 | SOFT | wording | F's right answer said "four remain" for four plus zero. | Changed to "still four" (same line as the FIRM fix). |
| docs/courses/math-kindergarten/s04.md:70 | SOFT | safety wording | Goal map says "a new pile of beans"; days.csv safety says no real beans and items.csv uses paper bean pictures. | Say "a new pile of large paper beans". |
| docs/courses/math-kindergarten/s04.md:76, 80, 81 | SOFT | exit form | Day 74, 78 and 79 exits are recognize items that a child can pass by pointing; day 74's goal also asks the child to explain the match. | Add a short spoken "how do you know" to the day masters. |
| docs/courses/math-kindergarten/s04.md:49 | SOFT | item design | The F1 distractor 3 - 5 is an expression with no kindergarten meaning (a negative result). | Use 5 - 3 as the subtraction-for-joining distractor. |
| docs/courses/math-kindergarten/s04.md:56 | SOFT | wording | "day 78 (U6 row)" is an unclear internal label. | Drop "(U6 row)". |

Counts: 2 FIRM, 5 SOFT.

For the layer above: none
For the layers below: u04-2 / items.csv: s04-X68's spoken ask says "beans"; keep the paper-bean picture line everywhere the day is printed. Day 64 supplies list handwritten 7/8 numeral cards while s04-X64's key is six: the day 64 section should confirm which numeral cards the exit uses.

Checked:
- Day span 64 to 83, sections 4.1 to 4.5, kinds 11/3/5/1 and their shares (57.9, 15.8, 26.3) against days.csv.
- Codes, assessed days (79 to 83 observe), the day 83 response and day 86 course-only response against the frame and scope.
- Minute sums of every U6 row (all 60), the day 83 budget, the 30-minute single-child path and the conference arithmetic.
- Every key: F1 (3 + 5 = 8, 9 - 4 = 5 and both total-left forms), F2 (4 + 6 = 10, 8 - 5 = 3), all 19 exits, error register examples and day 83 transfers. All within ten, with no unknown-position equations or Compare problems.
- Retrieval tasks on day 64, the order of the progression row (meaning before symbols), ten-frame use (model_in), and safety (large paper pieces, objects never children removed).
- Sources against sources.csv; `unitplan.py check`.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s04.md line 29: Focus reserved minutes set to 125, giving 1,015 instructional and 995 major (98.0 percent), matching scope.
2. s04.md lines 95 and 96: F and G sources set to the 2011 Counting and Operations Progression, PDF page 10, matching field 10 and the ledger.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:math-kindergarten:4": {"docs/courses/math-kindergarten/s04.md": "c3770e7281fc3bc4"}} -->
