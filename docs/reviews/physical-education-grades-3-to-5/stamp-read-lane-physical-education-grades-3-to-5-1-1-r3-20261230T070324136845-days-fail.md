STATUS: FAIL
Line: days physical-education-grades-3-to-5 1-11

I read days 1 through 11 in order, including their teacher, student and home pages, and matched them to the section plan, supporting pieces and applicable CSV rows. The movement engines have substantive retrieval, whole-class checks and teacher responses. The two check days and the response day retain their distinct roles. One additional FIRM stands on day 2. The shortened day 7 fault originates in the section plan and is counted there once.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d002.md:50-52,88 | FIRM | timing | The baseline gives five children 20 seconds each, including direction and tally, followed by 20 seconds to switch **after** the tactics question. The five observations and switch already consume 5 × 20 + 20 = 120 seconds per visit. Six visits consume all 720 seconds. Even five additional seconds for the question and simultaneous signs per visit require 750 seconds. The short path preserves the same 12-minute baseline. The tactics question after every round is required by days.csv:3. | Make the last 20 seconds of each visit include the tactics question and switch. Give five seconds for the question and simultaneous pointing or signing, then 15 seconds to switch and file. Keep the five 20-second observations, including the direction and private initials. State the same split on the short path. |
| items.csv:2,7,10,12,13,18,23 | SOFT | key | Several additional wrong samples have an error letter attached directly to their first word. Examples include `JSteps`, `CRushes` and `IBounces`. The generated answer text preserves these strings. The intended decisions remain clear from the look-fors and wrongs rows. | Remove the attached error letters from the sample text, leaving ordinary sentences. Retain the letters in wrongs.csv. |
| d005.md:53 | SOFT | other | The tactics question is typed directly into the lesson. Its exact wording already exists in s01-P2-3, but the day does not reference that row. LESSON-DAY.md:54-58 calls for questions to be drawn from data. | Reference the existing s01-P2-3 question at the three round endings and retain the ten-second simultaneous response. |
| d007.md:55-69,84 | SOFT | handoff | The classroom and home directions do not identify whose order cue is being revised when the author works independently. This is the implementation of the section-level feedback concern. | Give the order cue to the author when returning the card and have the author carry it into the revised start. Apply the same direction at home. |
| d010.md:81 | SOFT | other | A home learner who did the single-strip version on day 9 is told to use a different start and approach the right opening. The parent has not necessarily marked two openings yet. | Add an instruction to mark two openings and a separate parallel caller lane before the remaining turn. |

Counts: 1 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 0 | 1 |
| 2 | 1 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 1 |
| 6 | 0 | 0 |
| 7 | 0 | 1 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 1 |
| 11 | 0 | 0 |

The shared sample-formatting finding is counted at its first occurrence on day 1.

Data fixes for the lead: In `items.csv`, change only the `samples` cells as follows. Preserve the separators, item IDs, look-fors and wrongs.csv mappings.

| Item | Replace | With |
|---|---|---|
| s01-X1-1 | `JSteps` | `Steps` |
| s01-X5-1 | `EShifts`, `FNeeds` | `Shifts`, `Needs` |
| s01-X7-1 | `AShows` | `Shows` |
| s01-X8-1 | `CSpins` | `Spins` |
| s01-E9-1 | `CRushes` | `Rushes` |
| s01-E10-1 | `CRushes` | `Rushes` |
| s01-E10-6 | `IBounces` | `Bounces` |

For the layer above: Correct the shortened day 7 repair in u01-1.md:187 as specified in the section report.

Checked / not checked:

