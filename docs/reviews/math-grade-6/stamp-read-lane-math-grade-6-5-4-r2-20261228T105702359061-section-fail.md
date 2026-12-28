STATUS: FAIL
Line: section math-grade-6 5.4

I read `u05-4.md`, all nine section pieces, the complete unit plan, the relevant course rules and data rows, and the three lessons. The assessment covers both standards, preserves independent evidence and provides a workable route from feedback to revision. Two faults remain. Five error types lack matching independent practice before the retry, and the marking allocation contradicts the unit plan. The section needs a fix before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-4.md:147` | FIRM | engine | `ENGINES.md:108` requires a parallel case during Respond's On your own. The four fresh steps in `items.csv:934-937` exercise A, D, E and G respectively. A child repairing B gets an addition-place question, C gets a shifted-row question, H gets a whole-number placeholder, and F or I gets a divisor rewrite. For example, a child who appended the remainder can complete all the independent practice without interpreting another remainder. Revising the original item and subsequently taking E95 do not supply the missing parallel practice. | Keep the four groups and existing 3½-minute slot. Assign the independent step by error letter within each group. Retain the four existing steps and add five matching steps for B, C, F, H and I as specified below. Update `d095.md:59,127-135` and the ledger together. |
| `u05-4.md:133-134` | FIRM | timing | `s05.md:99` allocates 30 minutes after revision to score once. The section requires 30 × 3 = 90 minutes to score, plus 30 × 20 seconds = 10 minutes to sort retries. The scoring alone exceeds the unit allocation by 60 minutes. `d095.md:103-105` repeats the section allocation. The private record has 22 accuracy/method cells, 16 decision cells, a sketch and six additional checks per child. The unit allowance gives 60 seconds for 45 judgments, about 1.3 seconds each before examining any revised work. | Retain the section's honest estimate provisionally. Refer the conflicting unit allocation to the lead for the change below. Do not eliminate fields or combine independent method with revised accuracy to meet the shorter estimate. |
| `u05-4.md:60` | SOFT | other | The section uses “More than ten of thirty” for a common need. `UNIT-PLAN.md:114` defines the threshold as more than a third of the class. The two agree for thirty students, but the section wording does not scale to smaller classes. | Replace the head count with “More than a third of the class makes a common need.” |
| `retry-1.md` through `retry-6.md:12-16` | SOFT | content | Each master provides one `{tall}` box and one explanation line. The standard box is 1.5 inches high in `lesson.py:1122`. That leaves especially little room for the division work and a written reason on retries 4 through 6. `LESSON-DAY.md:222-226` calls for more writing room for grade 6 reasons. Actual half-sheet fit was not verified. | Give the explanation three full-width writing lines and the division versions a working box at least two inches high. Check the half-sheet masters at actual print size while keeping each student's assigned version separate. |
| `u05-4.md:159` | SOFT | content | “These links are planned only” understates the available evidence. The earlier lessons exist. Days 31, 53 and 68 contain the referenced ratio, benchmark and missing-factor work. | Replace that sentence with references to `d031.md:41`, `d053.md:37-41` and `d068.md:38-42`. |

Counts: 2 FIRM, 3 SOFT

**Data fixes for the lead**

Add these five practice rows to `data/plans/math-grade-6/items.csv`. Use stretch `5`, unit `5.4`, day `95`, practice `On your own`, check `practice`, judged `teacher`, and the existing practice-row conventions for steps and samples. Give each a corresponding `wrongs.csv` row. The proposed numbers were checked against the earlier unit items.

| Item ID | Code and part | Stem | Answer and compute | Wrong answer and error |
|---|---|---|---|---|
| `s05-P95-7` | 6.NS.B.3 b | In 6.003 − 2.418, how many thousandths are available in the last column after trading? | 13 thousandths, `3+10` | 3 thousandths, B |
| `s05-P95-8` | 6.NS.B.3 c | For 1.32 × 0.7, the whole-number product is 924. What place unit does 924 count? | Thousandths, `F(1;100)*F(1;10)` | Hundredths, C |
| `s05-P95-9` | 6.NS.B.2 a | Invented for practice. Share 31 meters equally among 9 teams. Each team has 3 meters so far. What fraction of a meter is still due to each team? | 4/9 meter, `F(31-9*3;9)` | 0.4 meter, F |
| `s05-P95-10` | 6.NS.B.3 d | In 6.93 ÷ 21, each share is 33 hundredths. Write the share as a decimal. | 0.33, `F(33;100)` | 33, H |
| `s05-P95-11` | 6.NS.B.2 a | In 736 ÷ 23, what amount do 30 groups remove? | 690, `30*23` | 30, I |

Update `ledger.csv:962` from four partial repair steps to nine, naming the added trades, product unit, shared remainder, decimal quotient unit and removed amount. Preserve the existing four practice IDs and all six exit IDs.

**For the layer above**

In `s05.md:99`, replace “plus thirty after revisions to score once” with “plus ninety after revisions to score the thirty records once and ten to sort the separate retries.” The evidence is the record at `u05-1/record.md:14-45` and the explicit section marking arithmetic above. This is a proposed lead decision. No file was changed.

**For the layers below**

Carry the error-specific independent practice into day 95. The marking discrepancy also appears there and is counted once above. Day-specific SOFT findings follow in the days report.

**Checked / not checked**

- Read all eleven section fields, the opener, short key, four-route sheet, six retry masters and the existing algorithm record.
- Checked the ownership and coverage of 6.NS.B.2 and 6.NS.B.3 against `parts.csv:30-34`, the unit assessment and the [grade 6 Number System standards](https://www.thecorestandards.org/Math/Content/NS/).
- Verified the adaptation basis against [Illustrative Mathematics, grade 6, unit 5, lesson 14](https://im.kendallhunt.com/MS/teachers/1/5/14/preparation.html). The source supports choosing decimal operations from measurements and using a diagram. The section's quantities and assessment wording are original.
- Checked all nine error contrasts, the separation of the two division retries, classroom supplies, access provisions and privacy. No factual picture fault or safety issue found.
- Both requested day-shape reports returned zero off-engine findings. The direct `check_piece` and `new_piece_gates` checks returned no failures for all nine pieces.
- The repository-wide lesson check stopped with a traceback before producing a section result. `python -X utf8 scripts/frame.py check math-grade-6` returned zero failures.
- No rendered print pages or classroom trials checked. Error predictions are marked from memory in the source plan. Timing estimates remain untested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:5.4": {"courses/math-grade-6/u05-4/key-94.md": "20e7308091f0984b", "courses/math-grade-6/u05-4/opener.md": "da6aa96dc8f69be6", "courses/math-grade-6/u05-4/retry-1.md": "0c436bd5cb9624f2", "courses/math-grade-6/u05-4/retry-2.md": "fc4eb03b57e5457e", "courses/math-grade-6/u05-4/retry-3.md": "052ed5dc5b4d6192", "courses/math-grade-6/u05-4/retry-4.md": "751505a5dd154ad7", "courses/math-grade-6/u05-4/retry-5.md": "5a2156ea37e9d695", "courses/math-grade-6/u05-4/retry-6.md": "11dcbfb96bf07d97", "courses/math-grade-6/u05-4/routes.md": "4d95430af8125a19", "docs/courses/math-grade-6/u05-4.md": "251f41b793bc87d3"}} -->
