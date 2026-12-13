STATUS: PASS
Line: days math-kindergarten 37-40

Read cold: d037.md to d040.md in full and in order, each against its u02-6 plan block, its days.csv row and its items.csv rows, plus the pieces each day uses. I worked through every part's arithmetic for one adult and 30 children in 60 minutes. Days 38 and 39 run as written. Days 37 and 40 had four hard faults: a part booked past its minutes, two rosters that contradicted each other, teacher work added to a conference block that was already full, and an unfunded teaching step after the 33-minute final block. All four were fixed in place. No item's stem, picture or key changed. daycheck.py is clean.

Checked minutes: d037 5+8+7+10+20+2+8; d038 5+8+7+10+20+2+8; d039 5+10+3+12+20+2+8; d040 5+10+2+33+2+8. Each day totals 60.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/math-kindergarten/u02-6/d037.md:32-37 | FIRM | timing | Connected work is 7 min. As found, it booked "two rounds, four 45-second turns, three minutes" plus "four minutes handle pieces" (7 min) and then "last five minutes" for O37 (0.5 + 6 x 0.75 = 5): 12 min in a 7-min part. It also contradicted its own "Use the first 2 minutes" and the plan ("In two minutes partners predict and verify one change apiece, 90 seconds plus handling"). | Fixed: the first two minutes are one round, one 45-s turn each, run in all 15 pairs at once (90 s), on the four-to-five case with P37-1; the puppet F37 is asked to the whole class in the last 30 s (90 + 30 = 120 s). Pieces are set out before class. O37 keeps its 5 min. |
| courses/math-kindergarten/u02-6/d037.md:18 | FIRM | other | Before class said "exit roster 19 to 24", but the Exit ticket observes "roster 13 to 18", which is also the O37 heard roster and matches days 38 to 40, where the exit roster is the heard roster. The page contradicted itself. | Fixed: "heard and exit roster 13 to 18". |
| courses/math-kindergarten/u02-6/d037.md:47 | FIRM | one-adult | Conferences take 5 children x (5 x 45 s + 15 s) = 20 min, the whole part. As found, the same part also had the teacher return three day 36 papers and "use one priority repair", which contradicted "No concurrent teacher-led repair". There was no teacher minute for it. | Fixed: the papers are placed at seats before class, and children not in conference revise them alone. |
| courses/math-kindergarten/u02-6/d040.md:61 | FIRM | timing | Final evidence is 9 (F2) + 4 (F3) + 10 x (45 + 45 + 30 s) = 33 min, the whole part. As found, it then added a whole-class print-size lesson (equal-print 3 and 5, enlarge the 3) "after all papers and reasons" with no minutes left. | Fixed: the sentence is deleted. The J repair stays in Tomorrow, which agrees with d041's s02-F41-J. Listed for the layer above in the section report. |
| courses/math-kindergarten/u02-6/d037.md:30 | SOFT | timing | After P37's 3 min, Model has 5 min for review, K37-1, K37-2 and K37-size. The plan gives 2 for review and 3 for modeling and does not name K37-size. It is tight. | Optional: cut the K37-size demonstration to one sentence. |
| courses/math-kindergarten/u02-6/d037.md:28 | SOFT | other | The P37 page is "collected" at minute 3, but the same page holds P37-1, which children use in Connected work. | Optional: fold the Exit box under, then collect the page at Tidy. |
| courses/math-kindergarten/u02-6/d037.md:53,57 | SOFT | other | After-class marking is booked twice: 15 min for practice at Tidy and 15 for the exit. The plan gives 15 min for the practice and exit packets together. | Optional: name one 15-minute packet pass. |
| courses/math-kindergarten/u02-6/d038.md:30-32 | SOFT | timing | The 2-min block has 2 x 45 s pair turns (90 s), leaving 30 s for the teacher's 5/8 demonstration and K38-less. In the 3-min block, 30 children each count out 13 pieces and complete K38 on copies of a sketch that is not on the print list. | Optional: add the K38 sketch copies to the print line. |
| courses/math-kindergarten/u02-6/d039.md:47-49 | SOFT | timing | The 3-min Rehearsal hands out 30 pre-drawn "two marks started" sketches, then runs K39, traces both routes and reviews five. | Optional: put the sketches at seats before class. |
| courses/math-kindergarten/u02-6/d039.md:38 | SOFT | other | The pocket transfer needs 30 strips with nine marks (and ticks for tracking) drawn before class. That is about 15 min of preparation the page does not name. | Optional: name the preparation in Before class. |
| courses/math-kindergarten/u02-6/d040.md:65-67 | SOFT | timing | In 2 min of Tidy: filing papers by roster, a 30-s count, the hide-four R40 and clearing pieces. It is tight but matches the plan line. | None needed. |

Counts: 4 FIRM, 7 SOFT. Day 37: 3 FIRM, 3 SOFT. Day 38: 0 FIRM, 1 SOFT. Day 39: 0 FIRM, 2 SOFT. Day 40: 1 FIRM, 1 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: see the section report (unit error register J "Day 40" has no teaching minute on day 40).
Checked / not checked:
- Checked: every part's arithmetic for one adult; the conference cohorts (16-20, 21-25, 26-30) and heard and exit rosters (13-18, 19-24, 25-30, 1-6) against the plan; rule 4 for each exit (X37 five-tower against 4/7 hidden cases; X38 2/8 against 5/8, 5/5 and 3/7; X39 6/8 against 3/5 and 7/4; X40 10/2 strip against 5/8 groups and the 4/8, 9/6 and 3/3 rows); practice shapes against the plan's Shape lines; hand-offs (day 36 returns on 37, 37 to 38, 38 to 39, 39 to 40 and 40 to 41, checked against d041's return and F41-J); safety (adult-cut large paper pieces, no food, no clips, no disclosure); At home 30 min each day.
- Not checked: solving every check item (left to the blind key read); d041 beyond its hand-off lines.
The read found 4 FIRM. Fixed and re-checked:
1. d037 Connected work: rewritten as one 90-s round plus a 30-s whole-class F37 in the first 2 min; pieces set out before class (Before class line).
2. d037 Before class: exit roster changed to "heard and exit roster 13 to 18".
3. d037 Counting conferences: day 36 papers placed at seats before class and revised alone; the teacher-led repair removed.
4. d040 Final evidence: the unfunded print-size lesson after the reasons deleted; Tomorrow keeps the J repair line.
daycheck.py after fixes: clean (one NOTE on d037: the student page prints P37-1 before P37)

<!-- read-hashes {"day:math-kindergarten:37": {"courses/math-kindergarten/u02-6/d037.md": "2ea6975f5e34a5ad"}, "day:math-kindergarten:38": {"courses/math-kindergarten/u02-6/d038.md": "921164ff3964034b"}, "day:math-kindergarten:39": {"courses/math-kindergarten/u02-6/d039.md": "039464dca1c057f0"}, "day:math-kindergarten:40": {"courses/math-kindergarten/u02-6/d040.md": "055de3510865f425"}} -->
