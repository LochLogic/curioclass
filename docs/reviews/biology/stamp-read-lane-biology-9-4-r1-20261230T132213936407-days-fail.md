STATUS: FAIL
Line: days biology 140

## Reader: clock (its own verdict: fail)

I read day 140 in full, including its preparation, classroom sequence, home version, shorter route, student page and referenced materials. I traced the 50-minute and 45-minute classroom routes for 30 students and the 40-minute home route. The opening exceeds its allocation, and the single-board instructions cannot provide different assigned displays simultaneously. Both classroom schedules retain those faults.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/biology/u09-4/d140.md:32–38 | FIRM | timing | The opening assigns 120 seconds to reading the cue, 60 to writing the comparison, 60 to scanning and 60 to confirmation or repair. That consumes all 300 seconds before folder distribution. The `Show: jot` response asks students to supply a missing comparison. Reading 30 written responses costs at least 30 × 5 = 150 seconds under the brief. Even counting student explanation concurrently, 120 + 60 + 150 + 60 = 390 seconds before distribution, 90 seconds over. Even a single-mark glance at three seconds each would require 330 seconds. Dropping Share leaves this block unchanged. | File the assigned focus on the existing private cue and pre-position closed numbered folders. Within the five minutes allow 15 seconds to open folders, 45 to read the cue, 45 to jot the comparison, 150 to scan all 30 while students explain and check their comparison against the claim, and 45 to model the missing comparison or confirm matched times and release the groups. Retain the same sequence on both schedules. |
| courses/biology/u09-4/d140.md:48–52,64 and courses/biology/u09-4/mill.md:11–19, key-mill.md:11–19 | FIRM | one-adult | The teacher assigns different focuses, then must show only the assigned focus and only the matching comparison line on one common board. A mixed class cannot receive those separate displays concurrently. Even two different comparison lines given the specified minute each require 120 seconds in the 60-second comparison slot. Five require 300 seconds, leaving the last group without its comparison for four minutes. The short route has the same five-minute solve. | Put each student's focus letter on the private return cue. Reveal the common stem and all five labeled focus rows together for four minutes, directing each student to answer only the assigned row. After every answer closes, display all five labeled comparison lines together for one minute. Students read and annotate only their own line. Keep the one-child version restricted to its matching line. |
| courses/biology/u09-4/d140.md:12–16,24,52 and data/plans/biology/materials.csv:179,205–206 | SOFT | other | The day names Mill and Mill comparison as separately covered masters. Their pages exist, but the materials ledger gives only a general reference to covered mill records under Repair strips. It does not explicitly account for the separate comparison master. The River kit also omits the named board marker. | Add the marker to the River kit note. Expand the day 140 Repair strips note to name the Mill focus master, Mill comparison master and separate resident display, with their release order. Keep the zero-new-copy arrangement. |
| courses/biology/u09-4/d140.md:58–60 | SOFT | timing | Four minutes for calculation, four for inference and two for checking and collection consume all 600 seconds. The closing review of use per person is required after collection. It can fit only if the last two minutes include a faster collection than the unit's usual two-minute allowance. | Specify the final 120 seconds as 30 seconds for private checking, 60 for simultaneous row passing and collection of the numbered stacks, and 30 for the post-collection review. Pre-position the numbered readiness leaves. |

Counts: 2 FIRM, 2 SOFT  
Day 140: 2 FIRM, 2 SOFT

Data fixes for the lead:

- `data/plans/biology/materials.csv`, `River kit`, made day 124, `note` → `Pencils, folders, notebook leaves, half slips, board, marker, covers and private class record. Stage numbered returns.`
- `data/plans/biology/materials.csv`, `Repair strips`, made day 140, `note` → `One assigned contrast each. Cover the Mill focus master, Mill comparison master and resident display separately. Reveal the comparison after all mill answers close and the resident display after earlier work closes.`
- No changes to `days.csv`, `items.csv` or `handbacks.csv` are needed for the proposed timing corrections.

For the layer above: none beyond the assessment scheduling and marking issues in the section report. The day 140 corrections fit its existing block allocations.

Checked / not checked:

