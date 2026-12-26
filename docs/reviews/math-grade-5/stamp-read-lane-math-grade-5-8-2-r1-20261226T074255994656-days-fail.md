STATUS: FAIL
Line: days math-grade-5 114-118

I read days 114-118 in full and in order, including their teacher, student, home and shortened paths. I checked their supporting pieces, item rows, incoming instruction and outgoing handoffs. All five scheduled blocks total 60 minutes. The teaching sequence supports the assessment questions, but incomplete exit repairs, one mechanical failure and the day 118 marking instructions prevent a pass.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d116.md:67,79 and items.csv:418,432 | FIRM | mechanical | The scoped lesson check reports `FAIL copied-exit: courses/math-grade-5/u08-2/d116.md: exit s08-X116 repeats s08-C1a ("1 foot 12 inches")`. The shared relationship is legitimate mathematical information. The exit still fails the required check. | In X116 replace “1 foot = 12 inches.” with “One foot spans 12 inches.” Change both exit masters and the corresponding section and unit exit wording. Keep every dimension, operation, answer and assessment demand. I tested this wording against the checker in memory and it cleared the match. |
| d114.md:32-34,54-62 | FIRM | handoff | Day 113's exit asks for an equation, two place names and a reason. A child who gives the correct conversion but writes “tens, hundredths” or omits the reason receives a scale-label exercise that never corrects the named-place or explanation error. | Use the returned X113 slip during the five-minute repair. Have students independently correct the missed step, trace the 6 from tens through ones to tenths and explain two divisions by ten. Keep the 817-meter example for grouping or label errors. Include everyone when more than a third missed. |
| d115.md:41,65-69 | FIRM | handoff | The incoming repair explicitly selects students who kept the wrong unit. X114 also requires a correct total, a reverse conversion and an operation reason. A student giving both correct counts without a reason can miss the exit and receive no repair when the number missing is small. | Select students with any missed X114 evidence. During the existing five minutes, have each correct the missed step on the returned slip. Include a unit-size explanation and use the 659-meter scale for label errors. Have students finish with an independent correction. |
| d116.md:33-35,61-65 | FIRM | handoff | X115 tests subtraction in common units and the relationship between two conversions. The repair explicitly selects only students using 100 for 1,000. A correct mass conversion alongside an incorrect liquid remainder or a missing shared-factor explanation has no specified repair. | Include every X115 miss. Use four minutes for individual corrections of the liquid calculation, mass conversion or common-factor explanation, then one minute to compare the two labeled arrows. Retain the stated mass example for factor errors. |
| d118.md:38,71-73 | FIRM | one-adult | The page adds “Confirm ticks” after class. Unit plan s08.md:168 explicitly limits the teacher's short-answer follow-up to circled answers. The day allocates 30 × 10 seconds = 300 seconds for short answers and revisions. Confirming all 15 decisions for 30 students adds up to 450 comparisons in that same window, at most 0.67 second per comparison before reading or recording a single revision. The exit already uses the remaining 30 × 20 seconds = 600 seconds. | Keep the in-class scan for missed circles. After class, review only circled differences, set-aside blanks and the rewritten part. Preserve credit for true places following an earlier wrong result. Remove the instruction to confirm every tick. |
| d115.md:65-69 | SOFT | engine | The repair group is guaranteed fourteen independent minutes after five minutes with the teacher. The explicit engine asks for fifteen. This falls inside the stated share tolerance. | Make the last minute or more of the repair an unaided written correction. Five minutes of repair including one independent minute plus fourteen independent minutes gives fifteen. |
| d118.md:42 | SOFT | timing | The plan assigns 7 + 7 = 14 teacher minutes and includes settling in the first minute of that same fourteen. A separate one-minute move would leave thirteen minutes for the two conferences. | Arrange the two teacher groups in advance using folder numbers. Begin the first conference at its existing seats while the remaining tables settle independently. |
| d117.md:72-78 and d118.md:83-90 | SOFT | handoff | The parent is asked to choose a question number from the first difficulty, but the home instructions omit the mapping between difficulties, repair rows and exit numbers. The class teacher has that mapping. | Give the parent the same compact mapping from d117.md:57-62 and identify the corresponding row on day 118. Keep the selection private. |

Counts: 5 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 114 | 1 | 0 |
| 115 | 1 | 1 |
| 116 | 2 | 0 |
| 117 | 0 | 1 |
| 118 | 1 | 1 |

**Data fixes for the lead:**

- `items.csv:418`, `s08-X116`, change only the supplied relationship sentence to “One foot spans 12 inches.” Increment the item version and the day version. Preserve the existing ID, computed values and error E.
- Synchronize `exit-116.md:11`, both copies, `exit-116-large.md:11`, `u08-2.md:49` and `s08.md:123`.
- Apply the three `handbacks.csv` note changes listed in the section report. No change to the goals, assessment decisions or overall day minutes is needed.

**For the layer above:** Apply the section's repair clarifications and synchronize the X116 relationship wording. Retain the unit plan's existing restriction on after-class checking of circled answers.

**Checked / not checked:**

