STATUS: FAIL  
Line: days math-grade-7 10-12

I read all three days in order, the section plan and its three pieces, the unit plan, the relevant course rules and data rows, and the earlier teaching and receiving pages needed to trace the checks and handoffs. Day 11 is ready for a final read. Day 10 needs a correction to its shorter schedule. Day 12 changes the prescribed retrieval and loses its only all-student check on the shorter path. The coverage retry also exposes a conflict in the section plan that needs resolution above the day.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d012.md:35-37,109-113 | FIRM | content | `s01.md:58` and `u01-4.md:150` prescribe 5:9 = 10:___, answer 18, and the reverse multiplier from 10 to 5, answer 1/2. The day and its item rows instead use 30, 54 and 1/6. The mathematics works, but the page contradicts both plans. | Restore the prescribed pair and reverse multiplier in the two item rows, ledger and teacher self-check. Keep the 45-square-unit area. |
| d012.md:39-47,83-85 | FIRM | engine | The shorter path removes the only `Show:` and the teacher’s check of every signal. `ENGINES.md:53,57-63,108,155-156` requires I2 in the Respond sort. The shortened schedule is 5 + 10 + 20 + 5 + 5 = 45 minutes, with no remaining all-student check before independent retry. A prior component record assigns groups but does not show whether students have identified their repair. | Drop the five-minute result comparison as planned. Retain `Show: cards` inside return and repair. Have students signal their assigned feature while reconstructing the comparison. Scan 30 × 3 seconds = 90 seconds during the first five minutes, confirm or redirect mismatches, then retain the five minutes for checking and recording differences. |
| d010.md:86-88 | FIRM | timing | `scope-and-sequence.md:148` specifies the 45-minute teaching path as 3 retrieval + 32 main task + 5 synthesis + 5 exit. Dropping Partners alone leaves 5 retrieval + 15 Together + 15 sorting + 5 workshop synthesis + 5 exit. The total is 45, but the opening and main task contradict the prescribed allocation. | Specify 3 minutes opening, 13 Together, 19 independent, 5 synthesis and 5 exit. In the opening use 60 seconds for folders and cues, 30 for writing and 90 for the ratio scan. Start Together with the remaining 90-second area scan and two 15-second corrections. Keep 11 minutes for guided conversion. Use 19 minutes for independent sorting, retry and verification, then five for the workshop comparison and filing. |
| d012.md:51,147-149 | SOFT | content | `s01-P12-5` asks students to measure an opening on “Repair choices.” The printed master is titled “Check one change,” and the student actually receives the opening inside a folded card. The teacher can resolve this, but a student working independently may look for a missing sheet. | Change the stem to “Measure the unlabeled opening you were given. Extend both arms and measure again.” Keep the card instruction and the home substitution. |
| d012.md:29,47,115-137 | SOFT | handoff | The private record allows an unlisted difficulty, but the response directions give only a letter or the secure cue. A student with correct dimensions and a missing same-space explanation has a retry slot but no explicit direction for using it. | Give that student the alternate-scale task with a private cue to recover both actual lengths and explain their agreement. Keep the original component score and record the difficulty without assigning an unrelated letter. |
| d010.md:41-49 | SOFT | engine | The initial labeled pair gets a real scan and a correction. The later return from 12 m to 4 cm gets a student self-check without an explicit teacher check of every response, although `DEFAULTS.md:6` calls for each answer to be shown. | Have everyone hold up the return length and unit. Scan 30 × 3 seconds = 90 seconds while students verify the forward product. Rebuild equal three-meter groups for reversals. |

**Counts: 3 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 10 | 1 | 1 |
| 11 | 0 | 0 |
| 12 | 2 | 2 |

**Data fixes for the lead:**

- `items.csv:31`, `s01-P12-1`. Change the stem to “Invented for practice. Complete 5:9 = 10:___.” Set `answer` and `value` to `18`, `compute` to `10*9/5`, and `version` to `3`.
- `items.csv:40`, `s01-P12-3`. Change the stem to “Invented for practice. Which multiplier takes 10 back to 5?” Set `answer` and `value` to `1/2`, `compute` to `5/10`, and `version` to `3`.
- `ledger.csv:219`. Replace the last ratio and reverse calculation with “5 to 9 becomes 10 to 18. Return from 10 to 5 by multiplying by 1/2.”
- `items.csv:62`, `s01-P12-5`. Use the revised opening instruction above, retain the answer and computation, and raise its version to `2`. Raise the affected day version when revising the items.

**For the layer above:**

