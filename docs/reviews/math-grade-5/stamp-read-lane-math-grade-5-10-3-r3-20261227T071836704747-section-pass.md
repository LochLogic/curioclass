STATUS: PASS  
Line: section math-grade-5 10.3

I read the complete section plan and all five pieces against the unit plan, course rules, relevant scope and frame lines, and supporting CSV rows. The section develops corresponding terms, changing differences, preserved relationships and ordered pairs in a coherent sequence. The independent triangle assessment preserves the intended classifications and inheritance evidence. The section is ready for Claude's final read. Two minor discrepancies remain.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-5/u10-3.md:85,129` | SOFT | content | Two Hard to see statements paraphrase their data rows. The brief requires copies of data to match word for word. The mathematical meaning survives. | At line 85 use “A step changes both counts while keeping their positions together.” At line 129 use “Two entries in a single row move to different axes.” These are the existing `hard-to-see.csv` entries. |
| `docs/courses/math-grade-5/u10-3.md:95,116-120` | SOFT | handoff | The separate 45-minute schedule explicitly receives day 142's deferred triangle sketch. The combined 45-minute schedule begins with pattern recall and leaves the sketch's disposition unclear. `source-map.csv:126` identifies it as repeated practice. The core triangle teaching and independent assessment remain intact. | State explicitly that the combined schedule replaces the deferred parallel triangle sketch with the supervised E142 comparisons before class. Keep the ten comparison minutes and the independent H1T allocation unchanged. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: none.

For the layer above: none.

For the layers below: Day 143's makeup directions conflict with the order required for late H1Q and put independent pattern work before the guided check on the shorter path. See the days report.

Checked / not checked:

- Read `u10-3.md`, `opener.md`, `rules.md`, `strips.md`, `table.md` and `triangles.md` in full. Read `s10.md` in full, the specified course rules, relevant earlier teaching and the receiving section plan.
- Checked the three exit stems and both triangle prompts against `items.csv`. All five match exactly. Verified the strip directions, fractional labels, twelve grid intervals on each axis, table headings and triangle descriptions from the source files.
- Checked the standard parts, error register, supplies, source mapping, ledger and return schedule. The combined schedules total 60 and 45 minutes respectively. The two hierarchy tasks retain 4 + 12 minutes on both.
- Verified the public preparation pages for [Generate Patterns](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-9/preparation.html), [Interpret Relationships](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-10/preparation.html) and [Patterns and Ordered Pairs](https://im.kendallhunt.com/k5/teachers/grade-5/unit-7/lesson-11/preparation.html). The stated sequence, mathematical purposes and CC BY 4.0 credits agree. The original checks are local. The error predictions are marked from memory in the plan and register.
- `dayshape.py shape` confirmed the explicit engine. Neither verbose shape report named this section or its days. The scoped in-memory piece checks returned no failures.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check math-grade-5` returned zero failures.
- No rendered-page inspection or classroom trial. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-5:10.3": {"courses/math-grade-5/u10-3/opener.md": "ffb4b8f5743e32c7", "courses/math-grade-5/u10-3/rules.md": "34383d8eac9d40a7", "courses/math-grade-5/u10-3/strips.md": "06dcbbc750364442", "courses/math-grade-5/u10-3/table.md": "47eaf6f36dfc0764", "courses/math-grade-5/u10-3/triangles.md": "2fd461b15e248ba7", "docs/courses/math-grade-5/u10-3.md": "cef6d8340758f1ac"}} -->
