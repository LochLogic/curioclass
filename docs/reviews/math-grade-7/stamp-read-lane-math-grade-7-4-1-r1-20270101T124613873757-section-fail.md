STATUS: FAIL
Line: section math-grade-7 4.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, its five pieces, the unit plan, the applicable course rules and the relevant data rows. The section needs revision before the final read. The shortened schedule loses the required synthesis, and the five-minute repair periods leave substantial gaps in the work assigned to classmates. The timing estimates below are walkthrough estimates for one adult and 30 students.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-1.md:93,117,140,164 | FIRM | timing | All four days identify Partners as the first cut. The day pages make it the only cut. This leaves 5 minutes of opening, 35 of main work and 5 of exit, with no separate synthesis. Even counting the two minutes of answer checking as synthesis leaves three minutes missing. Scope-and-sequence.md:148 requires 3 minutes of retrieval, 32 of main work, 5 of synthesis and 5 of exit. Keeping the prescribed synthesis with the unchanged blocks takes 50 minutes. | Specify the shortened schedule in the section and all four days. Use one minute for the return, three for retrieval, 15 for guided work, five for repair, 11 for independent work, five for synthesis including answer checking, and five for the exit. Count the return against the 32 main minutes. Name the parallel examples shortened inside independent work and retain the earlier-unit item. The 11 independent minutes meet the 45-minute floor in LESSON-DAY.md:181. |
| u04-1.md:71,105,128,152,176 | FIRM | one-adult | On the small-group branch, up to ten students receive 300 seconds of coaching. The other 20 have insufficient named work, even allowing the extra directions on the day pages. Day 47 allows roughly 30 seconds for a prediction and 60 seconds for each of two single-band calculations, leaving 150 seconds. Day 48 allows 60 seconds to sketch the copy, 60 to calculate and label its dimensions and 30 to shade, leaving 150. Day 49 allows 45 seconds to convert, 60 to scale back and 30 to check units, leaving 165. Day 50 allows 60 seconds to sketch, 75 to divide and 15 to label, leaving 150. None gives a fast finisher a further assignment before the next timed step. This breaks lessons.txt:27,57 on both schedules. | Give classmates a second, independently checkable task in each repair period. On day 47 have them reconstruct the shaded areas from individual bands and verify by subtraction. On day 48 have them calculate both enlarged areas and check their quotient. On day 49 have them reconstruct the whole journey in centimeters using a second time interval and scale back. On day 50 have them verify the predicted width at two further lengths and reverse each calculation. Show the checking method on the student page. Students returning from repair omit these additional cases. |
| u04-1.md:128,152 | FIRM | timing | The later independent work has another gap on days 48 and 49. Day 48 reserves 300 seconds for subdividing four bands and counting the shaded pieces. Eight dividing strokes at five seconds each, 30 seconds to count and 60 to verify the fraction use 130 seconds, leaving 170. Day 49 reserves 600 seconds for one comparison. Allowing 60 seconds to label, 90 to divide, 90 to convert, 60 to compare and 90 to multiply back uses 390 seconds, leaving 210. The following three-minute earlier-unit tasks are also single calculations. The pages give no further work until the check. | On day 48 add a second partition and require students to verify equivalence using the original square. On day 49 add a second feed comparison with a different ordering of the two times and a multiplication check. Provide a checking route for each. Identify these additional examples as the first independent examples omitted on the shortened schedule. |
| u04-1.md:83,162 | SOFT | timing | The uniform ten-minute marking allowance is particularly tight for exit 50. Three area entries at three seconds each, five seconds for the second rate and comparison, three for the record and three for a cue consume all 20 seconds before filing. The full allowance is 30 × 20 = 600 seconds. | Allow 30 seconds per exit 50, or 15 minutes for thirty, including checking the table and comparison, recording, cueing and filing. Update the section and day 50 together. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead: Add practice rows in `items.csv` for the additional independent cases in findings 2 and 3, with their answers and checking methods. Retain the existing exit and hand-back rows. The standard 50-minute `days.csv` allocations need no change.

For the layer above: none

For the layers below: Apply the shortened schedule and independent-work fixes to the corresponding day pages. Correct the scan budgets and the day 47 board-only exit identified in the days report.

Checked / not checked:

