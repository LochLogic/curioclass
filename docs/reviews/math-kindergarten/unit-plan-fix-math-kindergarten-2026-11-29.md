# Unit-plan and data fix: math-kindergarten

Job `unitfix`, dated 2026-11-29. All eight units were worked in order, so there is no stopping point to resume from. Nothing here is a read or a pass. The unit key reads still need new readers. No dated report, `reads.csv` or `item-reads.csv` was edited, and no goal, standard, day, schedule or item id was changed. File names are under `docs/courses/math-kindergarten/` unless a path is given. "Register" means a unit's list of lettered errors.

## Summary

| Set | Total | Closed | Plans agree, ledger text still open | Cory's question |
|---|---|---|---|---|
| FIRM partly findings | 16 | 11 | 5 (A F02, A F03, A F14, B F06, B F07) | 0 |
| SOFT partly findings | 12 | 11 | 0 | 1 (A F28) |

"Closed" means the cited passages in the unit plan, section plans and items now agree. It is not a new read of the course. A F14 also leaves one day-page conflict open, described in its row.

Three things apply to every unit:

- **U3.** The exit table was rebuilt from items.csv and wrongs.csv. 50 rows changed, including one new row for s06-X110b. A comparison after the last item change found no differences.
- **Day list.** It was rebuilt from days.csv; 118 rows changed. days.csv itself is byte for byte what it was when the job started.
- **U6 and the Goal map.** U6 minutes were corrected for days 39 to 43, 122 to 127 and 137. The day 136 goal and the day 110 exit list in U6 were also corrected. Goal map exit shapes were checked against the stems, and stale ones were replaced.

## Partly findings, report A

| Finding | Evidence in the current files | What changed | Left |
|---|---|---|---|
| F01 FIRM | Nine tabs plus one fills the tenth space. `s02.md` F1 now says "tenth space", as u02-6 and u02-7 do. | Replaced the F1 asks, sample and six-minute timing. Removed stale notes from u02-6 and u02-7. | None. |
| F02 FIRM | `s03.md` Collect once matches the section roster: 180 position cells on days 47 to 56, 150 name cells on days 50 to 57, and six 4.5-minute turns on each of days 58 to 62. | Rewrote F1, F2, F5, F6 and Collect once, with one ask at a time. | Two planned ledger notes share one selector (see Ledger). |
| F03 FIRM | `s01.md` uses 3.5-minute conferences for 8, 8, 8 and 6 children on days 15 to 18, 105 minutes in all. Day 18 holds at most eleven. | Rewrote the roster and minutes. The asks use s01-A1a, A1b and A1c separately. | Two planned ledger notes share one selector. |
| F04 FIRM | `s02.md`: day 40 takes 9 + 4 paper minutes and ten two-minute turns. Days 41 and 42 hear ten children each. | Replaced the bundled interview in F2, F3 and the final schedule. | None. |
| F05 FIRM | `s04.md`: day 79 is paper only (10 + 8 + 2). On days 80 to 82, ten children a day have four 45-second asks each, using 30 of the 35 minutes. | Rewrote F1, F2 and Collect once. | None. |
| F06 FIRM | `s02.md`: day 39 serves the day 38 group and day 40 serves the day 39 group. Each has five minutes of repair or revision and five of transfer. | Rewrote the response schedule and its U6 minutes. | None. |
| F10 FIRM | s03-X48, the day 48 Goal map row, U3 and u03-1 E48 all ask for one difference in side lengths. | Changed the Goal map, U3 and field 3. | None. |
| F11 FIRM | s03-X50 asks only for a triangle's name. s03-C50 is the separate circle check. | Changed the Goal map, U3 and u03-2 E50. | None. |
| F12 FIRM | s03-X53 asks for one thing to measure. u03-3 already agreed. | Changed the day 53 Goal map row and U3. | None. |
| F14 FIRM | u04-1 already reviews "altogether/total" from day 19. Day 19's lesson says "Name total as how many altogether". The written day 64 `total` row already cites day 19. | Already fixed in the section plan. | `courses/math-kindergarten/u04-1/d064.md:81` still says "Teach altogether", and its written ledger row calls the word new. See Ledger. |
| F23 SOFT | `s01.md` and `s02.md` use "shown, shown with help, not yet seen". | Replaced the second scale. | None. |
| F24 SOFT | The `s01.md` path is 25 minutes. The `s02.md`, `s03.md` and `s04.md` paths are 30 minutes and match their sections. All are within the 15 to 30 minutes in DEFAULTS. | Replaced four 35-minute paths. | None. |
| F26 SOFT | s01-X5, X6 and X7 agree with U3, the Goal map and the sections. | Changed eight Goal map rows, U3 and E6. Replaced the old stems on the printed cards in d006 and d007. | Number reuse: see Rule 4. |
| F27 SOFT | s02-X41 and s02-X42 only ask for a sort, with no ring. U3 and the Goal map agree with u02-7. | Changed U3 and the Goal map. | None. |
| F28 SOFT | `frame.md`, the scope and sequence, and days.csv all start the unit with base lesson 3.13 and place lessons 7.8 and 7.9 after 3.7. | u03-1 now names that order and says that changing it is a schedule decision. | Cory's question 2. |
| F29 SOFT | `s04.md` now teaches the route on day 65 and only rehearses it on day 66, as u04-1 does. | Changed the Rigor sentence. | None. |
| F30 SOFT | In `s03.md`, the F5 and F6 owner cells say section 3.3, collected in 3.4 and 3.5. | Changed both owner cells. | None. |
| F31 SOFT | The `s01.md` and `s02.md` day credits use the full title, lesson, page link, license and Curio Class form. | Replaced both templates. `s03.md` to `s08.md` did not have the short template. | None. |