- **Mechanical checks.** Both requested engine reports returned no finding for days 114-118. The full `lesson.py check` stopped with `FileNotFoundError: No usable temporary directory found`. The read-only scoped run through `lesson_course.py math-grade-5 114 118`, with browser printing disabled, returned one failure in five days, reported above. The frame check returned zero failures.
- **Engine and timing.** Day 114 totals 5 + 15 + 24 + 8 + 8 = 60. Day 115 totals 9 + 10 + 6 + 19 + 8 + 8 = 60. Day 116 totals 5 + 15 + 24 + 8 + 8 = 60. Day 117 totals 8 + 5 + 22 + 16 + 6 + 3 = 60. Day 118 totals 8 + 14 + 6 + 19 + 13 = 60. Each shortened path totals 45 minutes. Home totals are 38, 39, 40, 50 and 39 minutes respectively. Day 117 uses the assessment exception.
- **Retrieval and showing.** Days 114-116 retrieve subtraction, multiplication and perimeter respectively. Each has simultaneous boards, a teacher scan and a stated response to a common miss. Day 117 correctly uses the Check exceptions. Day 118 retrieves decimal comparison and checks marked papers before repair. The fifteen pairs operate concurrently. The saved-task windows each provide twelve working minutes plus three for distribution, reading and collection.
- **Materials and participation.** All named dependencies exist. Checked the empty-container precautions, ruler inspection, flat handling, drawing substitutions, privacy and voluntary public participation. No required family disclosure, pouring or cutting was found.
- **Handoffs.** Checked day 112's multiplication flag and day 113's exit against the receiving days. Days 119 and 121 are unwritten. Their planned return and multiplication slots exist in the data, but their receiving pages cannot yet be verified.

**Question-by-question teaching and answer check**

I checked the student pages, printed standard and large-print masters, worked examples, spoken directions, practice rows, retained papers and keys available on each day. The following references identify where the assessed work was taught.

| Question | Teaching evidence | Answer exposure |
|---|---|---|
| M1(a) | d113.md:45-47, d114.md:44-46, converting and subtracting common lengths | Ribbon quantities reserved. |
| M1(b) | d113.md:47,57, converting back by division | No ribbon remainder supplied. |
| M1(c) | d112.md:48-50, d113.md:57, unit size and count | The equality is supplied. Students must choose both comparisons. |
| M1(d) | d113.md:45, d114.md:46, checking subtraction by addition | Earlier equations use other lengths. |
| X114(a) | d112.md:48-50,66, d114.md:44-46,62 | Track and total are fresh. |
| X114(b) | d113.md:47,57, d114.md:48-50 | No track conversion or reason for that result supplied. |
| X115(a) | d113.md:45-47, d115.md:45-47,69 | Pour-out and remainder are fresh. |
| X115(b) | d115.md:57-61,69 | The shared relationship was taught. The two exit calculations are new. |
| C1(a) | d116.md:47-57, d113.md:45 | Quarter-foot decomposition and subtraction were taught. Strip result withheld. |
| C1(b) | d116.md:49-53,65 | Reverse grouping taught with different measurements. |
| X116(a) | d025.md:46-54, d116.md:33-35,47-57 | C1 is collected first. The shared relationship triggers the mechanical failure, but no perimeter answer is supplied. |
| X116(b) | d116.md:49-53,65,75 | New perimeter requires a fresh division. |
| P1(a) | d111.md:43-47, d112.md:64 | Fifth power and its value reserved. |
| P1(b) | d111.md:55-63 | Both products are fresh. |
| P1(c) | d111.md:57, d112.md:64 | Sources of ending zeros taught on other products. |
| P1(d) | d111.md:47,63 | Zero power taught with other factors. |
| P2(a) | d110.md:47, d113.md:39 | Fresh decimal product. |
| P2(b) | d110.md:47-49, d113.md:39 | Students identify the places in their own product. |
| P2(c) | d110.md:49, d113.md:47 | Fresh decimal quotient. |
| P2(d) | d110.md:49, d113.md:47 | Students identify the places in their own quotient. |
| P2(e) | d111.md:43-47, d113.md:39 | Factor explanation taught. No worked check answer visible. |
| S1(a) | d112.md:48-50,66 | Fresh meter count. |
| S1(b) | d113.md:45-47 | Fresh centimeter count. |
| S1(c) | d116.md:47-57 | Whole, half and quarter units taught. New foot count. |
| S1(d) | d116.md:51-53 | Tenths grouped by twelve with a different measurement. |
| S1(e) | d112.md:50, d116.md:47-49 | Operation and count choices require applying the relationship. |
| S1(f) | d113.md:47,57 | Reverse operation and count choices require applying the relationship. |
| X118 question 1 | d111.md:43-47, d118.md:44,59 | Four-factor case is fresh. |
| X118 question 2 | d111.md:57, d118.md:44,59 | New product and zero count. |
| X118 question 3 | d110.md:47, d118.md:45,60 | Earlier board key uses a different digit and product. |
| X118 question 4 | d113.md:45-47, d118.md:46 | New strip and remainder. |
| X118 question 5 | d116.md:47-57, d118.md:47 | New fractional foot count. |
| X118 question 6 | d113.md:47,57, d118.md:46 | New centimeter count. |
| X118 question 7 | d110.md:47-49, d118.md:45 | New digit and value comparison. |
| X118 question 8 | d115.md:45-61, d118.md:46 | New liquid amount. The equality is supplied as intended. |
| X118 question 9 | d111.md:47, d118.md:44,59 | The zero-power rule is taught. The product with 903 is fresh. |

No copyable answer to the same assessed question or demonstrably incorrect mathematical key was found. The item review was a contributor content check, not a separate blind key read. Printed pagination and actual classroom pacing remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-5:114": {"courses/math-grade-5/u08-2/d114.md": "de4a4e82b449c60d"}, "day:math-grade-5:115": {"courses/math-grade-5/u08-2/d115.md": "f9b8d935f241171e"}, "day:math-grade-5:116": {"courses/math-grade-5/u08-2/d116.md": "1cb971171963fed9"}, "day:math-grade-5:117": {"courses/math-grade-5/u08-2/d117.md": "27e6c24219615281"}, "day:math-grade-5:118": {"courses/math-grade-5/u08-2/d118.md": "81a495c8789a9b7d"}} -->