- Checked the complete section, opener, Paper banners, family note, private record and Mixture master against the relevant materials and return records.
- Checked the 50-minute, 45-minute and home schedules. The frame specifies five meetings a week. No once-a-week version applies.
- Checked the course shape using `python -B -X utf8 scripts/dayshape.py shape --course math-grade-7`.
- Mechanical gates, question quality and curricular hand-offs were outside this reader's assigned scope.
- Timing estimates are independent walkthrough judgments, untested in a classroom. No outside factual sources or memory-derived evidence were needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all five supporting pieces, the unit plan, the relevant course rules and data rows, and the questions for days 47 through 50. The mathematical answers are correct. One exit prompt omits evidence explicitly required by the unit plan and its scoring key. The section needs that correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-7/u04-1.md:24-29`, `courses/math-grade-7/u04-1/ticket-47.md:16`, `items.csv:530` | FIRM | key | Exit 47 asks students to report the dye share per liter and as a percent of the labeled whole. A student can fully answer that request with “0.4 L per liter, 40%.” However, `s04.md:185` explicitly requires students to explain the reference whole. The key requires identification of all 7/10 L including the dye, and `d047.md:91` treats a missing whole as an incomplete response. The prompt does not request that explanation. | Use the same prompt in all three places. “Use the mixture table on this slip. (a) Show how you find the liters of dye per liter of mixture. (b) What percent of the mixture is dye? Explain which amount represents 100% and why.” Retain the existing quantities and scoring requirements. Give each part its own response space. |

Counts: 1 FIRM, 0 SOFT.

Data fixes for the lead: Replace the `stem` of `s04-X47` in `data/plans/math-grade-7/items.csv` with the corrected wording above, retaining the invention label, ID, calculations, values and error A. Synchronize the section plan and Mixture master.

For the layer above: none.

For the layers below: Days 47, 49 and 50 have additional question or key faults detailed in the days report. Day 48 has a clarification concerning which design students enlarge.

Checked / not checked:
- Checked all four exit questions against `s04.md:185-188`, their answer and scoring rows, and the preceding teaching.
- Checked the Paper banners SVG directly. The four square bands and five rectangular bands are equal within each design, the dimensions are proportional, and the figure contains no prefilled shading or percentages.
- Checked the bilingual family activity, the private record, the opener and the Mixture table.
- Verified source rows 47A, 49A and 50A against [Lots of Flags](https://im.kendallhunt.com/MS/teachers/2/4/1/preparation.html), [Ratios and Rates With Fractions](https://im.kendallhunt.com/MS/teachers/2/4/2/preparation.html) and [Revisiting Proportional Relationships](https://im.kendallhunt.com/MS/teachers/2/4/3/preparation.html). Also checked the [Ratio Progression, pages 8 to 10](https://commoncoretools.files.wordpress.com/2012/02/ccss_progression_rp_67_2011_11_12_corrected.pdf). The invented numerical cases are supported by the course ledger and independent calculation. Day 48 is recorded as original.
- The prediction of reversed rates is explicitly from memory in `errors.csv:39` and the section plan. Its frequency remains unverified.
- Mechanical checks, timing and handoffs were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all five pieces, the unit plan, the relevant course rules and ledger rows, and the receiving day pages. Four FIRM findings remain. The section loses part of the first exit goal, leaves repeated misses without a second repair, promises record fields that the generated record lacks, and conflicts with the course’s shorter calendar. The section needs a fix round before Claude’s final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-1.md:24-31`, `ticket-47.md:12-16`, `items.csv:530` | FIRM | lost | `s04.md:90,185` requires students to explain the reference whole. The section and Mixture ask for the rate and percent “of the labeled whole.” The label is already supplied. A student can answer both requests without explaining what the whole includes. The key nevertheless expects that explanation. | Retain both calculations and add “Explain which amount represents 100% and whether it includes the dye.” Put the same wording in the section plan, Mixture master and X47 stem. Keep the inclusive whole in the key and marking directions. |
| `u04-1.md:69-71`, `opener.md:14` | FIRM | handoff | `lessons.txt:40` requires a named second place for students who miss a repair. The section provides one fresh retry. The receiving pages at `d048.md:46`, `d049.md:50`, `d050.md:50` and `d051.md:52` end with checking that attempt. None routes a continuing miss. Day 58’s priority rule at `d058.md:37` does not pick up these earlier rate misses. | Record continuing misses separately after the first attempt. Assign a second independent case for exits 47, 48, 49 and 50 on days 49, 50, 51 and 52 respectively, with a distinct named two-minute practice interval on each receiving page. Replace equivalent parallel practice, preserve the current exit group’s five minutes, and supply each case, answer and correction cue. |
| `record.md:9-14,22`, `items.csv:530-533` | FIRM | handoff | The private record directs separate judgments for calculations, units and reasons, then reserves the last column for a repair cue and observed change. Each of these four exit rows has one undivided `steps` entry. `lesson.py:1202-1203,3774-3786,3809-3823` therefore creates one cell per exit. The final assessment column belongs to N7. There is no dedicated repair column. The promised recording procedure cannot be followed on this sheet. | Split each exit’s required features into separately tickable entries. Supply a companion private repair grid with a student identifier, day, cue, first result, continuing need and observed change. Name that grid in the record and opener. Include the one-page quick record required by `LESSON-DAY.md:244-246`. |
| `u04-1.md:93,117,140,164` | FIRM | lost | `scope-and-sequence.md:148` reserves 3 minutes retrieval, 32 main work, 5 synthesis and 5 exit on the 45-minute path. All four blocks designate Partners as the only cut. The corresponding day pages therefore keep 5 opening minutes and 35 core minutes but remove the five-minute synthesis. The actual split is 5 + 35 + 0 + 5 = 45. Day 47 also loses its explicit connection to the changed-price question at `s04.md:13`. | Rewrite all four short paths together. Keep the return, three minutes of retrieval, five minutes of synthesis and the complete exit. Count the one-minute return inside the 32-minute main-work allocation, leaving 31 minutes for teaching and independent practice. Name the parallel examples reduced on each day and retain all required repairs. Update `drop_first` consistently. |
| `u04-1.md:195`, `opener.md:12` | SOFT | handoff | The section offers raised folds or a large outline on every task, including exits. The opener carries large print and scribing but omits the tactile or outlined alternative. Day 50 supplies raised axes. The other pages leave the corresponding adaptation to the teacher. | Add the raised-fold and large-outline options to the opener, including how students can direct a scribe to mark partitions and quantities on an exit. |

