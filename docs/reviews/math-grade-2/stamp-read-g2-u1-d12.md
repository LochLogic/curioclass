STATUS: FAIL

## FIRM
1. Exit handling contradicts itself on the printed teacher page. courses/math-grade-2/u01-3/d012.md, "5 min. Exit ticket": "They turn the slip over so that answer is hidden." The sheet's own note, courses/math-grade-2/u01-3/exit-12.md line 7, prints on the same page under Piece notes: "Keep the first mark visible while children write the matching equation." The materials.csv row "exit ticket day 12" says the same. The second question is "What number sentence fits your picture?", so the picture must be in view, and section plan field 3 says to save the drawing, not hide it. Day 11 already uses the working form ("with the graph still in view").
   - Old: "They turn the slip over so that answer is hidden. Read [[s01-X12b]]; they write it (1 minute)."
   - New: "They unfold the second question, with the bars and their first mark still in view. Read [[s01-X12b]]; they write it (1 minute)."
2. The student page lacks the first question the section plan asks for. docs/courses/math-grade-2/u01-3.md, Day 12, On your own: "easiest first: one bar's length, then differences and two number sentences." d012.md questions 1 to 8 are six differences and two number sentences; none asks one bar's length.
   - Fix on the day: replace question 2 (s01-P12-6, "How many more birds than bugs?", 1) with a bar-length question placed first, for example "How many cells long is the bugs bar?" Key 3; error D gives 2 (starts at tick 1). In the Check line, old "1 is 2, 2 is 1, 3 is 5" becomes new "1 is 3, 2 is 2, 3 is 5". The item and wrongs rows change with it.

## SOFT
- data/plans/math-grade-2/wrongs.csv, s01-P12-7, 6, error D: "Reads the hearts bar from tick 1 as 3 cells." There is no hearts bar; it prints on the day key. New: "Reads the birds bar from tick 1 as 3 cells." The number and letter are right. Worth fixing with the FIRM edits.
- Materials: "Per small group: 16 large paper squares", but in the parts group children each "lay out their own parts" and a wrong split can pass 16. New: "Per child in the parts group: 20 large paper squares."
- The student page ends with "These cells match. These cells are extra." with no line saying it is a talk frame.
- At home adds to 35 minutes; DEFAULTS.md says 15 to 30 (same on days 13 to 16).
- SOFT, whole unit, for the lead: `exit: half` also builds a plain slip page (dNNN-exit.html) beside the real sheet, "Exit ticket day NN". On days 12 and 14 that plain slip has no bars or tapes, so it cannot be answered; days 13, 15 and 16 lose labels or name boxes. The teacher page names the right sheet by title. Consider not building the plain slip where an exit sheet exists.

## Checked
Common to all five days: worked every warm-up, key line, together, page, partner, small-group and exit number cold before the key; checked items.csv, wrongs.csv, handbacks.csv, materials.csv and days.csv rows, letters against the unit register (A to K), and the built student, large print, exit, display, key and teacher pages. Class minutes 9 + 5 + 14 + 20 + 7 + 5 = 60. Six heard x 45 seconds = 4 1/2 minutes, roster places match the record. No em dashes; source teacher page under 1,200 words (cap 1,440). No private person, no classroom claim.
Preparation 4 + 1 + 3 + 3 = 11, four sheets named. Marking 30 x 15 seconds = 7 1/2 minutes. Answers 11, 3, 2, 3, 5, 8 - 3 = 5, 9; page 2, 1, 5, 9 - 4 = 5, 4, 3, 6, 9 - 3 = 6; exit 0 and 10 - 10 = 0. Exit errors: 20 is E, 1 is D. Taught by Teach steps 2 to 4 and bars C and D. The answer 0 is not said or printed before the exit. Day 11's E, D and G hand-backs all land; Tomorrow matches day 13.


<!-- read-hashes {"day:math-grade-2:12": {"courses/math-grade-2/u01-3/d012.md": "c9609e6e3b00605a"}} -->
