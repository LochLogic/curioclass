STATUS: FAIL  
Line: section math-grade-6 6.1

I read the section plan in full, all seven supporting pieces, the unit plan, the relevant course rules and data rows, and days 96 through 99. The sequence from tape diagrams to substitution, balanced hangers and independent equation solving is coherent. The assessment examples remain distinct from practice. One timing conflict needs correction before the section is ready for Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-1.md:79 | FIRM | timing | The five-minute opening assigns five minutes to the tape diagram. `handbacks.csv:108` separately reserves one minute for returning the day 95 papers and flagging a step. The opener at `opener.md:10` puts that return before the sketches. The required sequence takes 1 + 5 = 6 minutes on both paths. | Give the return and flagging minute 1. Give minutes 2 through 5 to reading, partitioning, bracketing and comparing the ribbons. Count the fifth tape minute during the existing ribbon modeling in Together. Preserve the mixed practice and exit. |
| u06-1.md:44 | SOFT | handoff | “More than ten of thirty” works for the stated class size but loses the proportional threshold in `UNIT-PLAN.md:114`. The opener and days already use the proportional wording. | Replace it with “More than a third of the class means many.” |
| u06-1.md:81 | SOFT | content | The notation `6 x y = 30` uses the same printed character for multiplication and the variable just defined in `x + 6 = 30`. The subsequent explanation resolves the intended meaning. | Print `6 × y = 30`, followed by `6y = 30`. Make the same typographic change in `d096.md:46`. |
| u06-1.md:125 | SOFT | timing | The widespread repair begins with the rectangle substitution, but the day allocates 2 + 2 + 1 = 5 minutes to correction, retry and feedback. The plan calls the rectangle the first substitution within the repair. The receiving page could make that overlap explicit. | Specify that the opening two minutes include the rectangle substitution and correction of the marked row, followed by two minutes of independent retry and one minute of correction. |

Counts: 1 FIRM, 3 SOFT.

Data fixes for the lead: none. The existing one-minute return row is correct.

For the layer above: `s06.md:265` prescribes a home lesson of 5 + 10 + 20 + 10 + 5 = 50 minutes. Replace that allocation with the 30-to-40-minute teaching-day range in `DEFAULTS.md:8` and `LESSON-DAY.md:257–260`. Retain the same goal, selected practice and independent exit. All four current home pages follow the course range.

For the layers below: Day 97 has an unnecessarily restrictive benchmark key. Day 98 leaves some unlettered day 97 misses without a repair slot. The days report gives the evidence and fixes.

Checked / not checked:

- Checked all eleven section fields, the four day blocks, standards ownership, assessment reservations, error register, model withdrawal, supplies, family note, component record and handbacks.
- Checked `contrasts.md`, `family.md`, `hanger.md`, `opener.md`, `record.md`, `rows.md` and `tapes.md`. The hanger has three unit weights with the unknown and eleven opposite. The two tape sheets carry the intended quantities.
- Both verbose day-shape reports found zero exceptions. The fallback frame check found zero failures.
- The ordinary lesson check stopped because the sandbox provided no writable temporary directory. The targeted check with printing disabled returned zero failures across the four days and seven pieces. Printed dimensions and page fit remain unverified.
- Verified the cited preparation pages for [Tape Diagrams and Equations](https://im.kendallhunt.com/MS/teachers/1/6/1/preparation.html), [Truth and Equations](https://im.kendallhunt.com/MS/teachers/1/6/2/preparation.html), [Staying in Balance](https://im.kendallhunt.com/MS/teachers/1/6/3/preparation.html) and [Practice Solving Equations and Representing Situations with Equations](https://im.kendallhunt.com/MS/teachers/1/6/4/preparation.html). Their instructional purposes support the adaptations.
- Error predictions are marked from memory in the plan and register. Classroom timing remains untested. No earlier review reports or git history were consulted.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.1": {"courses/math-grade-6/u06-1/contrasts.md": "31354e6c917b3bc3", "courses/math-grade-6/u06-1/family.md": "26b1908951227e27", "courses/math-grade-6/u06-1/hanger.md": "4be4531a46321f1f", "courses/math-grade-6/u06-1/opener.md": "20caed109f9e2f18", "courses/math-grade-6/u06-1/record.md": "6675c43dcdf64cbd", "courses/math-grade-6/u06-1/rows.md": "3ca305f079cf6ccf", "courses/math-grade-6/u06-1/tapes.md": "748e86318f96b08d", "docs/courses/math-grade-6/u06-1.md": "5360e9115f50ec21"}} -->