- All 11 full-day schedules total 35 minutes. The timed part names and minutes match the section plan exactly. The Show counts match. The eight movement days meet the movement engine's combined individual and partner floor. Day 11 retains nine minutes of independent parallel practice.
- Checked the shorter schedules and home schedules. Home teaching days total 30 to 32 minutes and home assessment days total 40 minutes.
- Checked the observation arithmetic. Day 4 and day 5 exits each use 30 + 6 × 35 = 240 seconds. Day 8 uses 60 + 6 × (5 × 10 + 10) = 420 seconds. Day 9 uses 6 × (5 × 40 + 40) = 1,440 seconds, or 6 × (5 × 32 + 30) = 1,140 seconds on the short path. Day 10 uses 3 × (5 × 25 + 55) = 540 seconds for movement and 8 × 45 + 120 = 480 seconds for one dictated set. Day 11 sorting uses 20 + 90 + 60 + 10 = 180 seconds, and its exit uses 60 + 6 × 25 + 30 = 240 seconds.
- Checked the day 10 marking allocation of 30 × 8 × 15 seconds plus ten minutes for grouping, totaling 70 minutes across two evenings.
- Checked the teacher wording under kit 21, which overrides the older teacher prose limit. The kit 21 check returned zero failures. Counting student text, applicable pieces and question stems together with `lesson.words()` kept every day below 350 words. The highest conservative count was 269 on day 2.
- Checked the water reminder against [Preventing Drowning](https://www.cdc.gov/drowning/prevention/index.html), weather precautions against [Heat Illnesses](https://wwwnc.cdc.gov/travel/page/travel-to-hot-climates), and the disclosure support descriptions against the [National Child Abuse Hotline](https://childhelphotline.org/how-it-works/) and [Lifeline](https://988lifeline.org/).
- Checked day 12's planned warm-up in u02-1.md:112. Its day file is not written yet, so the receiving lesson could not be checked.
- The requested full lesson check stopped because the sandbox has no writable temporary directory. The filtered course check with printing disabled returned zero failures across all 11 days and 22 pieces. The repository-wide nonprinting rerun had not finished at reporting time. Printed sides and physical slip fit remain unverified.

**Exit and assessment evidence**

| Item | Teaching evidence | Answer exposure checked |
|---|---|---|
| s01-X1-1 | d001.md:45-55 teaches the movement order and gradual pace increase. | The routine strip and student cues are covered at lines 63-65. The parade mime requires an individual performance. |
| s01-X2-1 | d002.md:44-56 teaches clearance and changing direction. | museum.md and lines 64-66 identify positions without drawing the solution. |
| s01-X3-1 | d003.md:50-58 teaches easing after activity and distinguishes phases. | skip.md supplies the finished activity. Cards and strips are covered at line 62. |
| s01-X4-1 | d002.md:44-52 and d004.md:43-53 teach scanning, slowing and controlled bends. | The dock opening at d004.md:61-63 is a fresh signal and layout. |
| s01-X5-1 | d005.md:45-55 teaches entry, marker use and independent stopping. | Pictures are removed at line 59. The island direction identifies its boundary without demonstrating the three actions. |
| s01-X6-1 and s01-P6-1 | d002.md:44-56 and d006.md:42-52 teach route selection and halting. | court.md has no marked route. Pictures are hidden before the observed halt and the routine strip is removed before the map. |
| s01-X7-1 and s01-P7-1 | d001.md:47-55 and d007.md:45-59 teach moving starts and responses to changed space. | path.md shows the obstruction and old path only. The live change response precedes discussion. The order-feedback concern remains SOFT. |
| s01-X8-1 | d004.md:43-53 and d008.md:45-51 teach slowing into available space. | The inside merge is revealed at d008.md:65-67 without a demonstrated solution. |
| s01-E9-1, s01-E10-1 | d002.md:44-56, d004.md:43-53 and d008.md:45-51 teach the controlled open turn. | The two-opening layouts are reserved. Waiting groups face away. The second start reverses the approaching side. |
| s01-E9-2, s01-E10-2 | d002.md:44-56 distinguishes an action from a place. Day 7 revisits the movement question. | The teacher asks after the actual turn. Both keys accept the action performed even after a route miss. |
| s01-E9-3, s01-E9-4, s01-E9-5 | d005.md:45-55 and d006.md:42-58 teach the three conduct cues. | The common game prompts do not supply the required individual actions. Original marks precede prompted retries. |
| s01-E10-3, s01-E10-4 | d001.md:45-55, d003.md:50-58 and d008.md:41-55 teach timing and fitting preparation. | activities.md shows only the two activities. The student page gives separate blank spaces without examples. |
| s01-E10-5, s01-E10-6 | d003.md:50-62 and d008.md:55-61 teach recovery timing, gradual finishes and gentle stretching. | The pictures and the four printed prompts supply no completed recovery response. |
| s01-X11-1 | d011.md:48-60 revisits the child's assigned cue and changes the starting condition. | skill.md offers legitimate cue choices. Selecting a personal next cue is the task. Copying previous marks is explicitly unscored. |

No additional same-question answer giveaway, incorrect movement key, factual picture contradiction or missing scored teaching step was found. The anticipated error examples remain marked from memory in the register.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:physical-education-grades-3-to-5:1": {"courses/physical-education-grades-3-to-5/u01-1/d001.md": "e39fb2671d6e6e52"}, "day:physical-education-grades-3-to-5:10": {"courses/physical-education-grades-3-to-5/u01-1/d010.md": "937a82a40659775f"}, "day:physical-education-grades-3-to-5:11": {"courses/physical-education-grades-3-to-5/u01-1/d011.md": "990e2c92b155cae7"}, "day:physical-education-grades-3-to-5:2": {"courses/physical-education-grades-3-to-5/u01-1/d002.md": "cd00f8cccc29db9c"}, "day:physical-education-grades-3-to-5:3": {"courses/physical-education-grades-3-to-5/u01-1/d003.md": "78595cf149857d22"}, "day:physical-education-grades-3-to-5:4": {"courses/physical-education-grades-3-to-5/u01-1/d004.md": "b01e29d4578df37a"}, "day:physical-education-grades-3-to-5:5": {"courses/physical-education-grades-3-to-5/u01-1/d005.md": "847e6204179ba6e2"}, "day:physical-education-grades-3-to-5:6": {"courses/physical-education-grades-3-to-5/u01-1/d006.md": "8579c1f70ce7c7a4"}, "day:physical-education-grades-3-to-5:7": {"courses/physical-education-grades-3-to-5/u01-1/d007.md": "8920855199822497"}, "day:physical-education-grades-3-to-5:8": {"courses/physical-education-grades-3-to-5/u01-1/d008.md": "1d1b894e71986dd6"}, "day:physical-education-grades-3-to-5:9": {"courses/physical-education-grades-3-to-5/u01-1/d009.md": "62f5956639057aac"}} -->
