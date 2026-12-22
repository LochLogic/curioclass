STATUS: PASS  
Line: days science-grade-7 29-33

I read days 29 through 33 in order, including every teacher, student and home block, their item references, supporting pieces, incoming work and outgoing handoffs. All five days run their assigned engines in substance. The investigation gives each student an independent record, day 32 explicitly models and checks the ratio comparison, and day 33 preserves the user requirements when experimental results fall short. I found no day-level FIRM. The section-level diagnostic correction still needs to reach the generated key.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/science-grade-7/u02-2/d029.md:43-45` | SOFT | timing | The paired trials use `6 + 3 + 6 = 15` minutes. There is no time for a complete rerun inside this part. The conditional rerun direction could lead a teacher to borrow cleanup time. | State that a failed six-minute run uses the matching invented record unless a full six-minute window remains. Keep the seven cleanup minutes protected. |
| `courses/science-grade-7/u02-2/d030.md:42-44` | SOFT | content | A single failed repeat can leave a group comparing its measured first run with a simulated repeat. The page labels the substitute, but could make the evidentiary limit clearer in this mixed case. | Tell students to use the two matched invented rows for a simulated repeat comparison when necessary. Keep the original measured run separately and leave real repeat agreement unconfirmed. |
| `courses/science-grade-7/u02-2/d031.md:48,56` | SOFT | other | Ten assigned wall rows leave no spare location when both a failed row and a replacement must remain visible. This is the day-level consequence of the wall-sheet issue above. | Direct students to attach the failed row beneath their assigned row or use the continuation sheet. Keep the substitute distinguished from the observation. |
| `courses/science-grade-7/u02-2/d032.md:45` | SOFT | content | Measured rises recorded to tenths and divided by 3 g can produce recurring decimals. No convention is given for displaying these rates or comparing small differences. | Allow the exact quotient as a fraction or a consistently rounded decimal. Remind students that rounding and measurement variation can affect apparent agreement. |
| `courses/science-grade-7/u02-2/d033.md:40-44` | SOFT | content | The teacher correctly preserves the required starting temperature, but “needs a qualification” leaves the consequence of an unmatched start implicit. | Give one example of an acceptable qualification, such as “Our target began at 22 °C, so this trial cannot establish that the device meets the requirement from 20 °C.” |

**Counts:** 0 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 29 | 0 | 1 |
| 30 | 0 | 1 |
| 31 | 0 | 1 |
| 32 | 0 | 1 |
| 33 | 0 | 1 |

**Data fixes for the lead:** No additional day-specific changes. Apply the `s02-X31` wrong-answer and sample corrections in the section report.

**For the layer above:** Correct the thermometer-resolution statement and E31 diagnostic classification identified in the section report. Preserve the day goals and exit demands.

**Checked / not checked:**

- Compared every part heading, minute allocation, `Show:` method and engine declaration against the section plan. All match.
- Checked all four invariants. Every warm-up requires a visible response. Every launch or guided comparison includes a teacher check of individual responses. Each day provides independent work and a targeted group or repair branch. Every exit is individually answered and handed forward.
- Verified the following timing arithmetic. Parallel activities count once in elapsed classroom time.

| Day | Part minutes in order | Total | One-adult and independent-work check |
|---|---|---:|---|
| 29 | 5 + 5 + 15 + 7 + 10 + 3 + 5 | 50 | Ten parallel stations. Two six-minute trials and a three-minute switch. Ten independent minutes for graphing and energy tracing while the teacher works with the E28 group. Concurrent wall posting. |
| 30 | 5 + 5 + 15 + 7 + 10 + 3 + 5 | 50 | Same trial allocation. Three reports at 45 seconds use 135 of 180 seconds, leaving 45 seconds for transitions and closure. Ten independent minutes for ranking and E29 repair. |
| 31 | 5 + 5 + 4 + 12 + 7 + 12 + 5 | 50 | Two setup minutes, six testing and four posting. Ten recorders have 240 seconds for posting, equivalent to 24 seconds each even if serialized. Twelve independent minutes for copying and plotting. |
| 32 | 5 + 7 + 10 + 15 + 8 + 5 | 50 | Teach and Together total 17 minutes. Six guided rows have 600 seconds, averaging 100 seconds per row for calculation, simultaneous board display and feedback. Independent work lasts 15 minutes. Partners use three minutes for checking and five for planning. |
| 33 | 5 + 10 + 15 + 10 + 5 + 5 | 50 | The three group tasks use five minutes each. Ten independent minutes support evidence checking and the E32 group. Two proposed revisions share five minutes. |

- Investigation-run independent work totals `10 + 10 + 12 + 15 + 10 = 57` of 250 minutes, or 22.8%. The four investigation days alone provide 42 of 200 minutes, or 21%. Both exceed the 20% run floor. The explicit day exceeds its 13-minute independent floor.
- Cleanup on each wet day allows two minutes for concurrent waste, rinsing and goggle care, followed by `5 sinks × 6 turns = 30 students` and `6 × 50 seconds = 300 seconds` per sink. This fits exactly under the stated rehearsal condition. Actual sink throughput and room supervision remain unverified.
- The exits use simultaneous written responses. The separate marking allocations for 30 students are 15, 15, 15, 35 and 20 minutes respectively. Day 32 correctly includes `30 × (30 + 40) seconds = 35 minutes` for the exit and written trial line.
- Verified home durations of 35, 35, 35, 38 and 36 minutes. Teacher prose counts are 712, 741, 750, 548 and 565 words. Student page counts including referenced questions are 148, 126, 164, 140 and 127 words. Day 31 is exactly at its teacher prose cap.
- Checked the day 26 criteria phrases, day 28 question-board and arrow handoff, all relevant handback rows, and the day 34 section-plan pickup. Day 34's lesson file is not yet written, so the receiving lesson cannot be verified. Its planned warm-up and independent group address the E33 result.
- Checked the [source unit](https://openscied.org/instructional-materials/7-2-chemical-reactions-energy/), [salt temperature directions](https://chem.washington.edu/lecture-demos/heat-solutions) and [secondary laboratory safety guidance](https://www.acs.org/content/dam/acsorg/about/governance/committees/chemicalsafety/publications/acs-secondary-safety-guidelines.pdf). The student tasks require no personal family, home or financial disclosure.
- Both day-shape reports had no in-scope findings. The full `lesson.py check` stopped at the sandbox temporary-directory error. `frame.py check science-grade-7` returned zero failures. Direct nonprinting `check_day` and `new_day_gates` checks returned zero failures, with two informational notes about the unwritten day 34.
- Printed page fit, actual classroom timings, household implementation and local chemical stocks were not tested. The timing judgments above are calculations from the written instructions. No factual finding rests on memory alone.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:science-grade-7:29": {"courses/science-grade-7/u02-2/d029.md": "9be9389fd25319bc"}, "day:science-grade-7:30": {"courses/science-grade-7/u02-2/d030.md": "4dec306675a926a0"}, "day:science-grade-7:31": {"courses/science-grade-7/u02-2/d031.md": "af7daa4b8fc64c34"}, "day:science-grade-7:32": {"courses/science-grade-7/u02-2/d032.md": "5ce4af815e65383e"}, "day:science-grade-7:33": {"courses/science-grade-7/u02-2/d033.md": "a6ffab116121d02a"}} -->
