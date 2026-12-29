STATUS: FAIL
Line: days math-grade-6 100-103

I read days 100 through 103 in order, including their teacher, home and student material, expanded item wording and supporting pieces. I traced the incoming work from section 6.1 and the assessment handbacks into section 6.3. The three teaching days use the explicit engine and the diagnostic uses the Check exception appropriately. One FIRM remains in the outgoing diagnostic handoff. The receiving lesson acknowledges error I but provides no matching changed retry. The assessment itself can retain its current questions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d103.md:71-73`; `handbacks.csv:117`; `u06-3/d105.md:34-36,74` | FIRM | handoff | `s06.md:145` requires a changed oral retry in the expression feedback opening. `handbacks.csv:117` explicitly promises a grouped-product retry for the M4b response `6v + 11`. Day 105 names I and repairs the original line, but its only changed choices are subtraction, identifying terms in `8p + 180`, and evaluating `18p`. None asks the student to multiply a whole sum. The feedback sheet also stops at H. A student whose only miss is I has no matching changed trial. | In section 6.3 add a fourth choice for I to the existing day 105 opening, student page and home block. For example, “Use the tens partial product of 18 × 12. Write twice the sum of b and that number. Box the sum.” Expect `2(b + 180)`, with `b + 180` boxed. Add a corresponding I contrast to the feedback sheet. Give this choice instead of F, G or H to the affected student, within the existing 1 + 2 + 1.5 + 0.5 = 5 minutes. Update the section 6.3 retry list. Preserve the M4b item and its handback. |
| `d100.md:19,61`; `bar.md:14-22` | SOFT | other | The direction to retain only three response lines leaves little space for a multi-step equality chain and a written product explanation. The work can be expressed compactly, but a student using the expanded chain in the section plan may need another line. | Allocate two lines to the equality chain and three to the product explanation, or explicitly allow continuation on the blank reverse of the same slip. Preserve the stacked fraction and the complete prompt. |
| `d101.md:49` | SOFT | timing | The two guided rounds fit exactly, 2 × (15 + 30 × 3 + 15 + 30) = 300 seconds. During each 90-second scan, however, the remaining task is writing a three-symbol expression. The page gives early finishers little mathematical work during that scan. The teacher does check every student's starting operand. | While students retain their large starting operand, have them write the expression and mark the quantity being removed or the divisor. Ask them to read the expression back silently and check that the marked quantity has the intended role. Keep the existing scan and retry times. |
| `d103.md:71-73`; `u06-1/record.md:14-25` | SOFT | handoff | The day directs the teacher to write one priority cue per opening. The record asks for a cue for each missed step, and the receiving lessons refer to remaining comments. With several misses, the instructions do not distinguish a priority comment from the other component entries. The two feedback openings and later independent correction time do exist. | State that every missed component receives a short written step cue in its record entry and that one cue per opening is marked for first attention. Keep the diagnostic unscored. Adjust the marking estimate if the individual cues require more than the existing allowance. |

Counts: 1 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 100 | 0 | 1 |
| 101 | 0 | 1 |
| 102 | 0 | 0 |
| 103 | 1 | 1 |
| **Total** | **1** | **3** |

The two independent-work allocations and the shared slip-cue issue are counted in the section report only.

Data fixes for the lead:

- In `data/plans/math-grade-6/items.csv` add the unused ID `s06-P105-10`, stretch `6`, unit `6.3`, day `105`, check `practice`, code `6.EE.A.2a`, part `a`, practice `Warm-up`, judged `teacher`, skill `m6-expressions-variables`. Use the changed prompt above, with the grouped expression and box as the required evidence. Accept equivalent grouping. Include the tens partial product `18 × 10 = 180` in the key.
- In `wrongs.csv` add `s06-P105-10`, shown `2b + 180`, error `I`, note `Doubles the variable but leaves the second addend outside the product.`
- Keep the existing `handbacks.csv:117` route. It already describes the required retry. The change belongs to the receiving section.

For the layer above: none.

Checked / not checked:

- **Engines.** Days 100, 101 and 102 open with visible retrieval at lines 35-37. Their Together checks at lines 47, 49 and 47 respectively use `Show: boards`, scan every student and provide responses to widespread and smaller misses. The five-minute teaching groups come from prior exits. The individual exit tickets at lines 61, 65 and 61 feed the Tomorrow directions at lines 90, 94 and 90. Day 103 follows `ENGINES.md:107`, which exempts Check days from I1, I2 and the separate exit.
- **Minutes.** Each teaching day totals 5 + 10 + 5 + 18 + 7 + 5 = 50. Dropping Partners leaves 43, and extending independent work by two gives 45. The openings use two and three minutes, with each thirty-paper scan taking 60 seconds concurrently with checking. Days 100 and 102 allow 300 seconds for Together, including the 60-second scan. Day 101's two scans fit as calculated above. The day 100 independent allocation is 5 + 6 + 5 + 2 = 18. Days 101 and 102 also total 18, with the solo-work qualification in the section report. Fifteen pairs work concurrently. The two-case day 101 partner routine uses 4 + 1 + 1 + 1 = 7 minutes. Exit scans take 30 × 2 = 60 seconds during individual work. Collection and sorting total 1 + 10 = 11 minutes before any additional written cues.
- **Diagnostic timing.** The assessment uses 8 + 4 + 1 + 2 + 12 + 5 + 8 = 40 minutes. Sheet exchange is included. The full path adds five opening and five Share minutes, while the shorter path retains the whole 45-minute assessment core. The deferred Share path is 1 + 2 + 2 = 5. Marking totals 30 × (80 + 15 + 25) seconds = 60 minutes, plus 30 × 8 × 5 seconds = 20 minutes for records. These are paper estimates, not observed classroom timings.
- **Materials and access.** Checked the paper and projection paths, returned slips, private folders, record, diagram masters, separate assessment sheets, answer strips, delayed key release and make-up instructions. The print-order cases use supplied fictional quantities. No personal disclosure, hazardous handling or movement is required.
- **Reading load.** Used `lesson.py`'s `words()` with the expanded prompts and applicable pieces. Conservative counts including additional material beyond the assigned individual route were 291, 399, 301 and 292 words respectively. All are within the 400-word cap. Teacher prose counts were 742, 737, 732 and 499. Home prose counts were 95, 95, 89 and 100.
- **Handbacks.** Checked day 99's Tomorrow, the three subsequent daily returns, day 104's separate percent repair and diagnostic opening, and day 105's expression opening. The day 117 plan and priority retry pieces exist, but `d117.md` is not yet written, so its eventual receipt of unresolved needs could not be verified.
- **Mechanical checks.** Both requested day-shape reports returned zero off-engine days or plans. The frame check returned zero failures. `lesson.py check` stopped because no temporary directory was writable. Running its in-memory day checks separately returned only NOTEs, including the unwritten day 117, the kit number 21 and the diagnostic grouping note. No printed-page or slip-fit result was available.

**Question-by-question teaching and answer check**

| Item | Where the required work was taught | Where I checked for a supplied answer |
|---|---|---|
| E100a | `d100.md:41-43,47,53` connects the bar to ordered division, equivalent scaling and fractional groups. | Student lines 104-118, the tenths model, practice rows and `bar.md`. The bar supplies the notation. The 3.5 and 1.4 calculation remains new. |
| E100b | `d100.md:41-43,53` establishes the missing-factor relationship and multiplication check. | Teacher model, spoken prompts, practice, fraction sheet and exit stem. The relationship is taught, but its numerical justification is still required for the new case. |
| E101 | `d101.md:41-45,49,55-61` teaches grouped products, terms, expansion, coefficients, ordered expressions and quotients. Day 100 teaches division notation. | Both practice sets, partner descriptions, sentence frame, returned work and `contrasts.md`. No complete `4(n + 2) + q/5` analysis is supplied. |
| E102 | `d102.md:41-47,53` models the meaning of each letter, converts percent to a multiplier, recovers the whole and checks it. | Card and label examples, `jobs.md`, poster and flyer practice, partner check and ticket. The 35% roll with 7.7 meters is new. |
| M1 | `d097.md:41-49,55-59` teaches specified inputs, substitution, strict comparison and the possibility of no listed solution. | Day 103 opening, both sheets, strip and held key. Earlier E97 uses different candidates and statements. No completed trial is provided. |
| M2a | `d097.md:41-43,55-59` distinguishes general inputs from a fixed unknown. `d101.md:45,55-57` connects multiplication and variable expressions. | First sheet, answer strip and opening. The equation containing `8n` is withheld until the expression response has been collected. The reason for allowing all counts is still required. |
| M2b | `d097.md:41-43` and `d098.md:49-53` teach testing an unknown and solving a product equation. | Second sheet, previously written strip and first-sheet wording. The given equation is the question to solve. Its solution is withheld. |
| M3a | `d098.md:47-49,59` and `d099.md:41,55` teach balanced subtraction, decimal quantities and substitution checks. | Both diagnostic sheets, opening calculations, earlier length work and strip. The increased length and decimal increase are new. |
| M3b | `d098.md:49-53,59`, `d099.md:43-45,55` and `d102.md:43` teach recovery from a fractional scale and verification. | Both sheets, prior tapes, practice rows and held key. The three-quarter and 4.5-meter case is new. |
| M4a | `d101.md:49` teaches subtraction order. `d102.md:51` supplies the scheduled contrast for misses. | Earlier practice, contrast, opening and diagnostic sheets. Neither the subtraction expression nor its answer with 19 and z is supplied. |
| M4b | `d101.md:41-45,55-61` teaches multiplying an entire sum and distinguishing it from multiplying one term. | Grouping examples, the earlier exit, both diagnostic sheets and strip. The new expression is protected. Its later error-I retry is the FIRM above. |
| M5 | `d101.md:41-45,49,55-61` teaches the vocabulary, outer addends, grouped factor, coefficient and quotient. | Student labels, practice, earlier exit, diagnostic tables, answer strip and held short key. The table names the requested categories without identifying their values. The three-term expression is new. |

No answer to the same exit or diagnostic question was available for students to copy before collection. I checked the mathematical content and selected keys against the printed prompts and data. This was not a separate blind key read. No finding relies on an unverified outside factual claim.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:100": {"courses/math-grade-6/u06-2/d100.md": "df61048e8d62e8ba"}, "day:math-grade-6:101": {"courses/math-grade-6/u06-2/d101.md": "ac451b72d7b7308d"}, "day:math-grade-6:102": {"courses/math-grade-6/u06-2/d102.md": "ca1a6a72643a0293"}, "day:math-grade-6:103": {"courses/math-grade-6/u06-2/d103.md": "19395e49cba0ce15"}} -->
