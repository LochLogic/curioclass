STATUS: FAIL  
Line: days career-pathways-grades-9-to-12 22

I read Day 22 in full against the unit plan, section plan, all 350 non-day pieces, the relevant course records and the receiving days. The assessment preserves the independent readings, private submission, alternate paths and three revised-work judgments. Its 45-minute sequence agrees with the plan. Three FIRM findings remain, including one mechanical failure and two defects in the scoring guidance. The day needs a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/career-pathways-grades-9-to-12/items.csv:141-311` | FIRM | key | All 171 assessment rows put instructions for withholding the assessment task during teaching into `steps`. `u02-1.md:22-33` expressly defines those instructions as exclusions from instruction. `scripts/lesson.py:2549-2553,2681-2686` prints them as scoring look-fors. I reproduced the home view in memory. Q1 tells the marker to avoid the paired-site subtraction the question requires. Q157 says to avoid complete route arguments. Q171 says to avoid feedback-to-next-step chains, precisely what `s02.md:155` and `d022.md:69` require. These are contradictory scoring directions. | Keep the instructional exclusions in the section plan. Replace the assessment rows' `steps` with the actual scoring criteria specified below. Preserve every question, answer, code and ID. Verify the resulting teacher key and home view. |
| `data/plans/career-pathways-grades-9-to-12/items.csv:297-310` | FIRM | key | All 14 P2 rows use the same passing sample about a design certificate taking ten weeks versus sixteen for drafting. It identifies neither a specific job nor its sub-cluster and gives no complete course-to-training-to-credential route. This contradicts the required P2 evidence at `s02.md:154`, `d022.md:69` and the sample rule in `docs/pipeline/kit/lessons.txt:38`. The unit plan already supplies a substantially fuller anchor. | Replace the positive sample in Q157 through Q170 with the P2 Meets anchor at `s02.md:154`, retaining the existing negative sample. Keep the anchor identified as an independent example. |
| `u02-1/d022.md:103` and `u02-2/d023.md:36` | FIRM | mechanical | The filtered lesson check reports one FAIL covering Q1 through Q171. Day 23 says “day 22 results,” while `LESSON-DAY.md:359-360` and `scripts/lesson.py:547` require the receiving page to name the assessment or items. The actual return and repair are present at `d023.md:36-44,56`. This is one mechanical fault, with no missing instructional slot. | On `d023.md:36`, replace “day 22 results” with “day 22 assessment results.” Preserve the rest of the return directions. That wording matches the check. |
| `u02-1/d022.md:89` | SOFT | handoff | The home response directs every learner to locate a missed reading. A learner with every reading correct has no applicable task for that ten-minute part. The short-path receiving page already handles this case at `d032.md:38`. | Add “If every reading is correct, choose one result and verify its heading, quantities and units.” Keep the original response unchanged. |

**Counts:** 3 FIRM, 1 SOFT.  
**Day 22:** 3 FIRM, 1 SOFT.

### Data fixes for the lead

In `data/plans/career-pathways-grades-9-to-12/items.csv`, retain the item IDs, scoring ownership, codes, stems and answers. Make these changes to the Day 22 rows only.

| Rows | Column | Replacement |
|---|---|---|
| `s02-Q1` through `s02-Q84` | `steps` | Use the corresponding row's existing `answer` as its acceptance criterion, accepting equivalent forms with the required units and year where applicable. Remove the instructional `Shape:` and `Avoid` directions from the scoring field. |
| `s02-Q85` through `s02-Q156` | `steps` | `Meets the field brief's constraint \| Uses a correct dated measure \| Shows how written feedback changed the work` |
| `s02-Q157` through `s02-Q170` | `steps` | `Connects a sub-cluster and job to a course, training and first credential \| Uses the two-job comparison and a dated figure to explain the next step \| Identifies a completed step and explains any change to a near or far goal` |
| `s02-Q171` | `steps` | `Names the marked problem \| Shows the improvement in the work \| Gives a next step tied to the result` |
| `s02-Q157` through `s02-Q170` | `samples` | Replace the text before the sample separator with the complete P2 Meets sample at `s02.md:154`. Retain the negative example after the separator. |

Use literal pipe separators between criteria in the CSV cells. Increment the changed item versions under `LESSON-DAY.md:320-321`. No changes are needed to the Day 22 goal, minutes, reading assignments, mathematical answers or handback rows.

### For the layer above

None. The unit and section plans distinguish what instruction must reserve from what the assessment must reward. The existing P2 rubric and anchor support the correction. The receiving-page wording belongs to Day 23.

### Checked / not checked

