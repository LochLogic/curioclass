STATUS: FAIL
Line: unit computer-science-grade-3 03

I read docs/courses/computer-science-grade-3/s03.md (Unit 3, Programs that choose, days 13 to 21) in full and with its facts from data. I judged it against the frame's unit 3 row, the mid-year and year-end check rows, the cross-subject leans and the seams, the scope and sequence's unit 3 section and course-level checks, the days.csv rows for days 12 to 27, and the progression rows g3-make-improve, g3-read-code, g3-variable-trace and g3-debug-combo, with one hop to the grade 2 rows they assume and the grade 4 rows they hand on to. I also read the CS standard, the lens, APPROACH.md and UNIT-PLAN.md as context. The plan agrees with the layers above: the day span, the kinds (5 understanding, 1 fluency, 1 application, 1 check, 1 respond), the codes per day, the retrieval rows and prompts, the solo build sources and rubric, the paper path, the "part met without a device" mark, the safety lines and all seven practices with their days. I traced every program shown. The Cone Game bumps twice, item 4 gives 2, 5, 9, 9, the ferry first docks wrongly, the bell rings a fourth time, the day 18 exit gives 6, 8, 8 and the day 19 exit packs boots for sun. Every key is right. One FIRM was found: the 30-minute assessment put 25 minutes of paper items into a 20-minute paper slot and did not say what to cut. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:59 | FIRM | time | The 30-minute assessment gives 20 minutes on paper, but the items are timed at 2 + 5 + 7 + 11 = 25 minutes, with no cut named. | Added: "On paper, drop item 5's bell display so each code keeps one prompt: 2 feedback, 5 purpose, 7 score and 6 for the ferry." (2 + 5 + 7 + 6 = 20; the scope says one prompt per id at about 20 minutes.) Done. |
| s03.md:65 | SOFT | item | Item 3's stem says the game "lets the player see the points earned", which nearly gives away the purpose of row 4 ("Show score"). | Cut the stem to "Lantern Score counts lantern points for the player." |
| s03.md:67 | SOFT | item | Item 5 (and the day 19 exit) says "repair the question", which tells the child which block holds the bug. Swapping the two paths is also a valid fix, yet error C reads it as a miss. | Ask "repair the first wrong block", and accept either a changed question or swapped paths in the key. |
| s03.md:66 | SOFT | item | Item 4 holds several asks (name, holds, which rows, four values, and the extra `scores` question). | Move the `scores` question to the day 18 exit or the respond day. |
| s03.md:63 | SOFT | item | Item 1 gives the meeting sample only as student cards, with no built program, and the miss is described in one line. | Add the built blocks for the kite cards as the meeting sample. |
| s03.md:25 | SOFT | approach | The frame says dispositions are named in the unit plans. s03 names none, while s02 and s04 do. | Add "Disposition: persistence when a run goes wrong (19)." |
| s03.md:129 | SOFT | tool | The link to TOOL-ASKS.md points to a file that does not exist yet. | Keep "when available" until the file is written, or drop the link. |
| s03.md:55 | SOFT | time | "Lay out the four cards before each turn" does not say who does it on 15 pair devices. | Say that the partner lays out the envelope of cards the teacher prepared. |

Counts: 1 FIRM, 7 SOFT.

For the layer above: STANDARD.md "Devices and rooms" says every unit has at least one unplugged day, but the frame and days.csv make all seven unit 3 teaching days device days. s03 honestly states "Zero whole unplugged days" and has an unplugged opening on day 13 and printouts on 17 and 18. Suggested owner call: either the frame's unit 3 row and days.csv day 17 or 18 note say "unplugged first, then device" (the progression note for g3-read-code already says "Device and unplugged day"), or STANDARD.md says a programming unit meets the rule through its paper path and its unit 2 step-card day. This is advisory only; s03 does not fail on it.
For the layers below: none (there are no section plans for unit 3).

Checked:
- The day list matches days.csv word for word (unitplan.py) and agrees with the header's kinds and days.
- Codes and items per day agree with the frame and the scope. The solo build sources are the day 11 or day 9 student cards, never supplied ones. The rubric is the frame's four look-fors.
- Retrieval rows for days 13 to 19 agree with the days.csv `retrieves` column, each prompt has a key and a miss action, and there is no readiness check.
- Every program and trace in the items, exits, retrievals and respond forms was traced; all keys are right and rule 4 holds (no reused story).
- Minutes: day 20 is 4 + 30 + 2 + 4 = 40. Paper is 25 and the build is 5. The station waves (5 x 5, then 4 x 6 + 2) and the one-screen turns (6 + 6 + 5 + 3 + 5 + 5 = 30) fit. Day 21 is 3 + 4 + 21 + 8 + 4 = 40. The 30-minute paper sitting now sums to 20.
- APPROACH fields: the anchor's name and days, practices with days, lettered errors including notional-machine ones, tool with mark, job and verdict, devices per pair, supplies, the technical staff line, the paper path, and the family note.
- Safety: devices carried with two hands, cords behind the table, no accounts or live generated text, kind wording on feedback forms, near-same variable names treated as a bug.
- Links carry no tracking parameters. No em dashes, US spelling.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s03.md field 5, the 30-minute assessment paragraph: named the cut (drop item 5's bell display) and the paper minutes 2 + 5 + 7 + 6 = 20.

unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-3:3": {"docs/courses/computer-science-grade-3/s03.md": "b27eb06a09115121"}} -->
