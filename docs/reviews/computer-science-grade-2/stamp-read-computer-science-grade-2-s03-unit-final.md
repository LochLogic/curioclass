STATUS: FAIL
Line: unit computer-science-grade-2 03

I read docs/courses/computer-science-grade-2/s03.md in full, with its facts from data (plan_facts.py). I judged it against the frame (unit 3 row, seams, models carried, checks, cross-subject, safety), the scope and sequence (unit 3 section and course-level checks), days.csv days 12 to 27, the four progression rows (g2-name-and-label, g2-code-loops, g2-debug-loops, g2-explain-build) and the CSTA statements for E2-PRO-VD-05, -PD-04, -TR-07 and -RD-06. The day list, kinds, codes, retrievals, assessed days, device and floor-grid safety and paper path all match the layers above. The build arc teaches honestly: trace, blanks, modify, debug, make, explain. Every exit, check item and recheck program traces to its key. I found two FIRMs, both in field 7 and both fixed. First, the day 17 minutes (3 + 7 + 16 + 4 = 30) left no time for the day's own salute exit (field 5). Second, the day 20 debug recheck asked for an event fix, not the repeat-count fault of item 3, but still claimed "the same look-fors". It also reused the day 16 exit's case (repeat 2 [open hand, close hand] with a wrong event).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-2/s03.md:102 | FIRM | time | Day 17 runs 3 + 7 + 16 + 4 = 30 minutes with no minute for the day 17 exit in field 5 ("Make and try the pictured salute", individual). | Re-timed: 3 retrieve, 5 build, 15 test and hear (30 x 20 s = 10 min, plus 5 to move between pairs), 3 for the salute exit, 4 to pack = 30. Done. |
| docs/courses/computer-science-grade-2/s03.md:112 | FIRM | check / contradiction | The day 20 E2-PRO-TR-07 recheck is an event bug (leaf to kite), so it does not give item 3 (a repeat-count fault, 2 to 4) "again in a new form" (days.csv day 20 goal). Its "meets the same look-fors" claim is false. It also repeats the day 16 exit's case. | Replaced with a count fault on a new case: kite tap, shrug, repeat 3 [touch nose, wiggle fingers], which should give four pairs. Meets: trace three full passes and the early stop, mark the repeat, change 3 to 4, retest for four full passes. Done. |
| docs/courses/computer-science-grade-2/s03.md:25 | SOFT | layers | IC5 is placed on days 14 to 18. The scope places it on days 14 to 17, and the day 18 days.csv note has no pair roles. | "IC5 pairs switch halfway on days 14 to 17." |
| docs/courses/computer-science-grade-2/s03.md:25 | SOFT | APPROACH field 2 | Practices are named by code only, without the STANDARD.md section 3 label (for example CT7 "abstract: find patterns, make reusable parts"). | Add each code's label once. |
| docs/courses/computer-science-grade-2/s03.md:117 | SOFT | APPROACH field 8 | There is no link to the course TOOL-ASKS.md (the course has none yet). The day 18 use "show the pair's program for recounting" is not one of rule 8's three jobs. | Link TOOL-ASKS.md once it exists. Name the day 18 job "show why". |
| docs/courses/computer-science-grade-2/s03.md:119 | SOFT | APPROACH field 8 | Devices needed per pair are only implied ("10 to 20 minutes per pair with devices"). | Add "one device per pair (15 for 30) when the editor exists". |
| docs/courses/computer-science-grade-2/s03.md:74 | SOFT | exit | The day 13 exit asks only for a label, but the key also needs "changes". | Ask: "Label a box for what these pictures tell us, and say if its value stays or changes." |
| docs/courses/computer-science-grade-2/s03.md:40 | SOFT | rule 4 | The day 14 retrieval "tap star, nod" uses the same star event as end-of-unit item 2 (when star tapped, bow, ...). | Use another shape in the retrieval (for example tap square, nod). |
| docs/courses/computer-science-grade-2/s03.md:104 | SOFT | time | The day 19 paper part is tight: 3 minutes for the debug item, with two trace strips read aloud to grade 2 children. Tallies are allowed, so it fits, just. | Note that tallies, not drawings, are the default on the trace strips. |
| docs/courses/computer-science-grade-2/s03.md:102 | SOFT | wording | "Score the recorded explanations on day 18" could be read as audio recording, which field 8 rules out. | "Score the checklist notes on day 18." |

Counts: 2 FIRM, 8 SOFT.

For the layer above: none.
For the layers below: no section plan u03-*.md exists yet. The course has no docs/courses/computer-science-grade-2/TOOL-ASKS.md for the picture-block editor ask that the frame names (lead).

Checked:
- Header days, sections and kinds against days.csv (understanding 4, fluency 1, application 1, check 1, respond 1); the day list matches days.csv (unitplan.py).
- Retrieval rows and prompts on days 13 to 18 and 20 against days.csv `retrieves` and the frame's Seams table. There is no readiness check, which is right.
- Each standard's parts in our own words, limits from the row notes, the math and ELA bridges, the anchor and its withdraw and first-alone days, and the one unplugged day counted.
- Every end-of-unit item, day exit and day 20 recheck traced by hand against its key and error letters. I checked that each item is taught before it is assessed and that numbers are not reused.
- Day 17, 19 and 20 minutes re-added: 17 = 3+5+15+3+4 = 30 (hearing 10 + moving 5 = 15); 19 = 3+10+15+2 = 30, paper 3+3+3+1 = 10, spoken 5 groups x (6 x 20 s + 1 min) = 15; 20 = 3+9+14+4 = 30.
- Safety: the floor grid is the teacher's only, walk with eyes open, devices carried in two hands with cords behind, no microphone, camera, account or generated text, the pretend post on paper.
- Sources: CSTA and archived base links carry no tracking parameters; the base's third-party check is listed as open.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s03.md:102, day 17 re-timed to 3 + 5 + 15 + 3 + 4 = 30 minutes, with the salute exit given 3 minutes.
2. s03.md:112, the day 20 E2-PRO-TR-07 recheck is now a new repeat-count fault (repeat 3 to 4) with matching look-fors.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:computer-science-grade-2:3": {"docs/courses/computer-science-grade-2/s03.md": "669e04fe7e3b2247"}} -->