## Partly findings, report B

| Finding | Evidence in the current files | What changed | Left |
|---|---|---|---|
| F01 FIRM | `s07.md` Collect once has six positions, four names and one description for each child: 330 asks, 247.5 minutes plus resets. It matches the u07-4 roster and days.csv notes. | Rewrote F1 to F4, the look-fors, the roster and the day 130 and 131 paper times. u07-4 now says twenty feedback minutes, not thirty. | None. |
| F04 FIRM | s07-X128a asks whether the shapes are the same kind or different. s07-X128b asks separately how the child decided. | Changed U3, the Goal map and u07-3 E128b. | None. |
| F05 FIRM | s05-X89 shows the split after one marked cell moves. The days.csv `shows` value already names s05-X89 and s05-A103-F1. | Changed the Goal map and U3. u05-1 and days.csv were already right. | None. |
| F06 FIRM | u06-2 already reviews "compose" from day 60. The written day 111 ledger row agrees. | Already fixed in the section plan. | The planned ledger note shares one selector with three others. |
| F07 FIRM | s06-X114 asks only for a drawing. `s06.md` field 5 names s06-Q114 as a separate check using sixteen ribbons. | Changed the Goal map, U3 and field 5. u06-3 was already right. | Two planned E114 notes share one selector. The checker does not allow Q114 in days.csv `shows` (see Other items for the lead). |
| F08 FIRM | s08-C151 matches a new four-bell picture to 4 - 1 = 3. The days.csv `shows` value already names it. | Added a C151 row to `s08.md` field 5 and named C151 in the day 151 Goal map row. | None. |
| F09 SOFT | s08-X135 only orders mats. S135 is the sort, and L135-1 to L135-3 are separate labels. | Changed the Goal map and U3. u08-1 was already right. | None. |
| F14 SOFT | `s08.md` keeps ones within twenty on days 135 and 136, teaches later ones on day 137, and rehearses them to day 145. | Changed Teaching moves, Limits, F2, the feedback text and the day 137 minutes. | None. |
| F15 SOFT | `s05.md` has twenty separate panels. `s06.md` paper runs inside centers, with 60, 60, 30 and 30 feedback minutes. In `s08.md`, day 138's exit shows one arrival, and A138-less is separate. | Changed field 5 of `s05.md` and `s06.md`, plus the Goal map and U3. | None. |
| F16 SOFT | Day kinds give 3 and 11 of 14 days in unit 7 (21.4% and 78.6%), and 2, 8 and 7 of 17 in unit 8 (11.8%, 47.1% and 41.2%). | Changed both Rigor lines. | None. |

