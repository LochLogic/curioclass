STATUS: FAIL
Line: section math-grade-6 6.3

## Reader: clock (its own verdict: fail)

I read the section plan, all five supporting pieces, the unit plan, the relevant course rules and data rows, and days 104 through 107. The section needs two timing repairs before the final read. The diagnostic openings cannot accommodate the promised whole-class scan, and the exit routine reserves no time for collecting papers. Both problems persist when Partners is dropped.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-3.md:65, opener.md:12, d104.md:34-38, d105.md:34-36 | FIRM | one-adult | The diagnostic openings reserve 60 seconds to locate feedback, 120 to correct it, 90 for two partner turns and 30 to scan all thirty results. Even a single-mark glance takes 30 × 3 = 90 seconds. The opening therefore takes at least 60 + 120 + 90 + 90 = 360 seconds against 300, before marking unresolved needs. Reading each written result takes 150 seconds, bringing the total to 420. The opener's two-second scan also exceeds the allotted 30 seconds. Both the 50- and 43-minute routes retain this opening unchanged. | Place the marked sheets in order in the folders. Allow 30 seconds to locate the assigned line, 75 to correct it and 45 for everyone to jot the changed trial. Give partners 75 seconds each to explain and verify while the teacher reads the thirty completed results at five seconds each. Flag a miss immediately and enter the written record separately after class, allowing another 150 seconds for thirty entries. Revise the opener, section plan and both days together. |
| u06-3.md:63, d104.md:64, d105.md:62, d106.md:60, d107.md:60 | FIRM | timing | Each exit promises every student 300 seconds alone, followed by collection by row. The teacher can scan for attempts during writing, but cannot collect the last student's ticket before those 300 seconds expire. Even six rows of five passing papers simultaneously at three seconds per handoff need 4 × 3 = 12 additional seconds, before the teacher collects the six stacks. The stated marking budget is already exhausted by 30 × 20 = 600 seconds. The full and short routes therefore both overrun. | Use day 102's existing procedure at d102.md:61,90. At the signal students leave their numbered slips face down on their desks. Allow one minute after dismissal to collect them and ten minutes to sort them. Change the section's four `mark_min` entries and the corresponding day headers and Tomorrow lines to 11 minutes, or 14 on days 104 and 105 if the diagnostic recording allowance above is adopted. |

Counts: 2 FIRM, 0 SOFT.

Data fixes for the lead: none. The proposed changes retain the five-minute handback rows and existing classroom block totals.

For the layer above: `s06.md:265` specifies 50 minutes at home (5 + 10 + 20 + 10 + 5), while `DEFAULTS.md:8` and `LESSON-DAY.md:248-260` specify 30 to 40 minutes for teaching days. Replace the ordinary home allocation in unit field U10 with five opening, ten model, five guided, fifteen independent and five exit minutes. The four home pages already use that 40-minute allocation.

For the layers below: The guided checks need work for students during longer scans, and independent practice needs enough work for students without repairs. The paper directions also need reconciliation with the materials ledger. See the days report. The two section findings above apply to the named days and are counted here once.

Checked / not checked:

