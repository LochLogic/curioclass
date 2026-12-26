# Post-burn backlog (2026-12-21)

One deduplicated list of everything parked during the burn (2026-12-19 to 12-21). Nothing here is applied yet. This is the working list behind later.csv rows L214 to L219 and HANDOFF "Next steps"; strike an item when it lands.

Sources read: the 21 side-session notes (local_348543b3…/side-session-notes: lead-post-burn, burn-runbook, and the per-course notes); per-lane `retool-later.txt`, `reassess-units.txt`, `scope-proposals.csv` under `_work\lanes\sd-*\build\lanes\*\`; `data/plans/later.csv` on origin/main (88 open rows); `docs/reviews/*/held-proposals.csv` and `scope-proposals.csv` on origin/main. The burn-reads `_scratch\burn-reads-2026-12-19\` top level holds only BRIEF.md, UBRIEF.md and scripts: it has no notes or ledger .md.

Tags: **PLAN** = edit touches a section or unit plan (needs a delta read). **SCOPE** = scope column (do it in the scope pass). **SOFT** = optional. ~~struck~~ = resolved or superseded.

---

## A. Decisions needed from Lemay

1. **ELA5 unit 4 marking load is not teachable.** Days 150-153 need about 2,610 teacher minutes (~43 h) of marking after class, plus 324 min for days 155-156. Day 140 needs 360 min and day 141 needs 450. Earlier units: u03 days 107-110 about 12 h (s03:386), and 3.9 about 300 min. This needs a unit 4 redesign of what gets marked, not just a rubric rule (see E1).
2. **SS5 assessment scale conflict.** s04 and u04-4 record 1/0, but u01-1.md says assessments use shown / with help / not yet seen. Pick one.
3. **Checker rule for Respond days that close on a readiness check (no exit).** These days fail "no exit question" in daycheck/plan.py/lesson.py: SS5 days 14, 43, 59 and SS3 day 48. A related case is ELA4 day 37, which the plan makes a rehearsal day with no new assessment, so its fail is false. Choose one: accept readiness or rehearsal as the close in the checker (spec change), or write real exits (see C, SS3/SS5).
4. **ELA5 u02-7/8: exit stems not printed.** No page prints the exit questions for days 70, 71, 73 and 74. d073 line 130 has an Exit box and the sealed leaf exists, so check whether the stem itself is missing. The gate blocks putting the stem on the student page. Decide the pattern, which may also need a gate rule.
5. **CTE 6-8 day 54 source.** The hires row credits the BLS Employment page on manufacturing for late-spring-2020 auto sales and factory restarts, but the read could not find it there. Lemay should check it in a browser before the day 54 sheet is built.
6. **Pre-kit unit retrofits.** Math2 unit 1 (days 1-19) uses old part names in days.csv opens/check_min/by_hand and handbacks.csv `where`, and has no On your own part. Solo work on days 12-16 runs 8-12 min against the 15-min floor (dayshape class C). Readers suggest a retrofit. It overlaps the teacher-reader fix pass (L213, PR #1324). The retrofit tasks were turned off during the burn: decide whether and when they resume.
7. **Math2 6.5 day 110 read timing.** Lemay said on 2026-12-21: no Claude budget now, it waits about a day. Confirm when the read is funded (see D1).
8. *(Only if he wants it.)* **Media arts 9-12, NFB "Bead Game".** It is optional now (described and linked), so the $100 supply ceiling holds. Making it required raises level 1 to $189. No ruling is needed unless he wants it required.
9. *(Only if he wants it.)* **SS2 Angel Island wording.** The text could say "about two years" (longest holds were 756 and 600 days; source AIISF).

Decided during the burn (record only, nothing to ask):
- ~~ELA1 4.5-4.8 same-day exits~~: RULED 2026-12-19. A grade 1 exit may use the day's own decodable page, so the 13 exits stay (s04-X125d, X126c, X128c, X130d, X132c, X133d, X134d, X134e, X141c, X142c, X143c, X145c, X146c). Still to do: write the rule into the exit spec (E7).
- ~~Math3 unit 6 item 9~~: DECIDED 6 × 6 (lead, 2026-12-21). The plan-fix is listed in C.
- PLAN-FIX jobs stay unprotected (Lemay 2026-12-20). keep_held covers only CLEANUP and key prep fixes, and burn-reads re-reads whatever a PLAN-FIX job changes.

---

## B. Tool / pipeline fixes

1. **DONE 2026-12-21.** The fix is on main; lanes get it when they pull main. A section whose own plan is unread still counts (ELA5 3.8, 3.9). Was: **Lane runner ahead cap.** The plain cap counts sections whose only unheld days are bare Check days with no page (ELA5 3.8/3.9 days 121-123; math3 5.3 day 90; math2 6.5). The green-parent exemption skips them but the plain cap does not. Make the plain cap skip page-less Check days too. A fix is written and unmerged on branch `claude/lane-runner-reads` (9af01c5b6, scripts/codex_lane.py, 2026-12-19): review it, merge it to main, then into each lane worktree before the restart.
2. **DONE 2026-12-21.** Rows of Check days with no page no longer block (`held_check`). Was: **Ledger gate (`scripts/ledger.py` gate).** It treats rows of page-less Check sections (ELA5 u03-9, days 122-123) as "planned only" forever. Three u04 rows were re-cited by hand (e3b109cb0), and later units that cite u03-9 will block the same way. Fix: count a held Check section's rows as written, or have plan data cite the taught day.
3. **DONE 2026-12-21.** The queue order stays, so job numbers hold; the runner goes on when every STOP is a text a queued TEXT job writes. Was: **coursegen step order.** Lead step 001 (`section_skeleton all`) runs before the TEXT jobs (002-007). Any ELA course with "to write" core texts then waits at 001 on STOPs that the TEXT jobs will clear (ELA6 u4-u6, 12 sections, cleared by hand on 2026-12-21). Fix: move the skeleton step after the TEXT jobs, or make it warn rather than fail on "core text still to write" when a TEXT job for that unit is queued.
4. **DONE 2026-12-22.** The gate stops at once, with the reason, when its python lacks a module it needs. Was: **`gate.py` lesson step** crashes under the default python. Readers use Python313.
5. With the site stream (lesson.py), 2026-12-22. **`lesson_course` (unranged)** crashes on a missing build PDF (u02-2 and u01-1 printing PDFs, ELA5). It should skip or warn.
6. **DONE 2026-12-21.** A cleared stop restarts the lane and runs the job again; `done <lane> <course>:<n>` skips it, and the WAITING note says both. Was: **Lane runner restart.** After "lead cleared <key>; lane goes on", the runner exits 0 and the task does not restart it (science 10:14, math 11:13 and 11:28 on 2026-12-20). It should keep running or restart itself. Also, `done <lane> <course>:<n>:stopped` clears the wait but does not mark the job done; use `<course>:<n>` to skip a job. Document that, or make `:stopped` mark the job done.
7. **DONE 2026-12-22.** `chain.py older <course>` lists held nodes whose parent changed after their read, by anchor. Was: **`_scratch/burn-reads-2026-12-19/stale.py`** compares against the parent's latest row. Chain subjects stamp the parent anchor, so it raises false alarms on chain courses (health, CS, SEL, PE…). Make it follow anchors (use stamp.state/capcheck meanwhile). It is worth promoting into scripts/ once fixed.
8. **DONE 2026-12-22.** The arts progression is counted by its 20 slices (stamp.py). Was: **Dashboard.** `prog:arts-and-music` (the whole arts.csv, 499 rows) shows unstamped although all 20 band/strand slices are held on finals. Count the slices, or drop the whole-file cell.
9. **DONE 2026-12-22, as a note.** `plan.py check` prints `plan-daylist` for each unit plan whose Day list differs from days.csv in any column (31 courses differ). Was: **`index.py` gate gap.** It checks only the `kind` column, so Day list notes and codes drift (ELA4 s03 differs on 32 of 39 rows).
10. Open: the new `plan-daylist` note names each plan; regenerating edits plans that reads hold, so the course streams do it. **Day list regeneration.** `python -X utf8 scripts/unit_skeleton.py --day-lists <course>` is needed for ELA4 s01-s04, math3 s08 (row 147) and SS5 (its generated day lists lack the sensitivity note). Consider running it as a post-write step.
11. With the site stream, 2026-12-22. **`lesson.py`** prints keys.md as a teacher key (CS1 1.1).
12. **DONE 2026-12-22.** True; such pieces are now listed. Was: **`day_pages.py:172`** may skip the `d024-covers.md` piece (health K-2; Codex claim, unverified).
13. **DONE.** channels.md says "Map legend:". Was: **Gate rule for a "Key:" line.** WGAC-I u04-1 channels.md:7 holds a map legend, not an answer key (checked 2026-12-21). Either teach the gate to allow a legend, or reword the line to "Map key:" (see C).
14. **daycheck: rehearsal and readiness days.** This goes with A3: allow no-exit Respond/rehearsal days by a days.csv flag (ELA4 day 37, SS5 14/43/59, SS3 48).
15. **DONE 2026-12-21.** Lint flags it, and the 35 damaged lines in CS K and SS5 are repaired. Lost quotes in items.csv: none found. Was: **Quote-damage check.** Curly quotes were lost to "?" in Codex-written files (pattern `(^| |\()\?[A-Za-z]` over courses/*.md plus items.csv). Add it as a gate or lint line. `_scratch/burn-prep-2026-12-19/quote_check.py` and `fix_qmarks.py` exist as a start. The instances are in C (CS K, ELA4, SS5).
16. **TOOL DONE 2026-12-22.** `scripts/proposals.py` lists, applies or drops them; the 109 on the list still need judging (C0). Was: **Held proposals and scope proposals need an apply-or-drop tool.** PR 1823 added `docs/reviews/<course>/held-proposals.csv` (with patches in `held-proposals/`) and `scope-proposals.csv`. They need a pass (see C0).
17. Read 2026-12-22: the only fault seen is that a failed push still prints "restarted". The lanes are stopped, so nothing was changed. **`merge_at_stop`.** The parked notes hold no specific bug for it. Only the general "check the merge exit before restarting a lane" memory exists. Confirm with the lead whether there is a known issue.

---

## C. Course data / plan fixes

### C0. Cross-course passes (do once, not per course)
- **Scope pass.** Apply or drop every lane scope proposal. Lane `scope-proposals.csv` counts at the stop:
  - ELA4: note 16, retrieves 2, skills 2.
  - ELA5: note 68, skills 21, codes 12, retrieves 2.
  - Math2: goal 4 (rows 137-140; this also clears C-math2 "trailing clause").
  - Math3: retrieves 36, assess 20, codes 3, note 3, skills 3.
  - PE K-2: assess 11, retrieves 9, skills 3.
  - Science 6: retrieves 6, assess 4.
  - Science 7: retrieves 5, assess 4.
  - WGAC-I: retrieves 25, note 2, skills 1.
  - SEL K-2: retrieves 4.
  - CS2: assess 4.
  - CTE 9-12: retrieves 2.
  - Health K-2: note 1.

  There are also 45 pre-1823 rows in `_scratch/burn-prep-2026-12-19/scope-proposals-copy/`, and on main `docs/reviews/science-grade-7/scope-proposals.csv` (5 rows) and `docs/reviews/math-grade-2/held-proposals.csv` (2 rows, 7.1/7.2 return-cards patch 050f).
- **Scope drift carried on lanes from before keep_scope.** ELA4 days.csv has 132 cells (note 92, retrieves 22, skills 12, assess 4, codes 2; days 18-141). Science 6 days 116-134 have retrieves 2 and assess 2. Settle both before lane/ela and lane/science go to main.
- Other SCOPE items noted below are marked SCOPE in their course.

### Math K / grade 1
- Math K: days 81-82 don't name a counting center.
- Math1 items.csv:
  - s06-X119b samples "107 to 112" -> "108 to 111".
  - s02-P37d/e: the "4 (H)" notes are wrong.
  - Add day 40 transfer rows P40u-A2, B2, F2, J2.
  - Replace P42r-5 (it collides with M3c).
  - M3a-f roster text: day 67 = 16-27, day 68 = 28-30.
  - P56-2 note is stale.
- Math1 handbacks.csv: R41 row 41->42 `where` should be "own", not Warm-up. Row 66->67 retry 15 + 4.
- Math1 days.csv row 125 note: "in Partners" (SCOPE).
- Math1 unit retrieval rows say "After the hook".
- Math1 layer above (PLAN):
  - s01:179 hook vs retrieval order on day 1.
  - s02 U3 rows 17-21 and exit rows 27/29.
  - s03: line 230 day 62 exit; field 5 E55/E56/M2; the U10 35-min home path is over the cap; rows 40/42; M3 roster lines 63/200/280; 120 s per child fills the rotation; day 93 "no task form".
  - s06: day 119 repair placement; S10/S11 and the d124 Picture B numbers.

### Math grade 2
- ~~Day 110 has no page~~: CORRECTION 2026-12-21. d110.md is written (cleanup job 064, 2bf2d2dfd). Only the read is outstanding (D1).
- days.csv:
  - Supplies for days 39-43 omit the exit stock.
  - Day 57 opens/opens_min are blank.
  - Day 100 by_hand: "Warm-up 5; Directions 5; Shapes 10; Shares 20; Missing parts 5; Whole names 10; Exit ticket 5". Its shows should drop s06-W, s06-W-b, s06-W-c (day 110 items).
  - Codes (SCOPE): row 105 "2.MD.C.8; 2.OA.A.1"; row 106 "2.MD.C.8; 2.NBT.B.6; 2.OA.A.1".
  - Rows 108-109 safety clock boilerplate ("Adults precut paper and tape movable hands"): drop.
  - Row 147 codes lack 2.MD.C.7 and m2-time-five-minutes, although the d147 Money block and the ledger review the clock. Add the codes or drop the clock part.
- days.csv `shows` on the wrong day:
  - 4.3: day 69 drop s04-Q2, Q3, Q5, Q6; day 70 drop s04-Q9-Q16 and add them to day 72; day 71 drop s04-D and s04-D-equation.
  - Unit 7: rows 113, 125, 128, 129, 130.
  - Unit 8: rows 137-140 carry a trailing "; Add and subtract mentally within 20 = s08-F1xx-1 … -4" that is not in the goals (4 daycheck FAILs). Delete the clause, or apply the math2 goal scope proposals (C0).
  - Row 132 ties "describe any leftover" to s08-X132, which has no leftover.
  - Row 141 shows lists s08-R (a day 142 item).
- items.csv:
  - Codes: X44 add 2.MD.A.4; X48 add 2.MD.A.1.
  - s03-P41-gap uses 83 and 32, which the plan reserves for S6/S7.
  - P50-pair2/P50-compare share 38 and 33 with X50.
  - s02-W38a repeats F2's sum.
  - s02-P33-1 and P33-smaller are the same calculation.
  - s04-P66-match should be judged by the teacher, not the key.
  - Unit 5: four comparison wrong answers lack error letters; X88 uses rows instead of scattered tickets.
- Unit 8 items:
  - Practice rows are wrongly tagged m2-odd-even in items/skills.
  - P140-a/b repeat P138-b/a. Suggest "Take 52 from 87." (35) and "What is 46 plus 28?" (74).
  - P132-a = P134-a; P134-b = P136-a; P133-a/b = P135-a/b.
  - wrongs.csv s08-X141: wrong E is impossible on the printed 4×4 panel.
  - Day 133 keeps 6 + □ = 10 where the plan says 6 + □ = 9 (s08.md:46 vs P133-1/d133). Settle on one.
- Unit 9: errors.csv row L `if_many` omits 154 (handbacks 153->154 runs L).
- Plans (PLAN):
  - u03-3.md:20 and the s03 owner column disagree on T, E, D, F, S.
  - s02.md lines 79/90: day 36/37 minutes.
  - s04.md Q1/Q4 paper track vs the items' mural/scenery cloth.
  - s05.md lines 70/98: F cases (34+25, 47+18, 86-32) vs items (54+23, 76+18, 89-46). s05 row 89 says 28+16 and 63-27, but items use 31+24 and 52-14.
  - u05-3 holds d090-d092 and the midyear pieces, but its plan ends at day 89.
  - s06.md line 129: missing parts come before whole names. s06.md lines 91-119 show older cases (tray, flag) where items use the Mika stories.
  - u07: S5 is still "263 + □ = 518"; everything else has 214 + □ = 518 (answer 304). Several unit 7 check-item numbers no longer match items.csv.
  - s08.md F table lines 66-69 differs from items.csv.
  - s09.md:167: suggest "K and L on 153; L on 154; F, G and L on 155". s09.md:43 says 4+5 and 9-5, but items use 1+5 and 6-5.
- Cold key read directions for u08 are at `_scratch/keyread/directions-math-grade-2-u08.md`.

### Math grade 3
- Unit 1:
  - The plan field for earlier rows the unit builds on is empty. The goal map calls the day 1-3 exits spoken, but two are on paper.
  - Day 21 goal still says "saved graphs" (s01:77 uses the fresh item 2 graph; s01:190 copies the old goal).
  - s01 field 5 day 6 split 10/10 vs days.csv 5/6/9.
  - Optional: fresh numbers for P7-7, P7-8, P8-6.
  - Days 10-14 tool columns are blank (tool_min 0).
  - wrongs.csv error letter "x" is outside A-F.
  - The s01 goal map day 11 practice shape differs from the plan and page.
  - materials.csv gives paper squares per pair, but d016 needs 24 per child plus 12 for the exit.
  - s01:92 Check sitting "38 minutes" vs check_min sum 60.
- Unit 2:
  - items s02-E1a..E2c unit 2.3 -> 2.1.
  - days.csv day 25 shows drop E3a-E3d; day 26 drop E4b.
  - s02-X27 stem: add "to cover this rectangle".
  - Codes outside the day's codes: P22-1, P22-10, P23-2, P27-1, X26 (3.MD.C.6 on a 3.OA.A.1 task). See L183.
  - The ruler retrieval carries area skills (P28-2, P31-2, P31-3).
  - PLAN: the section 5 Owner column says 2.3 for items 1-4 (2.1 owns 1-2, 2.2 owns 3-4). Day 29 exit kind "recognize", but X29 is produce.
- Unit 3:
  - s03-X43 stem says "first record" where the small numbers are in the second (the key is right).
  - Day 51 needs a 100-200 number line that no handout supplies.
  - 3.4: 650 is both d057's estimate and operand E2h. match.md tape B prints 414 while tape A leaves 639 unlabeled. X55's 136 repeats P47-5 and P49-5.
  - PLAN: the error list misses one code the data uses (§6 lacks G and H; H is used all section). Remove the stray "line unavailable" note. "Blocks" appear on days 39 and 42 but nowhere else.
- Unit 4:
  - days.csv row 66: supplies add ", precut paper squares". Split the exit at "and": "Write division expressions for equal-sharing and grouping stories = s04-X66 s04-E1aii s04-E1bii".
  - s04-P74-9 repeats P74-4. Fresh case: "ten threes less one three", key 27.
  - PLAN: §8 counters "days 62 to 66"; goal map rows 67 and 74 pair the answer with "and why"; §6 lacks error J (errors.csv, wrongs s04-X75 and handbacks 75-77 use it).
- Unit 5:
  - days.csv row 80 shows only s05-X80. Row 81: s05-X81 s05-E5a..E5e (E5e is on neither row now).
  - Optional: P79-6/7/8 use the same 45/15/3 on all three tapes.
  - Day 88 after-class marking is ~100 min (E1).
- Unit 6:
  - PLAN (DECIDED): s06 lines 63 and 87 item 9 -> 6 × 6 = 36, wrong 30 for error M.
  - days.csv 102: supplies add "grid paper".
  - P98-4 stem: "Arch thirds on the top line and sixths on the line below. Label the first landing on each line."
  - Optional: X103 add "Each frame is one pair."
  - ledger.csv:808 has no day; set 90.
  - s06-X94 regions C and D are the same shape turned (replacement map in the 6.1 report).
  - X96: accept any direction.
  - The days.csv 96 goal names non-unit fractions, but the exit tests only the whole.
  - PLAN: Limits says >1 stays in day 100, but row 99, day 101 and item 7 (8/2) exceed it. Tapes give way on day 99, but days 100-101 use tapes.
  - Reword the s06-P110-2 answer.
  - DEFAULTS "at home 30 to 40 minutes" fails on Check days 113/115 (50 min).
  - Course error letters I-W reuse unit letters I-P.
  - 11 SOFTs are in the 6.4 report.
- Unit 7:
  - days.csv shows: row 122 remove s07-E2a-E2f (day 123 items); row 123 replace E2g/E2i with E2a-E2f; row 124 remove s07-E3d (day 132).
  - items: s07-E2d "1 kilograms" -> "1 kilogram"; s07-E2g "1 liters" -> "1 liter".
  - The errors.csv stretch 7 J example runs opposite to wrongs s07-X127 J (12:25 p.m., counting backward). Reword it, then re-copy the u07-3 §4 J row and time-cues.md.
  - SOFT: s07:149 restore the exit rule "measures its whole goal".
  - 7.4: days.csv 130/131 shows none for the liquid half of 130 and the compare half of 131. Many X/E/T133 items lack compute/value (rows in r/m74/days-math-grade-3-7.4-p1.md). P129-7: the 38 g gap equals the smaller wheel's mass.
  - PLAN: day 132 marking is 40 min for ~51 boxes per child; ~80 min is suggested.
- Unit 8:
  - s08-P137-2 repeats P136-2's 623/266. Suggest "358 + 275" and "842 - 586" (answers 633/256).
  - s08-P138-5 "short base" -> "short top".
  - days.csv shows 134-137 list day 138's E1 items.
  - s08-X143 samples: append " | 14 units adds two adjacent sides (F)."
  - Optional: s08-P146-2 reuses 643 on days 144-146; suggest "475 + 169" (key 644).
  - s08-T148-H key "narrower" is ambiguous; suggest "any whole rectangle with adjacent sum 17 other than 7 by 10".
  - PLAN: the §9 family note previews perimeter/area (taught from 139) but goes home on day 134. Item 1 "give fresh cards" vs days.csv 147, which retains the day 138 record. Regenerate the s08 Day list (row 147).
  - scope-and-sequence.md:117 "independent design record" -> "revised comparison file; robot formative".

### ELA K / grade 1
- ELA K: days 77/78 say "100 per day" vs 120.
- ELA1 items.csv:
  - s02-A48 stem "three labeled sky objects" -> "a bell, a rope and a pail labeled beside her".
  - c1-F76b-d and F77a-d "(it begins …)" need the real sentences ("The pick can chip", "Snips cut tin", "The pump can pump").
  - c1-F77i and k: /n/ /k/ -> /ng/ /k/.
  - s03-A21 "A and H" -> "B and H".
  - s03-A15 stem: the sample is taken while the class works alone.
  - X88-F stem: "Pat ate a ____".
  - s03-X118bv2 wrongs "feathers | green" -> "beak | green".
- ELA1 sources.csv: the oystercatcher row.
- ELA1 materials.csv: row 95 "per" -> child. Species page "labeled S" -> W.
- ELA1 ledger.csv:
  - Line 265 "wide beak" -> "forked tail".
  - Line 1012 needs the umbrella and bicycle menus.
  - Rows 1108, 1119, 1133 have old dictation sentences -> "June has a cute mule", "Kate rides a bike", "Kate is making jam".
  - Rows 1106, 1117, 1141 have stale exit cases.
- ELA1 handbacks.csv:
  - X106a (B) has no row; its 5-min repair vs the new 4-min turns needs a call.
  - B rows for 87-89.
  - 98->99 error A wording.
  - Add `113,114,s03-X113b,own,5,E,contrast a liking with a fact on three cards`.
- ELA1 days.csv: day 152 omits s04-A81 to A85. Day 154 lacks W.1.6 and any W.1.6 item, though d154 records D3.
- ELA1 errors.csv: the AA example is from another unit.
- ELA1 s03.md (PLAN):
  - Line 139 reserves napkin/hotel/same, but each is taught or replaced.
  - Lines 61/63 "eagle" -> oystercatcher.
  - Line 141: pelican card with no sourced fact; roadrunner sentence.
  - Line 143: the reserved list includes "packed" (day 117 cohort word).
  - Lines 307, 309-313, 325 hold older exit cards than items.csv; line 332 holds the old duck card for X113b.
  - Day 107 Heron exit passage is taught whole on day 97 (exit leak; fix upstream).
  - X85bv2 reuses Feet for Swimming (day 84). A6v2 needs a menu entry.
  - W109-F/W111-F segment the dictation exits' words (suggest "bakes", "hoped").
  - X113av2 and X114av2/bv2 texts were worked on days 84 and 82.
  - A29v2 stem "the icon" vs a key that counts two.
  - Day 124 works Nia paragraph 4, which is reserved for day 153.
- ELA1 s04.md (PLAN):
  - Lines 171 vs 258: drawing tool start.
  - Ben vs Theo; Lee vs Zane (s04-A20).
  - The "Card kept for" lines and U3 kept cards 131-134 are stale.
  - Line 370: bill vs bat.
  - cr20 header perch/chirp vs A3/A4 winter/skirt.
  - cr21 "kept out" snail vs A6 braid.
  - U8 week-27 words vs texts.
  - Day 152 L.1.1j: 8 prompts in 6 minutes.
  - u04-8.md has no block for days 158-160.

### ELA grade 2
- **Blocker:** text g2-u4-04 is still the placeholder Lizard play (see D).
- days.csv: day 87 shows no items, but items.csv puts exit s03-X87 on day 87. Day 150: shows, note and codes. Day 146 goal "complete sentences" is untested. Day 144 recalls sprinkle/pour/dump, which day 138 doesn't teach.
- items.csv:
  - s03-X81 needs_text yes -> no.
  - s03-X80v2 text_ref 31 -> 32 words.
  - A1-A20 (3.2) path -> paper; A6/A7 stay pointing.
  - s03-A3 "seasons" -> "generations".
  - Optional: s03-A55 "bleed" -> "deed"; don't reuse "edible" in s03-A48.
  - 3.11: RI.2.3 rows for 113 and 114 plus the days.csv codes. P1 prompts A78, A79, A79b need rows for 114 and 115.
  - s04-X143v2 text_ref paragraphs 5-6, not 6-7 (the strips stop at "Water gently").
  - Optional: X128bv2 shows its answer on the picture card (L197 class); XF125 and the X125 picture pair.
  - "does (oe)" A58/A59 are still missing on 4.2 days 124-125.
  - Exit leaks: XF148 "comical", XF151 "marvelous" and XF152 "crocus" appear in texts read before the exit.
  - (SOFT) XF133 "robin" is not a cycle 22 pattern.
- materials.csv:
  - "blank flower diagram" per child.
  - 3.5: bat chart 3 rows; sort cards per group; mining bee photo used_days add 92.
  - Optional 3.4: cycle 15 sort cards per group of five.
  - 3.6: the reserved photo needs a home copy.
  - 3.11: the task-sheets row lists 3 tasks, but the piece has 4.
  - Line 274 used_days "121 122 123".
  - "editing checklist (day 141)" add 142.
  - 4.3: two rows (burn-reads r/sec-…-4.3.md).
  - 4.2: add a "cave" picture row; remove the duplicate dictionary-page row.
  - "per" and the dictionary page (4.8-4.10).
- ela-texts.csv and texts:
  - The Label for the Bin first reading is day 104, not 103 (ela-texts.csv and the cr18 file).
  - g2-u3-tp13 dictation line: waddle, cable, "I guess one table is little".
  - g2-u3-mira.md 74 -> 64 words.
  - g2-u3-cr19.md: Dawn in the Garden is day 109, not 108.
  - g2-u3-bats header 55 -> 45.
  - g2-u4-oral.md: oral days 119-123, not 120-123.
  - Text headers' first-reading days are off by one (cr22 129 not 130; cr23 134 not 135; cr24 139 not 140).
- errors/handbacks/wrongs:
  - The error R example is inverted (3.11).
  - Row E 5 min vs handbacks 3; AI 3 vs 5 (harmless).
  - handbacks row 107,108 AO -> Y or AN.
  - Optional 3.8: day values for B, Y, AN.
  - wrongs X124/X124b have stale cave/Owl/Mouse text.
  - errors.csv error O example (4.3).
  - Handbacks 150-151: "where".
- Write the cycle 17 reader (3.6). Optional: 3.7 days 99-101 have no word-review items.
- s03.md (PLAN):
  - The exits table rows 96-98 are stale. 113, 114 and 116 differ from items. 117 and 118 are picture-choice vs the spoken cards X117, X118, X118b.
  - Day 87 goal-map exit (lines 236, 263-265).
  - §7: day 74 timings and the exit table are stale. The day 84 window lacks the AL/AP group.
  - Days 75-77 have no plan block, and their error letters collide with the unit register.
  - Day 92 check table vs A29-A32.
  - X94F "hedge" is also a day 97 check word.
  - s03-X104 reuses day 103's moth case.
  - Day 83 check texts plus the answer sheet run over the 150-word cap.
  - 3.11 after-class marking is well over 20 min.
- s04.md (PLAN):
  - U3 exits hear six children in 5 min, but the days hear all 30 in 12 (4.2, 4.4).
  - Row 125 vs items.
  - s04.md:411-412 E135/E136 vs items.
  - s04.md:413 E138 seed/place/toss vs items tub/set/tossed.
  - U3 rows 147/148.
  - At home 15-30 vs 35.
- Unit 4 (PLAN/SCOPE): Wright edition 1882 vs 1888. The day 119 10-min culture bridge doesn't fit (days.csv, scope-and-sequence).

### ELA grade 3
- s03-A40 key ("lets readers notice smaller changes") is set in s03.md:156 and u03-9.md. Fix the plan, then the item.
- d049.md, u02-3.md:103 and skills-sequence.csv:36 quote g3-u2-03 para 8 as "Then, all at once, Kikker had an idea…". The text says "That gave him an idea." (s02-P49-81).
- Day 136 exit (women): the s04.md exit table (lines 426-428), field 2 "(women)" and the ela-texts.csv m136 note don't match items X134-X136.
- 2.9: s02.md row 283 hopping vs beetle.
- 17 pre-existing lesson_course fails:
  - Day 38 and day 156 parts.
  - Materials days 60 and 68-70.
  - Copied exits on days 109 and 110.
  - s04-A49..A57 are missing from the day 154 page.

### ELA grade 4
- Gate orphans: u01-2/companions.md and tray.md are listed in no day's leans_on (u01-2 days 5-9 have empty leans_on). Add them to d005-d009 leans_on, or delete them if they were unused after R2.
- skills-sequence.csv:
  - Rows 97, 100, 101 put exit words inside the guided words (projector/project, object/objected, auditorium/auditoriums).
  - Rows 81, 82, 84 preview later targets (structures, constructs, support). A99a and A99g are near-duplicates.
  - Row 120 "report" shows the base of a ticket word (suggest "retelling").
  - Rows 132 (visiting), 133 (transform), 134 (scribble/subscription) and 138/140/141 put practice words beside ticket words.
- days.csv:
  - Rows 1-4 opens_min 33 vs plan 30.
  - check_min part names are legacy on days 5-8, 23-26 and 37.
  - Rows 122, 132, 134: the 1-min Skills warm-up clashes with the 1-min handback.
  - Rows 143-144 list F1-aspects/F1-sources (day 146 items).
  - Row 154 shows should be s04-R154-register, not J1-register.
  - Notes (SOFT):
    - Day 4 says the last five screened readers are heard "in Word work", but d004 hears them in Partner rereading; it also keeps "15 minutes partner rereading … rotating group".
    - Day 38: "during independent work" -> "in the first five Word work minutes".
    - Day 32 dropped g4-u1-07 from Reads, but the warm-up rereads the Williams profile paragraph 2 (add it back).
    - Many rows say "15 minutes partner rereading" while check_min gives 9 or 12.
- items.csv:
  - s03-P113-show says "two lakes"; the text says two routes.
  - s03-X113-phrase "smaller stream" is unsupported.
  - s03-A115-word quotes "a second Heracles", which is not in c115.
  - s01-X06c stem asks about words not in the commentary.
- wrongs.csv: the s01-P14-7 sample differs from items. Code "x" is used for P14-6, P14-7 and K14-1.
- ledger.csv line 1122 (u04-3, day 132, s04-X132) describes the old selection.
- g4-u3-07 should add day 133.
- texts/g4-u4-01.md Reading notes need an exception: installment 10 releases the whole episode at the exit.
- materials.csv: day 19 quote strips are a single teacher display copy; materials still lists a student handout that is collected.
- d014 does not mention returning the day 12 word rows (handbacks 12->14 has 0 min).
- Quote damage: u01-2/choice-key-01.md:22 (held).
- PLAN:
  - s03 §4 row 81 names the 1825 card (day 82's); use 1808/1816/April 1817.
  - s03.md lines 318, 320, 325 are stale vs items v2 (X92-effect key, X93-progressive key, X96-detail stem).
  - u01-4.md §5 has children inspect the sign on day 15, but the day 14 items do it on day 14. §6 short spans of 20-35 words vs day 14 Partners reading of ~105 words.
  - s04.md budget rows 125-128 are out of step with days.csv. s04.md lines 80-82: the 60-min split for days 148-150 vs days.csv.
  - Regenerate the s01-s04 Day lists. s03 notes differ on 32 of 39 rows, and day 81 lacks RI.4.2.
- **Skills-engine migration (one coordinated job, then one read pass).** frame.md moved to the skills engine on 2026-12-15. These still use the old split:
  - scope-and-sequence.md:56: old 10-min long words, MWF 20 min reading/conferences, TTh 5-min grammar + 15 partner rereading, 10-min spelling, 15-child screen windows.
  - scope-and-sequence.md:198 (1t/1u).
  - s02.md:90 (check-day skills minutes).
  - 31 files under docs/courses/english-language-arts-grade-4/ (most section plans u01-1 to u04-7).

  Model the job on ELA5's skills section plans.

### ELA grade 5
- frame.md:51-52 "a check every few weeks" contradicts the engine sentence at line 12. Fix it and read.
- Article 13 printed text has "state" lowercase; the official text has "State".
- UK spellings: frame.md licence, g5-u1-02 colour, practises in s01-s04 (L126 class).
- Unit 1:
  - skills-sequence.csv rows 23/26/27 list unofficial/impartial/inequality, where the ledger and days use unprofessional/impersonal/irregularity.
  - Days 36/37 together_words and day 37 dictation_words still say "spectator", which s01 38G bars (replacements in burn-reads r/e5d/sec-…-1.7.md).
  - handbacks s01-X32 -> "Share day 34's ten-minute Return."
  - Optional: s01-X24 answer "helps only the city" -> "helps the city".
  - days.csv day 41 shows lists s01-A41E2 twice. The day 39 note says 15 min partner rereading vs check_min 7.
  - Unit 1 key prep failed (see D).
- Unit 2:
  - skills-sequence day 52 exit_spell/exit_split vs X52S1/X52S2.
  - X43d key: "bend and viewing angle", not "landmarks".
  - X47b stem is vague. X52b could name the Rio Abajo work.
  - s02-A58A2 stem names the trust concept.
  - d054 Response retry has no printed side 2 prompt.
  - days.csv row 60 opens/opens_min names the Skills Words block (9), unlike the other rows.
  - handbacks X60 is labeled error AE, but wrongs s02-X60 is a misquote sample (Y in the plan table).
  - g5-u2-canopy-model.md:44: the use note should release the pacing sentence on day 66 and the P66R1 use.
  - 79A names share and attach, but items.csv has only comment, reply and save.
  - Optional A80L2/L3 wording: "original connected reading" -> "first"; "original dictation" -> "day 75".
  - Rebuild the build/lessons day 75 cards (they still say "regionality").
  - Gate (2026-12-20):
    - 44 "end item not on student page" lines, 32 of them on u02-9 d080 (s02-A80*), the rest in u02-7..9. Readers of 2.7-2.9 to fix the day 80 lines.
    - u02-2 cold-a-responses and u02-4 cold-c-responses print 3 sides.
- Unit 3:
  - days.csv 89 shows should be "s03-X89 s03-X89a s03-A95A". Day 104 shows "logical order = none". The notes for 102-105 are tripled.
  - The X94a stems block says Half slip (data: Exit box).
  - A95A/A95B keys overlap. The A95B2 id collides with the B2 passage.
  - wrongs s03-A101C2: error C, not I.
  - X100b could accept quote marks.
  - Add handbacks row `106,107,s03-X106,Return,0,P`.
  - s03:260-261 day 105/106 response wording differs from items.
  - Exit stems X98/X98a/X104/X105 were shortened for print fit (keys unchanged; check them).
  - s03.md:218 D2 punctuation.
- Unit 4:
  - **needs_text rows with empty text_id:** s04-A146A, X145, X147, X148, X149. They need ela-texts.csv rows and texts files. Proposed ids, untested: g5-u4-supply-145, g5-u4-pavement-147, g5-u4-refill-148, g5-u4-dishes-149, g5-u4-print-146, g5-u4-search-146.
  - days.csv shows 125/128 list s04-A146 items; 142 shows lists A144A/B and A153C/D.
  - s04-A152H stem and visual-response-152 -> "How does one picture detail add to the passage's meaning, tone or beauty?" (change both together).
  - Optional: X119a key "invitation" vs 05:90 "brought her into his training program". The day 135 sealed alternate "miscalculation" was already read on day 81.
  - wrongs s04-X136 M nearly restates the key's metaphor.
  - 144b answer lacks the stated difference.
  - The days.csv "light" mark vs the 105-min after-class budget.
  - s04-P156-1 needs a day 157 handback row.
  - texts/g5-u4-03.md:124: the picture 4 description uses the key words "muted"/"repeated".
  - PLAN:
    - s04.md:79-80: the 135a/b Meets examples use day 129's rain barrel, not bulletin-board pockets.
    - s04:228: prose check in the 141 rotation vs the days' Choice reading.
    - s04:280 asks the 155 exit for written refinement, but X155B is spoken. s04:279 vs X154.
    - Marking load (A1).
  - Unchecked claim: research-145 "$25,000 / trail or helicopter".

### ELA grade 6
- The u4-u6 skeletons waited on the coursegen order (B3); cleared by hand. No data notes.

### Science 4 / 5
- sci4: C-E74-create asks for one code, but days.csv row 74 says two. s04-P73-change answer text vs d073.
- sci4 days.csv rows 36 and 39 (soft): heat reset; whole-class viewing.
- sci4 s06.md (PLAN): item 2 still has the "loud bang" clause. Field 10 says the otter detail is unsourced, but sources.csv U6-otter covers it.
- sci5: s02-P41-D/-F/-G/-H stems state their own answers. The s02-P41-K stem omits the rabbits its key names.
- sci5 s04 field 7 (PLAN): retry 20 vs days.csv 15+5. The day 81 exit uses practice rows, but the days.csv exit lists R81.

### Science 6
- wrongs.csv s04-P106 has the error "x". ledger.csv:263 case-100 jumps "3 m" where 4 cm × 20 years is 80 cm.
- errors.csv row 4,O puts the O repair on day 102; the u04-3 plan says day 104.
- s04 field 10 cites a Chinese-language regional bulletin for the Everest figures; prefer an English source.
- PLAN: the s04 cap of 24 per adult vs a class of ~30 puts days 98, 99 and 111 on the paper path.
- s05.md:120: the day 134 observation names ~MS-ETS1-1/-2 with no item row yet (recheck after 5.5's items). s05 field 4 day 117 minutes vs days.csv check_min.
- s05 field 5 has no day 133 row (optional).
- Day 111 assess could be "observe" (SCOPE).
- Ripple: once 5.5 is written, day 133 needs a record scored later (assess=observe).
- SOFT:
  - Days 116/128 don't name retrieval ids (no sci6 day does).
  - The scope s5-design-test row lists only day 18.
  - The assessment prose doesn't name day 133.
  - The unit 4 retrieval table lists only day 94, but scope names 8 more.
  - Unit 5 item 1 pulse-storage question has no wording or answer.

### Science 7
- **Day 13 kind (lead decision, PLAN).** days.csv and s01.md:213 call it Check, but u01-3 owns no unit assessment items (P13-1 is practice), so daycheck fails. Lean: kind -> Application in days.csv and the s01 days table, plus an s01 delta.
- PLAN, same pass: s01 and s01-E3 should mark the 142.6 g / 141.9 g flexible-apparatus readings as idealized, as days 20-23 now do.
- materials used_days:
  - "Which records conflict?" 11 14.
  - "Claim and evidence for day 12" 12 14.
  - "Water, singles and pair" 10 11 14.
  - Add 23 to: Groups and repeating patterns; What remained after fizzing?; record card N1; mass record cards; What we saw in open cups; Which records conflict?
- s01-X17 stem differs from the s01 field 5 wording.
- Optional: one goggle-wipe set for the class. d003:33 add "until day 8" to "wipe it up and tell the teacher".
- s02-X27 answer/samples: "A and B both read 21 °C at the start and at minute 10".
- s02 PLAN:
  - Codex-proposed edits at s02.md lines 32, 79 and 136 are unchecked.
  - Gloves: s02:134 and scope-and-sequence:171 allow 120, but 10 handlers plus the teacher over 6 wet days need 132.
  - scope-and-sequence:25,107 omit day 30 for MS-ETS1-4.
- Unit 1 balance budget.
- science-grade-7 scope-proposals.csv on main (5 rows): C0.

### Social studies K / 2 / 3 / 5
- SSK d059 lacks maker, time and purpose.
- SS2 Angel Island wording (A9).
- **SS3 missing exits:** days 48, 66, 68 and 118 fail "no exit question" / "shows names no exit". Each real exit needs an items.csv row, wrongs.csv rows, a handbacks.csv row (N -> N+1), the slip in the day page, key-pages.csv and the days.csv shows link. Do it as one pass with a re-read of 5.8 and those days' sections, or resolve it with A3.
- SS5 data:
  - days.csv row 91 retrieves ss4-trade-north-america, but no items.csv row matches (suggest s06-P91-trade).
  - P90 key wording ("equipment… or lessons").
  - Day 59 has no exit question (Respond-day pattern, as days 14, 26 and 43; see A3).
  - items.csv X3b and X6b need check=exit plus key-pages.csv rows.
  - Days 14 and 43 have no exit item: set check=exit on s01-R14a-i or s02-R1a/b, R2, and on s03-R43a/b or s03-F43-*.
  - s01-R3-2 stem needs a real sentence.
  - Add an R6 item for error C and reword R6-2 (its stem gives the answer).
  - The days.csv day 43 note says grade 4 has no money content (wrong per the frame).
  - From the Check days: u10-4.md:352 drop the "confirmation/U master" to-make line. ledger.csv rows 322-330 (u04-4) have a blank day (packet/marking rows day 58, the 59 rows day 59). items s04-Q3 key states the unconfirmed Bay of Quinte detail as fact. The days.csv day 58 note lacks the Bay rule. Ledger line 941's blank-day planned row duplicates the 159 row at 1662 (retire it).
  - Quote damage: u07-3 d105-d107 and u09-4 d136 (on main, held).
  - Regenerate the day lists (the sensitivity note is missing).
- SS5 plans: day 14 has no display sort. The day 43 plan and the unit plan disagree on pairs vs alone for the repair.

### World Geography & Ancient Civilizations I (WGAC-I)
- items.csv:
  - s01-X8b is check=practice, but day 8 prints it as part of the exit; make it exit if both E8 questions count.
  - s04-X41c check practice -> exit (n=3). Add it to days.csv day 41 shows, then re-check 4.1.
  - s03-X55a stem -> "What settlement question follows from the limited outcome this reply confirms? Include the outcome in your question."
  - s03-X55b stem -> "Use the West gate caption. How far does this evidence reach?"
  - Optional: s05-P58-10 painting question plus a wrongs K row (rows in burn-reads r/wg51/sec-…-5.1.md lines 18-19).
- handbacks.csv:
  - Add error J to the 21->22 row (d022 uses J).
  - Rows 127-132 give one error letter each, while the plan and wrongs route more.
  - `65,66,s05-R65,own,0,V` -> `65,65,s05-R65,Together,0,V`.
- wrongs: line 521 s05-P63-2 T -> x; line 522 s05-P63-3 AD -> x.
- days.csv:
  - Day 32 goal "nearly empty deserts" -> "dense river valleys beside lower-density dry areas".
  - Row 34 goal "water or energy" vs the plan and exits, which are water only.
- sources.csv:
  - Add day 63 to 66G5ril.days.
  - 61G5nu rights are "paraphrase only", but held-61 prints one attributed quotation (check).
  - held-65/67 credit "Egypt Museum" (a website); the objects are Met 26.3.231 and 2002.8.
  - The Met 15.5.1 date was not rechecked (429).
- s03.md (PLAN): lines 73, 74, 146 kilometres/millimetres -> US spelling. s03.md:62 Gray Earth "version 3.2.0" vs sources.csv 30G58 and credit 2.0.0.
- s04.md:133 says "five forms", but s04-X44b lists four.
- u04-1 channels.md:7 "Key:" -> "Map key:" (or B13).
- s05 PLAN:
  - s05:30 doesn't mention the day 155 return (that is WGAC2).
  - Error A says "ten minutes", but the repair fits ~7.5.
  - s05:80: repairs run inside On your own.
  - s05:98 day 64: the aim is named both "language-teaching" and "preservation". The exit compares Meroe with Egypt, but the card has no Egypt evidence and reuses the taught case. Suggested X64: "Two columns. What does each column support in its own time? Then compare Meroe's economy with Egypt's."
  - Unit 5 delta SOFTs, including the H caption hinting items 3.3/8.
- Older gate lines: 17 u05-4 orphans; 11 materials rows for days 40-50; unit 3 day jump 38->55.
- SOFT: owner cells in s01/s02 run into their print notes. s02.md:118 day 18 exit shape says "storage sequence", but the exit is a basket record.

### SEL K-2
- s03.md day 28 and the goal map say "ribbon"; the plan, items and days.csv say "paper spirals".
- s04.md goal-map day 35 example "Would you like to draw?" conflicts with X35; suggest "Do you like chalk paths?".
- materials.csv: the "Story time" note and the rug.md teacher_note list voices in the old order; match the u05-1 rug order. u06 practice booth sets go per student, not per pair.
- s05.md field 10 sources don't match sources.csv.
- handbacks.csv 18->20 and 19->20 return minutes. Add error letter N (mad for a smile, 3a).
- u02-1/record.md "hear one pair per spoken exit round" is stale. items s02-X17a-d path "paper". The d012-d014 print lines still say "paired exits".
- Day 9 retrieves k-rel-talk-listen (the lane had it; main is blank; scope-and-sequence.md:27 says "optional review"). SCOPE.
- days.csv row 50 lists X50a-k as the exit, but the plan and day run them in On your own as an unscored retry.
- u06 (6.3): optional X64b steps add "Not the split the card already shows". The s06 field 6 register stops at I, while items use J and K (errors.csv adds). 21 SOFTs with exact fixes are in the 6.3 final report (for example, d061 paper blind is not in materials; post2/d064 "cloth" vs the plan's "sack").
- 7.1: items s07-E1/E4/E5 (lines 300, 303, 304) and X72a-d carry unit 7.1, but s07 assigns them to 7.2. PLAN: §2 "needs a path" vs days/s07-P65-3 "side". §8 day 67 split 4/2/9/2/3 vs days.csv 5/1/5/4/5. 10 final-read SOFTs (for example, d066:37 "Show: fingers" has no mapping; d067 scissors vs precut strips).

### CTE (6-8 and 9-12)
- **Prints first:** sources.csv U7S10 and U7S11 rights CC BY 4.0, source organization "O*NET, US Department of Labor, Employment and Training Administration" (not "paraphrase only").
- errors.csv:
  - Row 25 (S) -> "12, I picked a desk / I checked its size before picking it".
  - Row N and u01-1.md line 115: "old count".
- materials.csv:
  - Record the 2026-2027 school year on the data sheets.
  - "Seven routes sheet" used_days "41" -> "41 86"; add the sheet to d086 materials and print.
- items.csv s05-X62 and s01-X7: add "Invented for practice" labels.
- days.csv day 40 note "school days 3 to 25" -> "13 to 25", and the ledger.csv u03-1 day 40 note.
- d068: 683 words vs the 675 teacher-page cap (daycheck FAIL). Trim it, then re-read.
- d046: the administrator profile says employers "require" a certificate; the source says "some certificate routes".
- Bloomer is the day 73 exit strip, but s06 field 10 lists him for day 79.
- PLAN:
  - s02 field 7 says four minutes per group for day 30; it is three now.
  - s02.md:147 hands-up wording.
  - s07 field 10 dates the rights and disability reads December 10, 2026; rights.md and access.md say December 14.
- SOFT:
  - s01-Q7 stem vs the field 5 Q7 look-fors.
  - s06 day 82 minutes vs handbacks X81 five-minute repair.
  - Education has no sourced worker from a seldom-represented group.
  - s05 folded budgets carry no minutes for returns and repairs.
  - s03 item 8 could print "two semesters a year".
  - The frame's 230-page print estimate needs a recount.
  - d008:37 reads the common pair as optional.
  - d091 quotes only column A trail counts.
  - d062:112 has no bar space in bike.md.
  - d065:35 uses error H outside the plan's register.
- Apply in one pass with a unit plan re-read, together with the PE notes.

### Health K-2
- items.csv s03-X15c check "practice" -> "exit".
- wrongs.csv: add s04-E8b (favorite color, error H) and s05-E1b ("The visitor who waves every day.", error B).
- errors.csv B -> "familiar adult who has not shown help (the waving visitor or the adult who asked for secrecy)".
- materials.csv: a row folder for 5.1. Day 21 materials omit the figures.
- u10:
  - errors.csv row 10 D has an unquoted comma (9 fields).
  - materials "Unit 10 retry" should say the leader and the office adult have separate printed lines.
  - s10.md field 7 says missed steps return on day 56, but handbacks rows 52-56 route a private return before day 53 and then on day 56 (change field 7; needs a delta read).
- PLAN:
  - s05.md minutes differ from days.csv. The scope's "most frequent missed step" rule vs the s05 single-item tally.
  - Course-level days 27-28 need real 20-minute cuts; day 26's short slot uses 17 of 20.
  - s07: the day 37 minute split differs from days.csv; item 7 wording differs from the s07-E7 stem; the 7.1 header says days 33-38, but days 39-40 exist; the 7.1 rehearsal engine has no stated reason.
- Day 18 side-table minutes -> L209 (F).

### Physical education K-2
- errors.csv E, wrongs s04-P39-1 and X42c say "switches silently"; the plan says "with no offer by words, sign or aid".
- The s04 error register stops at H. errors.csv J ("counts a miss as contact") is narrower than items ("wrong tally").
- days.csv day 45 shows needs "not yet seen" (the only daycheck FAIL).
- The 20-to-25-minute rule leaves days 40 and 41 over.
- SCOPE: DATA jobs 058/062 added skills/assess on days 65, 74, 78, 79 and 88 (k-share-space, k-jump-land, observe), which were restored to main. Days 99 and 101 skills: the lane proposed k-equ… twice. Review both in the scope pass.
- Optional:
  - wrongs s09-X92 note.
  - The 9.1 plan line 296 sources are missing from sources.csv.
  - d014-d023 materials mix curly and straight apostrophes in "arm's".
- The PE tree maps day 20 under 3.1, but it was read against u02-1.

### Library K-2
- K: the s03 field 5 day 17 10-min drawing block can't hold the visits and replays (needs 780 s). The s03 field 7 day 19 allocation and the s02 field 7 day 12 split (3/10/9/3) disagree with days.csv check_min (3/5/5/5/5/2). Scope has no workable shorter path for days 17 and 19.
- The library explicit engine has no Set-up part.
- G1:
  - s01 field 6: error D wording disagrees with wrongs; the new error letter G belongs there.
  - No 20-min path on days 2-3; the frame says 19 min, but the days are 25; day 5 overhead.
  - s03: the day 18 minute list omits the 5-min Return; no shorter path.
  - s04 field 5 needs the one-sentence quiet-work note.
  - u04-1: the day 21 warm-up has no every-child retrieval; the day 22 Groups part has no regroup time; day 27's last 3 min are overloaded.
- G2 u01:
  - materials know-and-wonder sheet used_days 2 4 6.
  - days.csv day 3 note "six alone, then four partner".
  - errors.csv B "yellow border" -> "yellow petals".
  - items s01-X4 and X6e carry AASL.IV.A.2 and part "choice" on a map-position item.
  - days.csv shows maps days 1-4 to the day 5 end items E1a-E5.

### ELD K-2
- errors.csv row 107: "Its lip is flat" -> "The lip touches the floor".
- items s06-X148 still says "crossing the plain link".
- days.csv:
  - Day 139 codes: add WIDA.ELD-MA.K.Inform.Expressive (SCOPE).
  - Row 116 "works at" vs the unit text "works in" (scope column? check).
  - Row 138: On your own is 5 min, under the 6-min floor. Suggested check_min: Groups Return 3; Groups Repair 14; On your own 6; Exit ticket 7 (the page changes with it).
- wrongs letters for E92, E95, E106a. Handbacks row 167. handbacks row 61->80 leaves day 80 with a stale "Use day 61's retry notes"; drop it.
- Day 113 materials need cart and bench pictures. Unit 4 has no practice rows. DEFAULTS.md:10 vs the sampled exits.
- PLAN:
  - Spoken exits hear 2-6 of 30 children vs ENGINES.md:77-78 (fix the 4.1 and 7.1 section plans and items).
  - s05 says vote frames go "after 125", but the plan and d125 say "end vote frames here".
  - s02.md line 102 "mitten" -> "wristband".
  - u08-1.md line 366 "first five minutes" for work that sums to six.
  - The 20-minute paths and the folds of days 173 and 178 need layer-above decisions.
- Delete the 22 stray tracked .tmp files in docs/reviews/english-language-development-grades-k-to-2/ on lane/eld.

### Computer science K-2
- K:
  - items s01-E3a stem "Circle the animal?s group." prints a broken apostrophe on d005; suggest "Circle where the animal goes."
  - P3a-d answers ("post", "keep back") differ from the printed headings.
  - "enlarging" wording in the E1b/E1d/P1b/P1d keys.
  - s01.md day 3 goal row says "shared-device scene", but interrupt.md shows no device.
  - s02-P10-2 wrong sample "Lift the flat label for ridges.": "flat" -> "smooth".
  - Quote damage: u02-1 d012, d013, key-midyear.md.
  - 3.1:
    - handbacks row 92 note "Nose and last card 2, nearer goal 3".
    - errors row I sync with the new day 20 repair.
    - items X20d wording.
    - item-reads hashes are stale.
    - Day 21: 12 min holds 18 turns at 40 s with no change-over.
    - The 20-25 min path can't hold days 20/22.
  - 4.1: day 26 materials pencils; s04 has no 20-min path; the CSTA credit line is course-wide.
  - 5.1: the s05-R1b path is spoken; the 20-min path on days 31/32 is untested.
- G1:
  - s01.md:43 day 4 "5 and 2" vs the ledger "4 and 3".
  - Day 3 On your own ~5 min vs the 6-min floor (s01.md:99, scope).
  - ledger.csv row 175.
  - s02 "pond" -> "log".
  - s02 field 7: the 25-min path.
  - **Sign-out recall:** errors 4,H (sign-out) is tested at year end (key-year.md, key-retry.md, u04-1.md field 6 item 6), but no unit 4 day (23-26) teaches it, and the example day 28 fails daycheck. Add a short sign-out recall to a unit 4 day (day 26 lacks it), or drop it from the check.
  - s04.md:268 "Day 28, 25 minutes" vs days.csv 30.
  - days.csv row 29 shows cites day 31 items.
  - The s05 "2003 HUB" source is not in sources.csv.
- G2: s01 sections 6 and 7 omit errors I and J. The engines table code and project rows lack Clean-up (dayshape flags days 8 and 9).

---

## D. Unread / held work

1. **Math2 6.5 (day 110).** Written (d110.md, job 064). It waits for a Claude delta read of 6.5 (Lemay: about a day; no budget now).
2. **ELA4 days 157-158 (Check days).** No page and no queued job (the CHECKS jobs covered only math2 90-92/144-147). They need a writing job, then a read.
3. ~~**ELA5 days 75-76.**~~ Written on lane/ela (grade 5 has all 160 day pages there, 2026-12-21); confirm their read when lane/ela lands.
4. **ELA2 g2-u4-04.** The text is still a placeholder (Lizard play). Day 124 promises a Japanese folktale, its reserved exit lines and a 10-min cultural introduction. Write them plus a sensitivity read, re-read 4.2 days 123-125 (filed FAIL), and re-check day 131 (4.4, passed on the placeholder). This also touches L58.
5. ~~**SS5 days 58 and 159 (Check pages).**~~ On lane/social-studies (grade 5 has all 160 day pages there). The Check-day read findings are in C.
6. **SS3 days 48, 66, 68, 118.** Real exits are unwritten (C, or A3).
7. **CS1 days 30 and 32.** No pages yet (lane writes).
8. **CS K u02-1 d012, d013, key-midyear.md.** From lane job 09c32191e (12-15). Unread, with quote damage.
9. **ELA5 skills ela-texts rows.** `_scratch/l87/texts-out/english-language-arts-grade-5-skills.csv` was not found. Find or regenerate the rows, then read them. The 49 gate orphan lines clear once the skills section plans link them.
10. **ELA5 unit 1 key prep failed.** It was left for the key loop, and delta re-checks follow.
11. **Science 7 days 10-23.** daycheck FAILs in sections after 1.1 were noted as unread on 12-19. Sections 2.1/2.2 were read on 12-21; section 1.4 was read and merged into lane/science on 12-21 (ad742ed8d); confirm 1.2 and 1.3.
12. **ELA6.** The lane was reading grade 6 unit plans 1-4 at the stop. The u4-u6 skeletons (12 sections) were cleared by hand.
13. **Day pages to align when their day reads run:**
    - CTE 6-8: d005, d007, d008, d010, d012-d016 (1.1); d034, the d035 nine-meeting path, d038, d042, d043, d045 (3.1); and the 4.1-7.1 days whose pieces changed.
    - PE K-2: d028, d031-d033 (3.1); d037-d040, d042 (4.1); d047-d049 (5.1).
14. **Units flagged for reassessment** (lane `reassess-units.txt`):
    - CS K u1, u2
    - CTE 6-8 u1, u2
    - ELA4 u1, u2
    - ELD K-2 u1, u2
    - Health K-2 u1, u2
    - Library K u1, u2
    - Math2 u2
    - Math1 u8
    - PE K-2 u1, u2
    - Science 6 u1, u2
    - SEL K-2 u1
    - SS5 u4, u5, u6
15. **Grade-close retool stops not done** (lane `retool-later.txt`; each needs browser checks, `gate --record`, the grade report, `pass_marks.py add`, a `spacing.py` read and a `day_version.py` grade-read):
    - Math K, Math1, Math2.
    - ELA4, ELA5.
    - Science 6.
    - SS4, SS5.
    - CS K, CS1.
    - Library K, Library 1.
    - CTE 6-8.
    - CTE 9-12 subject close: run `python -X utf8 scripts/ledger.py recheck cte`, then add the later.csv row and the token report.
16. **ELA lane SKIP holds grade 3** (runbook leftover). Decide whether to lift it.
17. **Re-reads owed after the post-burn plan-fixes.** Every C item tagged PLAN needs a delta read (burn-reads re-reads what PLAN-FIX jobs change).

---

## E. Recurring patterns worth a rubric or brief rule

1. **Teacher marking load over any budget.** 10 hits in 4 courses:
   - ELA5 (6): u03 107-110 (12 h), 3.9 (~300 min), day 140 (360), day 141 (450), days 150-153 (2,610), days 155-156 (324).
   - ELA2 3.11.
   - Math3 (2): day 88 (~100 min); day 132 (40 min for ~51 boxes per child, too low).
   - ELA5 "light" mark vs the 105-min budget.

   Rule: a per-day after-class marking cap in the rubric and the section-plan brief, computed (boxes × seconds × 30), plus a dayshape check.
2. **Plans and printed pieces lag items.csv after key prep or fix passes.** Seen in 13+ courses: math1, math2 (s05, s06, u07, u08, s09; u9 had 10 FIRMs), math3, ELA1, ELA2, ELA3, ELA4, ELA5, sci4, SEL, CTE, PE, CS. Rule: a key-prep or fix job that edits items must grep the section and unit plans and the pieces for the old wording, or a lint that diffs the plan exit tables against items.csv.
3. **days.csv `shows` lists another day's items.** 9 courses, 30+ rows: math2, math3, ELA2, ELA4, ELA5, CS1, Library 2, SS5, WGAC-I. Rule: daycheck fails when a shows item's day ≠ the row's day.
4. **Exit problems.** About 25 hits:
   - **No exit on Respond, readiness or rehearsal days:** 8 days (SS5 14/43/59, SS3 48/66/68/118, ELA4 37); see A3.
   - **Exit items marked check=practice but printed as exits:** 6 (WGAC-I X8b, X41c; SS5 X3b, X6b; Health X15c; SEL day 50 in reverse).
   - **Exit words leaked earlier:** 5 (ELA4 rows 97/100/101 and 81-84; ELA2 XF148/151/152; ELA1 day 107 Heron; ELA5 day 135 "miscalculation"; ELA1 reserved paragraph on day 124).
   - **Exit or print overflow:** 6 (ELA5 44 "end item not on student page" lines; cold responses on 3 sides; ELA5 X98/X104/X105 shortened for fit; ELA2 day 83 over the 150-word cap; CTE d068 683/675 words; L172 class).
   - **ELA5 exit stems not printed at all:** days 70, 71, 73, 74.
5. **Spoken exits or side-table visits hear too few children.** 6 courses:
   - ELD: 2-6 of 30.
   - ELA2: 6 in 5 min.
   - Health day 18: 11 in class.
   - Library K day 17: needs 780 s.
   - CS K day 21: 18 turns in 12 min.
   - SEL "one pair per round".

   Rule: a seconds-per-child × 30 check in the brief.
6. **Idle children and thin independent time during small-group or rotation.** 5 hits:
   - Math3 3.3: four days at 5-13 min.
   - Math2 u1 days 12-16: 8-12 vs 15 floor.
   - ELD day 138: 5 vs 6.
   - CS1 day 3: ~5 vs 6.
   - Library G1 day 22: no regroup.

   Rule: name what non-group children do, with a minute floor, in the rotation brief.
7. **Grade 1 same-day decodable exits.** Ruled OK; write the rule into the exit spec so readers stop flagging it.
8. **Quote damage ("?" for curly quotes) in Codex output.** 5 locations, about 11 files:
   - CS K: d012, d013, key-midyear, items E3a.
   - ELA4: choice-key-01.
   - SS5: d105-107, d136.
   - ELA5: d118-120 (fixed).

   Rule: a gate or lint line (B15) plus a one-time sweep of all Codex-written days.
9. **Unit-plan error register missing letters the data uses.** 8 hits:
   - PE s04 stops at H.
   - SEL s06 stops at I; SEL s03 lacks K (L205).
   - Math3 s03 lacks G and H; s04 lacks J.
   - CS2 lacks I and J.
   - Library G1 lacks G.
   - Letter "x" outside the register: math3 u1, ELA4, sci6.

   Rule: a lint that checks wrongs/handbacks letters ⊆ the plan register.
10. **Section-plan minute splits disagree with days.csv check_min.** About 12 hits: Library K days 12 and 19; Health s05 and s07; SEL day 67; Math3 day 6; CTE day 82; ELA4 148-150 and 125-128; Sci6 day 117; Sci5 retry; CS1 day 28. Rule: render the split from days.csv instead of restating it.
11. **No real 20-minute short path.** 7 courses: CS K (3 sections), CS1, Health days 26-28, Library K days 17/19 and G1 days 2-3, ELD days 173/178, PE days 40/41. This needs a layer-above decision on whether the short path is required for every day.
12. **Number or case reuse across practice, exit and assessment.** About 10 hits in math2 and math3 (P41-gap, P50, W38a, P33, P132-P140 set, P74-9, P137-2, P146-2, X55, d057). Rule: a reuse lint within a section, with UNIT-PLAN rule 4 (see L177).
13. **Item stem states its own answer.** 4 hits: sci5 P41-D/F/G/H, SS5 R6-2, ELA5 A58A2, ELA5 wrongs X136 M.
14. **Unverified or weak source claims.** 7 hits:
    - CTE: day 54 BLS; d046 "require".
    - ELA5: research-145 $25,000.
    - WGAC-I: Met 15.5.1; Gray Earth version; Egypt Museum credit.
    - Sci6: Chinese-language bulletin.
    - SS5: Bay of Quinte.

    The browser-check bucket is L101/L157.
15. **UK spellings.** biology, chemistry, physics, US history, ELA5, WGAC-I → L126.

---

## F. Already in later.csv (do not re-add)

| Parked note | L-id |
|---|---|
| Health K-2 s03 field 5 day 18 side-table visit 90 s; field 7 18 vs 19 visits | **L209** (duplicate) |
| Images: CS G1 1.1 S1 pictures identical, S2 keyboard above touchpad; Health u04-1 ride.md harness/belt panels; PE u04-1 tap.md/kick.md ball position | **L211** (end image pass) |
| UK spellings (biology s08/s09, chemistry s08, physics s06, US history s03-s09, ELA5 frame/g5-u1-02/s01-s04, WGAC-I s03) | **L126** |
| Math3 codes outside the day's codes (P22-1, P22-10, P23-2, P27-1, X26) and other code drift | **L183** |
| SEL K-2 unit 3 error K missing from s03 | **L205** (already there; the SEL "error N" note is separate) |
| ELA2 X128bv2 shows its answer on the picture card; any "student page shows answer" finding | **L197** (class) |
| ELA2 g2-u4-04 placeholder text and ELA5 new u04 texts ("to write" texts) | **L58** (partial; D4 and C-ELA5 keep the specifics) |
| ELA5 ela-texts rows (edition and rights for the new texts) | **L32** (when the rows are added) |
| Math2 unit 1 teacher-reader notes (overlaps A6 retrofit) | **L213** |
| Sources that refuse automated reads (CTE day 54 BLS, Met 429) | **L101 / L157** (browser-check class) |
| Printed sheets moving to more sides (ELA5 u03-8 check-d-response) | **L172**; the ELA5 u02-2/u02-4 3-side cold responses are new |
| Number reuse in math practice | **L177** (recheck number reuse) |
| SS5 D1.1 observation loose ends | **L210** (separate items; the SS5 notes in C are new) |
| Math2 unit 1/3/5 key-wording small faults | **L190 / L191 / L192** (the unit 5 "four comparison wrongs lack letters" note may belong in L192) |

Everything else in A-E is new; none of it is in later.csv yet.

---

## G. Carried from the 2026-12-16 HANDOFF "Known leftovers"

Moved here verbatim when HANDOFF was re-baselined on 2026-12-21; some may have been done by the burn, so check each before acting.

- ELA R2: grade 4 unit 2's reads all pass on branch `claude/ela4-r2` (lane/ela now points at it; days 74 to 77 and 80
  read 2026-12-17 on the PC, day 77 got exit s02-X77, day 80 exit sC-X80-source; days 78 and 79 are not written yet).
  Its new items s02-X77, s02-P77-spell1/2 and sC-X80-source and the changed sC-P80-story still need a blind key read;
  day 81 must hand back sC-X80-source. lane/ela cannot land yet: its unit 1 DATA jobs added skills rows that days 1 to 38 never use
  (ELA 4 gate lines 205 to 301), and unit 1's days need rewriting in the engine shape.
- ELD K to 2: the final reads' RIPPLE means sections u03-1, u04-1, u06-1, u10-1, u12-1 and u14-1 and their check
  days must follow the three-day talk-task schedule; days.csv check days 157, 203, 242, 292, 336, 449 and 477 miss
  carried talk codes. The ELD lane committed 22 unfinished `.md.tmp` read reports under
  docs/reviews/english-language-development-grades-k-to-2/: finish or remove them at its next run.
- PE and health K to 2 now use the kit's marks ("shown, shown with help, not yet seen") from the frame down to the
  unit plans; some sections and days still say "met, partly": align them at their next edit. PE days.csv day 229
  names three water rules health unit 13 lacks. PE unit plans 2 to 4 day tables are stale (`plan.py tables`).
- SEL K to 2 unit 3's error register skips K, which section 3.2 uses (later.csv L205; 3.2 itself green, PR #1681).
  Library grade 1 job 021: the draw passes after the u03 directions stopped reading the answer titles aloud; the
  wait is marked done, so the lane takes it up at its restart. Environmental Science unit 5's sensitivity read is
  applied (L68, PR #1682); its days get the same read when written (L206).
- Recipes and briefs: docs/pipeline/shared/curriculum/retrofit-reads/ and .../regreen-reads/ ([pipeline/shared/](../pipeline/shared/)).
- Lane costs and PC gotchas: [pipeline/LANE-NOTES.md](../pipeline/LANE-NOTES.md).
