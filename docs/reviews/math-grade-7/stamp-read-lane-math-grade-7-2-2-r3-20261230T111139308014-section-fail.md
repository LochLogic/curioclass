STATUS: FAIL
Line: section math-grade-7 2.2

I read the complete section plan, all four pieces, days 17 through 22, the unit plan, the applicable course rules and the relevant data rows. The mathematical sequence is sound, and the assessment preserves the distinction between complete equation evidence and partial diagnostics. Two FIRM findings remain. The repair routine releases some students to independent work before the required check, and day 18 uses a numerical pair reserved for exit 22. The section needs a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-2.md:100,122-124` | FIRM | engine | ENGINES.md:53 and DEFAULTS.md:6 require the check of every student before release to independent work. On the many-misses path, students with correct slips start independent Extra practice during Teach or at the beginning of Together. The first `Show:` comes afterward. On day 18 this even sends them to reverse a new equation before the reciprocal model. The same ordering appears in days 17 through 20. | During the five-minute repair, have students with correct slips participate in the guided contrast, reconstructing and checking the old relationship with the teacher. Give them a specific second representation to prepare and compare. Start the four Extra practice items only after the day's Together check. Keep the existing five-minute repair and independent retry slots. Make the same change on all four days. |
| `u02-2.md:283,92-96` | FIRM | content | UNIT-PLAN.md:98-106 and LESSON-DAY.md:296-297 reserve the numerical case of a check. Day 18's `s02-P18-1` explicitly teaches `(7,63)`, the quotient `63/7 = 9` and the rule `y = 9x`. Exit 22 uses precisely 63 liters in seven minutes and asks for the corrected rule and unit pair. The pair and the calculation were already assigned. | Preserve the unit's exit 22. Change the second day 18 retrieval pair to `(8,72)`, keeping `(3,27)`, the multiplier 9 and the inverse factor 1/9. Update field 8 and the item row together. |
| `u02-2.md:291` | SOFT | handoff | The 45-minute path defers four kinds of extra work to later openings without identifying an opening, the work it replaces or when the delayed attempts are checked. The same promise recurs on the day pages. | Name a receiving opening for each deferred exercise, with a brief self-check after the required retrieval. Where no later attempt is intended, describe the exercise as optional enrichment omitted on that path. |
| `u02-2.md:5-7` | SOFT | other | The header links the unit but omits the day range, counts by kind and the planning disclaimer specified in UNIT-PLAN.md:238-239. The facts link supplies much of the missing information indirectly. | Add the course, days 17 to 22, three Understanding days, one Application day, one Check day, one Respond day and “A plan, not a lesson.” |
| `u02-2.md:287` | SOFT | other | The reading allowance is expressed as a double-sided page. DEFAULTS.md:7 and LESSON-DAY.md:21 set a cumulative 400-word limit, including separately supplied reading. A page allowance alone does not establish that limit. | State the 400-word cumulative allowance and specify that the two day 22 guided prompts are read aloud. Distinguish the assigned retry from the unassigned alternatives. |

Counts: 2 FIRM, 3 SOFT.

Data fixes for the lead:

- `items.csv:159`, `s02-P18-1`. Change `(7,63)` to `(8,72)` in `stem`, change `63/7` to `72/8` in `answer`, and set `compute` to `27/3|72/8|F(1;9)`. Retain `value` of `9|9|1/9`. Advance the item and corresponding day versions under LESSON-DAY.md:320-321.
- No change to `s02-X22`, the day goals or the standards allocation.

For the layer above:

- `s02.md:50,61` already places the pair `(6,21)` and its quotient `3.5` in day 14 retrieval before M1 uses 21 liters in six minutes. `items.csv:133` confirms that students calculate precisely `21/6`. UNIT-PLAN.md:98-106 reserves assessment numbers. Preserve M1 and change the middle retrieval pair to `(16,56)` in the unit plan, section 2.1 field 8 and `s02-P14-1`. Change its corresponding quotient to `56/16`. The other two pairs and common factor remain unchanged. This originates above the present section and is not counted against it.

For the layers below:

- Apply the section's repair-order correction to `d017.md:42`, `d018.md:42`, `d019.md:42` and `d020.md:42`. Counted once above.
- Carry the corrected retrieval pair through day 18.
- Restore the home retry routes identified in the days report.

Checked / not checked:

- Read `u02-2.md`, `opener.md`, `directions.md`, `components.md` and `rule-retry.md` in full. Checked the seven assessment prompts, nine component marks, retry choices and change record against the unit and data.
- Checked the unit's field 5 assessment, error register, response allocation, model withdrawal, day goals, exit reservations, relevant frame and scope lines, defaults, engine rules and requested planning rules.
- Both verbose day-shape reports returned zero off-engine findings. The structural frame check returned zero failures.
- `lesson.py check` stopped because the sandbox had no usable temporary directory. Direct nonprinting lesson and piece checks returned no failures for this section. Printed page counts and slip fit remain unverified.
- Checked the original open preparation narratives for [Lesson 4, Proportional Relationships and Equations](https://im.kendallhunt.com/MS/teachers/2/2/4/preparation.html), [Lesson 5, Two Equations for Each Relationship](https://im.kendallhunt.com/MS/teachers/2/2/5/preparation.html), [Lesson 6, Using Equations to Solve Problems](https://im.kendallhunt.com/MS/teachers/2/2/6/preparation.html) and [Lesson 7, Comparing Relationships with Tables](https://im.kendallhunt.com/MS/teachers/2/2/7/preparation.html). Their stated goals and CC BY 4.0 notices support the credited adaptations.
- Errors C and H remain explicitly memory-derived hypotheses in the unit's register. No outside claim in this report rests on memory.
- Checked the bag drawing by its SVG geometry. Each of three outlines contains five counters. The assessment and piece use the same drawing. Visual quality was outside this read.
- No classroom trial, independent blind key read or rendered-page inspection was performed. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-7:2.2": {"courses/math-grade-7/u02-2/components.md": "1d3c631f4662eef7", "courses/math-grade-7/u02-2/directions.md": "31f97da7bbaeaa6f", "courses/math-grade-7/u02-2/opener.md": "198d7c05cecf9c7b", "courses/math-grade-7/u02-2/rule-retry.md": "46eeb302e1661f8f", "docs/courses/math-grade-7/u02-2.md": "6e49f7a7b9aedae5"}} -->