- Checked all six classroom parts, the 45-minute version without Share, the one-board route, the 40-minute home version, seven minutes of preparation and ten minutes of readiness marking.
- Traced the A through D repair groups, simultaneous E pairs, unmatched written turns, secure students' changed-assumption work, the largest-group repair and the many/few readiness branches. The two-minute first-repair check allows a 10-student recheck at five seconds each with 70 seconds remaining for feedback. The following 13 solo minutes remain intact.
- Checked the folder, marked responses, returned evidence, classroom record, reusable displays, notebook paper, mill half sheets and separate readiness leaves against the listed materials and source pages. The 15 simultaneous partner exchanges require two minutes, followed by the stated three-minute private check. Readiness marking totals 30 × 20 seconds = 10 minutes.
- No physical safety issue identified in the paper-only activities. No once-a-week route is specified.
- Mechanical checks and the other readers' question and handoff judgments were outside this assignment. Timing was calculated from the written directions and supplied rates, without a classroom trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read day 140 in full and independently solved the lamp comparison, all five repair strips, the revision and extension, all five mill assignments, the partner explanation, the resident problem and the home versions. The resident arithmetic and conditional habitat inference are sound. Two day-level faults remain. The corrected portfolio can supply the answer to the feeding repair, and the home page cannot supply the resident question it directs the parent to give.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u09-4/d140.md:34-48,68-75` | FIRM | key | `s09-P140-2` strip D asks students to complete the fish, nutrients, algae, prey and survival return. Day 130:44,58 taught and recorded that exact path. Day 133:55 retained the corrected diagram, and day 138:55 filed it with the four portfolio entries. Day 140 returns the folder before the strip and first closes earlier work at line 52. At home, line 68 explicitly places returned work beside the strip. A student with a correct saved diagram who missed the plant loop can copy the complete feeding return. This is the same question in hand, under lessons.txt rule 1. | After the priority cue is read, close the portfolio and all earlier diagrams before the group strips. Keep only the assigned strip and blank response paper available. Reopen the returned evidence for `s09-P140-3`. Give the same sequence at home, replacing the instruction to put the returned work beside the strip. |
| `courses/biology/u09-4/d140.md:76,94-108` | FIRM | lost | The home instruction says “Give the resident problem alone for ten minutes,” but never names `[[s09-R1]]`. The student page contains neither its record nor its question. `scripts/lesson.py:2556-2560,2601-2607` builds the parent question table from the named rows, and line 2575 lists the student page and ordinary exit ticket for printing. The ordinary exit is `s09-X140`. Consequently the home materials omit the numbers and prompt needed to produce both readiness findings. This breaks `LESSON-DAY.md:265-269` and the section's home requirement at `u09-4.md:172`. | Put `[[s09-R1]]` on a separately withheld second side of the student page with a readiness heading. Name `[[s09-R1]]` explicitly in the home exit instructions. Direct the parent to keep that side separate until Mill and its comparison are closed, then give it alone with a fresh response leaf. Preserve the unit 10 question unchanged. |

Counts: 2 FIRM, 0 SOFT  
Day 140: 2 FIRM, 0 SOFT

Data fixes for the lead: none for the two day-level findings. The mill and repair-key changes are counted in the section report.

For the layer above: none. The resident prompt agrees with `s09.md:162` and `s10.md:40`. Its omission is confined to the home delivery.

Checked / not checked:

