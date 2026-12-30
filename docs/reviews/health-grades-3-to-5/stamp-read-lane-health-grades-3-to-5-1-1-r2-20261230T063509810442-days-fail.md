STATUS: FAIL
Line: days health-grades-3-to-5 1-4

I read days 1 through 4 in order, including the teacher, student and home directions, then traced the questions to their teaching, scoring and return paths. Day 2's student directions ask for less evidence than its practice item and key require. Day 3 also inherits the release-order fault counted in the section report. The ordinary 30-minute schedules add up, and the assessment covers the intended facts and skills.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d002.md:120-122`, `fresh.md:17-19`, `items.csv:36` | FIRM | content | The displayed student page says “Explain one link.” The actual `s01-P2-5` stem requires “Explain one difference.” Its key requires a contrast with the unprotected or out-of-range child, and `d002.md:67` checks that contrast. A student can correctly explain that Kai's glasses protect his eyes while omitting the comparison the teacher requires. This is a direct contradiction between the student direction and the judged task. | Replace the two sentences at line 122 with “Circle who benefits directly in each picture. Explain one difference.” Keep the notebook dots, existing CSV key and three-minute independent task. Remove the extra space after “Circle” in `fresh.md:19`. |
| `d002.md:83-88` | SOFT | handoff | The home lesson permits substituting the combined exit, but its listed 30 minutes teach only the ordinary day 2 content. A parent following this block alone has no timed instruction for the pace or recovery link. The necessary teaching exists in the day 3 home block. | Give the parent a stated combined route before offering X23, including the activity week, gradual start and finish, water, invitation and second private rating. Alternatively keep the ordinary separate home lessons and remove the substitution from this block. |
| `d003.md:61-65` | SOFT | timing | The whole-class garden branch assigns a 90-second scan during revision, while the preceding 30-second scan instruction names only the small-group branch. The work for everyone during the intervening 30 seconds is recoverable from the invitation retry and tracing directions, but the branch change is easy to miss. | State explicitly that when everyone draws, the next 30 seconds are for the invitation retry or tracing hours. Begin the 90-second scan with water revision. Preserve the 20-second canopy retry and final private rating. |
| `d004.md:21,32,86-88` | SOFT | handoff | Day 4 prepares 30 E5 reverses during its five-minute copying allowance. The receiving section plan, `u02-1.md:102`, separately directs day 5 to copy those slips again. Recopying an already selected set risks losing the circled individual assignment. | Identify the numbered, selected E5 set as the one day 5 receives. Have the receiving writer lay out those copies instead of making a second set. Apply the separate gardening-prompt correction from the section report at the same time. |

**Counts:** 1 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 0 | 0 |
| 2 | 1 | 1 |
| 3 | 0 | 1 |
| 4 | 0 | 1 |

The day 3 I2 fault and the day 4 garden-sheet disclosure are counted once in the section report, where they originate.

**Data fixes for the lead:** None for the day-specific findings. The correct comparison already appears in `s01-P2-5`. The combined-exit prompt change is listed under the layer above in the section report.

**For the layer above:** Resolve the combined-exit wording and the 20 to 25 minute alternative identified in the section report. The receiving section should preserve the selected E5 set and make the day 6 opening correction explicit in `u02-1.md:126`, as required by `handbacks.csv:48`.

**Checked / not checked:**