**Counts:** 4 FIRM, 1 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s04-X47`, retain the rate and percent request and append “Explain which amount represents 100% and whether it includes the dye.”
- Split the `steps` cells for `s04-X47` through `s04-X50` into separate required entries. X47 needs the dye rate, percent and inclusive whole. X48 needs both rates and the explanation of the whole and units. X49 needs each directional calculation and interpretation. X50 needs the labeled table, both rates and comparison. Preserve equivalent work and count consequential errors once.
- Add the second-attempt cases to `items.csv` and the relevant case records to `ledger.csv` when the receiving intervals are settled. Preserve the current one-minute return and five-minute first repair.

**For the layer above:** `s04.md:181,218` requires “invented for practice” on every printed case. `LESSON-DAY.md:235-239` and `scripts/practice_label.py:64-71` remove that label from student-facing math pages. Revise the unit instruction to retain the label in source data and the teacher’s generated notice. The section’s corresponding instruction at `u04-1.md:22` should follow that rule.

**For the layers below:** Correct the short paths and second-attempt routing throughout the affected days. The separate days report identifies the ticket, paper custody, retry, sentence-frame and home-version findings.

**Checked / not checked:**

- Read `lessons.txt` first, the complete section and unit plans, all five pieces, relevant higher-layer rules, goals, items, errors, wrong answers, materials, handbacks, source records and ledger entries.
- Traced the assessment reservations, carried models, retrieval tasks, earlier-unit practice, support promises and both section boundaries.
- Both verbose dayshape reports showed zero engine faults. All five section pieces had zero filtered lesson failures. The frame check passed.
- Verified record construction against the generator and source rows. Browser print fitting was disabled for the read-only check.
- No external research was required for this handoff assignment. The prediction of error A is marked from memory in the unit plan and error register. These findings rely on the current files and generator behavior.
- Independent timing feasibility and blind question solving were left to the other assigned readers.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:math-grade-7:4.1": {"courses/math-grade-7/u04-1/banners.md": "dbe83fcf30a18648", "courses/math-grade-7/u04-1/family.md": "1b59720cc3d56a5f", "courses/math-grade-7/u04-1/opener.md": "9f6e473d57d174b5", "courses/math-grade-7/u04-1/record.md": "e3f5f6e787a9802d", "courses/math-grade-7/u04-1/ticket-47.md": "b4fe74797d5c8a27", "docs/courses/math-grade-7/u04-1.md": "732091f0103046b1"}} -->