- Checked `s09-P140-1`, all versions of `s09-P140-2`, `s09-P140-3`, all versions of `s09-X140` and `s09-R1`, including the spoken follow-ups, extension and home directions. Compared each with its complete CSV key and the material available before the response.
- Located instruction for matched comparisons at days 124:55 and 128:61, measurable criteria at day 125:50, species richness at days 124:53 and 128:35, feedback at day 130:44, and binding constraints at days 126:43 and 134:55. Revision is practiced at days 133:55, 135:57 and 137:53.
- Verified the resident products independently, \(40 \times 2 = 80\) and \(60 \times 3 = 180\) water units. Grade 7 day 144:39 teaches the multiplication. Biology day 135:65 and `s09-X135` supply the downstream habitat example. The possibility of reduced habitat under greater withdrawals is supported by the [USGS South Fork Shenandoah habitat study](https://pubs.usgs.gov/sir/2012/5081/). The key appropriately allows a plausible effect without claiming habitat loss is certain.
- The biodiversity definition is carried by `ledger.csv:1408` from grade 7 day 121:42 and agrees with the [American Museum of Natural History definition](https://www.amnh.org/research/center-for-biodiversity-conservation/what-is-biodiversity). The numerical scenarios are identified as invented. No substantive factual judgment here rests solely on memory.
- The mill D giveaway is counted once in the section report. No mechanical checks, timing review or general hand-off audit performed under the narrowed assignment. No safety fault found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read day 140 in full, traced its classroom, shorter, home and alternative-room routes, and checked the relevant item, error, material, handback and ledger records. The classroom sequence preserves the six planned parts, the private return, the independent mill correction and the separate readiness check. The home route loses the actual readiness problem, and several explicit teaching and return promises do not reach the page. Section-level findings are counted only above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u09-4/d140.md:68-76` | FIRM | lost | `u09-4.md:153,172` and `days.csv:141` require the resident readiness problem at home. The parent is told to give it, but the home block never names `s09-R1`. `lesson.py:2556-2560,2601-2607` includes only referenced questions on a Respond day. I checked the generated text in memory. Neither the parent view nor the student page contains the 40 and 60 residents. The home directions also never identify Repair strips or Mill comparison by title. | Supply a separate covered resident panel drawn from `s09-R1`, with its parent-only key. Name that panel, Repair strips, Mill and Mill comparison in Swap. Direct the parent to reveal the resident panel only after the mill comparison closes, allow ten minutes alone and retain the two findings separately. Keep the readiness prompt off the earlier visible student page. |
| `courses/biology/u09-4/d140.md:42-48` | FIRM | lost | `u09-4.md:160` explicitly requires two questions after return. Neither appears in the classroom sequence. The home paraphrase at line 74 covers only the evidence question. `LESSON-DAY.md:129-132` requires planned questions to appear as Ask lines with expected answers. | In Groups, after return, ask “Which piece of evidence changed your choice?” Expect the relevant measurement or requirement. For the feedback group ask “Where does your explanation return to its starting point?” Expect the link back to the earlier variable. Put the questions in the existing contrast examination, provide their item rows and use the matching question at home. |
| `courses/biology/u09-4/d140.md:24,34,48` | FIRM | handoff | `handbacks.csv:202` returns `s09-E1` through `s09-E12` in five minutes. The day names folders and marked responses generically. It never identifies the four scored portfolio records or the twelve returned items. The materials rows for Mill matrix, Feedback diagram, Version log and Ranked comparison end on day 139, although a student assigned one of those components needs the original evidence on day 140. This breaks `lessons.txt:37` and the revision promise at `u09-4.md:150`. | Specify that each numbered folder contains marked `s09-E1` through `s09-E8`, plus `s09-E9` Mill matrix, `s09-E10` Version log, `s09-E11` Feedback diagram and `s09-E12` Ranked comparison, with the Report and sealed Search trace returned separately from the science score. Name the records in the materials and home directions. Preserve the five-minute private return and the 15-minute revision. |
| `courses/biology/u09-4/d140.md:42-44` | FIRM | lost | `u09-4.md:98` promises teacher modeling for the largest group when many miss. The day tells the teacher to join that group and check its work, but never to model its contrast. The only explicit whole-class correction at line 38 concerns the lamp comparison. | Within the first five minutes of Groups, specify that when more than a third missed the priority, the teacher models its wrong and corrected reasoning for the largest group while the other groups examine their written contrasts. Retain the independent application in the second five minutes. |
| `courses/biology/u09-4/d140.md:84,104-106` | FIRM | lost | The sentence frame “I changed ___ because ___” is promised at `u09-4.md:168` and appears in Words and supports. It is missing from the student page, contrary to `LESSON-DAY.md:207-208`. The generated student text also omits it. | Print “I changed ___ because ___” immediately under the Individual box at line 106, available after return and closed before the independent mill case. |
| `courses/biology/u09-4/d140.md:52,64` | FIRM | handoff | The independent case must show each student only the assigned focus and then only the matching comparison. Other rooms directs everyone to one common board. With different assigned letters, the board cannot simultaneously display different private focus and comparison lines. The materials provide no individual delivery method. | Display the common mill stem on the board. Before class place the assigned focus and its separately folded comparison inside each student's numbered folder, using notebook paper and the reusable masters. Open the focus only at solve and the comparison only after all answers close. Name the same arrangement in Other rooms and the preparation line. |
| `courses/biology/u09-4/d140.md:88` | SOFT | handoff | The outgoing threshold correctly says more than a third. The receiving `u10-1.md:94` says more than ten, which agrees for 30 students but changes the decision in smaller classes. `s10.md:42` and `UNIT-PLAN.md:114` use the proportion. The discrepancy originates in the receiving section. | Keep day 140's threshold. In the receiving plan and future day 141 page, use “more than a third of the class, counting nearly and not yet together.” |

Counts: 6 FIRM, 1 SOFT  
Day 140: 6 FIRM, 1 SOFT

Data fixes for the lead:

- `materials.csv:185,190,191,195,197`, append `140` to `used_days` for Mill matrix, Feedback diagram, Version log, Ranked comparison and Search trace respectively. Preserve their existing scoring status.
- `days.csv:141`, add those five records to `supplies` alongside the section-level additions.
- `items.csv`, add the two planned day 140 discussion questions with their expected evidence and return-link look-fors. Keep them separate from `s09-X140` and `s09-R1`.
- Keep `handbacks.csv:202-203` unchanged. The recorded five-minute assessment return and ten-minute readiness response agree with the plans.

For the layer above: none. The receiving section's threshold discrepancy is identified separately in the table. The section-originating repair and question-board omissions are counted in the section report.

Checked / not checked:

- Checked all six classroom parts against `u09-4.md:148-153`, including `Show: jot`, the two-box routine, the 13 uninterrupted solo minutes and the matching `drop_first`.
- Checked all five day 140 item rows and the A through E wrong-answer rows. The mill leaf remains unscored and student-held. The readiness leaf is collected separately.
- Checked the home view and student text in memory without creating files. The home view includes all three practice rows and `s09-X140`, but omits `s09-R1`.
- Checked the incoming and outgoing promises against the available plans. Neither `d139.md` nor `d141.md` exists in this checkout, so their actual Tomorrow and receiving-page instructions could not be verified.
- Both day-shape reports had no scoped finding. The scoped lesson check reported zero failures and three informational notes. The full lesson check stopped at the sandbox's temporary-directory restriction. The frame check passed.
- No separate timing or blind question-solving verdict was attempted. No unsafe activity was identified in the paper-only routes. No external facts were assumed from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:biology:140": {"courses/biology/u09-4/d140.md": "c3b110795bf78e07"}} -->
