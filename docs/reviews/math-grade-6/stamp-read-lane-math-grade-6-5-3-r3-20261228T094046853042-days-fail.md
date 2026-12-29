STATUS: FAIL  
Line: days math-grade-6 88-92

I read all five days in order, including teacher, student and home text, the 47 associated item rows, their wrong-answer records, the supplied pieces and the incoming and outgoing repair instructions. All five days have the intended engine order, visible retrieval, an individual exit and a usable handoff. Day 90 has one FIRM because its Together instructions expressly exclude one of the two requested answers from the teacher's check. I found no exit answer given away, missing exit instruction or incorrect numerical exit key.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d090.md:46-48`, `items.csv:903` | FIRM | engine | `s05-P90-3` requires both the amount left and the next quotient digit. The day tells students to show both, then directs the teacher to “Scan only the digit.” This breaks the Together requirement in `LESSON-DAY.md:180` that every child answer each question and the teacher check before proceeding. A student can show an incorrect remainder alongside a correct zero and pass both scans without the incorrect subtraction being noticed. | Have students hold up one large two-entry record, `amount left / tens digit`. Scan for `1,001 / 0`. Cue a subtraction error by aligning 43,901 and 42,900, or a place error by comparing 1,001 with 1,430. Rescan both entries. Retain 45 + 90 + 30 + 90 + 45 = 300 seconds, with 30 × 3 seconds per scan. Keep the existing item and key. |
| `d089.md:59`, `items.csv:899` | SOFT | other | `s05-P89-6` asks students to restore the final subtraction of a decimal division record. Its part tag is `6.NS.B.3,c`, which `parts.csv:32-33` defines as multiplication. The multiplication is supporting work in the division step. | Change the part to `d`. Keep the prompt, numerical work and key. |
| `d090.md:36`, `items.csv:901` | SOFT | other | `s05-P90-1` asks for the whole when 25% is 43. Its part tag is `6.RP.A.3c,a`, which means finding a percent of a given quantity. `parts.csv:19` assigns recovery of the whole to part `b`. | Change the part to `b`. Keep the question and answer of 172. |
| `d091.md:93`, `items.csv:809` | SOFT | key | The item key says to follow the student's own digits after a calculation slip. Tomorrow describes “has it” as correct division with every place interpreted. The teacher can distinguish computation from interpretation, but the sorting instruction does not explain how to preserve that distinction. | Add “After a calculation slip, credit correct place meanings for the student's own digits and mark the computation for repair.” Keep the requirement for an accurate division to earn the complete result. |
| `d088.md:88`, `d089.md:88`, `d090.md:85`, `d091.md:85`, `d092.md:85` | SOFT | handoff | The five supervised minutes for a missed exit appear under Shorter or longer without identifying when the returning student sits. The regular and short paths already total 50 and 45 minutes. Adding a separate sitting inside either would require 55 or 50 minutes. The opener does require supervision before answers are shared, so a recovery route exists. | Specify a supervised five-minute make-up before the returning student's first exposure to the answer, with the teacher retaining that student's marked slip until the attempt is complete. Name the available school make-up period or concurrent independent-work slot. Exclude those minutes from the ordinary lesson total. |

Counts: 1 FIRM, 4 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 88 | 0 | 1 |
| 89 | 0 | 1 |
| 90 | 1 | 1 |
| 91 | 0 | 1 |
| 92 | 0 | 0 |

The shared make-up finding is counted once on day 88. The two findings originating in the section plan are counted only in the section report.

Data fixes for the lead:

- `items.csv`, `s05-P89-6`, change `part` from `c` to `d`.
- `items.csv`, `s05-P90-1`, change `part` from `a` to `b`.
- No changes to the exit stems, answers, wrong-answer rows or handback minutes.

For the layer above: The home-minute conflict in `s05.md:195` is reported once in the section report. No further changes identified.

Checked / not checked:

