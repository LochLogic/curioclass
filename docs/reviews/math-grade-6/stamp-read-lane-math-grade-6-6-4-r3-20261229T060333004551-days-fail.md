STATUS: FAIL  
Line: days math-grade-6 108-111

I read days 108 through 111 in full and in order, including the teacher, student and home paths, then checked the linked items, exit evidence, previous and receiving pages, and repair records. All four days follow the explicit engine's part order and meet its nominal independent-work floor. Two day-level faults remain, involving a restrictive practice key and an incomplete guided check. The section-level M repair discrepancy is counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d109.md:55, 124 and items.csv:1167 | FIRM | key | `s06-P109-10` asks students to show that `(3/4)^2` exceeds one half. Its `Needed for has it` requires the comparison with `8/16`. A student who correctly shows `0.75² = 0.5625 > 0.5` has answered the entire question without satisfying that stated requirement. This breaks the key rule that other true reasons receive credit, lessons.txt:41, numbered lesson 41. | Require a correct evaluation and a valid comparison with one half. Keep the sixteenths method as an example. Change “Look for a reason based on 8/16” to “Check the comparison with one half. Accept any correct justification.” |
| d110.md:45, 108 and u06-4.md:58 | FIRM | engine | The guided item asks for one face area and the entire surface area. Every student shows I or O, but the teacher reads at most ten corrected face areas and has no check of all 30 numerical results. The section requires every guided answer on paper, scanned before feedback. `DEFAULTS.md:6` and `LESSON-DAY.md:180` require that check. The current 90 + 90 + 60 + 50 + 10 = 300 seconds leaves no additional scan. | Have students display one large row containing the base decision, face area and total. Allow 90 seconds to calculate, 120 seconds to scan 30 rows at four seconds each, 50 seconds for feedback and correction, 30 seconds to recheck up to ten corrected rows, and ten seconds to switch. Total 300 seconds. Keep both widespread and individual feedback branches. |
| d108.md:41 | SOFT | content | The six-by-six array and stack establish the power counts, but the unit's explicit connection between square side and area at s06.md:240 is left implicit in the dot drawing. | Say that the array represents a square of side six units containing 36 unit squares, then connect six such layers to 216 cubic units. Retain the existing example and minutes. |
| d109.md:17, 53–55 | SOFT | one-adult | The page displays one task at a time. Students outside the repair group are told to verify fractional products with another grouping, but the first independent item is the whole-number product `(2 × 11)^2`. The page leaves the initial display choice unclear while the teacher is occupied. | Display `s06-P109-8` for the first five minutes. Have students calculate and verify it by grouping the first two and last two factors in turn. At minute six bring everyone to P109-7, with the returning group then completing P109-8. |
| d111.md:49–51 | SOFT | timing | Students outside the repair group already place parentheses for 54 and 324 and verify the products during the first five minutes. The next five minutes assign substantially the same grouping problem again. On the full path this gives those students ten minutes on one short grouping case. | Use the first five minutes for the two target products and their checks. At minute six have early finishers annotate both expansions and justify which factor changed, then begin their two rewrites. Returning students complete P111-5 in the stated interval. Retain the three-minute version for the 43-minute path. |

Counts: 2 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 108 | 0 | 1 |
| 109 | 1 | 1 |
| 110 | 1 | 0 |
| 111 | 0 | 1 |

**Data fixes for the lead**

- `items.csv`, `s06-P109-10`, `steps` → `Needed for has it: Evaluate (3/4)^2 correctly and justify why its value is greater than one half. Accept any valid comparison. | Extra, never required: One method compares 9/16 with 8/16.`
- Retain the existing answer, which is a valid sample. Raise the item and day versions under `LESSON-DAY.md:320–321` when changing the key.
- The section report gives the separate `errors.csv` and `materials.csv` changes. No change to the four `days.csv` goals or exit identifiers is needed.

**For the layer above**

The section report carries the unit's home-minute discrepancy and the day 109 repair requirement. No additional change to a higher layer is needed.

**Checked / not checked**