## What the key reads left open

Rows marked "closed" were checked against the current items.csv or wrongs.csv row and the named file.

| Unit | Leftover | Result |
|---|---|---|
| 1 | Field 3 for E14, E17 and E6 | Closed in u01-4, u01-5 and u01-2. No extra counting ask is left in E6. |
| 1 | Old printed stems in d014 and d017 | Already fixed before this job. |
| 1 | Number reuse in s01-X1 to s01-X11 | Open: Rule 4. |
| 2 | Field 3 for E21, E22, E27, E34, E37 and E38 | Closed in u02-2, u02-3, u02-5 and u02-6. |
| 2 | E23 asks for confirmation as well as the finish mark | Closed in the s02-X23 steps and two places in `courses/math-kindergarten/u02-2/d023.md`, including its practice paragraph. Field 3 was already right. |
| 2 | E24 could make a heard reason part of the paper exit | Closed in the s02-X24 steps and u02-2. s02-O24 hears the reason. |
| 3 | Field 3 for E48, E50, E58, E60 and E61 | Closed in u03-1, u03-2, u03-4 and u03-5. The stale line about twenty-minute day notes is also gone from u03-4. |
| 4 | Field 3 for E68, E69, E72 and F1 | Closed in u04-2, u04-3 and u04-4. |
| 4 | F1 choices in the unit plan | Closed. `s04.md` has seven choices and wrong B. |
| 4 | E69 and E72 ledger cases | Closed. E69 and the written E72 row were already corrected. This job marked the planned E72 row's old numbers as superseded. |
| 5 | Field 3 for E88, E96 (two places), E101 and E102 | Closed in u05-1, u05-2 and u05-4. |
| 5 | Number reuse | Open: Rule 4. |
| 6 | Field 3 for E107 and E113 | Closed in u06-1 and u06-3. The u06-4 F2 stems were also matched. |
| 6 | Repeated split in teen-split-116 | Already fixed. A count of the shapes in its drawing gave the splits 14, 19, 12, 16, 11, 18, 15, 17 and 13, once each. |
| 6 | Number reuse | Open: Rule 4. |
| 7 | Field 3 for E122a, E122b and E128b | Closed in u07-1 and u07-3. |
| 7 | F31 to F36 use old targets | Closed in u07-4 and `s07.md`. Both use the six current panels. F3s and F4b now name all their item ids. |
| 7 | d122 accepts questions about one group | Closed in `courses/math-kindergarten/u07-1/d122.md`. Only a joining story with both groups shows the goal. |
| 8 | Field 3 for E139, E146 and E148 | Closed in u08-1 and u08-3. |
| 8 | d148 setup | Closed in `courses/math-kindergarten/u08-3/d148.md`: Before class, Exit ticket and At home. Both halves stay hidden, as on exit-148.md. |
| 8 | d138 says "ten before, twelve after" | Closed in `courses/math-kindergarten/u08-1/d138.md`. The answer is twelve, with the eleven kept. |
| All | New independent reads | **Open.** This job's reader has seen the keys, so new readers are needed. |
| 1, 3, 4, 6, 7 | Page counts the gate could not check | **Open.** No page count is claimed. The reports name exit-14, exit-17, exit-48, exit-50, exit-58, repair-58-D, the unit 4 boat card and symbol sheet, exit-107, exit-109, exit-113, exit-122 and exit-128. The cards changed in d006 and d007 also need a print check. |
| 1, 3, 4 | Classroom handling, access and real timing | **Open.** These need a teacher's trial. |

