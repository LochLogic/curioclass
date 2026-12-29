STATUS: FAIL
Line: section math-grade-6 6.1

I read the complete section plan, all seven pieces, the unit plan, the applicable course rules and the supporting data. The mathematical sequence is sound, and the four exits preserve the unit's intended evidence. Two FIRM findings remain. The opening retrieval on day 96 cannot accommodate the prescribed checks, and the day 98 input repair supplies one of its own retry answers.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-1.md:63,80,163,165 | FIRM | timing | The plan requires scanning every answer before revealing results, at three seconds per large mark. P96-2 asks for both the share size and bundle count. Checking 30 × 2 × 3 = 180 seconds exceeds its 120 seconds before anyone calculates. Even treating both answers as one written response takes 30 × 5 = 150 seconds. Both paths retain this part. | Have everyone calculate both answers. Give 45 seconds to calculate, 60 seconds to scan each compact two-number response at two seconds per student and 15 seconds to confirm both units. State this exception to the scan rate in field 6 and opener.md:12. Carry the timing into d096.md:40. |
| u06-1.md:44,51; contrasts.md:16 | FIRM | key | Field 4 promises a fresh independent attempt. The C contrast explicitly gives the output 7 for input 1 in 7n. P98-12 immediately asks for that identical input and output among its three trials. One answer is available to copy, contrary to AGENTS.md:110-113 and lessons.txt point 61. | Keep the unit's original contrast. Change the retry to 7n for inputs 3, 9 and 11, with outputs 21, 63 and 77. Update field 4, the item row and d098.md:38 together. |
| u06-1.md:44 | SOFT | other | “More than ten of thirty” expresses the correct threshold for this class size but does not carry over to smaller classes. UNIT-PLAN.md:114 gives the proportional rule. | Write “More than a third of the class means many.” |
| u06-1.md:14 | SOFT | content | “Dividing by zero cannot be reversed” can suggest that division by zero is a permitted operation with an unfortunate consequence. | Write “Division by zero is undefined. Multiplying by zero loses the original input, so division cannot recover it.” |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead: In `items.csv:1130`, retain `s06-P98-12`. Change `stem` to “For n in {3, 9, 11}, label each input with its output for 7n.” Change `answer` to “3 gives 21, 9 gives 63 and 11 gives 77.” Set `compute` to `7*3|7*9|7*11` and `value` to `21|63|77`. Update `steps` and the meeting sample accordingly. Set `version` to 2. The existing wrong sample remains valid. Raise day 98's draft version.

For the layer above: `s06.md:265` allocates 5 + 10 + 20 + 10 + 5 = 50 minutes at home. `DEFAULTS.md:8` and `LESSON-DAY.md:257-260` require 30 to 40 minutes for these teaching days. Replace the ordinary home allocation with a 30-to-40-minute selection of the same tasks, preserving independent exit work. The four current home blocks already meet that course rule.

For the layers below: Day 98's generated repair display exposes later retry answers. The days report gives the separate finding. Carry both section fixes into their named days.

Checked / not checked:

- Read all eleven section fields, the opener, bilingual family note, record, worked contrasts, tape sketches, equation rows and hanger. Checked the drawing contents against the quantities and keys. The hanger has three unit weights beside the unknown and eleven opposite it.
- Checked the applicable `days.csv`, `items.csv`, `wrongs.csv`, `parts.csv`, `materials.csv`, `errors.csv`, `handbacks.csv`, `hard-to-see.csv`, `ledger.csv`, `sources.csv` and `source-map.csv` rows. All four exit stems match the section plan word for word.
- Verified the cited base lessons and their published attribution information against [Tape Diagrams and Equations](https://im.kendallhunt.com/MS/teachers/1/6/1/preparation.html), [Truth and Equations](https://im.kendallhunt.com/MS/teachers/1/6/2/preparation.html), [Staying in Balance](https://im.kendallhunt.com/MS/teachers/1/6/3/preparation.html) and [Practice Solving Equations and Representing Situations with Equations](https://im.kendallhunt.com/MS/teachers/1/6/4/preparation.html).
- The error predictions are explicitly from memory in the unit register. Classroom timings are untested estimates. No outside factual finding rests on memory.
- Both dayshape reports returned zero engine exceptions. The frame check returned zero failures.
- The ordinary lesson check stopped because the sandbox has no writable temporary directory. The read-only rerun with printing disabled returned zero failures for all seven pieces and all four days, with exit 1 elsewhere. Printed pagination and physical slip fit remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.1": {"courses/math-grade-6/u06-1/contrasts.md": "31354e6c917b3bc3", "courses/math-grade-6/u06-1/family.md": "26b1908951227e27", "courses/math-grade-6/u06-1/hanger.md": "4be4531a46321f1f", "courses/math-grade-6/u06-1/opener.md": "20caed109f9e2f18", "courses/math-grade-6/u06-1/record.md": "6675c43dcdf64cbd", "courses/math-grade-6/u06-1/rows.md": "3ca305f079cf6ccf", "courses/math-grade-6/u06-1/tapes.md": "748e86318f96b08d", "docs/courses/math-grade-6/u06-1.md": "6bdd5e5bdbb8709e"}} -->