- **Mechanical checks.** Both verbose `dayshape.py` reports completed with zero engine departures. The first `lesson.py check` stopped because the sandbox had no usable temporary directory. With browser printing disabled, the filtered check reported the handback FAIL above. A separate read-only run of the day and piece checks across all 360 section files confirmed that single failure. The full repository-wide retry had not completed at reporting time. `frame.py check career-pathways-grades-9-to-12` returned zero failures. Printed pagination was not checked.
- **Engine.** `ENGINES.md:107` exempts Check days from retrieval, the pre-release showing and a separate exit ticket. Day 22 follows the assessment sequence. The check itself supplies individual evidence. The heading at `d022.md:63` introduces collection and routing without adding a second scored task.
- **Minutes and one adult.** The classroom and short paths both retain 3 + 18 + 9 + 5 + 10 = 45 minutes. Four, five or six readings require 12, 15 or 18 minutes, leaving 6, 3 or 0 minutes for checking. Submission uses three simultaneous individual steps of three minutes each. Marking uses private comparison and six or fewer simultaneous signals. Collection and logging have five minutes each, or an average of ten seconds per student for each operation. After-class scoring is 30 × 3 = 90 minutes, expressly reserved. Home is 21 + 9 + 5 + 10 = 45 minutes, within the assessment exception at `LESSON-DAY.md:257-260`. These are desk calculations, not classroom observations.
- **Reading load.** Using `lesson.words()` across 276 combinations of assigned readings and eligible decision labels, the largest counted combination was 449 words. That includes the 97-word student page, 203-word trimmed insert, 14-word matching key, 69-word index and 66 words of relevant revision headings and directions. This assumes students locate their previously completed work without rereading all six original briefs.
- **Data and security.** All 84 unseen records and their exact item prompts matched the corresponding inserts. All 84 short answers matched the teacher key. All 86 selectable decision and plan labels appeared on their respective masters. Q171 appears on the student page. All 171 rows have corresponding handback records and their codes resolve to the section's 87 parts. The 12 substitutions credit the replacement branches as directed. I found no identical unseen record or complete scored reading question in the other section pieces.
- **Handbacks.** Day 21 preserves the submission and delayed return at `d021.md:60-62,90`. Day 23 provides the data and rubric response at `d023.md:34-44,56`. Day 32 explicitly takes the short-path return at `d032.md:30-44,58`. Day 40 takes up the saved employer work at `d040.md:48`.
- **Safety and privacy.** The assessment is paper-based. It permits private alternatives, adult choice from age 18, supported responses and an invented learner. The support references at `d022.md:99` agree with [Childhelp's description of its support service](https://childhelphotline.org/) and [SAMHSA's crisis support guidance](https://www.samhsa.gov/mental-health/988). The check records are labeled invented. I did not independently revalidate every employment, tuition or hiring figure in the earlier contextual comparison sheets.
- **Memory.** No finding rests on recalled outside facts.

#### Scored-question teaching and answer trace

The following references identify the earlier teaching for each numbered reading. The field numbers refer to `field-NN.md` in section 2.1. The shared arithmetic instruction is at `d015.md:51-58` for part, whole, rate and units, `d013.md:44,50,54-56` for dated columns, `d016.md:53` for purchased inputs and labor, and `d020.md:43-49` for dated evidence, percentage points and relative change. The frame also explicitly carries grade 7 percent and rate work at `frame.md:168-169`.

| Scored items | Earlier teaching located | Answer search |
|---|---|---|
| Q1 to Q6 | Fields 01:36-46, 02:16-18, 03:14-18, 04:14-18, 05:14-18, 06:14-18. Dated comparisons, subset counts, failure shares, survey pace, sign-in counts and hosting terms. | `insert-22-01.md:16-42` and matching reading files. No supplied answer. |
| Q7 to Q11 | Fields 07:14-20, 08:14-16, 09:14-18, 10:16-37, 11:14-16. Break-even, error counts, dependent durations, hourly capacity and updated records. | `insert-22-02.md:16-38` and matching reading files. No supplied answer. |
| Q12 to Q15 | Fields 12:14-18, 13:14-22, 14:14-16, 15:14-16. Seasonal comparisons, survey shares, discounts and response rates. | `insert-22-03.md:16-34` and matching reading files. No supplied answer. |
| Q16 to Q20 | Fields 16:14-18, 17:14-20, 18:14-26, 19:14-16, 20:14-18. Cycle times, defect counts, relative load change, service intervals and saved moves. | `insert-22-04.md:16-38`, trial records and corresponding reading files. No supplied answer. |
| Q21 to Q26 | Fields 21:14-18, 22:14-16, 23:14-18, 24:14-16, 25:14-16, 26:14-18. Whole trays, net return, percentage displays, ration costs, scaling and remaining allocations. | `insert-22-05.md:16-42` and matching reading files. No supplied answer. |
| Q27 to Q32 | Fields 27:14-18, 28:16-18, 29:14-16, 30:14-16, 31:14-16, 32:14-16. Paid time, costs, power, scale, remaining time and variable pay. | `insert-22-06.md:16-42` and matching reading files. No supplied answer. |
| Q33 to Q36 | Fields 33:14-18, 34:14-20, 35:14-16, 36:14-16. Coverage, rental costs, slope ratios and contingency. | `insert-22-07.md:16-34` and matching reading files. No supplied answer. |
| Q37 to Q40 | Fields 37:14-24, 38:14-16, 39:14-16, 40:14-16 and `d017.md:46`. Before-and-after counts, attendance shares, staffing limits and participation counts. | `insert-22-08.md:16-34`, teaching slips and matching reading files. No supplied answer. |
| Q41 to Q46 | Fields 41:14-18, 42:14-16, 43:14-16, 44:14-16, 45:14-16, 46:14-18 and `d018.md:46`. Energy measures, crew availability, payback, density, exceedances and volume. | `insert-22-09.md:16-42` and matching reading files. No supplied answer. |
| Q47 to Q51 | Fields 47:14-18, 48:14-16, 49:14-16, 50:14-16, 51:14-16. Net income, rating tables, financial ratios, comparable prices and fees. | `insert-22-10.md:16-38` and matching reading files. No supplied answer. |
| Q52 to Q57 | Fields 52:14-18, 53:14-16, 54:14-20, 55:14-16, 56:14-16, 57:14-16. Capacity, record errors, correction counts, booking intervals, service shares and workforce counts. | `insert-22-11.md:16-42` and matching reading files. No supplied answer. |
| Q58 to Q61 | Fields 58:14-22, 59:14-16, 60:14-16, 61:14-16 and `d015.md:62`. Relative price change, cleaning intervals, guest budgets and daily scheduling. | `insert-22-12.md:16-34` and matching reading files. No supplied answer. |
| Q62 to Q66 | Fields 62:14-18, 63:16-18, 64:16-22, 65:14-16, 66:14-27 and `d020.md:59`. Budget headings, document counts, missing information, elapsed times and commitment periods. | `insert-22-13.md:16-38` and matching reading files. No supplied answer. |
| Q67 to Q72 | Fields 67:14-18, 68:14-16, 69:14-20, 70:14-16, 71:14-16, 72:14-16. Travel rates, reorder points, baggage counts, opposing loads, route segments and labor estimates. | `insert-22-14.md:16-42` and matching reading files. No supplied answer. |
| Q73 to Q78 | `deeper-63.md:14`, `route-63.md:20`, `deeper-64.md:14`, `route-64.md:20`, `deeper-65.md:14`, `route-65.md:20`, with `d016.md:51`, `d017.md:58`, `d018.md:56`. Crew limits, training time, unresolved shares and year-specific totals. | `insert-22-15.md:16-42` and the replacement practice rows. Figures and records differ. No supplied answer. |
| Q79 to Q84 | `deeper-66.md:14`, `route-66.md:20`, `deeper-57.md:14`, `route-57.md:20`, `deeper-46.md:14-18`, `route-46.md:14-24`, with `d019.md:57` and `d020.md:47,59`. Service capacity, fee-equivalent hours, audit shares, practicum shares and relative decreases. | `insert-22-16.md:16-42` and the replacement practice rows. Figures and records differ. No supplied answer. |
| Q85 to Q156, P1 | `d021.md:42-48,106` and `revision.md:16-18`. One selected field decision is revised from feedback against its dated constraint. | The selected label identifies previously completed work. No second performance or supplied defense. |
| Q157 to Q170, P2 | `d013.md:48-56`, `d014.md:44-56`, `d021.md:52,110-112` and `revision.md:20-22`. Branch, job, credential route, comparison, dated figure and completed step. | Existing private plan and comparison supply the evidence. The scoring-anchor defect is recorded above. |
| Q171, P3 | `d021.md:48,108` and `revision.md:24-26`. Trace the marked problem through the visible repair to the next improvement. | `d022.md:119` identifies the existing note. No supplied student response. The contradictory scoring instruction is recorded above. |

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:career-pathways-grades-9-to-12:22": {"courses/career-pathways-grades-9-to-12/u02-1/d022.md": "721ff62c60be8cde"}} -->