Other corrections made while matching these passages:

- **Home paths.** The one-child path is now 30 minutes in `s05.md`, `s06.md`, `s07.md` and `s08.md`. It matches their sections.
- **`s08.md` response text.** It said no scored item catches A, D, E, I and L. wrongs.csv uses A, I and L on scored items, so that claim was removed. The response itself is unchanged.
- **Unit 1 register.** errors.csv dated letter E day 10. s01-G11, u01-3 and d011 use day 11, so the row now says 11. Examples A to E in `s01.md` were also matched.

## Check items changed

| Unit | Stem or key | Printed card | Steps only |
|---|---|---|---|
| 1 | None | **s01-X6, s01-X7**: copies in d006 and d007 now match items.csv | None |
| 2 | None | None | **s02-X23, s02-X24** |
| 3 to 8 | None | None | None |

Nothing changed in wrongs.csv or handbacks.csv. The teacher directions on day pages also changed for s01-X6, s01-X7, s02-X23, practice item s02-P23-1, s07-X122a and X122b, s08-X138 and s08-X148. Their item rows did not change, except the s02-X23 steps listed above. New readers should use the current day pages.

## Rule 4

**Does a new story, picture, arrangement or order make a reused small number acceptable? No, not under the rule as written.**

- **`docs/courses/UNIT-PLAN.md`, rule 4:** "No unit assessment item or exit question reuses the numbers or the story of a worked example, a wrong example, a planned question or a tool item in the same unit." It adds "Same error, new numbers." Because it says numbers **or** story, changing only the story does not meet it. Its only written exception is for fractions.
- **`docs/courses/LESSON-DAY.md`, rule 3:** it says "Every number is new" and asks for new numbers in math checks. The brief named `docs/pipeline/LESSON-DAY.md`, which does not exist.
- **Kit `key.txt`, step 3:** it bars reusing a case, picture or numbers shown in a shared piece of the unit.
- **Full ranges:** UNIT-PLAN rules 5 and 19, and Cory's "always cover the whole standard" in DESK-ANSWERS (q-plans-4d-1), require full ranges.
- **No exception found:** keyword searches of DESK-ANSWERS, and checks of COURSE-RUN, the briefs and the kit notes, found no small-range exception. That was not a full read of DESK-ANSWERS.
- **Other courses:** readers of grade 1 units 4 and 8 accepted new cases with repeated numbers. Grade 1 unit 3 cited a within-ten allowance that I could not find written down. Grade 1 units 5 and 6 and grade 2 units 1 to 3 changed the numbers instead. These are readers' decisions, not Cory's rulings. I found no evidence of a signed-off kindergarten to grade 3 math course to use as a model.
- **This course's own wording:** the unit 1 sections say the complete case, not the quantity alone, must be new. Unit 6 says finite numerals must recur. A course plan cannot waive a shared rule.

### Items caught

- **Unit 1 (11): s01-X1 to s01-X11, not only X1 to X5.** The unit starts within five, and day 6 is about recognizing groups up to four. Teaching shows one, three, four and five. Day 6's target of two is new, but its other cards show one and four. X12 to X17, A1 and the response items use six to nine, which teaching holds back. The "eight plates" register example, which clashed with that, was removed.
- **Unit 5:**
  - **F1:** the key read reports reuse in F1. The panels with totals from two to ten are s05-F1-2-1 to s05-F1-10-2 (18 items). Each total has two copies.
  - **F2:** s05-F2-1 to s05-F2-9 (nine items). The section 5.3 opener shows 3/7, 1/9, 2/8, 5/5 and 4/6, so every pair has already been seen.
  - **Make-ten exits:** s05-X97, X98, X99, X100 and X101 use 6/4, 8/2, 6/4, 9/1 and 7/3. Every possible answer to s05-X102 is also a pair the opener showed.