- **Day 1.** Real retrieval at `d001.md:36-38`, all-student finger checks and correction at 48-50, independent wheel with the retrieval group at 60, individual exit at 64 and return at 95. The clock is 5 + 2 + 4 + 9 + 5 + 5 = 30. The opening takes 30 + 45 + 90 + 15 + 30 + 90 = 300 seconds. Together takes 20 + 90 + 25 + 90 + 15 = 240 seconds. The 15 simultaneous pairs use 60 + 3 × 2 × 45 + 30 + 2 × 2 × 45 = 540 seconds. Dropping the final two rounds saves three minutes.
- **Day 2.** Retrieval and correction at `d002.md:37-39`, finger checks at 49-51, paired card withdrawal at 55-59, mural repair and individual matches at 63-67, private rating and exit at 71, and return at 106. The clock is 5 + 2 + 4 + 8 + 5 + 6 = 30. Partners use 120 + 2 × 2 × 45 + 180 = 480 seconds. Solo work uses 40 + 35 + 45 + 180 = 300 seconds. The combined route uses 11 + 5 + 5 + 5 + 1 + 3 = 30 minutes, including the 15 + 105 + 60 second combined exit.
- **Day 3.** Retrieval at `d003.md:37-39`, marked-page check at 43-45, safety and water at 47-51, invitation and unaided water practice at 55-57, solo work and rating at 61-65, exit and cleanup at 69-71 and return at 100. The clock is 5 + 5 + 3 + 5 + 5 + 2 + 5 = 30. The retained partner round takes 15 + 45 + 45 + 15 = 120 seconds. The garden and water block allows 30 + 30 + 180 + 60 = 300 seconds. A 20-second retry leaves 160 seconds for water revision. The invitation exchange before Together still needs the section fix.
- **Day 4.** The Check engine correctly omits ordinary retrieval, Show and a separate exit. Launch takes 35 + 15 + 30 + 10 + 90 = 180 seconds. The assessment takes 7 + 13 + 5 = 25 minutes, including eleven quick decisions plus two extra minutes. Collection and the family note take two minutes. The whole check totals 30. Marking allows 120 ÷ 30 = four minutes per packet across four named school days.
- **Handbacks.** At 20 seconds each, 30 ordinary exit slips require ten minutes. The mural, garden, launch correction and day 5 retry have named slots. The receiving plan includes day 5's three-minute retry and two-minute E5. Day 6's separate path repair is present in its plan. The actual day 5 and 6 lesson files do not yet exist.
- **Safety and access.** Checked fictional cases, public pass options, private disclosure response, individual drinking water, stable seats, noncontact movement, paper-player alternative, stop signal, spill cleanup, bilingual note, unmarked pointing choices and the one-adult fallback. The supporting SVG week shows three distinct days for each weekly target. No factual picture fault found.
- **Reading and home paths.** The four student frames contain 44, 42, 43 and 45 words. The home blocks contain 131, 160, 162 and 128 words and run 30, 30, 30 and 40 minutes. The five assessment panels total 353 printed words by `lesson.words()` before adding the student frame. Their prompts are read aloud under the opener and day directions. The read-aloud provision matters for the 350-word independent-reading limit. Physical printing and classroom execution were not tested.
- **Mechanical checks.** Both dayshape reports returned no in-scope faults. The regular lesson check encountered the temporary-directory restriction. The scoped browser-disabled check returned zero failures, and `frame.py check` returned zero failures. Notes about kit numbers, the unwritten next days and assessment response groups were treated as information.

**Question-by-question teaching and answer check**

