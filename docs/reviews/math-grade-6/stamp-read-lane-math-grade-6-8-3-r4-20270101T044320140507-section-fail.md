STATUS: FAIL
Line: section math-grade-6 8.3

## Reader: clock (its own verdict: fail)

I read the section plan, all four pieces, the unit plan, the relevant course rules and CSV rows, and the preceding section's repair directions. I walked the 50-minute and 45-minute schedules for one teacher and 30 students, including the calendar that combines days 145 and 146. The separate construction and description repairs fit. Three timing faults remain in the section's instructions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-3.md:55,59,63 | FIRM | one-adult | Days 147 to 150 reserve one minute for the older item and its private check. Line 55 requires scanning all 30 before continuing. Even one numeric answer costs 30 × 3 = 90 seconds to check, before students work it. Allowing 30 seconds to solve gives 120 seconds against 60. The combined 45-minute day 147 retains the same one-minute limit. The teacher instructions repeat this on d147:58, d148:56, d149:58 and d150:56. | Reserve two minutes for Look back, 30 seconds to solve and 90 to scan while students reverse-check their calculations. Reduce the four-minute explanation to three minutes. On combined day 147 at 45 minutes use 5 repair, 6 construction, 2 explanation and 2 Look back. Update the four day pages and the combined schedule in opener.md:26. |
| u08-3.md:117-118 | FIRM | timing | Day 149 Together uses 3 × 30 × 3 = 270 seconds for the first three scans. The remaining 30 seconds must hold the shared correction, marking the middle dot, changing answers and checking the reshow. Even a second look at one corrected mark from ten students costs 10 × 3 = 30 seconds. That leaves zero seconds for the correction itself. The same problem occurs on both schedules and on d149:48. | Use 330 seconds for the model, 120 for the starred retry, 60 to prepare the three distances and 90 to scan the first distance during Teach. In Together use 180 seconds to scan the other two distances, 30 to correct and 90 to recheck up to three corrected marks each for ten students. Keep the paper show in Together and update d149:38-48. |
| u08-3.md:57,131; opener.md:20 | FIRM | timing | The common ten-minute marking budget fails for E150. The teacher must check both means, both MADs, the comparison and the explanation of the departure. On papers giving the four numerical results separately, even four glances and two short written judgments cost 4 × 3 + 2 × 5 = 22 seconds each. For 30 papers that is 660 seconds, already 11 minutes before writing cues and filing. See items.csv:1675 and d150:95. | Give day 150 fifteen marking minutes. Allow 22 seconds for the evidence and eight for the cue, sorting and filing, or 30 × 30 = 900 seconds. Change the section's common marking direction and opener to distinguish day 150, set its `mark_min` to 15 and carry that budget onto d150. |
| u08-3.md:76,96,116,136,151 | SOFT | timing | All four openings use 30 + 90 + 75 + 90 + 15 = 300 seconds. They fit with prefiled returns and one visible mark per pass, but there is no separate allowance for uncovering the answers or signaling the change. Day 147's two scaled amounts make the single-mark instruction particularly important. | Specify one large response per pass, including the single ratio 33:48 on day 147. Have the first response ready within 25 seconds and use the remaining five seconds of that first two-minute segment for the signal and paper change. Keep the returns prefiled. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead: none. The proposed changes preserve the `days.csv` part totals and the `handbacks.csv` repair allocations. The marking change belongs in the section and day headers.

For the layer above: none.

For the layers below: Days 148 and 150 also give the teacher only 60 seconds to scan two answers from every student. See the days report. Carry the three section fixes onto the affected days without counting them twice.

Checked / not checked:
- Checked the ordinary and combined calendars, shortened schedules, repair branches, classroom materials, preparation, marking and one-adult coverage.
- Verified the source pages for Sharing places, Balance arrows, Distance cards, Grouping grid, Histogram cards, Twin plots and Statistics record. Checked the retained and generated slip arrangements against the material rows.
- The combined day 147 totals 50 minutes or 45 minutes as printed. Its two five-minute repair slots remain separate. Day 148 has separate two-minute slots for construction and gap stars.
- No unsafe activity found. The course meets five times weekly and specifies no once-a-week route.
- Ran `dayshape.py shape --course math-grade-6`. Mechanical reports, independent question review and general handoff review were outside this reader's assignment. No outside research or memory-based factual claims were needed. Timing estimates use the brief's allowances and are untested in class.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, opener, three practice pieces, their drawings, the unit plan and the relevant course records. The mathematics of the four exits is correct. Two question-design faults remain. The day 148 reconstruction exposes the missing value before the student reconstructs it, and the day 150 exit requires an explanation beyond what its question explicitly requests.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-6/u08-3.md:99, courses/math-grade-6/u08-3/balance.md:18, data/plans/math-grade-6/items.csv:1853 | FIRM | content | P148-14 asks students to cover a different dot on their completed plot and reconstruct it. The plan's example hides 16, which is already printed on the plot. Students have also just found its shortage when completing P148-8. They can reproduce the position and distance without reconstructing either. This breaks lessons.txt rules 38 and 61. | Start the reconstruction on a fresh plot with three supplied counts and a different balance. For example, give 17, 20 and 27 balancing at 22. Shortages total 7, excess is 5, so the missing dot is 24. Change the supplied counts and balance for subsequent rounds without first displaying the missing dot. Update day 148 line 54 and P148-14 together. |
| docs/courses/math-grade-6/u08-3.md:33-35, data/plans/math-grade-6/items.csv:1675 | FIRM | key | E150 asks students to explain the striking departure in B. The section's scoring instruction additionally requires explaining how it increases variability. A student could correctly give both means and MADs, compare consistency and explain that 12 is separated from the nearest other length by 7 centimeters, yet miss the required causal connection. Unit plan s08.md:193 accepts identification of the separated value alongside the comparison. The printed question must elicit the additional evidence required here. | Replace the final sentence with “Which length in B stands apart from the others? Explain how its distance from the mean affects B’s mean absolute deviation.” Keep both measures and the comparison required. Keep the exact contribution optional. |