- `u01-4.md:140` and `repair-choices.md:18` prescribe doubling a five-square strip to obtain 20 square units. `items.csv:82`, `s01-P6-7`, already asks students to double a 1 by 5 rectangle and obtain 20 square units. Day 6 retains that work with students (`d006.md:55,137`). The later retry therefore cannot be fresh for every coverage student as prescribed. Amend the section’s independent coverage case and master to a seven-square strip, giving two rows of fourteen and 28 square units. This preserves the intended two-factor reasoning and agrees with `s01-P12-6`, `ledger.csv:224` and the current day. Counted here once because the conflict originates above the day.
- `u01-4.md:134-135` should explicitly retain the short-path card check during repair when the comparison is dropped. The day finding above counts this fault once.

**Checked / not checked:**

- Both verbose day-shape reports returned zero off-engine days or plans. The course shape gives a 13-minute independent floor. The interleaving summary is informational.
- The full lesson check could not print because the read-only sandbox has no usable temporary directory. The filtered nonprinting check reported zero failures for all three days, and `lesson_course.py math-grade-7 10 12` reported zero failures for the three days and pieces. `frame.py check math-grade-7` returned zero failures. Printed side counts and physical slip fit remain unverified.
- **Day 10.** Full schedule 5 + 15 + 20 + 5 + 5 = 50. The opening accounts for 60 + 30 + 180 + 30 = 300 seconds. The Together scan takes 30 × 6 = 180 seconds. The five-minute repair runs alongside independent sorting. The retry scan takes at most 150 of its 180 seconds. Fifteen simultaneous pairs need two minutes for the two turns. Day 9’s tickets and outlines arrive as promised.
- **Day 11.** The independent sitting is 8 + 8 + 20 + 4 = 40 minutes between two five-minute parts. Retrieval scanning requires 30 × 2 × 3 = 180 seconds plus one minute for flags. Marking requires 30 × (20 + 20 + 70 + 10) = 3,600 seconds, or 60 minutes. The Check exception permits no separate Show, small group or exit. Day 12 receives the numbered work and component feedback.
- **Day 12.** Full schedule 5 + 5 + 10 + 20 + 5 + 5 = 50. Comparison uses 60 + 90 + 150 = 300 seconds. The retrieval scan uses 270 of 300 seconds during independent work. The change record uses 90 + 180 + 30 = 300 seconds. Day 13 returns the plaza slips and repairs direction before mixture work (`d013.md:30,36`).
- **X10.** Matching units are taught at `d007.md:39` and `d010.md:41-49,53`. Checked the chart, scale slips, workshop drawings, spoken conversion and student page. The shelter conversion and millimeter pair are fresh.
- **E1.** Actual lengths and units are taught at `d006.md:43-49` and `d007.md:55`. Checked the retrieval, both assessment sides and available materials. No supplied 45.5 m solution.
- **E2.** Two area factors are taught at `d005.md:43-51` and `d006.md:59-67`. Checked both assessment sides and the permitted scratch materials. No supplied 220 m² solution.
- **E3.** Rectangle construction and equivalent rescaling are taught at `d008.md:44-58` and `d009.md:42-56`. Checked the assessment prompts and reserved courtyard case. The 12 by 8 cm construction and same-space justification remain independent.
- **X12.** Both-side conversion and verification are taught at `d008.md:44-58`, `d009.md:56` and `d012.md:119-135`. Checked both student sides, repair master, returned assessment and retries. No supplied solution to the plaza case. The turn diagrams agree with their intended measurements.
- Checked the assigned reading paths, home schedules, measuring-tool precautions, paper substitutes and privacy. No additional blocking issue found.
- Verified day 10’s source sequence against [Lesson 11 preparation](https://im.kendallhunt.com/MS/teachers/2/1/11/preparation.html), [Activity 11.3](https://im.kendallhunt.com/MS/teachers/2/1/11/index.html), [Lesson 12 preparation](https://im.kendallhunt.com/MS/teachers/2/1/12/preparation.html) and [Activity 12.2](https://im.kendallhunt.com/MS/teachers/2/1/12/index.html). Days 11 and 12 are recorded as original. The error examples identified as memory-based in the unit plan remain memory-based examples, not independently established claims about prevalence.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:math-grade-7:10": {"courses/math-grade-7/u01-4/d010.md": "bed0ee1c83abd60f"}, "day:math-grade-7:11": {"courses/math-grade-7/u01-4/d011.md": "bf67692bc875b01b"}, "day:math-grade-7:12": {"courses/math-grade-7/u01-4/d012.md": "1031bb66e97fe837"}} -->
