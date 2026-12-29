STATUS: FAIL
Line: section math-grade-6 6.4

## Reader: clock (its own verdict: fail)

Read the section plan, opener, Dot collections, Worked contrasts, unit plan, relevant course rules and supporting records. The ordinary opening does not accommodate the required written-answer checks for 30 students. The full-length partner rounds on days 108 and 109 also leave substantial time without assigned work. The widespread-error opening can run within five minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-4.md:57,157-162, opener.md:12 | FIRM | timing | Days 108-111 require feedback on both written results. Reading 30 written answers at five seconds each costs 150 seconds per result. The first scan alone exceeds its 120-second allocation. Both scans consume 300 seconds before opening folders, marking yesterday's slip, solving or confirming answers. The two-second allowance is below even the three-second allowance for one mark. This affects all three classroom lengths. | Keep the two-minute and three-minute allocations. Have students solve each problem on paper, then show one large response mark against displayed choices. Allow 15 seconds for opening and marking the return, 15 for the first computation, 90 for its scan with students checking their calculation, then 75 for the algorithm, 90 for its scan and 15 for confirmation and filing. Prepare the response choices before class. Update the opener and all four Warm-ups together. |
| u06-4.md:57,77,100 | FIRM | one-adult | On days 108 and 109 the seven-minute partner round gives each student one minute to speak. That leaves 300 seconds. On day 108, even allowing 30 seconds to begin, 60 to mark the two groups and 60 to compare with the board leaves 150 seconds. On day 109, allowing 30 seconds to begin, 90 to label the three quantities and 60 to check leaves 120 seconds. Students already have the drawings or worked calculation. Neither day names further work before the exit. | Keep the two speaking turns. Use the remaining five minutes for an individual reconstruction from covered work, comparison with the partner's reconstruction, revision and the board check. On day 108 reconstruct both arrangements and label corresponding copies. On day 109 reconstruct the calculation from the edge, distinguishing the count, length and two areas. Give two minutes to reconstruct, two to compare and revise, one to check. Carry this into d108.md:57 and d109.md:59. |
| materials.csv:213, dots.md:8-26, d108.md:16-17 | SOFT | other | The Dot collections row says to give only the assigned letter for repair and retry. The sheet has no lettered repair tasks. The classroom path uses one displayed master and student-made copies. The drawing can run as written on the day. | Replace the row's note with “Display one master in stages. Each student draws the collections on Unit 6 paper and keeps the work in the private folder.” |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead: `data/plans/math-grade-6/materials.csv`, material `Dot collections`, made_day `108`, replace `note` as specified above. Retain the student quantity and storage fields.

For the layer above: `s06.md:265` gives the home route 5 + 10 + 20 + 10 + 5 = 50 minutes, exceeding `DEFAULTS.md:8` and `LESSON-DAY.md:257-260` by ten minutes. Replace the ordinary home allocation with five opening minutes, ten modeling, five guided practice, fifteen independent practice including explanation, and five exit minutes. Retain the separate assessment rules. All four day pages already use this 40-minute allocation.

For the layers below: Release independent work before the repair group begins on days 108 and 111. Fill the day 108 broken-chain interval and retime the day 110 guided check. Details follow in the days report.

