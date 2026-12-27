STATUS: FAIL
Line: section science-grade-8 6.1

I read `u06-1.md` in full, all nine non-day pieces, the complete unit plan, the relevant frame, scope and sequence and course records, and the specified lesson rules. The penguin investigation distinguishes actual fossil evidence from invented measurements, and the reproduction assessment preserves its three comparisons. Two FIRM findings remain. The section changes what the printed X135 question explicitly requires and exceeds the unit's marking allocation on day 136.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-1.md:39-40` | FIRM | content | The quoted X135 asks students to compare two traits in a testable question. Its key requires controlling one trait. `items.csv:908` explicitly requires varying one and holding the other fixed, as does `days.csv:136` in its exit description. A question comparing the joint effect of both traits satisfies the section's printed instructions but misses the required control. | Replace the quoted question with the complete stem from `s06-X135`, including “Write one testable question about finding mates that varies one trait and holds the other fixed.” Keep the existing control requirement and both acceptable choices of variable. |
| `u06-1.md:182-183` | FIRM | timing | `s06.md:172` explicitly states that marking stays at 15 minutes daily, including one comment per student after day 136. The section budgets 30 × 40 seconds for comments plus 30 × 10 seconds for tickets, totaling 1,500 seconds or 25 minutes. This exceeds the allocation by ten minutes. `d136.md:70` faithfully repeats the overrun. | Preserve the individual feedback and ticket sort. Establish a workable 15-minute procedure, such as a prepared bank of specific feedback cues with 20 seconds per draft and ten seconds per ticket, and verify that each cue identifies the student's actual missing link. If that cannot support the required feedback, obtain the unit-plan exception described below. Update both marking fields and the day prose together. |
| `u06-1.md:20-34` | SOFT | content | Other quoted prompts also drift from the item records. P3 omits the explicit direction to explain each mechanism with its comparison. R1 omits the two part labels. The surrounding directions recover their intended substance. `UNIT-PLAN.md:249-252` also places the complete unit assessment on the unit plan. | Reference P3 by its ID and four requirements, leaving its complete prompt on the assessment record. Use the exact `items.csv:929` wording for the first recheck, including (a) and (b). |
| `u06-1.md:96,147,221` | SOFT | other | The plan still describes discovery verification as outstanding. `sources.csv:66-67` records completed checks, and `opener.md:12`, `outlines.md:11-16` and `strip.md:21-25` already use the resulting discovery evidence. The distinction between measured evidence and invented practice is sound. | Identify 132A and 132B as the sources for the discovery. State that the invented grid and its 33-million-year model date remain separate even when the discovery sources are available. Remove the obsolete verification instruction for those facts. |
| `u06-1.md:178-195` | SOFT | engine | The explicit day places Partners before On your own. `ENGINES.md:72` permits this swap when the plan explains why. Line 179 explains the engine choice but leaves the reason for the swap implicit. | State that students critique a practice caption together before the protected individual assessment, so no discussion of P3 follows the release of its evidence. |
| `u06-1.md:28-34`, `items.csv:929,931-932` | SOFT | key | Three teacher-judged rechecks have only a successful sample. `LESSON-DAY.md:100-105,428-429` calls for a second sample showing the miss. The existing correct answers are sound. | Add a distinct unsuccessful sample to each affected row, using the examples below. Keep the first recheck's two component marks separate. |
| `u06-1.md:66`, `readiness.md:7-22` | SOFT | one-adult | The follow-up record is a one-student teacher form. The plan requires recording 30 students' separate results during five short windows but never explains how the teacher indexes those individual forms. A consolidated roster would make the simultaneous checks more practical. | Give the teacher a class grid with 30 rows and six result columns, separating order from scale, plus a short next-need column. Keep the existing individual form available for detailed notes. |

Counts: 2 FIRM, 5 SOFT.

**Data fixes for the lead**

- `items.csv`, `s06-P133-1`, append to `samples` the unsuccessful response ` | The ash came first. I marked 69 at 46.`
- `items.csv`, `s06-P133-3`, append to `samples` the unsuccessful response ` | The striped figures escaped more often.`
- `items.csv`, `s06-P133-4`, append to `samples` the unsuccessful response ` | The plant should do well because any crack is deep enough.`
- Preserve the existing item IDs and correct answers. Apply the repository's version rules when changing the rows.

