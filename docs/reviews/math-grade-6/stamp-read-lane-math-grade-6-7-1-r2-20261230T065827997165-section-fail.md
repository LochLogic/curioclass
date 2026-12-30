STATUS: FAIL
Line: section math-grade-6 7.1

I read `u07-1.md` in full, all 13 supporting pieces, the complete unit plan, the relevant course rules and CSV records, and the four receiving day pages. The mathematical sequence, exit answers, drawings and assessment reservations are generally sound. One required practice step is missing before E121. The section needs that correction before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-1.md:126-130`, `practice-121.md:16-22` | FIRM | lost | `s07.md:131,290` expressly requires students to partition equal units in both orientations during practice. Students partition the horizontal strip, but the upright strip already has all ten subdivisions. P121-7 asks them to read its dot. The teacher demonstrates vertical subdivision, and the partner task checks a fold. Neither gives students the required upright partitioning practice before E121 asks them to make fractional placements on both lines. | Within the existing ten minutes for the two placements, give five to horizontal fifths and five to vertical tenths. Have students construct an upright unit from 1 to 2 on scrap, divide it into ten equal spaces, transfer the supplied dot, label it and explain their spacing. Retain the printed strip for checking. Update P121-7, both practice copies and the home route. |
| `u07-1.md:102` | SOFT | handoff | The section describes five minutes checking decimal labels but omits the changed missing-addend problem promised by `d119.md:93` and `handbacks.csv:135`. The actual day supplies it, so the handoff survives. | Specify two minutes aligning decimals, two finding the missing addend in 8.67 + ___ = 16.052 and one verifying 7.382 by addition. |
| `opener.md:10-21` | SOFT | other | `LESSON-DAY.md:32-34` calls for an adult explanation of the mathematics and the error register in plain words. The opener explains the routines and follow-up scheduling but leaves most mathematical diagnoses to the plan. | Add a short explanation of chosen zero, equal distances, uniform units and increasing direction. Name A, B, P, L and C beside their corresponding misconception and first corrective move. |
| `u07-1.md:33`, `insert-120.md:14` | SOFT | content | The supplied diagram shortens the unit's prescribed middle label, “bridge deck, zero meters” (`s07.md:232`), to “Bridge deck.” The stem still designates the reference, so the mathematical task remains solvable. | Restore “Bridge deck, zero meters” on the insert and in the section's description of the sketch. Keep the question about whether this reference must be sea level. |

Counts: 1 FIRM, 3 SOFT

**Data fixes for the lead:**

- `items.csv:1397`, `s07-P121-7`. Change the stem to “Draw an upright unit from 1 to 2 on scrap. Divide it into ten equal spaces. Transfer the upright dot, label it as a decimal and explain your spacing.” Require an equally partitioned vertical unit, a mark at 1.9 and the interval explanation in `answer`, `steps` and the meeting sample. Retain 1.09 as the wrong example. Set `version` to `2` and advance the day version.
- `errors.csv:107`, stretch 7, letter L. Its recorded example is on day 132, but `if_many` names only day 122. Preserve both applications by setting `if_many` to “After day 121, use day 122 to repeat one paper unit and mark four of eight spaces. After day 132, use day 133 to repeat a fixed strip and show that four quarter steps reach one.” The second repair is specified in `u07-4.md:79`.
- `materials.csv:241,308`. Include day 124 in `used_days` for Exit slip 122 and Exit ticket 122 insert, with a note that day 124 applies on the combined calendar.

**For the layer above:** none. The required vertical practice fits the existing day 121 budget. The unit plan needs no reduction.

**For the layers below:** Carry the vertical partitioning correction into `d121.md:57,80-83,144-146`. Resolve the receiving-page omissions on days 124 and 125 described in the days report. Preserve the existing day 119 repair and day 136 factor handoff.

**Checked / not checked:**

- Read the kit lessons first, section fields 1 through 11, opener, family note in both languages, component record, three inserts, four practice sheets and three retry sheets.
- Checked the unit's M1 to M3 and F1 to F4 assignments against `items.csv:1338-1340,1345-1348` and the component record. The assigned evidence covers contextual signs, reflection, rational placement and positional comparisons. The plane portion of F3 remains linked to P1.
- Checked all four `days.csv` rows, relevant standards parts, items, wrong answers, errors, handbacks, materials, ledger entries, hard-to-see entries, source map and sources. All four exit stems match their section-plan quotations.
- Verified the cited mathematics sequence and attribution against [Positive and Negative Numbers](https://im.kendallhunt.com/MS/teachers/1/7/1/preparation.html), [Points on the Number Line](https://im.kendallhunt.com/MS/teachers/1/7/2/preparation.html), [Comparing Positive and Negative Numbers](https://im.kendallhunt.com/MS/teachers/1/7/3/preparation.html) and [Ordering Rational Numbers](https://im.kendallhunt.com/MS/teachers/1/7/4/preparation.html). The first-edition pages identify the CC BY 4.0 license.
- Verified the water-freezing reference against [NIST, SI Units: Temperature](https://www.nist.gov/pml/owm/si-units-temperature).
- The error predictions are marked from memory in the plan and ledger. Classroom timings remain untested estimates.
- Both requested `dayshape.py` reports found zero engine failures. `frame.py check math-grade-6` found zero failures.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. Direct read-only calls to its `check_piece` function found zero failures across the 13 pieces.
- Checked SVG coordinates and labels for mathematical accuracy. Printed pagination, physical writing space and rendered appearance were not verified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:7.1": {"courses/math-grade-6/u07-1/family.md": "e5071a85299c73bd", "courses/math-grade-6/u07-1/insert-120.md": "0fafab3b64d5db1f", "courses/math-grade-6/u07-1/insert-121.md": "b81835059ff7f069", "courses/math-grade-6/u07-1/insert-122.md": "4695bf5a0b3b04e9", "courses/math-grade-6/u07-1/opener.md": "c12429ea66d9349d", "courses/math-grade-6/u07-1/practice-120.md": "722e68da62322efa", "courses/math-grade-6/u07-1/practice-121.md": "1320fdfcabd9edbc", "courses/math-grade-6/u07-1/practice-122.md": "54754bc64a1158a3", "courses/math-grade-6/u07-1/practice-123.md": "c506a2a2e7052647", "courses/math-grade-6/u07-1/record.md": "b882337244ccc4f2", "courses/math-grade-6/u07-1/route-121.md": "3d9fe8e83b945125", "courses/math-grade-6/u07-1/route-122.md": "a5b4ec0f08a93b89", "courses/math-grade-6/u07-1/route-123.md": "06a9513554c83160", "docs/courses/math-grade-6/u07-1.md": "f3557e4a4746ae8e"}} -->
