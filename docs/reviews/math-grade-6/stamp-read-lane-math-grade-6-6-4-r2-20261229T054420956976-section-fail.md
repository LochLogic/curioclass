STATUS: FAIL  
Line: section math-grade-6 6.4

I read `u06-4.md` in full, all three pieces (`opener.md`, `dots.md`, `contrasts.md`), the unit plan, the relevant course rules and ledger rows, and all four days. The mathematical sequence, assessment ownership, drawings and exit answers hold. One required discussion disappears on the shorter path. The section needs that correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-4.md:57,135,145-146,153` | FIRM | lost | Unit plan `s06.md:253` specifically requires asking on day 111 why one agreeing value cannot prove equivalence. Section field 7 promises that question and what one failure shows. Its only placement is optional Partners. `d111.md:80` drops all seven minutes, including `s06-P111-7`, on both shorter paths. The remaining explanation concerns preserving factors, a different question. `scope-and-sequence.md:137,143` requires the shorter path to retain the content and synthesis. | Keep Partners as the first cut. Put an individual response to `s06-P111-7` in the final two minutes of On your own when Partners is omitted. On the 43-minute path use three minutes for the first grouping comparison, five for the rewrites, three for their explanation and two for the general claim, following the five-minute repair. On the 45-minute path retain the five-minute comparison. Mirror this in `d111.md:51,80`. |
| `contrasts.md:14` | SOFT | handoff | The M master contains only the positive-power contrast. `u06-4.md:46` and `d110.md:17` require the independent day 110 version to include `11^0 = 1`. The teacher can recover it from `d110.md:27`, so the repair remains runnable. | Add a separate line to the master reading “Day 110 only. A nonzero base raised to zero gives one, so 11^0 = 1.” Keep that line out of the earlier M repair. |
| `u06-4.md:176` | SOFT | other | Field 11 still lists the dot drawings and feedback examples as work to make. Both pieces exist and the four slip rows are present. | Replace that sentence with “The dot drawings and worked contrasts are supplied. Exit slips come from the four exit rows.” Retain the caution about untested timings. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: none for the section-level finding. Keep the existing `s06-P111-7` row and `drop_first: Partners`.

For the layer above: `s06.md:265` specifies a 50-minute home path, totaling 5 + 10 + 20 + 10 + 5. `DEFAULTS.md:8` and `LESSON-DAY.md:257-260` require 30 to 40 minutes for these teaching days. Replace that unit-plan sentence with “At home, use five opening minutes, ten for teaching, five together, fifteen for selected independent practice and five for the exit. Fold the explanation to the adult into these parts.” All four existing home paths total 40 minutes. This conflict belongs to the unit plan.

For the layers below: Carry the day 111 shorter-path correction into the day page. Days 108 and 110 also have questions outside the item ledger, detailed in the days report.

Checked / not checked:

- Checked the complete unit plan, specified frame and scope lines, course defaults, engine rules, lesson-day rules, section-plan rules, relevant AGENTS.md rules and the kit's recurring faults.
- Checked the four complete `days.csv` rows, practice and exit rows, wrong answers, standards parts, errors, materials, handbacks, ledger entries, hard-to-see entries and source records.
- The section's four quoted exit stems, answers and practice restrictions match the corresponding `items.csv` cells exactly. S6 and S9 retain their separate assessment cases.
- The dot diagrams contain 1, 2 and 4 dots, then 8 and 32 around the missing stage. The intended missing count is 16. Artwork quality and rendered dimensions were outside this read.
- Verified the credited preparation pages for [Meaning of Exponents](https://im.kendallhunt.com/MS/teachers/1/6/12/preparation.html), [Expressions with Exponents](https://im.kendallhunt.com/MS/teachers/1/6/13/preparation.html), [Evaluating Expressions with Exponents](https://im.kendallhunt.com/MS/teachers/1/6/14/preparation.html) and [Equivalent Exponential Expressions](https://im.kendallhunt.com/MS/teachers/1/6/15/preparation.html). The fourth source includes variable work deliberately omitted under `s06.md:158`. The source map describes the base lessons, while the unit plan governs the adaptations.
- Error predictions are explicitly from memory in the plan and error register. Timing estimates are untested. No outside mathematical claim in this verdict rests solely on memory.
- Both requested day-shape reports returned zero engine mismatches. `frame.py check math-grade-6` returned zero failures. The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. In-memory checks of all three pieces returned no failures.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.4": {"courses/math-grade-6/u06-4/contrasts.md": "79551c5044601a83", "courses/math-grade-6/u06-4/dots.md": "0becd6386a79004a", "courses/math-grade-6/u06-4/opener.md": "39084349d0ff69d5", "docs/courses/math-grade-6/u06-4.md": "7b3e963df4aae2a4"}} -->
