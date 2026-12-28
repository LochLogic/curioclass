STATUS: FAIL  
Line: section math-grade-6 5.4

I read the complete section plan, opener, short key, four repair routes and six retry masters against the unit plan, course rules and relevant data rows. The assessment covers the required algorithms, preserves independent evidence and provides appropriate mathematical repairs. One conflict with the unit plan's marking allocation needs resolution before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u05-4.md:133-134` | FIRM | timing | `s05.md:99` allows thirty minutes after revision to score the records once. The section requires 30 × 3 minutes = 90 minutes for that same scoring, plus 30 × 20 seconds = 10 minutes for retry sorting. The scoring alone exceeds the unit allocation by 60 minutes. Day 95 repeats this conflict. | Use the two already-budgeted feedback sessions to record the evidence observed without assigning ratings. After revision, compare changed work with those observations and finalize the record once. Demonstrate that this takes 30 × 60 seconds, then allow ten separate minutes for retry sorting. Set `mark_min: 40` and synchronize the explanation and day 95. If the complete record cannot be finalized in that time, retain the honest estimate and refer the allocation above. |
| `courses/math-grade-6/u05-4/routes.md:19` | SOFT | content | The independent D route tells students to match the product to the wider strip, but the sheet supplies no rectangle or instruction to partition one. The teacher models this when teaching that route. A pair working independently must reconstruct the intended picture. | Add “Draw a rectangle for 28 × 13. Split 13 into 10 and 3. Match each partial product to its strip.” |
| `courses/math-grade-6/u05-4/opener.md:10` | SOFT | other | “Everyone works independently on the two-sided student page each day” reads as including day 95, which uses a displayed page, partner repairs and a separate retry. The surrounding paragraph appears to mean the two assessment sittings. | Change the sentence to “On days 93 and 94, everyone works independently on a two-sided student page.” |

Counts: 1 FIRM, 2 SOFT.

Data fixes for the lead: none.

For the layer above: `docs/courses/math-grade-6/s05.md:99` needs an owner decision if the revised record genuinely takes three minutes per student. The existing Algorithm record at `courses/math-grade-6/u05-1/record.md:16-45` includes 22 accuracy and method judgments, 16 additional P1 judgments, the sketch and six division checks, plus revision information. If the one-minute finalization cannot preserve those judgments, replace the thirty-minute scoring allowance with ninety minutes and explicitly budget ten additional minutes for sorting retries. Do not remove evidence to meet the shorter allowance.

For the layers below: Day 95 repeats the marking allocation at `d095.md:10-11,108-110`. Synchronize it with the resolution above. Counted once in this report.

Checked / not checked:

- Verified the section against `s05.md` in full, the relevant frame and scope lines, `DEFAULTS.md`, the engine and lesson rules, the section-plan rules and the applicable repository reading rules.
- Checked days, items, wrong answers, standard parts, error letters, material quantities, handbacks, source map, ledger and hard-to-see rows. The six assigned retry forms and the short numerical key agree with their item rows.
- Checked the assessment ladder and possible answer exposure individually.

| Item | Earlier teaching | Answer exposure checked |
|---|---|---|
| P1a | `d082.md:38,48-50`, `d083.md:40` | Measurement-plan stem and sketch directions give the measurements without the sum or operation. |
| P1b | `d082.md:52-54`, `d083.md:42` | The earlier decision supplies the student's own starting length. No difference is supplied. |
| P1c | `d073.md:41`, `d086.md:41-43`, `d087.md:40-42` | The plan supplies dimensions without a product or area calculation. |
| P1d | `d063.md:38-42`, `d072.md:39-41`, `d092.md:40-48` | The interval length is supplied. The interval count and scaling remain independent. |
| P2 | `d089.md:41-47`, `d090.md:40,54,60` | Inventory and capacity are present without the case count, remainder or check. |
| S1 | `d083.md:40` | Horizontal sum only. |
| S2 | `d083.md:42` | Horizontal difference only. |
| S3 | `d085.md:42`, `d087.md:40-42` | No partial products or scale supplied. |
| S4 | `d091.md:40-42`, `d092.md:40-48` | No equivalent rewrite or quotient supplied. |
| S5 | `d089.md:41-45`, `d090.md:46-54` | No quotient or multiplication result supplied. |
| S6 | `d089.md:47`, `d090.md:40,54,60` | No share or remainder supplied. |
| E95a-f | Individual teaching lines in the days report | Separate masters contain only their assigned stems, name lines and working space. |

- Day 93 permits 6 + 4 × 7 = 34 minutes for P1 and 6 + 5 = 11 for P2, with five opening minutes. Day 94 permits 5 + 5 + 6 + 7 + 9 + 8 = 40 independent minutes, five opening minutes and five comparison minutes. The scheduled shorter paths retain the assessment cores. Day 95 arithmetic is detailed below.
- Verified the standard verbs against [6.NS.B.2](https://www.thecorestandards.org/Math/Content/6/NS/B/2/) and [6.NS.B.3](https://www.thecorestandards.org/Math/Content/6/NS/B/3/). The [grade 6 unit 5 lesson 14 preparation page](https://im.kendallhunt.com/MS/teachers/1/5/14/preparation.html) supports the measurement, operation-choice and diagram basis of the adaptation and identifies its CC BY 4.0 license.
- The predicted misconceptions are explicitly marked as from memory. The timing estimates are untested. I found no unsafe physical task, required personal disclosure or factually incorrect picture.
- Both requested `dayshape.py` reports returned zero off-engine findings. The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check math-grade-6` returned zero failures. The lesson checker's read-only day and piece functions produced no failures for this section.
- Printed page fit and actual classroom performance were not tested. Days 93 and 94 were consulted for assessment evidence and handoffs, without a separate full day-page verdict.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:5.4": {"courses/math-grade-6/u05-4/key-94.md": "20e7308091f0984b", "courses/math-grade-6/u05-4/opener.md": "da6aa96dc8f69be6", "courses/math-grade-6/u05-4/retry-1.md": "0c436bd5cb9624f2", "courses/math-grade-6/u05-4/retry-2.md": "fc4eb03b57e5457e", "courses/math-grade-6/u05-4/retry-3.md": "052ed5dc5b4d6192", "courses/math-grade-6/u05-4/retry-4.md": "751505a5dd154ad7", "courses/math-grade-6/u05-4/retry-5.md": "5a2156ea37e9d695", "courses/math-grade-6/u05-4/retry-6.md": "11dcbfb96bf07d97", "courses/math-grade-6/u05-4/routes.md": "4d95430af8125a19", "docs/courses/math-grade-6/u05-4.md": "60ac874c5100cd05"}} -->