Counts: 2 FIRM, 0 SOFT

Data fixes for the lead:
- `items.csv`, `s08-P148-14`. Replace the completed-plot reconstruction with the fresh case above. Change `answer`, `steps`, `samples`, `compute` and `value` accordingly. For the initial case use `(22-17)+(22-20)`, `27-22` and `22+7-5`, giving 7, 5 and 24. Retain acceptance of other correctly constructed rounds.
- `items.csv`, `s08-X150`. Replace the final sentence of `stem` as specified above. Retain its existing scoring requirements.
- Increment the changed item versions and corresponding day versions. Retain the IDs.

For the layer above: none.

For the layers below: Carry both corrections into the day materials. The days report identifies the additional question and key faults.

Checked / not checked:
- Checked all four section exits against s08.md:190-193, the practice sequence, the relevant ledger rows, and the SVG positions and labels.
- Verified `source-map.csv:133-136` against the original lessons on [equal sharing](https://im.kendallhunt.com/MS/teachers/1/8/9/preparation.html), [balance](https://im.kendallhunt.com/MS/teachers/1/8/10/preparation.html), [mean absolute deviation](https://im.kendallhunt.com/MS/teachers/1/8/11/preparation.html) and [comparison](https://im.kendallhunt.com/MS/teachers/1/8/12/preparation.html). The invented numerical records are local examples. Their results were independently calculated. The anticipated errors are marked as coming from memory in the curriculum records.
- Read the applicable course rules and the read-only day-shape description. Mechanical checks, timing and handoff review were assigned to the other readers. No rendered files were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: pass)

I read the section plan, all four pieces, the unit plan, the applicable course rules and ledger rows, and the adjoining sections' handoffs. The section preserves the four exit goals, the progression from sharing to variability, both calendars and separate repair opportunities. One error-register omission merits clarification. The section is ready for Claude's final read on the assigned scope.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u08-3.md:25,43,119` | SOFT | handoff | E148 lists H alone, although `wrongs.csv:1686` also identifies G when a student divides nine by two distinct pile sizes. Field 4 routes G from day 147 only. The actual day pages preserve the second G route at `d148.md:95`, `d149.md:54` and `d150.md:42`, so no student loses a repair. | Add the 4.5-counter wrong answer under E148. Extend G's repair entry to include counting both repeated piles and tracing their separate shortages on 149, followed by the changed transfer on 150 if needed. |

Counts: 0 FIRM, 1 SOFT

Data fixes for the lead: none

For the layer above: `s08.md:183,232` and `u08-3.md:55` require the invented-data label to print on every fictional card. `LESSON-DAY.md:235-239` and `scripts/practice_label.py:1-13` specify that the math build removes it from student-facing output. Align the unit instruction with the build rule by requiring the label in the source files and teacher record. Preserve the existing labels in the section's source text.

For the layers below: Restore the combined-calendar Twin plots check on day 147 and the supervised completion deadline on days 147 through 150, as detailed below.

Checked / not checked:

- Checked the four pieces, all four day blocks, exit wording, paper quantities, named materials, error letters, supporting questions, sentence frames, extensions and calendar alternatives.
- Checked the incoming day 146 handoff and the outgoing commitments through day 152 against `handbacks.csv:173-178`. The day 151 and 152 pages are unwritten. Their second attempts are specified in `u08-3/opener.md:34`.
- Both verbose day-shape reports found zero engine deviations. The frame check reported zero failures.
- The full lesson check stopped because the sandbox had no usable temporary directory. The scoped lesson check with printing disabled reported zero failures for all four pieces and four days.
- No outside research was required for this handoff read. The error predictions are identified as memory-derived in the supplied plans and register. No findings rely on outside memory.
- Independent timing and question-quality judgments were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:8.3": {"courses/math-grade-6/u08-3/balance.md": "f1bc67527880526a", "courses/math-grade-6/u08-3/distance.md": "05729151643a3953", "courses/math-grade-6/u08-3/opener.md": "8673441166cb8a56", "courses/math-grade-6/u08-3/sharing.md": "c0534364bc4df3cd", "docs/courses/math-grade-6/u08-3.md": "ea3997f3e2390f07"}} -->
