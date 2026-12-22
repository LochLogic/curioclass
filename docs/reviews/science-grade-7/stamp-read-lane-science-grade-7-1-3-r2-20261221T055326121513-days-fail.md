STATUS: FAIL
Line: days science-grade-7 13-17

I read all five days in order, including their teacher, student and home material, and traced their referenced items through the planning records. Day 13 correctly uses the Check exception. Days 14 to 17 have substantive retrieval, visible all-student checks, independent work and exit handoffs. Two FIRM findings remain, concerning the earlier evidence needed on day 14 and the gas-test evidence omitted on day 16. I found no demonstrated safety fault, incorrect numerical key or unavoidable one-adult timing failure.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d014.md:7-11,19,41-45` | FIRM | handoff | The teacher is told to display the day 12 candidate grid, then use the Amber, Dune and Copper conclusions. The four-candidate grid belongs to day 11 (`materials.csv:40`, `items.csv:83`, `ledger.csv:521`). Day 12 supplies three runs against Amber and a qualified claim (`materials.csv:41-42`, `items.csv:57`). The listed day 14 dependencies omit both the earlier grid and the day 10 observation records. A teacher following the preparation list cannot recover the named four-candidate evidence from the day 12 sheet. | Name the retained day 11 grid **Which records conflict?** and the returned day 12 qualified claim separately. Display the day 10 class trial table, or its labeled fallback, alongside them. Add the necessary earlier sheets to `leans_on` and the preparation list. Use the day 11 grid for the candidate conclusions and the day 12 repeat record for the qualification about comparable conditions. |
| `d016.md:38-46`, `sort.md:10-24` | FIRM | lost | Day 16 teaches the density and condensation comparison but omits the supplied gas-test evidence required by `days.csv:17`, `source-map.csv:10` and `scope-and-sequence.md:17`. The day 17 invented supplement does not supply that portion of day 16. | Restore the reported heated-water flame observation from the [teacher edition, printed page 297](https://d16dnhlej6sizh.cloudfront.net/assets/portal/1670347273-7.1%20Teacher%20Edition.pdf#page=305). During the water row, have students distinguish the flame observation from the density comparison and state what remains unresolved. Use the existing five-minute water-row allocation. No live test. |
| `d014.md:35-37,81,91-109` | SOFT | other | The useful qualified-claim sentence frame appears only on the teacher page. Students who need it have to remember it while annotating their model. | Print the frame directly below the independent annotation prompt, as required by `LESSON-DAY.md:207-208`. |
| `d015.md:32-40,44` | SOFT | ladder | Students predict the intact-particle outcome explicitly, but the directions leave the changed-grouping prediction implicit until the exit. Also, both observed outcomes have already been read before the initial prediction is requested. | Ask students to write what each account would lead them to expect before comparing the two sketches with the reported cooling results. Keep both accounts provisional and accept different testable predictions for regrouping. |
| `d015.md:60-69`, `d016.md:66` | SOFT | handoff | The home version says to cut six pieces without identifying the four rounds and two squares or the two identical starting loops. The next day's count and changed-neighbor exercise assumes that starting arrangement. | Specify four round and two square paper pieces. Start with two loops containing two rounds and one square each. Save the before and after sketches for day 16. |
| `d016.md:40-42` | SOFT | timing | Two minutes locating conditions plus three rows at five minutes each uses all 17 minutes. Reading the supplied report separately and posting the results have no explicit allowance. These can fit if included in the existing steps. | Use the opening two minutes for uncovering, reading and locating the conditions together. Include posting each result in its five-minute row, with the final minute of that row reserved for checking and recording. |
| `d017.md:37-41` | SOFT | timing | Four rows at three minutes each consume all 12 minutes. The initial reading and any repeat board scan must fit inside those row allocations. A separate preliminary reading would exceed them. | State that each three-minute cycle includes reading the relevant evidence, writing, scanning and correcting. For example, allow 30 seconds to read, 45 to write, 45 to scan 30 boards at 1.5 seconds each and 60 to correct and recheck. |
| `d017.md:43-49,98-102`, `claim.md:10-20` | SOFT | content | The independent claim asks which account fits each treatment. It leaves the actual identity judgment and identification of the changed variable less explicit than the day goal and no-kit requirement. A student could describe two accounts without stating whether the electrical gases match the heated vapor. | Add a direction to name the treatment changed, state whether each electrical output is supported as unchanged water, and connect that judgment to the recorded conditions before proposing the particle account. Preserve the two observations and limitation. |

Counts: 2 FIRM, 6 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 13 | 0 | 0 |
| 14 | 1 | 1 |
| 15 | 0 | 2 |
| 16 | 1 | 1 |
| 17 | 0 | 2 |
| **Total** | **2** | **6** |

Data fixes for the lead:
- `materials.csv:40`, **Which records conflict?**, change `used_days` from `11` to `11 14`. Retain a class copy for the day 14 review.
- `materials.csv:42`, **Claim and evidence for day 12**, change `used_days` from `12` to `12 14`. Note its return with comments on day 14.
- `materials.csv:63`, **Water, singles and pair**, change `used_days` from `10 11` to `10 11 14`. Retain the class copy through day 14. Make the corresponding change to the contingency record **Replacement observations for day 10** at `materials.csv:35` when that route is used.
- `items.csv:95`, `s01-P16-2`, add the flame-evidence question and corresponding answer, look-for and meeting sample described in the section report. Keep the existing density calculations and missing-temperature comparison.
- `items.csv:58`, `s01-P17-1`, if adopting the SOFT clarification, add the changed treatment and identity judgment to the stem and look-fors. Keep `claim.md:10` identical to that stem.

For the layer above: Correct the section plan's day 16 evidence allocation and E14/E15 printed-question descriptions as detailed in the section report. The upstream day 17 goal-map wording also needs the correction identified there. No change to the days.csv goals, assessment limits or minutes is needed.

Checked / not checked:
- The requested course shape and both verbose day-shape reports ran. No reported exception names these five days. `lesson.py check` stopped for lack of a writable temporary directory. The fallback frame check passed with zero failures. Separately, the read-only `check_day` and `new_day_gates` routines returned no failures or notes for these five files. Printed side counts and exit-ticket fit remain unverified.
- **Day 13** totals 5 + 30 + 10 + 5 = 50 minutes. The Check engine exempts it from the teaching-day Warm-up, Show and exit requirements. Thirty packets collected in five minutes permit ten seconds each. The separate marking estimate is 30 × 90 seconds = 45 minutes. All six checkpoint property values and their stated conditions agree with the unit case.
- **Day 14** totals 5 + 10 + 5 + 10 + 10 + 5 + 5 = 50 minutes. The opening response is exactly 15 minutes. The teacher checks the marked sheets before group work. Independent work names the checkpoint group.
- **Day 15** totals 5 + 8 + 15 + 12 + 5 + 5 = 50 minutes. The group sequence uses 2 + 3 + 3 + 4 + 1 + 2 = 15 minutes, including collection. The prediction scan precedes group work. The independent task and E14 group are identifiable.
- **Day 16** totals 5 + 5 + 17 + 13 + 5 + 5 = 50 minutes. The condensation drawings receive an individual scan and a specified correction. The density calculations are correct, including 0.90 and 0.94 g/mL for the comparison requiring a repeated temperature measurement.
- **Day 17** totals 5 + 6 + 12 + 15 + 7 + 5 = 50 minutes. Teach and Together use 18 minutes, independent work uses 15 and Partners uses seven. All four rows require every student's board before advancing. The day 18 handoff is supported by `handbacks.csv:50-51` and `items.csv:114`.
- The investigation run provides 10 + 12 + 13 + 15 = 50 independent minutes out of 200, or 25%. The five-minute shares allow six speakers × 45 seconds = 270 seconds, leaving 30 seconds for transitions. Written participation and passing are available.
- All five home versions fall within their applicable minute ranges. Paper-only work, teacher-prepared cards, no live gas or flame tests and no compelled personal disclosure are consistent with the section's safety limits.
- Checked the reported water observations against the [teacher edition, printed pages 297 and 309](https://d16dnhlej6sizh.cloudfront.net/assets/portal/1670347273-7.1%20Teacher%20Edition.pdf#page=317). The error examples are explicitly memory-derived in the unit register. Timing judgments are desk estimates, without a classroom trial. The receiving day 18 lesson was outside the assigned day read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:science-grade-7:13": {"courses/science-grade-7/u01-3/d013.md": "687145a70085fa70"}, "day:science-grade-7:14": {"courses/science-grade-7/u01-3/d014.md": "daffd2cea7ded9e9"}, "day:science-grade-7:15": {"courses/science-grade-7/u01-3/d015.md": "1d7124dcb4fcb605"}, "day:science-grade-7:16": {"courses/science-grade-7/u01-3/d016.md": "56ba8ddb297184d4"}, "day:science-grade-7:17": {"courses/science-grade-7/u01-3/d017.md": "fcff28e00d9e1915"}} -->
