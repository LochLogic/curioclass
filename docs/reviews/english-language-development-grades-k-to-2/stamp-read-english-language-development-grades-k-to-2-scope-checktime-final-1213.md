STATUS: PASS
RIPPLE: yes (every unit plan sNN.md: the end-of-unit check days and the day before them now carry about ten talk tasks each of up to two minutes; the fold-in Fluency list moved K day 109 to 105 and grade 2 day 129 to 114, so plans and days that name a fold-in day need a look)

Line read: delta ss:english-language-development-grades-k-to-2

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| days.csv, 60 changed rows (the last day before and both end-of-unit Check days of units 1 to 20) | none FIRM | A script check found that all 60 changes follow one pattern and match frame.md "How a check runs in 30 minutes". (1) The day before each end-of-unit check (days 27, 58, 82, 110, 132, 157, 181, 203, 223, 242, 269, 292, 317, 336, 355, 375, 397, 422, 449, 477) keeps its goal, codes and old note word for word and adds the same "talk tasks begin" note. (2) On check day 1 the only changes are "about 15 ... about a minute each" -> "about ten ... up to about two minutes each ... (about ten were heard the day before)", and "the first half of the X" -> "about ten more X" in the goal. (3) On check day 2 the only changes are "the other 15" -> "the last talk tasks, about ten, up to about two minutes each", and "the second half of the X" -> "the last X". No codes, skills, assess, kinds or school days changed. Units 1, 2 and 19: the note is on the day before the end checks (not the mid-unit check). Course-level C rows are unchanged and still say one minute, about 15 a day, as the frame keeps for them. | none |
| scope-and-sequence.md:27-29 | none FIRM | The day-type summary now gives about ten talk tasks of up to two minutes on each check day, plus about ten on the day before. This matches the frame. | none |
| scope-and-sequence.md:199-202 | none FIRM | Fold-in days: K 109 -> 105, G2 129 -> 114. Each old day had become the day before the check or folded into it (K 109 folds into 110, the day-before talk day; G2 129 = band day 449 is itself the day-before talk day). The new days are Fluency days in the same unit (105 in unit 4, band day 434 in unit 19), and the next day is an ordinary Application day, so the counts per unit hold (K: units 1 to 4 two each, 5 and 6 one each). None of the 30 fold-in days is now a day before a check, a day two before one, or a day that folds into one. | none |
| scope-and-sequence.md:204-207 | SOFT | In the 20-minute period, end-of-unit talk tasks spread over "the two days before". The frame names only the unit's last day. This is an allowed adaptation of a shorter period (30 x 2 minutes cannot fit into fewer 20-minute days), not a contradiction, but the frame does not mention it. Line 206 also runs past the line width. | Optionally note "(the frame's one day before becomes two in a 20-minute period)" and rewrap. |
| days.csv rows 133 and 134 (K unit 5) | SOFT (unchanged text) | The check goal names no drawing or writing task, yet the boilerplate note, and now the day-before rule, says that on check day 1 the group "does only the drawing or writing task". This was already there and is not new in this diff. | Unit 5's plan should say what the day-before group does on day 133, or the scope should name the drawing task at its next full read. |
| days.csv day-before rows | SOFT | "the text read twice ... about four minutes" is tight for G2 unit 19 (two accounts) and does not fit K unit 4's viewed photo pair word for word. | Leave the wording to the plans. |

## Fixed and re-checked
none (no FIRM found)

## For the layer above
none

## For the layers below
- Every unit plan: the day before the end check must hold the ten talk tasks (the others rehearse or work in pairs without the teacher), plus the small group with the heard part and its interpretive item where the talk task tells about the new text. Check day 1 must send that group straight to the drawing or writing task. Minutes must add up on all three days.
- Plans for K unit 4 and G2 unit 19 that print a fold-in day: K day 109 is no longer a fold-in (105 is); G2 day 129 (band 449) is no longer a fold-in (114, band 434, is).
- K unit 5 (days 132 to 134): say what the day-before group does on check day 1, since the goal names no drawing or writing task.
- Day 375 (G2 unit 16, "Make alone: write a resource-to-use chain") is the day-before talk day. It is independent work, so it can run while the teacher hears, but the day writer should keep it teacher-free.

## Checked / not checked
Checked: every changed days.csv row (script-diffed old against new for each column, with goal and note substitutions checked word for word); the day-before row identified for each of the 20 units by assess=end; the scope-and-sequence diff in context (lines 20-30, 170-210); the fold-in list against days.csv (unit, kind, next day, nearness to the checks); course-level rows unchanged against the scope's line 176 and the frame; minutes for the day before and both check days. Not checked: the `shows` column (out of scope); unchanged rows and sections.

## Late leans
None of the flagged late leans fall in the changed lines.

<!-- read-kind delta -->

<!-- read-hashes {"ss:english-language-development-grades-k-to-2": {"docs/courses/english-language-development-grades-k-to-2/scope-and-sequence.md": "48753bda09fc0a6d", "data/plans/english-language-development-grades-k-to-2/days.csv#-shows": "18e652ecd993e3f4"}} -->