- Checked the full section plan, opener, Feedback sheet and reverse grid, Worked contrasts, Area records and Shared sides against the classroom arrangements.
- Checked 30 students, 15 simultaneous pairs, the diagnostic and held-exit routes, preparation, collection and marking. The separate five-minute supervised opportunity for unfinished tickets was counted outside the next lesson.
- Checked the unit and course timing rules, relevant materials and handback rows, and the read-only `dayshape.py shape` output.
- No once-a-week route is prescribed. No outside factual research was needed for this assignment. Timing estimates are walkthrough estimates, not classroom measurements.
- Mechanical checks, question quality and instructional handoffs were left to the other readers as directed. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all five supporting pieces, the unit plan and the relevant course and assessment records. Two independent practice questions reuse the exact numerical product just established during teaching. The section needs a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-3.md:105–107`, `areas.md:12–16` | FIRM | content | Day 105 teaches \(8(12+6)=96+48\), then \(8(t+6)=8t+48\). The independent rectangle asks for the missing area \(6\times8=48\). The sheet already supplies the other product, \(18p\). A student can copy the complete expansion using the printed first product and the just-taught second product. This breaks lessons 1, 29 and 46. The home version explicitly prints the first product too. | Change the independent rectangle to height 6 and widths \(3p\) and 7. Leave both regions empty. Ask students to complete \(6(3p+7)=\_\_\_+\_\_\_\) and identify the right region. The answer is \(18p+42\). Update the drawing, section plan, practice row and both day paths together. |
| `u06-3.md:128–130` | FIRM | content | Day 106 establishes \(6\times13=78\) in the rectangle and again in six written copies. The first independent question supplies \(13w\) and asks for the missing \(13\times6=78\). The numerical answer is already available. At home the parent even asks where 78 came from immediately before this practice. Lessons 1 and 46 require a new independent case. | Change the independent question to \(13(w+7)=13w+\_\_\_\). Require an explanation that the multiplier also acts on 7. The missing term is 91. Update the section plan, item row and day 106 comparison line. |
| `u06-3.md:106–108`, `items.csv:1108` | SOFT | content | The partner question asks for two descriptions of the width of the joined strips. Together has already displayed \((6+8)t=14t\). The two numerical descriptions are available, although students still have to interpret the dimensions and explain the fixed term. | Ask partners to join new strips of areas \(5t\) and \(12t\), with height \(t\), and compare the two descriptions of the width. Expect \(5+12\) and 17, with the existing fixed-area explanation. |
| `u06-3.md:130`, `items.csv:1117` | SOFT | other | The planned retry is \(13(2c+5)\), giving \(26c+65\). The actual question is \(13(2c+16)\), giving \(26c+208\). Both are mathematically correct and assess the same operation. The two records describe different questions. | Retain the actual item and replace the retry in line 130 with \(13(2c+16)=26c+208\). |

Counts: 2 FIRM, 2 SOFT.

**Data fixes for the lead**

- `items.csv`, `s06-P105-6` — Replace the stem with “Fill both regions on Area records. Complete the sum. Which product belongs in the right region?” Set `compute` to `6*3|6*7` and `value` to `18|42`. Update `answer`, `steps` and `samples` to require \(18p\) and 42, with 42 on the right. Change the corresponding `wrongs.csv` example to `18p + 7`.
- `items.csv`, `s06-P106-6` — Replace 6 with 7 in the grouped sum. Set `compute` to `13*7` and `value` to `91`. Update the answer, required reasoning and samples accordingly. Change the corresponding `wrongs.csv` example to `7`.
- If adopting the partner improvement, update `s06-P105-8` to supply the new strip areas and height, and change its answer, steps and meeting sample to \(5+12=17\).
- Keep existing item IDs and raise the versions of changed items and days.

**For the layer above:** none. The unit plan requires fresh practice and explanations of distribution. Both proposed numerical changes preserve those requirements.

**For the layers below:** Apply the first fix to `d105.md:54,70,78` and the second to `d106.md:52,76`. The separate question and key findings follow in the days report.

**Checked / not checked**

- Checked all four planned exits against `s06.md:201–204`, the reserved assessment questions and the section's practice.
- Read the SVG code in `feedback.md:34`, `areas.md:14` and `sides.md:14,18`. The grid is unmarked. Both shared-side pictures supply the necessary dimensions and leave their requested widths unknown.
- Verified the instructional claims in `sources.csv:64–67` against [Equal and Equivalent](https://im.kendallhunt.com/MS/teachers/1/6/8/preparation.html), [The Distributive Property, Part 1](https://im.kendallhunt.com/MS/teachers/1/6/9/preparation.html), [Part 2](https://im.kendallhunt.com/MS/teachers/1/6/10/preparation.html) and [Part 3](https://im.kendallhunt.com/MS/teachers/1/6/11/preparation.html).
- Independently calculated the numerical examples. The predicted misconceptions are explicitly from memory in `errors.csv:67–78,86` and `u06-3.md:184`.
- Mechanical checks, timing and hand-off coverage were assigned to the other readers. No rendered files or previous reports were opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all five pieces, the unit plan, the applicable course rules and ledger rows, and the incoming and outgoing handoffs. The section preserves the mathematical progression and the four exit goals. Two promises need repair before the final read. The diagnostic response omits a specifically assigned retry, and the alternate-calendar plan does not provide the required 45-minute lesson.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-3.md:49-53,104,168` and `feedback.md:14-28` | FIRM | handoff | `u06-2.md:160`, `d103.md:71`, `wrongs.csv:999` and `handbacks.csv:117` explicitly send M4b error I, writing `6v + 11`, to day 105 for a changed grouped-product retry. Section 6.3 provides F, G and H only in that opening. Its I contrast is assigned to days 106 and 107. Day 105 mentions boxing the sum but supplies neither the promised matching contrast nor a changed grouped-product trial. The three available retries test subtraction, outer terms and substitution. | Add an I contrast to the Feedback sheet and to field 4 for day 105. Contrast `4j + 9` with `4(j + 9)` for four copies of the sum. In fields 6 and 8 assign a changed trial using the tens partial product of `18 × 12`, asking for four times the sum of `j` and that product. Expect `4(j + 180)`. Assign this instead of F, G or H within the same five-minute opening. Carry it into the teacher, student and home versions of day 105. |
| `u06-3.md:63,75,98,121,144` | FIRM | handoff | `scope-and-sequence.md:143` requires a 45-minute version with five opening minutes and 40 core minutes, explicitly including days with embedded diagnostic response. The section only provides for dropping all seven Partners minutes. All four receiving pages consequently specify 43 minutes. The remaining parts give `5 + 10 + 5 + 18 + 5 = 43`. No scheduled 45-minute version assigns the missing two minutes. | Keep Partners as `drop_first`. Add the 45-minute route to field 6 and all four day pages. Use five minutes Warm-up, ten Teach, five Together, twenty On your own and five Exit ticket. Use the added two solo minutes for a written synthesis of the day's reasoning. Preserve both diagnostic openings, every repair and the complete exit. The existing 43-minute contingency may remain separately. |