- **Unit 6 (77):** every exit and end item except the four record rows, s06-A119-F1 to s06-A119-F4. `numeral-cards.md` teaches 0 to 20, s06-M104-4 rehearses 11 to 20, and the checks need every numeral and every teen split. s06-X104 to X110 are the items whose answers that reader saw early. They are not the full list of items caught by rule 4.
- **Units 2, 3, 4, 7 and 8:** not fully counted under the literal rule. The unit 2, 3, 7 and 8 readers reported none, judging whole cases. The unit 4 reader fixed s04-X69 and s04-X72. A literal count could find more, so do not read this as zero.

No item was changed. In unit 1, new numbers would break the small-number goals. In units 5 and 6, they would drop required pairs, numerals or splits. Holding those numbers back from teaching would mean redesigning it. Nothing was waived.

### Question 1 for Cory

**Rule 4 says no check may reuse the numbers or the story shown in its unit, and only fractions have an exception. It catches the items listed above, where goals need a small, complete set of numbers. Which should we do?**

1. **Add a small-range rule.** When a goal or standard covers a small, complete set that teaching must also cover, a check may reuse a number or pair. The complete case must still be new: the story or picture, plus the arrangement or order. The child must not be able to copy the answer from anything shown. Otherwise, the numbers must be new.
2. **Keep rule 4 as it is.** Hold check numbers back from teaching and rebuild these units. That would cut the full ranges being taught or tested, so it also means changing goals, standards coverage or scope.

**Pick: option 1.** It keeps the whole standard and still requires a new case with no answer to copy. It would not pass these items automatically. New readers would need to check each case, and some pictures or response forms might still need to change.

### Question 2 for Cory (A F28)

**Should unit 3 keep its documented order, or follow the base lessons in strict order?** Today it opens with lesson 3.13 on day 45 and places lessons 7.8 and 7.9 after 3.7.

1. **Keep the documented order.** The frame, scope and sequence, and days.csv already agree.
2. **Use strict base order.** This changes the schedule and means reworking those files, the sections and the day pages.

**Pick: option 1.** It supports the position words social studies uses from school day 47, and it keeps the measurement lessons together. I found no ruling from Cory in a keyword search of DESK-ANSWERS.

## Ledger

`ledger.py note` updated 19 case notes; nothing was added or promoted. "Planned" rows have no day.

- **Planned rows:** E21, E22, E24, E27, E37, E38, E48, E50, E72, E139, E146 and E148.
- **Written rows:** E22 (day 22), E23 (23), E37 (37), E38 (38), E122a and E122b (122), and E128b (128).

The planned rows below cannot be selected. `note` uses only the day and entry name, and each name matches more than one row. The lead needs a selector that also uses `where`. Then these notes can be set:

| Planned rows | Text wanted |
|---|---|
| `altogether`: u02-1, u04-1 | u02-1: "Day 19 names total as how many altogether." u04-1: "Review of math-kindergarten u02-1 day 19; same whole-group meaning, applied to joining." Settle the `altogether` conflict below first. |
| `total`: u02-4, u04-1 (the older report counted three; two remain) | u04-1: "review of math-kindergarten u02-1 day 19". The u02-4 text is already right. |
| `compose`: u03-4, u06-2, u07-1, u07-2 | u06-2: "review of math-kindergarten u03-4 day 60; same meaning, applied to ten ones and further ones." Leave the other three; F06 does not concern them. |
| `Three-minute retained counting conference`: u01-4, u01-5 | u01-4: "Conferences are 3.5 minutes: eight children on each of days 15 to 17 and six on day 18." u01-5: "review of math-kindergarten u01-4 day 15; conferences are 3.5 minutes." |
| `Rolling shape-attribute-comparison conferences`: u03-4, u03-5 | Both: "Six 4.5-minute turns on each of days 58 to 62: three F5 asks, one weight ask and one 75-second capacity turn, plus 15 seconds. 27 of 28 minutes, or of 31 on day 61." For u03-5, keep its review citation in front. |
| `E114 reserved nineteen blank drawing-equation record`: both rows are in u06-3 | Both: "X114 is the nineteen drawing only. Q114 is a separate equation check with sixteen ribbons." Both rows also share a `where`, so the selector needs something more, such as the current note. |

