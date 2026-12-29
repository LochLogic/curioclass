STATUS: FAIL  
Line: days math-grade-6 108-111

I read days 108 through 111 in order, including the teacher, student and home paths, all 36 practice items and four exits, and the receiving instructions on days 107, 112 and 117. All four days have a substantive explicit engine and teach their principal mathematical goals. Two additional student tasks lack item rows. The shorter day 111 omission is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d108.md:75` | FIRM | content | The home Say question introduces `4^5` and its answer. No day 108 item contains that problem. `LESSON-DAY.md:54-57,264-271,291-294` and `DEFAULTS.md:10` require questions to have keyed rows and the home selection to come from the day's questions. The home version introduces a separate numerical task. | Replace the Say line with “How many factors of six describe the stack? Show me.” Expect `6 × 6 × 6 = 216` dots. Tie it to the already named `s06-P108-4`. This keeps the explanation and home minutes unchanged. |
| `d110.md:49` | FIRM | lost | Students without repairs must convert their fractional result to a decimal and check its size during the five-minute group. The preceding task, `s06-P110-4`, ends at `3/8` square centimeter. No row asks for or keys the decimal conversion. This breaks `LESSON-DAY.md:54-57,291-294` and `DEFAULTS.md:10`. It also leaves the independent group without a stated check of its answer. | Add `s06-P110-9` as specified below. Display it for students without repairs at the start of On your own. Have them convert, check by multiplication and compare with the bound. Reveal the check at minute six. Keep the other thirteen minutes intact. |
| `items.csv:1171` | SOFT | content | `s06-P110-2` is decimal subtraction, but its part is `a`, the addition part of `6.NS.B.3` in `parts.csv:30-33`. The student calculation and answer are correct. | Change only `part` from `a` to `b`. |
| `items.csv:1179` | SOFT | content | `s06-P111-2` is decimal multiplication, but its part is `a`, again indicating addition. | Change only `part` from `a` to `c`. |
| `d111.md:49-51` | SOFT | content | The first grouping target reuses `6 × 3^2 = 54` from `d109.md:45`. The earlier practice key also contains 324 as the contrasting wrong answer. Students still have to construct and justify the two groupings, so the earlier calculation does not supply the complete answer. | For fresher independent evidence, use `5 × 6^2`, with targets 180 and 900, and ask which factor repeats only in the second version. If adopted, update the day, home line, section plan, practice row, wrong row and ledger case together. |

Counts: 2 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 108 | 1 | 0 |
| 109 | 0 | 0 |
| 110 | 1 | 1 |
| 111 | 0 | 2 |
| **Total** | **2** | **3** |

The day 111 shorter-path loss is counted under the section plan and still requires a corresponding day-page fix.

Data fixes for the lead:

- Change `items.csv` row `s06-P110-2`, `part=b`, and row `s06-P111-2`, `part=c`. Leave their stems and arithmetic unchanged.
- Add the following row to `items.csv` for the day 110 independent task, in the existing column order.

```csv
s06-P110-9,6,6.4,110,practice,P9,6.NS.B.3,d,On your own,teacher,Write 3/8 square centimeter as a decimal. Check by multiplying by 8. Explain why the result is less than one half.,0.375 square centimeter. Multiplying 0.375 by 8 gives 3. Three eighths is less than four eighths.,F(3;8)|F(375;1000)*8,0.375|3,,,Needed for has it: 0.375 square centimeter and a multiplication check giving 3. Explain that 3/8 is less than 4/8 or give another valid comparison.,0.375 square centimeter because 8 × 0.375 = 3 and 3/8 < 4/8. | 0.38 exactly.,,1,m6-decimal-operations
```

- Add its corresponding `wrongs.csv` row.

```csv
s06-P110-9,0.38 exactly,F(38;100),0.38,x,Rounds to hundredths without checking the exact quotient.
```

- If the optional day 111 freshness change is adopted, retain `s06-P111-5`, raise its version, change targets to 180 and 900, answer to `(5 × 6^2) = 180` and `(5 × 6)^2 = 900`, repeated factor to five, `compute=5*6*6|(5*6)**2`, and `value=180|900`. Change its wrong row to `900 both times`, `(5*6)**2`, `900`, error N. Update the corresponding look-fors, samples and ledger case. This optional change is separate from the required shorter-path correction.

For the layer above: The home-minute conflict is identified in the section report. No additional change to the goals, standards, assessment questions or handback allocation is needed.

Checked / not checked:

- **Mechanical checks.** `dayshape.py shape --course math-grade-6` confirms the explicit engine and 13-minute independent floor. Both verbose reports returned zero mismatches across 98 teaching days and 131 plan days.
- **Lesson check limitation.** The filtered `lesson.py check` stopped at temporary-directory creation in the read-only sandbox. The fallback frame check returned zero failures. Direct in-memory `check_day`, `new_day_gates`, `check_piece` and `new_piece_gates` returned no failures in scope. Four informational notes refer to the number 21, which is the kit version in each header. Printed side counts and slip fit remain unverified.
- **Reading load.** Using `lesson.words()` on the student frames, referenced questions, current and returned slip stems, the applicable contrast and day 108 dot sheet gave conservative totals of 295, 249, 221 and 207 words respectively, before individual handwritten feedback. All have substantial room under 400. Teacher prose counted 747, 742, 738 and 746 words against 750. Home prose counted 107, 95, 102 and 88 against 170. Keep the teacher-page fixes concise.
- **Safety and access.** Ordinary seated paper-and-pencil work, private folders, optional private writing, enlarged work and scribe alternatives are provided. No hazardous handling, required movement or personal disclosure appeared.

### Engine and timing evidence

| Day | I1 retrieval | I2 visible response and teacher action | I3 individual work and repair | I4 exit and handoff |
|---|---|---|---|---|
| 108 | `33-35` Ratio and division, or visible common-side repair | `47` Scan circled copies, loop the entire group for widespread misses, cue individuals and recheck | `51-53` J repair, dot reconstruction, factor chain and exponent one | `61,90` Collect E108, route M to day 109 |
| 109 | `33-35` Percent and decimal addition, or factor-count repair | `49` Scan the ringed base, expand the decimal factors after misses, cue and recheck | `53-55` M repair, grouped and fractional bases, zero exponent, comparison and operation order | `63,92` Collect E109, separate N and M for day 110 |
| 110 | `33-35` Fraction division and decimal subtraction, or base repair | `45` Scan all I/O responses, box one face for widespread misses, cue individuals and check corrections | `49-51` N or M repair, bounded volume, changed surface-area case and grouped expression. The additional decimal check needs its row | `59,88` Collect E110, flag N or O for day 111 |
| 111 | `33-35` Unit rate and decimal multiplication, or precedence repair | `45` Scan separately marked sixes, connect occurrences after misses, cue and recheck | `49-51` N or O repair, grouping targets and justified rewrites | `59,88` Collect E111, route V to day 112 |

- Each full day totals `5 + 10 + 5 + 18 + 7 + 5 = 50` minutes. Dropping Partners gives 43. Adding two independent minutes gives 45. The home path totals `5 + 10 + 5 + 15 + 5 = 40`.
- Ordinary opening timing is `15 + 15 + 30 × 3 + 75 + 30 × 3 + 15 = 300` seconds. Returns are already filed. The widespread-repair branch replaces the ordinary opening and starts with a visible attempt.
- Days 108, 109 and 111 allow 60 seconds to attempt and two scans of `30 × 2 = 60` seconds each, leaving 120 seconds for demonstration, feedback and correction. Day 110 allocates `90 + 30 × 3 + 60 + 10 × 5 + 10 = 300` seconds. Its initial scan covers everyone.
- A student receiving the five-minute group retains `18 − 5 = 13` individual minutes. The remaining allocations are `5 + 5 + 3` on days 108 and 111, `4 + 6 + 3` on day 109, and `4 + 3 + 3 + 3` on day 110. The group and unrelated student work run concurrently.
- Fifteen pairs speak simultaneously, so two one-minute turns consume two class minutes. Days 108 and 109 specify `2 + 2 + 2 + 1 = 7` minutes in their respective orders. The other partner rounds include written checking.
- Exits use concurrent individual work, a `30 × 2 = 60` second attempt scan during writing and 30 seconds for collection. Marking estimates give `30 × 20 = 600` seconds, or ten minutes. These are planning estimates, not classroom measurements.
- `handbacks.csv:121-125` agrees with the five-minute routes. Day 107's Tomorrow at `d107.md:90` is received on day 108. Day 112 receives the critique and V repair at `d112.md:34-36,52`. Day 117's third repair group includes I through O and V at `d117.md:44-46`.

### Exit and assessment trace

| Question | Where taught | Where the answer was sought and result |
|---|---|---|
| `s06-X108` | `d108.md:39-47,51-53` establishes repeated factors, complete copies and growth beyond cubes. | Checked the student page, both dot diagrams, the home prompt, worked contrasts and all nine practice stems. The sevenfold step-four case and its 2,401-dot result are withheld. |
| `s06-X109 (a)` | `d109.md:39,43,49,55` distinguishes complete grouped bases and outside factors. | Checked the fractional cube, decimal square, grouped product, supports, home examples and contrasts. The two products with 0.2 are absent. Their values are 0.12 and 0.36. |
| `s06-X109 (b)` | `d109.md:41,49,55` teaches exponent zero and comparison using benchmarks. | Checked the powers of six and nine, earlier fractional power and half comparison. No supplied ordering of the exit's three powers. The order is `0.04 < 0.25 < 1`. |
| `s06-X110 (a)` | `d109.md:45,59` and `d110.md:39-45,51` teach substitution, units and the separate volume and surface calculations. | Checked the student and home pages, examples, formula displays and returned E109. No worked 0.6-centimeter cube. The results are 0.216 cubic centimeter and 2.16 square centimeters. |
| `s06-X110 (b)` | `d109.md:43,55` teaches precedence and both equal-priority orders. `d110.md:51` rehearses grouping and division. | Checked both earlier order examples, the displayed missing line, partners and contrast O. No same-expression result is supplied. `25 + 8 × 2 = 41`. |
| `s06-X111` | `d108.md:43,53` teaches expansion. `d105.md:51` and `d107.md:43` teach reverse distribution. `d111.md:39-51` teaches critique by comparing expanded products. | Checked the proposed shortcut, matching factors, independent rewrites, partner question, home page, E110 and all four contrasts. The first sum contrast is withheld until day 112. The two sides give 50 and 625. An exact corrected right side is `2 × 5^2`. |
| `s06-S6a` | `d109.md:45,59` and `d110.md:39-51` provide the formula and fraction work. | Checked the practice edges and E110. No paired calculation for edge 3/2 was supplied. |
| `s06-S6b` | `d109.md:43,55` and `d110.md:51` provide precedence and operation order. | Checked the numerical examples and E110. The reserved difference with division and a power remains separate. |
| `s06-S9a` | `d109.md:41,55` teaches the nonzero-base zero power. | Checked the six, nine and eleven examples. The assessment's seven-to-zero case is fresh. |
| `s06-S9b` | `d109.md:39,55` teaches converting and evaluating repeated fractions. | Checked fractional practice, formula examples and E109. The repeated two-fifths product is withheld. |
| `s06-S9c` | `d108.md:43,53`, `d109.md:49,55` and `d110.md:39-41` connect repeated factors, decimal bases and cubing. | Checked decimal practice and E110. No repeated 0.3 product or 0.027 result is supplied. |

The four daily exit keys examined accept the required mathematical reasoning. I found no same-question answer giveaway. The unit-item trace covers the evidence this section owns, without extending the verdict to the full day 116 assessment page. The credited source links and memory qualifications are given in the section report.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:108": {"courses/math-grade-6/u06-4/d108.md": "21132edd8b6b4945"}, "day:math-grade-6:109": {"courses/math-grade-6/u06-4/d109.md": "c6b164ced3460eef"}, "day:math-grade-6:110": {"courses/math-grade-6/u06-4/d110.md": "16ae0b4c483b8101"}, "day:math-grade-6:111": {"courses/math-grade-6/u06-4/d111.md": "1a1d4def4465d2f9"}} -->
