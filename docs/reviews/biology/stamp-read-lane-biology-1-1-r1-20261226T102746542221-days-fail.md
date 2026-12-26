STATUS: FAIL
Line: days biology 1-3

I read all three days in order, including teacher, student and home instructions, their supporting pieces, every associated item and wrong-answer row, and the receiving day 4 handoff. The daily schedules and engine structures fit. Three day-level FIRMs remain. Day 1 has an unrecorded individual check, day 2 supplies the answer to its tissue check, and day 3 loses the required revision of the carried models. The earlier section findings are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u01-1/d001.md:39-43` | FIRM | lost | The required individual `Show: jot` asks which change might last longer and whether the claim is tentative. None of `s01-P1-1`, `s01-P1-2` or `s01-P1-3` asks that question. `LESSON-DAY.md:54-56,291-294` requires every student question to have an item row. This is the release check, and its response determines the day's group. | Add `s01-P1-4` for the prediction. Place its reference in Launch and on Side 1 after the pea observation. Accept either proposed duration when identified as tentative because the records have different time scales. Keep the teacher's scan and second attempt. |
| `courses/biology/u01-1/d002.md:42-44,120-124` | FIRM | key | Before `s01-P2-2` asks students to identify the tissue supporting recoil, the teacher says “Elastic tissue springs back as pressure falls.” The student page also supplies that exact fact immediately below the question. The answer can be copied to the same question, contrary to `AGENTS.md:110-112` and `LESSON-DAY.md:217`. | Model turning a dashed return arrow solid from the pressure observation without naming the tissue. Ask students to distinguish the responsible tissue from smooth muscle using observations A and B. Remove the printed answer at line 124 and explain the distinction after checking all marks. |
| `courses/biology/u01-1/d003.md:49-53,115-123` | FIRM | handoff | `s01.md:26` and `u01-1.md:42` require students to revise the system-model and structure-function views beside the originals on day 3. The page directs them to make a headed arm model, revise that new drawing and keep the practice page. It never returns them to either carried view. The item also leaves the levels required by `days.csv:4` and the section's writing look-fors implicit. | During the existing fifteen solo minutes, have students reopen the foldout, nest lining cells within tissue, organ and system, and revise the two original views beside their earlier marks. Label the water, nutrient and nerve routes and the tissue's job. Retain the missed-signal prediction. Name these revisions in `s01-P3-3` and the home task. |
| `courses/biology/u01-1/d001.md:29,63`, `d002.md:34` | SOFT | handoff | The family note travels home on the returned runner sheet. `materials.csv:4` expects that same sheet in the private folder for days 9 and 11. The later days have class copies, so the work remains possible, but the personal record can disappear. | Have students copy the family message or take the separate family note home while retaining the graph and light diagram. Alternatively, state when the sheet comes back and where it is filed. |
| `courses/biology/u01-1/d001.md:57-59` | SOFT | timing | The ten-minute independent block includes a vocabulary review and a supported annotation without reserving the minimum uninterrupted work for the group. The run has enough minutes, but the allocation is unclear. | Put the brief vocabulary reminder at the end of Together. Give everyone five minutes alone before drawing the support group for up to five minutes. The supported path then has 5 + 10 + 15 = 30 solo minutes across 150 minutes, exactly 20%. |
| `courses/biology/u01-1/d002.md:88,128-134` | SOFT | other | The teacher offers a carrier sentence frame, but the student page omits it. `LESSON-DAY.md:207-208` places teacher-page frames on the student page too. | Print “The ___ carries ___ from ___ to ___.” beneath the revision prompt. Keep the materials and message lines distinct. |
| `courses/biology/u01-1/d003.md:25-29` | SOFT | safety | The optional watering instructions name clearance, advance growth and handwashing. They omit the untreated-seed condition in `s01.md:119` and leave the washing supplies implicit. The teacher only handles established plants, with a pulse fallback. | Specify matched garden peas grown from untreated seed. Include soap, water and towels in the optional preparation list and include handwashing in the two-minute watering allowance. Choose pulse if that preparation cannot fit. |

**Counts: 3 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 1 | 2 |
| 2 | 1 | 1 |
| 3 | 1 | 1 |

**Data fixes for the lead:**

- `items.csv`, add `s01-P1-4`, stretch 1, unit 1.1, day 1, practice 4, MS-LS1-3, teacher judged, skill `bio-body-systems`. Stem “Which change might last longer, the runner's raised heart rate or the pea's reduced gas passage? Mark your prediction as tentative and explain why.” Accept either prediction with the missing common time scale as the reason for uncertainty. Add a corresponding `wrongs.csv` row with error `x` for treating the prediction as measured.
- `items.csv:31`, `s01-P3-3`, replace the stem with “Build a headed model of the lift. Nest lining cells, tissue, organ and system. Revise your first two foldout views to show the supply and message routes. Predict what a missed movement signal would change.” Add the nested levels and both evidence-based revisions to the look-fors and passing sample. Preserve error B.
- Apply the section report's transport and day 3 board-task changes. No change to the exit stems or their keyed scientific conclusions is required.

**For the layer above:** The section report identifies the readiness sequence and day 3 board check. No additional higher-layer change is required by these day findings.

**Checked / not checked:**

- Both required engine reports found no scoped fault. The biology frame check passed. The original lesson check encountered the read-only temporary-directory failure. Its text-only rerun and `lesson_course.py biology 1 3` reported zero scoped failures. Physical print fit remains unverified.
- **Day 1.** The graph retrieves axis reading at line 35. Launch checks every prediction and responds to confusion at lines 39-43. The first-day group comes from those jots. Everyone completes readiness and the handoff names both errors. The six parts total 5 + 10 + 10 + 5 + 10 + 10 = 50 minutes. The shortened path drops five partner minutes, leaving 45. The two readiness intervals are 5 + 5 = 10. Home totals 33 minutes.
- **Day 2.** The nesting retrieval, teacher response to every mark, readiness group and individual caption appear at lines 34-36, 40-44, 52-54 and 62. The check's answer exposure is reported above. The seven parts total 5 + 10 + 10 + 15 + 5 + 5 = 50 minutes **across six timed headings**. The 15-minute solo block reserves five for support and ten for everyone alone. The two volunteer turns use 2 × 1 = 2 of five Share minutes. Dropping Share leaves 45. Home totals 33 minutes.
- **Day 3.** The explicit explain phase opens with heart levels, uses the artery table, checks every lifted sheet, meets the E2 group and closes with a new written case. The six parts total 5 + 10 + 5 + 20 + 5 + 5 = 50 minutes. The supported group retains 20 − 5 = 15 solo minutes, exceeding the 13-minute explicit floor. Dropping Partners leaves 45. Home totals 34 minutes.
- Pre-positioned materials and simultaneous marks permit one-adult delivery. At five seconds per visible mark, 30 × 5 = 150 seconds, leaving 150 seconds in a five-minute check for directions and correction. This is a feasibility estimate, not observed classroom timing. Daily sorting at 30 × 20 seconds = 600 seconds, or ten minutes, matches the marking allocation. Owed work has ten supervised minutes before day 2 and five before days 3 and 4.
- Checked the content of both runner plots. Their six points match at 80, 120, 140, 120, 100 and 80 beats per minute. The intestine cutaway, light diagram and artery layers agree with their intended tasks. No student disclosure or compulsory movement occurs in these three lessons.

**Exit and check audit**

| Item | Where the required learning occurs | Where the answer was sought and result |
|---|---|---|
| `s01-R1` | Grade 7 `u03-1/d042.md:39` teaches the ordering relationship. `u03-5/d064.md:67` and `d066.md:44` reinforce the hierarchy. | Checked day 1 lines 35-59 and 105-148, the graph, light diagram, foldout, readiness master and panel. No solved mixed list. Appropriate unscored prerequisite check. |
| `s01-X1` | Grade 7 `u03-1/d046.md:117`, `u03-3/d055.md:56` and `u03-5/d066.md:54`, with `s03-P66-2`, establish absorption, blood transport and muscle delivery. | Checked both sides, the separate slip, lining cutaway, teacher talk and supporting pieces. The cutaway provides anatomy without the completed transport route. |
| `s01-R3` | Grade 7 `d046.md:117`, `d064.md:67-68` and `d066.md:54` establish tissue roles and interacting delivery systems. | Checked the cutaway, the preceding leg sketch, readiness master and family text. The student's preceding attempt supplies no official answer. The carrier still has to be explained. |
| `s01-P2-2` | Day 2 lines 42-44 and `artery.md:15-21` teach recoil and active contraction. | The teacher's statement and line 124 give the same tissue identification. FIRM above. |
| `s01-X2` | Day 1 lines 57-59 retrieve signals. Day 2 lines 42-54 and 112-118 teach tissue action, opening width and flow. | Checked the artery card, wall drawing, class revision and swimmer stem. The stem supplies timing. Students must connect signal, tightening, narrowing and closure. The swimmer caption is fresh. |
| `s01-P3-2` | Day 3 lines 39-41 teach absorption and onward delivery. | Lines 41 and 109 and `absorption.md:11` give the requested labels directly. Counted in the section report. |
| `s01-X3` | Day 2 lines 52-54 and day 3 lines 39-53, 109-117 teach absorption, circulation and use by working tissue. | Checked the absorption card, spoken model, arm task, board and fan stem. The new vessel sample requires application to the fan. The earlier model is ordinary daily teaching. No same-case answer was supplied. |

The source checks supporting these judgments are linked in the section report. The grade 8 light retrieval was also checked against `science-grade-8/u02-4/d042.md:48,62`. Day 4 `d004.md:25,35,51` receives E3, restores the blood link and provides additional support. No blind key read, classroom trial or rendered-image quality review was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:biology:1": {"courses/biology/u01-1/d001.md": "9c6d674544b7c5c7"}, "day:biology:2": {"courses/biology/u01-1/d002.md": "a94a3a7643a1a288"}, "day:biology:3": {"courses/biology/u01-1/d003.md": "148fae2f5a3fb381"}} -->
