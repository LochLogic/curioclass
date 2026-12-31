STATUS: FAIL
Line: section math-grade-6 7.3

I read the complete section plan, all twelve supporting pieces, the unit plan, the relevant course rules and the supporting data. The mathematical sequence is sound, the supplied diagrams represent the intended values, and the assessment covers both directions of strict inequalities. One FIRM stands. The section's marking commitment exceeds the unit plan's explicit allocation by 45 minutes. The discrepancy needs resolution before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-3.md:197-208`, `opener.md:24` | FIRM | timing | Unit plan `s07.md:182` allows two minutes per day 130 paper and two 30-minute batches, totaling 60 minutes for thirty students. The section requires 135 + 40 + 20 + 15 = 210 seconds per paper, or 105 minutes. Its judgment step alone takes 30 × 135 ÷ 60 = 67.5 minutes. The section also requires two cues where the unit budgets one. Neither period length changes this conflict. | Resolve the unit allocation through the lead as specified below. Preserve all 37 judgments and both response cues. If the 60-minute allocation must stand, redesign and substantiate the marking procedure within 120 seconds per paper before changing the section, opener and day together. |
| `u07-3.md:40` | SOFT | key | The E128 answer omits the three explicit substitution statements that open `items.csv:1328`. The decisions and mathematical explanation agree, but this copy is incomplete. | Begin the answer with “-2 > -1.5 and -1.5 > -1.5 are false. -1.25 > -1.5 is true.” Retain the explanation that follows. |
| `u07-3.md:138` | SOFT | content | The student goal says a list cannot include every solution. The argument establishes that no **finite** list suffices. The plan makes that distinction correctly at line 156. | Write “I can test values and explain why no finite list contains every solution.” Carry the wording into the day 128 student goal. |
| `u07-3.md:170` | SOFT | key | The E129 marking rationale mentions checking a reason. The actual question and `items.csv:1329` require the upper inequality, three decisions and a contextual graph. They do not ask for a separate written reason. | Replace the rationale with “Allow thirty seconds per slip to check the inequality, three decisions, graph and retry cue.” Match the day header. |
| `key-130.md:22` | SOFT | other | The M7 answer changes the opening words of both definitions from `items.csv:1344`. The mathematics agrees, but the short key is not a verbatim copy. | Copy the existing M7 answer cell directly, beginning “Temperature t in °C” and “Elevation h in meters.” |

Counts: 1 FIRM, 4 SOFT.

Data fixes for the lead: none.

For the layer above: `docs/courses/math-grade-6/s07.md:182` needs a decision on the day 130 marking allocation. The current component record requires 6 + 5 + 4 + 3 + 4 + 3 + 12 = 37 judgments. The section's stated procedure requires 105 minutes. If retained, change the day 130 allocation to 210 seconds per paper, three 35-minute batches before day 131 and one cue on each response side. Leave day 140 at its existing allocation unless independently reviewed. Change the combined initial reading total from 180 to 225 minutes if the other two allocations remain unchanged. The section should not silently override the unit budget.

For the layers below: Day 128's home lesson loses the inequality during its solution-set explanation. Day 129's home lesson loses the introduction of inclusive notation. See the days report. The day 130 marking conflict is counted above only.

Checked / not checked:

- Read `lessons.txt` first, then the full section plan, opener, three practice masters, three retry masters, two exit inserts, two feedback masters and the short assessment key.
- Read the complete unit plan, course defaults, relevant frame and scope lines, engine and lesson rules, section-plan requirements, and the specified AGENTS.md rules. Checked the relevant day, item, wrong-answer, error, materials, hand-back, standards-part, ledger and source rows.
- Both verbose `dayshape.py` reports returned zero off-engine findings. The shape command confirms a 13-minute independent-work floor.
- `lesson.py check` stopped because no writable temporary directory exists in the sandbox. `frame.py check math-grade-6` returned zero failures. Direct nonprinting lesson checks returned zero failures for all twelve pieces and four days. Printed pagination and physical answer space remain unverified.
- Verified the adaptation against [Writing and Graphing Inequalities](https://im.kendallhunt.com/MS/teachers/1/7/8/preparation.html), [Solutions of Inequalities](https://im.kendallhunt.com/MS/teachers/1/7/9/preparation.html) and [Interpreting Inequalities](https://im.kendallhunt.com/MS/teachers/1/7/10/preparation.html). The course deliberately limits the last adaptation to one variable. The source pages identify the CC BY 4.0 license.
- Verified the Celsius freezing reference against [NIST's temperature reference](https://www.nist.gov/pml/owm/si-units-temperature).
- Checked the SVG scales and positions numerically. The open endpoint at 14.5, unfinished endpoint at -8.2, integer-only display and quarter-degree exit scale agree with their prompts.
- Checked incoming repairs against days 125 and 126 and outgoing routes against `handbacks.csv` and the available section 7.4 plan. The receiving day files 131 through 134 do not yet exist. In particular, the receiving writer must reconcile `u07-4.md:62,72` with the new-case assignments and the -38.5 distance retry on Opening 132.
- Error predictions are marked from memory in the supplied register. Classroom pacing remains an untested estimate. No earlier read reports or repository history were consulted.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:7.3": {"courses/math-grade-6/u07-3/feedback-131.md": "27cf4e17811d6ed4", "courses/math-grade-6/u07-3/feedback-132.md": "9bb5df1fe34b929b", "courses/math-grade-6/u07-3/insert-127.md": "c110086c1cbc9e58", "courses/math-grade-6/u07-3/insert-128.md": "eb0710be9a5e0e03", "courses/math-grade-6/u07-3/key-130.md": "8f3bee3c7d47874d", "courses/math-grade-6/u07-3/opener.md": "f1ea5ad9cf964907", "courses/math-grade-6/u07-3/practice-127.md": "e3928fcfbd9a781f", "courses/math-grade-6/u07-3/practice-128.md": "b35a0b37749dcd0a", "courses/math-grade-6/u07-3/practice-129.md": "0ab29d17220fa290", "courses/math-grade-6/u07-3/route-127.md": "6cac112f4c3bd87d", "courses/math-grade-6/u07-3/route-128.md": "e4509aa5f200ee7f", "courses/math-grade-6/u07-3/route-129.md": "17158e6274a5cbfa", "docs/courses/math-grade-6/u07-3.md": "9c2f2f157908d24c"}} -->