**Written rows for the lead.** These can be selected, but I did not change them:

- **Conference row, day 15:** it still gives ten children and the old three-minute plan. It needs 3.5 minutes and eight children.
- **Conference row, day 58:** it still gives "Five separate spoken asks, 25.5 minutes plus 2.5 reserve". It needs the 27-minute plan in the table above.
- **`altogether`:** day 19's lesson uses it to explain "total", but its ledger row is only planned. The day 64 lesson and written ledger row call the word new, and many later rows cite day 64. The section plan instead reviews it from day 19. If the lead accepts day 19 as the first teaching, d064, the day 64 row and the later citations need to change together. I did not promote the day 19 row alone, because that would leave them in conflict.

## Other items for the lead

- **Registers outside unit 1.** Error examples, letters or days in unit-plan field 6 often differ from errors.csv and the sections in units 2 to 6. Examples are unit 2 B, E, H, I and M; unit 3 B to E; unit 4 C to H; and unit 5 B, D and E. Unit 3 differs in many places. Units 7 and 8 were not compared. None of these were changed.
- **Unit 8 error E.** This error, restarting at one, has no wrongs.csv row on a unit 8 check. I did not invent one. X139 only asks for card order, and s08-R-start keeps the unit 6 evidence.
- **Checks missing from `shows`.** s06-Q114 and s08-A138-less are practice rows, but `shows` allows only exits and end items. I tried adding them on days 114, 137 and 138. The gate gave six new failing lines, three findings reported by two gates, so I restored days.csv. Days 137 and 138 still use s08-C151 as their end-item evidence for "one less". Please check that mapping.
- **Day 81 `shows`.** It says "one is added = none". s04 says exit 81 and the day 83 transfers check zero and one, but s04-X81 checks only zero. This was there before the job.
- **LESSON-DAY rule 8 and this brief.** The rule gives a changed item a new id, but this brief keeps ids. No stem or answer changed, only the steps for s02-X23 and s02-X24.
- **Empty folders.** No empty folder was found directly under `courses/math-kindergarten/`. Deeper folders were not checked.
- **Scratch files.** Helpers are in `_scratch/l87/tmp/math-kindergarten-unitfix/`.

## Gates

| Gate | Before | After |
|---|---|---|
| `unitplan.py check math-kindergarten` | Exit 1: 16 messages, all for the day 133 row at `s07.md:81` | Exit 1: output unchanged |
| `ledger.py check math` | Exit 0 | Exit 0: output unchanged |
| `gate.py --course math-kindergarten` | Exit 0: 280 failing lines | Exit 0: 280 failing lines, **0 new**, 13 new note lines |

- **Course gate.** Four of its 12 checks still exit non-zero, as before: index-reports, plan-links, plan-math-kindergarten and unitplan-math-kindergarten. The 13 notes are word counts and summaries for changed files.
- **The attempt that failed.** Trying the three `shows` changes made the gate exit 1 with 286 failing lines. Restoring days.csv brought it back to 280. The table shows the final run, after the ledger notes.
- **Baseline.** The gate stored one automatically during the before run, while the course had no uncommitted changes (commit 22ca3604e). I never asked it to store one, and the after runs did not. They noted that HEAD had moved to c573c4dee. This job did not make that commit.
- **The 16 unit 7 messages.** They say no item row names the listed codes for days 120 to 125. I did not change codes to clear them.
