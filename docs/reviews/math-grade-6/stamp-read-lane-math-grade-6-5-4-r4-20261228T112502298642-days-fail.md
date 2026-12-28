STATUS: FAIL
Line: days math-grade-6 93-95

I read days 93, 94 and 95 in full, in order, including their student and home directions, expanded item stems, relevant earlier teaching, materials, keys and handoffs. Days 93 and 94 run independent assessments with the Check-engine exceptions. Day 95 has a substantive all-student check, differentiated repair and individual retry. Its no-copy exit path cannot deliver the assigned private prompts in the allotted time. The independent-work fault originating in the section plan is counted there once.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d095.md:72–84` | FIRM | one-adult | The no-copy path requires privately giving each student just the assigned retry on blank paper after covering the board. Lines 72–80 allocate 60 seconds to distribution, 480 seconds to solving and 60 seconds to collection. One adult has 60 ÷ 30 = 2 seconds per student to supply a private written prompt. Even the shortest card has 26 prose words including its heading and name line. Writing thirty complete versions in the six preparation minutes at line 28 would require about 130 words per minute before the route sheets. No workable alternative is specified. This breaks `LESSON-DAY.md:136–139` and the one-adult rule in `ENGINES.md:78`. | In the no-printer room, write the common algorithm and explanation directions once on the board. During the six preparation minutes, handwrite only the assigned expressions on numbered blank slips, allowing 10 seconds each for 30 = 300 seconds. For Retry 6, use a common board sentence with blanks for the supplied length and project count, and put those two values on its private slip. Keep all other expressions private. Use the remaining minute to order the slips. Retain the existing one-minute distribution, eight-minute solve and one-minute collection. Have students copy the selected repair contrast from the board during Groups. |
| `d093.md:63–66` | SOFT | timing | Home directions reserve five finishing minutes in Skip, but the timed parts total only 34 + 6 = 40 minutes. The generated home duration therefore omits the five-minute reserve. The extra time is explicitly available, so the assessment opportunity survives. | Put the five finishing minutes in the timed inventory part and retain the full 45-minute home sitting. Have the lead reconcile the home-duration checker’s treatment of an Application day running the Check engine if necessary. |
| `d094.md:67–68` | SOFT | handoff | The parent collects the paper and all steps, then asks the child to compare a separate list of results. The home assessment directions never tell the child to make that list. | Add “Copy each final result onto a separate numbered scrap as you work. Keep that scrap for review.” |
| `d095.md:38–42` | SOFT | timing | The teacher has four minutes to inspect choices on two returned papers. At four seconds per student per paper, 30 × 2 × 4 = 240 seconds, using the entire window before allowing students to read and mark. The wording also permits one combined four-second inspection, which would fit. | Specify one combined inspection per student. Have students place the two circled entries side by side. Allow 120 seconds for reading and marking and 30 × 4 = 120 seconds for the combined scan, with students checking their choices during the scan. |

Counts: 1 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 93 | 0 | 1 |
| 94 | 0 | 1 |
| 95 | 1 | 1 |
| **Total** | **1** | **3** |

Data fixes for the lead: None additional to the section report. Preserve the existing assessment and exit IDs, assigned-slip separation and `handbacks.csv:105–108`.

For the layer above: The day 95 parallel-work conflict is reported once in the section report. No additional higher-layer change identified.

Checked / not checked:

- **Mechanical checks.** Both verbose day-shape reports returned zero findings. The original `lesson.py check` stopped because the sandbox had no usable temporary directory. The read-only retry with browser printing disabled reported zero failures on the three days, and `lesson_course.py math-grade-6 93 95` confirmed zero failures across all three days and nine pieces. `frame.py check math-grade-6` returned zero failures. Printed side counts were not checked.
- **Mechanical notes.** The number 21 reported against days 93 and 94 is the kit version. Day 96 is unwritten. These are informational notes.
- **Engines.** Day 93 explicitly substitutes Check with a reason at `u05-4.md:86–88`. Day 94 is Check. Both retrieve earlier work and collect independent evidence without an extra exit. Day 95 retrieves at line 34, uses `Show: mark the page` with teacher redirection at line 42, teaches the largest group at lines 46–53 and assigns one individual exit at lines 70–80. The independent-work issue is counted in the section report.
- **Minutes.** Day 93 runs 5 + 34 + 6 + 5 = 50. Day 94 runs 5 + 10 + 13 + 17 + 5 = 50. Day 95 runs 5 + 5 + 10 + 15 + 5 + 10 = 50. The scheduled shorter paths retain 45 minutes by removing the unrelated opening, as the scope permits. Each repair round uses 60 + 60 + 90 + 90 = 300 seconds, with the final scan costing 30 × 3 = 90 seconds.
- **Marking.** Day 93 budgets 5 + 4 × 20 + 20 + 15 = 120 seconds per product. Day 94 budgets 4 × 15 + 2 × 20 + 20 = 120 seconds per paper. Each costs 60 minutes for thirty students. Day 95 budgets 30 × 60 + 30 × 20 = 2,400 seconds, or 40 minutes, subject to the workload assumption noted above.
- **Reading load.** Using `lesson.words()` on expanded material, the student pages contain 201, 68 and 214 words respectively. The day 95 route sheet adds 101 and the longest assigned retry adds 41, giving 356 words for all newly supplied student text. Returned work is used selectively. No required reading of every earlier stem was identified.
- **Safety and access.** The tasks supply fictional quantities, require no family disclosure, and involve drawing without physical cutting or measuring. Blank grids, enlarged print, dictated explanations and teacher reading without mathematical cues are available.
- **Handoffs.** `d092.md:93` promises held feedback and a scaling repair. `d093.md:35`, `d094.md:27` and `d095.md:38–53` carry it. The two assessment comment periods and E92 return consume 1 + 2 + 2 = 5 minutes. `u06-1.md:79–82,155–157` schedules the return, matching calculation and further five-minute group. The receiving day page could not be checked because it does not yet exist.

**Scored-item teaching and answer-exposure check**

The following references are day-file line numbers. For each item, I checked the expanded student stem, teacher directions before submission, opening, accompanying sheets and available earlier work. I also checked the timing of the numerical key and the separation of the six retry masters.

| Item | Where the required work was taught | Where the answer was sought and result |
|---|---|---|
| P1a | `d082:38,48–50`, `d083:40,46–48`, `d085:46–54` teach estimation, alignment, exchange and labeled sketches. | `d093:37–45,94–100` gives the dimensions and requirements without the combined length or choice of operation. |
| P1b | `d082:52–54`, `d083:42,54–56` teach subtraction, trades and inverse checking. | `d093:94–104` supplies the removed amount. Students must establish the preceding total and remaining length. |
| P1c | `d076:41`, `d085:40–42`, `d086:41–47`, `d087:40–42` teach rectangle area, square units, partial products, scaling and estimation. | `d093:41–45,106–112` supplies the width. The teacher explicitly withholds the operation explanation. |
| P1d | `d063:42`, `d090:40`, `d092:40–48` teach interval counting, quotient estimation and equal scaling. | `d093:94,114–116` gives spacing and asks for complete intervals. No count or transformed division is supplied. |
| P2 | `d089:41–47`, `d090:40,46–54` teach long division, loose remainders and multiplication checks. | `d093:47–53,118–124` supplies inventory and capacity without either count or the check. |
| S1 | `d082:48–50`, `d083:40–48` teach equal-place addition. | `d094:33–39,94–96` leaves the addends horizontal. `key-94.md:14` is withheld until completion. |
| S2 | `d082:52–54`, `d083:42` teach trading across empty places. | `d094:37–39,98–100` supplies no trades. `key-94.md:15` is withheld. |
| S3 | `d085:40–48`, `d087:40–48` teach shifted partial products and decimal placement. | `d094:41–43,102–104` supplies no partial rows. `key-94.md:16` is withheld. |
| S4 | `d091:40–48`, `d092:40–54` teach quotient units, equivalent scaling and decimal continuation. | `d094:41–43,106–108` supplies no selected scale. `key-94.md:17` is withheld. |
| S5 | `d089:41–45`, `d090:46–54` teach zero placeholders, three-digit divisors and verification. | `d094:45–49,112–116` supplies no quotient or check. `key-94.md:18` is withheld. |
| S6 | `d089:47`, `d090:40,54`, `d091:52` teach fractional remainders and dividend restoration. | `d094:45–49,118–122` supplies the no-waste condition without the exact share. `key-94.md:19` is withheld. |
| X95a | `d083:40,48`, `d095:48,61` teach alignment and its repair. | `routes.md:16`, the returned work and `retry-1.md:12` use different values. No matching answer supplied. |
| X95b | `d083:42`, `d095:48,61` teach exchanging through zeros. | `routes.md:17` and `retry-2.md:12` use different differences. No matching answer supplied. |
| X95c | `d085:40–42`, `d087:40–42`, `d095:49,62` teach product units and row shifts. | `routes.md:18–19` and `retry-3.md:12` use different products. No matching answer supplied. |
| X95d | `d091:40–42`, `d092:40–48`, `d095:50–51,63–64` teach equal scaling and quotient units. | `routes.md:21,23`, the earlier E92 slip and `retry-4.md:12` use different dividends and divisors. |
| X95e | `d088:43–45`, `d089:41–45`, `d095:50–51,63–64` teach removed amounts and empty quotient places. | `routes.md:20,24` and `retry-5.md:12` omit the target quotient. The sharing version is separately assigned. |
| X95f | `d089:47`, `d090:40`, `d095:51,64` teach distributing the remainder among equal shares. | `routes.md:22` and `retry-6.md:12` use different cases. Retry 5, which has the same whole quotient, is withheld from this student. |

No same-question answer giveaway or incorrect scored key was identified. The numerical checks and teaching references are based on the current files. The error predictions are the plan’s explicitly memory-based judgments. The physical print layout and classroom performance remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:93": {"courses/math-grade-6/u05-4/d093.md": "a82e4b6e728641a7"}, "day:math-grade-6:94": {"courses/math-grade-6/u05-4/d094.md": "1d1f42b9b49799a2"}, "day:math-grade-6:95": {"courses/math-grade-6/u05-4/d095.md": "0d1e546046ac7abf"}} -->