**Counts:** 2 FIRM, 0 SOFT.

**Data fixes for the lead:**

- Add `s06-P105-10` to `items.csv`, stretch 6, section 6.3, day 105, practice, Warm-up, `6.EE.A.2a`, part `a`, skill `m6-expressions-variables`. Stem: “Find the tens partial product of 18 × 12. Write four times the sum of j and that partial product.” Answer: `4(j + 180)`. Compute `18*10`, value `180`. Require multiplication of the entire sum and accept equivalent correct expressions.
- Add its `wrongs.csv` row with `shown=4j + 180`, `error=I`, explaining that the multiplier reaches only the first term.
- Retain `handbacks.csv:117`. It already specifies the correct receiving day, part and minutes.
- The shorter route needs no change to the ordinary 50-minute `days.csv` rows.

**For the layer above:** `s06.md:265` prescribes 50 minutes at home, totaling `5 + 10 + 20 + 10 + 5`. This conflicts with `DEFAULTS.md:8` and `LESSON-DAY.md:257-260`, which require 30 to 40 minutes on teaching days. Replace that unit-plan sentence with a 40-minute home teaching route of five opening, ten Teach, five Together, fifteen independent and five exit minutes. Retain the separate assessment and response budgets. The four existing home versions correctly total 40 minutes.

**For the layers below:** Correct the day 105 diagnostic route and the four alternate-calendar instructions above. The days report also identifies conflicting practice numbers, a reserved retry exposed by practice, inconsistent sheet quantities and incomplete home handoffs.

**Checked / not checked:**

- Read `u06-3.md`, `opener.md`, `feedback.md`, `contrasts.md`, `areas.md` and `sides.md` in full.
- Traced the unit's retrieval, diagnostic response, model withdrawal, factoring, assessment reservations and exit promises against the section and relevant data rows.
- Checked the incoming E102 and M1 through M5 records and the outgoing E107 repair against the neighboring plans and available pages.
- Both verbose day-shape reports returned zero off-engine plans. The frame check returned zero failures.
- The full filtered lesson check stopped because the sandbox had no usable temporary directory. The read-only course check with browser printing disabled returned zero failures for all five section pieces and four days.
- The day 108 and day 117 plans and relevant pieces exist. Their day pages are unwritten, so delivery on those pages remains unverified.
- This was the assigned promises and mechanical read. Independent timing feasibility and question-quality judgments belong to the other readers. No outside research was required for these findings. The unit's predicted errors are labeled from memory in the source files. No finding here rests on recalled external information.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.3": {"courses/math-grade-6/u06-3/areas.md": "a4ad254040239fe2", "courses/math-grade-6/u06-3/contrasts.md": "22febebcf357813d", "courses/math-grade-6/u06-3/feedback.md": "67dca4f44e68cc07", "courses/math-grade-6/u06-3/opener.md": "b821f45e87fc9d06", "courses/math-grade-6/u06-3/sides.md": "c26cc6866297b91f", "docs/courses/math-grade-6/u06-3.md": "f9218ac69a0167d9"}} -->
