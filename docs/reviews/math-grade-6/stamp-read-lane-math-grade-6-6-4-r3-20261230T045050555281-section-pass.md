STATUS: PASS
Line: section math-grade-6 6.4

I read the complete section plan and all three pieces, `opener.md`, `dots.md` and `contrasts.md`, against the unit plan, course requirements and relevant data rows. The four days build from repeated factors to evaluating formulas and testing equivalence. The exit questions are taught, independently answerable and correctly keyed. The repair routes and instructional minutes hold at the section level. Two SOFT findings remain. The section is ready for Claude's final read. A separate day 110 implementation fault belongs to the layer below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-6/u06-4/contrasts.md:14` | SOFT | handoff | The M contrast contains the positive power only. The section plan at lines 46 and 101 requires the comparison with `11^0 = 1` after teaching the zero convention. The day instructions supply it separately, so the repair survives, but the master is incomplete for copying. | Add a separately concealable line under M reading “After the zero convention is taught, compare `5^3 = 5 × 5 × 5 = 125` with `11^0 = 1`.” Keep it hidden during day 109's opening. |
| `docs/courses/math-grade-6/u06-4.md:144` | SOFT | content | “Grouping changes how often a factor occurs” is too broad. Line 147 correctly demonstrates that associative regrouping preserves the factors. The distinction is clear in the example but missing from the summary. The wording comes from the data above. | Change the shared wording to “Putting a factor inside a squared base makes that factor repeat.” Retain the associative regrouping example. |

Counts: 0 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `items.csv:1171`, `s06-P110-2`, change `part` from `a` to `b`. This is decimal subtraction, as defined in `parts.csv:31`.
- `items.csv:1179`, `s06-P111-2`, change `part` from `a` to `c`. This is decimal multiplication, as defined in `parts.csv:32`.
- `days.csv:112`, day 111 `holds`, and `hard-to-see.csv:112`, day 111 `note`, use the revised squared-base wording above. Keep the section plan synchronized.

**For the layer above:** The day 111 wording and two practice-row classifications above need correction. The unit plan itself requires no change.

**For the layers below:**

- `courses/math-grade-6/u06-4/d110.md:17–18,28,46` has lost the second-sheet work required by `u06-4.md:124`, `opener.md:12`, `materials.csv:199` and `s06-P110-4(b)`. The teacher currently directs mental checking during the scan. Restore the two prefiled sheets, display both parts together and have every student draw, label, add and explain the six face areas during the scan. The available time is 60 seconds for the response row + 30 × 5 seconds for the scan + 50 seconds for feedback + 30 seconds for rechecking + 10 seconds to switch = 300 seconds. Requiring the drawing during the initial 60 seconds leaves no separate drawing time. This is a day-level FIRM, excluded from the section count under the rule that layers align up.

**Checked / not checked:**

- Both `dayshape.py` reports completed with zero engine deviations. The earlier-unit interleaving notice is report-only.
- `lesson.py check` stopped because the read-only sandbox has no usable temporary directory. `frame.py check math-grade-6` returned zero failures. Direct read-only lesson and piece validations returned no FAILs, only metadata-number notes. Printed fit remains unverified.
- All four plan blocks follow the explicit engine. Each totals 5 + 10 + 5 + 18 + 7 + 5 = 50 minutes. A student receiving five minutes of repair retains 13 independent minutes. Dropping Partners leaves 43 minutes, with two additional independent minutes available on the 45-minute path. The home sequence totals 40 minutes.
- The two ordinary opening tasks take 15 + 10 + 5 + 90 = 120 seconds and 70 + 5 + 90 + 15 = 180 seconds. Each scan allows 30 × 3 seconds. Fifteen simultaneous pairs fit the seven-minute partner allocation. Marking takes 30 × 20 + 12 × 20 = 840 seconds, or 14 minutes.
- The four exit stems, answers and practice descriptions match their CSV entries word for word. I checked the stated examples, student-facing prompts, dot drawings, worked contrasts and earlier unit cases for answers students could copy.
- **E108.** Lines 75–77 teach repeated factors, successive copies and powers beyond cubes. The sevenfold fourth step is reserved. `7^4 = 2401` is correct.
- **E109(a).** Lines 99–101 teach complete bases, outside multipliers and grouped products. The two decimal products are fresh. Their values are 0.12 and 0.36.
- **E109(b).** Lines 99–101 teach zero powers, fractional powers and benchmark comparisons. The three-way ordering is reserved. The correct values are 0.04, 0.25 and 1.
- **E110(a).** Lines 99 and 123–125 teach substitution, separate cube measures, units and estimation. The paired record for the 0.6-centimeter cube is fresh. Both results are correct.
- **E110(b).** Lines 99, 101 and 125 establish precedence and left-to-right ties. The new expression evaluates to 41.
- **E111.** Lines 147–150 teach expansion, testing a claim, valid regrouping and correction through equivalent expressions. The earlier factoring work is in `s06.md:237–239`. The sum comparison is withheld until collection. The two sides evaluate to 50 and 625, and the key accepts other exact corrections.
- **S6 and S9.** Checked the reserved assessment rows against section practice. The fractional cube, separate order calculation, zero power and two product conversions remain available for independent assessment.
- E107 returns on day 108. The M, N and O routes are present, and day 112 receives E111 and error V. The handback rows agree with the five-minute repair allocation.
- The dot diagrams contain 1, 2, 4 and then 8 and 32 dots as specified. The staged display protects the missing picture. No factual picture, safety or personal-disclosure fault found.
- Student reading counts, including the exit and applicable pieces, remain below the 400-word course cap. Classroom timing has been checked arithmetically and has not been tested with students.
- Verified the cited preparation pages and their CC BY 4.0 notices for [lesson 12](https://im.kendallhunt.com/MS/teachers/1/6/12/preparation.html), [lesson 13](https://im.kendallhunt.com/MS/teachers/1/6/13/preparation.html), [lesson 14](https://im.kendallhunt.com/MS/teachers/1/6/14/preparation.html) and [lesson 15](https://im.kendallhunt.com/MS/teachers/1/6/15/preparation.html). The unit plan explicitly omits the exponent-equation extension. Error predictions are identified as from memory in the section and unit records.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:math-grade-6:6.4": {"courses/math-grade-6/u06-4/contrasts.md": "79551c5044601a83", "courses/math-grade-6/u06-4/dots.md": "0becd6386a79004a", "courses/math-grade-6/u06-4/opener.md": "b026d9e179af7627", "docs/courses/math-grade-6/u06-4.md": "e35ed2dfe6187a17"}} -->