| Question | Where the requested knowledge or action was taught | Where the answer was checked |
|---|---|---|
| E1, X1 and X1r | `d001.md:42-56,89` teaches social care, taking turns, shared benefits and reasons. | `actions.md:13-17`, `wheel.md:13-17`, `exit-1.md:15-19`, `point-1.md:15`. The book dispute is new. The cue band is withheld. |
| E2, X2 | `d002.md:43-55,67` teaches reduced exposure, remaining rays and who benefits. | `habits.md:13-19`, `fresh.md:13-19`, `exit-2.md:15-19`, `point-2.md:15`. The pickup location is new. |
| E3, X3 | `d003.md:47-51` teaches gradual slowing and the effect on breathing and heartbeat. | `week.md:13-21`, `strip.md:13-25`, `exit-3.md:15-19`, `point-3.md:15`. The unexpected return to seats is new. The week is hidden. |
| Combined X23 | `d002.md:43,94-98` teaches shade and models the gradual finish. | `exit-combined.md:15-21`, `mat-combined.md:15-19`, sets 2 and 3. The prompt and required reasons need the upper-layer clarification. |
| 1 | `d001.md:42-60,89` teaches all three wellness parts and fitting actions. | `assessment-a.md:15`, `mat-a.md:17`, `point-4.md:15`. New fair scene with unmarked choices. |
| 2 | `d001.md:42-44`, `d002.md:37-43,55` teach the washing method, before-food timing and possible transfer to others. | `assessment-a.md:17`, `mat-a.md:19`, `point-4.md:15`, `point-4b.md:15`. The ball and snack sequence is new. Both effects have response spaces. |
| 3 | `d002.md:43,55,67` teaches sunscreen, shade and UV eye protection. | `assessment-b.md:15`, `mat-b.md:17`, `point-5.md:15`. The covered table supplies the situation, leaving both protections to choose. |
| 4 | `d002.md:45-55` teaches reducing loudness for listeners. | `assessment-b.md:17`, `mat-b.md:19`, `point-5.md:15`. Shouting over fair music is a new cue. |
| 5 and 5r | `d002.md:43` teaches floss reaching plaque between teeth. | `assessment-b.md:19`, `mat-b.md:21`, `point-5.md:15`. The residue after brushing is a new problem. |
| 6 and 6r | `d001.md:36-38`, `d002.md:43,57` teach sleep and attention. | `assessment-b.md:21`, `mat-b.md:23`, `point-5.md:15`, `point-5b.md:15`. Lee's rehearsal requires applying the link. |
| 7 | `d003.md:43`, `week.md:13-19` teach the daily duration and effort. | `assessment-c.md:15`, `mat-c.md:17`, `point-6.md:15`. The quiet next day is new. |
| 8 and 8r | `d003.md:43`, `week.md:13-19` teach predominantly aerobic activity and sustained effort. | `assessment-c.md:17`, `mat-c.md:19`, `point-6.md:15`. The two activities must be compared in a new allocation. |
| 9 | `d003.md:43-45`, `week.md:15-19` teach the vigorous effort sign and weekly minimum. | `assessment-c.md:19`, `mat-c.md:21`, `point-6.md:15`, `point-6b.md:15`. Two more days follows from the taught three-day minimum. Item 10 remains hidden. |
| 10 | `d003.md:43`, `week.md:15-19` teach both strengthening targets and possible overlap. | `assessment-d.md:15`, `mat-d.md:17`, `point-7.md:15`. Both totals are independently recordable. |
| 11 and 11r | `d003.md:47-51` teaches a gradual start and increasing breathing or heartbeat. | `assessment-d.md:17`, `mat-d.md:19`, sets 7 and 7b. The fair dance is new. |
| 12a and 12ar | `d003.md:47-51,69` teaches gradual finishing and recovery. | `assessment-d.md:19`, `mat-d.md:21`, sets 7 and 7b, and the prior slip correction at `d004.md:38-40`. The earlier correction concerns a different return case and closes before the check. |
| 12b and 12br | `d003.md:47,51,57,65` teaches drink timing and replacing fluid lost through sweat. | `assessment-d.md:21`, `mat-d.md:23`, `point-7b.md:15`. Students must assemble the schedule and select the effect. |
| 13 | `d001.md:54-60`, `d003.md:37-39,55-57` teach inclusion, a voluntary role and accepting refusal. | `assessment-e.md:15`, `mat-e.md:17`, `point-8.md:15`. The filled partnerships create the new problem. The offer and reason are recorded separately as practice. |
| 14 and 14r | `d001.md:36-38`, `d002.md:43,57` teach effects of sufficient sleep. | `assessment-e.md:17`, `mat-e.md:19`, sets 8 and 8b. The sign-making priority is new. Only the factual reason is judged. |

The gardening retries use the corresponding teaching above. G9 and G10 change the given counts to two, requiring one more day for the relevant target. The printed G4 and T interaction is the answer disclosure already counted in the section report. No additional same-question answer disclosure was found in the ordinary exits or assessment panels.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:health-grades-3-to-5:1": {"courses/health-grades-3-to-5/u01-1/d001.md": "263d2fe312602769"}, "day:health-grades-3-to-5:2": {"courses/health-grades-3-to-5/u01-1/d002.md": "95583571d97e04cc"}, "day:health-grades-3-to-5:3": {"courses/health-grades-3-to-5/u01-1/d003.md": "5b42ace49eb74638"}, "day:health-grades-3-to-5:4": {"courses/health-grades-3-to-5/u01-1/d004.md": "9633c98b32bc0d77"}} -->