- **Day 88.** `d088.md:35-37` retrieves multiplication checking or repairs E87. Lines 41-45 record the unmarked grade 5 attempt and teach the relation between width and removed area. Lines 49-51 check every displayed remainder, with separate responses to widespread and isolated misses. Lines 55-57 provide independent cases and the E87 group. Lines 67 and 96-98 provide E88 and its return.
- **Day 89.** `d089.md:35-37` retrieves ratio scaling or repairs E88. Lines 41-53 teach the bracket, places, placeholder, remainder forms and decimal continuation. Line 53 supplies the two scans and revision. Lines 57-59 and 88 preserve the practice and the comparison on both paths. Lines 67 and 96-98 hand E89 to day 90.
- **Day 90.** `d090.md:34-36` retrieves the whole from a percentage or repairs E89. Lines 40-42 compare loose objects, fractional shares and decimal continuation. Lines 46-48 contain the FIRM above. Lines 52-54 supply varied division records, feedback and a changed retry. Lines 64 and 93-95 identify both E90 needs and their separate repair rounds.
- **Day 91.** `d091.md:34-36` retrieves fractional groups or repairs one widespread E90 error. Lines 40-48 teach and check decimal quotient places. Lines 52-54 provide separate five-minute meetings for E and F, with named work for everyone else. Lines 64 and 93-95 send H to day 92.
- **Day 92.** `d092.md:34-36` retrieves common scaling or repairs H. Lines 40-48 establish equal scaling and check the transformed dividend. Lines 52-54 retain all four practice cases, multiplication checks and the E91 comparison. Lines 64 and 93 hold E92 through both assessments. `d093.md:35` and `d095.md:28-38,52-55` receive that promise.
- **Timing.** Days 88, 90, 91 and 92 total 5 + 10 + 5 + 20 + 5 + 5 = 50 minutes. Day 89 totals 5 + 10 + 8 + 17 + 5 + 5 = 50. Dropping Partners gives 45. Day 89 preserves its comparison within 5 + 3 + 2 + 2 + 5 = 17 independent-block minutes. The ordinary opening uses 60 + 60 + 150 + 30 = 300 seconds. The five-minute Together routine uses 45 + 90 + 30 + 90 + 45 = 300 seconds. Day 89 uses 195 + 60 + 90 + 30 + 90 + 15 = 480 seconds. Partners work concurrently in fifteen pairs for 1 + 2 + 1 + 1 = 5 minutes. Exit scans take 30 × 3 = 90 seconds during student work, leaving the last 30 seconds for collection. Marking takes 30 × 20 seconds = 10 minutes, or 30 × 30 seconds = 15 minutes on day 89.
- **Reading and materials.** Conservative totals using `lesson.words()` for the student page, questions, current and returned slip stems and relevant student pieces were 211, 232, 224, 240 and 177 words respectively, all below 400. Teacher prose and home blocks passed their caps. All five home blocks total 40 minutes. Checked paper quantities, drawing labels, private returns, access supports and fictional contexts. No material-dependent safety or disclosure fault found.

**Exit-by-exit instruction and answer exposure**

| Exit | Where the required work was taught | Where the answer was sought and result |
|---|---|---|
| E88 | `d088.md:41-51,55-57` teaches area removal, matching widths to products and combining cuts. | Checked the model, both supplied rectangles, displayed questions and home work. The independent 936 ÷ 18 partition and total of 52 are reserved. |
| E89 | `d089.md:41-45,53,57-59` teaches the repeated cycle, place labels, empty quotient places and exchanging. Day 88 establishes partial quotients. | Checked the chart, covered record, worked divisions, student definitions and comparison. None gives the requested 7,416 ÷ 24 record or its labeled 309. |
| E90a | `d089.md:41-45` establishes zero placeholders. `d090.md:46-54` applies them to longer dividends and three-digit divisors. | Checked all supplied starts, the covered-record table and practice rows. The 28,014 ÷ 138 computation yielding 203 is new. |
| E90b | `d089.md:47,51` and `d090.md:40-42,60` teach sharing a remainder exactly and distinguishing it from loose objects. | Checked the counters, clay, continued decimal, practice records and home prompts. None gives the ribbon share of 219 5/18 centimeters. |
| E91 | `d089.md:51-53` and `d091.md:40-48,54` teach decimal sharing, exchanges and the significance of quotient places. | Checked earlier and current worked divisions, proposed quotients, blank records, partner prompts and home work. The 58.32-meter case and its 2.43-meter result are reserved. |
| E92a | `d092.md:40-48` explains the unchanged factor and matching scale. Lines 52-54 exercise several supplied divisor changes. | Checked the chart, equations, four supplied rewrites and partner comparison. Students must select and justify their own scale for 5.796 ÷ 0.28. |
| E92b | `d089.md:51-53`, `d091.md:40-54` and `d092.md:48-54` teach division after rewriting and the placement of the quotient point. | Checked all displayed and retained practice cases. None supplies the requested quotient of 20.7. |

- **Mechanical checks.** Both `dayshape.py report` commands returned zero departures. `frame.py check math-grade-6` returned zero failures. The filtered `lesson.py check` output reported zero failures on all five days. Its two NOTES about 21 on days 88 and 90 refer to the kit number. Direct checks of all five days and three pieces also returned zero failures. The repository-wide command had not finished at report time, and rendered print fit was not checked.
- No classroom trial, independent blind key read or visual-design review was performed. No findings rely on remembered outside facts. The error predictions in the curriculum are explicitly marked from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:math-grade-6:88": {"courses/math-grade-6/u05-3/d088.md": "6d8cd6ccfa1347a4"}, "day:math-grade-6:89": {"courses/math-grade-6/u05-3/d089.md": "a0a895c34e375245"}, "day:math-grade-6:90": {"courses/math-grade-6/u05-3/d090.md": "2e34c36faaedcd94"}, "day:math-grade-6:91": {"courses/math-grade-6/u05-3/d091.md": "6c415abd4b720358"}, "day:math-grade-6:92": {"courses/math-grade-6/u05-3/d092.md": "2dc279a1b03adc55"}} -->