- **Engine and minutes.** All four days use 5 + 10 + 5 + 18 + 7 + 5 = 50 minutes. Dropping Partners gives 43 minutes. Adding two independent minutes gives 45. A five-minute small group leaves 13 minutes of independent work, meeting the floor. Day 111's short route includes the general-claim question in those independent minutes. The home paths total 40 minutes each.
- **Retrieval and handoffs.** The ordinary openings retrieve days 31, 50, 70 and 26 respectively, alongside the rotating algorithms. The four return routes agree with handbacks.csv:121–125. I checked day 107's outgoing J repair, the intervening M, N and O routes, day 112's receiving V repair at d112.md:34–36 and 52, and the persistent-error grouping at d117.md:44–50.
- **One adult.** Paper preparation precedes teaching. Fifteen pairs speak concurrently, with two minutes covering one minute per speaker. A two-second exit-attempt scan of 30 students takes 60 seconds during their independent work. The last 30 seconds collect slips. No second adult, simultaneous individual interviews or unsafe materials are required.
- **Reading load.** Using `lesson.words()`, the student pages including referenced questions contain 199, 180, 178 and 143 words. Conservative totals including the current ticket, preceding returned ticket and all applicable contrast and dot text are 347, 305, 299 and 262 words. All remain below 400. Teacher prose counts are 747, 742, 725 and 737. Home prose counts are 109, 95, 102 and 88.
- **Mechanical checks.** Both requested day-shape reports passed. `lesson.py check` stopped because the sandbox had no usable writable temporary directory. The fallback frame check had zero failures. Direct read-only `check_day`, `new_day_gates` and `check_piece` calls produced no failures. The four notes about the number 21 refer to the kit header.
- **Sources and safety.** Checked the four linked lesson narratives listed in the section report and the matching credit lines. The supplied cases use paper, drawings and invented quantities. No compelled personal disclosure or physical safety issue was found.
- **Limits.** No generated pages, print rendering, previous reviews or history were opened. Physical print fit and classroom execution remain untested. The supplied error predictions rest on memory.

**Exit-by-exit teaching and answer audit**

| Item | Where the required work was taught | Where checked for an available answer | Result |
|---|---|---|---|
| `s06-X108` | d108.md:39–47 teaches exponent counts and growing collections. Lines 51–53 connect doubling, repeated products and a fifth power. | Teacher examples, student page lines 100–122, Dot collections, Worked contrasts and the returned factoring ticket. | The sevenfold growth case is fresh. Four factors give `7^4 = 2401`, with a new factor for each step. No copyable answer found. |
| `s06-X109(a)` | d109.md:39, 45, 49 and 55 teach the complete base, outside coefficients, decimal squaring and grouped products. | Student page lines 102–128, the model expansions, repair contrast and earlier dot ticket. | The two decimal products are fresh. Their values are 0.12 and 0.36. Neither expansion is supplied. |
| `s06-X109(b)` | d109.md:41 establishes the zero convention. Lines 49 and 55 teach comparisons using fractional and decimal benchmarks. | The same materials, including the `6^0` example and independent exponent-on-nine question. | The particular ordering is new. `0.04 < 0.25 < 1`. The earlier zero-power convention teaches the rule without supplying this order. |
| `s06-X110(a)` | d109.md:45 and d110.md:39–51 teach substitution, square and cubic units, decimal volume and fractional surface area. | Both method demonstrations, guided face calculation, independent cube tasks, student page lines 98–118 and returned E109. | No earlier worked cube uses the same 0.6 cm edge for both measures. Volume is 0.216 cubic centimeter and surface area is 2.16 square centimeters. |
| `s06-X110(b)` | d109.md:43 teaches exponent precedence and equal-priority multiplication and division from left to right. d110.md:51 revisits grouping and division before addition. | Earlier order examples, independent missing line, Worked contrasts and the student page. | The operation sequence is fresh. `25 + 8 × 2 = 41`. No answer is supplied. |
| `s06-X111` | d104.md:47 distinguishes numerical agreement and general equivalence. d106.md:43–47 and d107.md:41–53 establish collecting and factoring. d111.md:39–51 teaches expanding and comparing numerical powers. | Day 111 teacher and student pages, the grouping targets, P111-7, Worked contrasts, earlier unit examples and returned E110. | The sum contrast is withheld until day 112. The two sides give 50 and 625. The key accepts another exact correction with the comparison shown. No copyable answer found. |

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:108": {"courses/math-grade-6/u06-4/d108.md": "c74d8ec567e3b54f"}, "day:math-grade-6:109": {"courses/math-grade-6/u06-4/d109.md": "c6b164ced3460eef"}, "day:math-grade-6:110": {"courses/math-grade-6/u06-4/d110.md": "b4522f75242f9003"}, "day:math-grade-6:111": {"courses/math-grade-6/u06-4/d111.md": "5769026af0785001"}} -->