Checked / not checked:
- Checked the 50-, 45- and 43-minute classroom routes, 40-minute home routes, preparation, returns, collection, marking, repair branches and available materials.
- Checked the course shape with `python -X utf8 scripts/dayshape.py shape --course math-grade-6`. The independent-work floor is 13 minutes.
- No once-a-week route or compressed-year fold applies to these four days.
- Mechanical reports, question quality, keys and curricular handoffs were outside this reader's assignment. No outside factual source was needed. Timing estimates use the brief's allowances and stated classroom assumptions. No classroom trial was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all three pieces, the unit plan, the relevant course and data rows, and the four days. The question review found two FIRM faults. The day 109 partner question repeats a completed calculation, and the day 110 exit asks for less than its key requires. The dot drawings accurately represent the intended collections.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-4.md:97,100,153` | FIRM | key | The teacher identifies six as the face count, gives the 3 cm edge, and calculates the face and total areas as 9 and 54 square centimeters. Partners then answer `s06-P109-12` using that same calculation. Every required answer was supplied in Teach. This breaks lessons.txt rules 4 and 29. | Give Partners a fresh cube with edge 7 cm. Ask which factor counts faces and have students label the edge, face area and total surface area. Key six faces, 7 cm, 49 cm² and 294 cm². Update the day and item together. |
| `u06-4.md:34` | FIRM | key | E110(b) asks students to show the evaluation order. A student can correctly give “power, division, multiplication, addition” without calculating 41. The key requires evaluation, as does `s06.md:207`. This breaks lessons.txt rule 41. | Replace (b) with “Evaluate 5² + 24 ÷ 3 × 2 on one line. Show the order of your steps.” Retain the existing numerical answer. |

Counts: 2 FIRM, 0 SOFT

Data fixes for the lead:

- `items.csv:1169`, `s06-P109-12`. Replace `stem` with “Invented for practice. A cube has an edge of 7 cm. Which factor counts its faces? Label the edge, one face area and the total surface area with units.” Update `answer`, `steps` and the meeting sample to six faces, 7 cm, 49 cm² and 294 cm². Set `compute` to `7*7|6*49` and `value` to `49|294`.
- `items.csv:970`, `s06-X110`. Replace part (b) of `stem` as specified above.

For the layer above: none.

For the layers below: Carry the fresh partner case into `d109.md:59,128` and the revised exit wording into the generated day 110 ticket and home question. Additional day-level findings follow.

Checked / not checked:

- Checked the four exit questions against the unit's required evidence and reserved assessment cases.
- Read both SVG drawings in `dots.md:14,20`. They contain collections of 1, 2 and 4 dots, followed by 8 dots, an empty drawing space and 32 dots. The missing collection is unmarked.
- Checked `contrasts.md` and `opener.md` for premature answers and mathematical accuracy.
- Verified source rows 108A through 111A against [Meaning of Exponents](https://im.kendallhunt.com/MS/teachers/1/6/12/preparation.html), [Expressions with Exponents](https://im.kendallhunt.com/MS/teachers/1/6/13/preparation.html), [Evaluating Expressions with Exponents](https://im.kendallhunt.com/MS/teachers/1/6/14/preparation.html) and [Equivalent Exponential Expressions](https://im.kendallhunt.com/MS/teachers/1/6/15/preparation.html). The numerical practice cases are original calculations. The plan identifies its error predictions as from memory.
- Read the course shape. Mechanical reports, timing and hand-off judgments were assigned to the other readers.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, opener, Dot collections and Worked contrasts against the unit plan, course rules, relevant CSV rows and receiving days. The four exit questions, answers and reserved task descriptions match their item rows exactly. The section needs correction before final read because several planned practice examples disagree with the questions and keys teachers receive.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-4.md:97,99,144,162` | FIRM | content | Four practice assignments disagree with the actual questions. Day 109 plans two order examples giving 18 and 10, and a grouped square giving 64. `items.csv:1161,1164` gives 88 and 18, and 484. Day 111 plans a commutativity example with 2 and a decimal multiplication giving 3.29. `items.csv:1179,1181` uses 13 and gives 4.23 for the multiplication. `wrongs.csv:1186` still describes multiplying the divisor by three although the current multiplier is eleven. These differences change what teachers demonstrate and check. | Synchronize the plan to the existing item rows. At line 97 use `96 ÷ 12 × 11 = 88` and `17 + 13² ÷ 13 − 12 = 18`, showing the intermediate steps. At line 99 use `(2 × 11)² = 22 × 22 = 484`. At line 144 use `13 × 6 × 6 = 6 × 13 × 6`. At line 162 use `2.35 × 1.8 = 4.23`. Correct the wrong-answer note below. |
| `u06-4.md:153` | FIRM | content | The planned day 108 question asks what students copied in the **last** picture. `d108.md:53,116` identifies that picture as 32 dots. The actual partner question, `items.csv:1157`, asks about the **middle** picture and expects two copies of eight. The last picture instead contains two copies of sixteen. | Replace the planned question with the actual partner prompt, “Compare loops and rows in the middle picture. What did you copy?” Keep the existing answer of two eight-dot groups. |
| `u06-4.md:46` | SOFT | handoff | `s06.md:128` and `errors.csv:79` say to include a nonzero base raised to zero from day 109. The section specifies the additional example after day 109. Day 109 does teach and practice the zero exponent, but its M repair at `d109.md:53` does not connect that work to the repair. | Specify that day 109 connects the M correction to `6^0 = 1` after the convention is taught, with `11^0 = 1` used on day 110. |
| `materials.csv:213` | SOFT | other | The Dot collections row instructs the teacher to give only the assigned repair and retry letter. `dots.md:12-24` contains no lettered versions. Day 108 actually uses one displayed master and individual folder-paper copies. | Describe the displayed master and student-made copies in the material note. Remove the unrelated letter-selection instruction. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead:

- `wrongs.csv:1186`, `s06-P109-4`, change `note` to `Multiplies the divisor by eleven first.` Keep the existing shown answer, computation and value.
- `materials.csv:213`, `Dot collections`, change `note` to `Display one master in stages. Each student makes a copy on folder paper. Keep the lower drawing covered until independent work.` Retain `made_day=108`, `used_days=108` and `per=student`.

For the layer above:

- `s06.md:265` specifies 5 + 10 + 20 + 10 + 5 = 50 minutes at home. `DEFAULTS.md:8` and `LESSON-DAY.md:257-260` require 30 to 40 minutes on teaching days. Replace the unit's teaching-day home allocation with the 40-minute version of five opening, ten teaching, five guided, fifteen independent and five exit minutes. Retain the separate assessment and revision provisions. All four home versions already follow the course rule.

For the layers below:

- Restore the promised sentence frames to the student pages.
- Supply the independent repair groups on days 110 and 111 with their assigned paper contrasts.
- Keep the day 110 partner release after the guided check.
- Clarify the day 108 early independent task and the transfer of persistent exit needs into day 117.

Checked / not checked:

- Read the complete section, three pieces, unit plan, relevant frame and scope lines, defaults, engine rules, lesson-day rules and section-plan requirements.
- Traced the four day blocks, all 36 practice rows, four exits, reserved S6 and S9 tasks, materials, credits, ledger entries and error routes.
- Both requested `dayshape.py report` runs returned zero engine faults. The filtered lesson check reported zero failures on all three pieces. The repository-wide command exited 1 outside this section. `frame.py check math-grade-6` returned zero failures.
- Print rendering was disabled to preserve the read-only boundary. No external research was required for this assigned comparison. The error predictions are explicitly identified as memory-derived in the curriculum.
- Independent timing feasibility and blind question solving belong to the other readers.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.4": {"courses/math-grade-6/u06-4/contrasts.md": "79551c5044601a83", "courses/math-grade-6/u06-4/dots.md": "0becd6386a79004a", "courses/math-grade-6/u06-4/opener.md": "a4cff784ae686cad", "docs/courses/math-grade-6/u06-4.md": "5e776fbb151b3a60"}} -->