**For the layer above**

- `s06.md:172` needs a lead decision if the current feedback procedure is retained. Replace its blanket 15-minute statement with an explicit day 136 exception of 25 minutes for individual draft feedback and ticket sorting. The evidence is the 1,500-second calculation above. The other four days' scheduled unit 5 marking remains 30 × 30 seconds, or 15 minutes each.
- `s06.md:106` gives a P3 meeting sample that omits how attendance could help young and the actual seed-set comparison. Field 5 at lines 93-95 requires evidence and reasoning, and `items.csv:940` supplies a complete meeting response. Replace the unit sample with that response, retaining all four points. The assessment piece itself has the necessary evidence.

**For the layers below**

- Day 136 promises retrieval of both retained day 124 papers on day 137. The receiving page substitutes a fresh sketch and does not reopen the argument. See the days report.
- The day 136 marking overrun originates in this section plan and is counted here only.
- The student-facing pages use the correct X135 item record. Preserve that wording.

**Checked / not checked**

- Read `lessons.txt` first, then the plan, all nine pieces and the five days in order. Checked the specified higher layers, relevant CSV rows, neighboring hand-offs and engine rules.
- Both verbose `dayshape.py report` commands completed. Their reported faults concern days 99-102, outside this section. No section 6.1 finding.
- The full filtered `lesson.py check` stopped because the read-only sandbox has no usable temporary directory. `frame.py check science-grade-8` returned zero failures. The scoped `lesson_course.py science-grade-8 132 136` check with printing disabled returned zero failures across the five days and nine pieces. Printed pagination and slip fit remain unchecked.
- Verified the Peruvian fossil's approximate age and recovered skull, mandible, scapula and humerus against [Clarke et al., Figure 1 and the discovery account](https://static.squarespace.com/static/5440102fe4b06dfc38466967/t/54594d99e4b07304c9c7b87f/1415138713518/fossil-evidence-for-evolution-of-the-shape-and-color-of-penguin-feathers.pdf). Verified the stiff flipper and packed feather claim against the [University of Texas discovery account](https://www.jsg.utexas.edu/news/?p=153).
- The [base unit landing page](https://openscied.org/instructional-materials/8-6-natural-selection-common-ancestry/) returned a browser challenge. Browser check remains for that page. The accessible [unit materials reference](https://openscied-uploads-production.s3.amazonaws.com/temp-materials-pdf/tref/8.6%20Lesson%201%20Teacher%20Reference%20Unit%20Materials%20Planning.pdf#page=1) corroborates the opening penguin comparisons. I did not independently verify the full base teacher editions.
- Checked the SVG coordinates and data relationships, including 9/18 versus 3/9, the separate 33- and 36-million-year records, and the P3 visitor paths. No factual picture contradiction found. Visual polish was outside this read.
- Classroom pacing, marking speed and predicted misconceptions remain estimates. The error forecasts labeled “from memory” were not treated as observed frequencies. General pedagogical judgments rest on professional reasoning from the supplied rules and prior knowledge.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-8:6.1": {"courses/science-grade-8/u06-1/calls.md": "71653addda0a67a0", "courses/science-grade-8/u06-1/family.md": "0c4b78fa7d734b28", "courses/science-grade-8/u06-1/nest.md": "a12c1304e3d9ecc3", "courses/science-grade-8/u06-1/opener.md": "0fa87fb1b899d200", "courses/science-grade-8/u06-1/outlines.md": "2301973342fa5328", "courses/science-grade-8/u06-1/readiness.md": "22163cdc1557568d", "courses/science-grade-8/u06-1/recheck.md": "dff65b07c9a11a5e", "courses/science-grade-8/u06-1/record.md": "e05aec0bd908e6fd", "courses/science-grade-8/u06-1/strip.md": "314bb9132fd271df", "docs/courses/science-grade-8/u06-1.md": "d8975b97492fc291"}} -->
