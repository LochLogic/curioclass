STATUS: FAIL  
Line: section math-grade-6 8.4

I read the complete section plan, all five pieces, the unit plan, the relevant course rules and ledger rows, and the four corresponding days. The progression from median to quartiles to box plots is coherent. The section needs one mathematical correction before final read. The assessment cases are distinct from the teaching cases, and the planned repairs preserve the principal teaching sequence.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/math-grade-6/u08-4/opener.md:10` | FIRM | content | “Removing matched ends preserves rank” is mathematically false. In the ordered list 16, 19, 23, the rank of 19 changes from second to first when the ends are removed. The middle observation is preserved. This contradicts the correct explanation in `d151.md:38` and the distinction between position and distance required by `u08-4.md:9`. | Replace the first sentence with “Removing one observation from each end of an ordered list preserves the middle observation or middle pair because both sides lose equally.” |
| `docs/courses/math-grade-6/u08-4.md:96` | SOFT | other | The opening says everyone raises both results, then specifies one verification mark for the mixture. Day 152 actually has students show a verification mark for the mixture and the numerical quotient for division. The intended routine is recoverable. | Say “Students verify both mixture quantities and raise one check or question mark. Then everyone raises the division result.” |
| `docs/courses/math-grade-6/u08-4.md:99` | SOFT | content | The explanation risks conflating a cluster’s width with the interquartile range. For 3, 19, 20, 21, 22, the next day's quartile convention gives 11 and 21.5. The IQR is 10.5 cm, although the four close observations span just 3 cm. The middle width still responds to this extreme. | Explain that the median stays in the cluster and a middle-half width can be less affected than the full range. Say explicitly that the middle half need not coincide with the cluster. Carry that distinction into `d152.md:56`. |
| `docs/courses/math-grade-6/u08-4.md:171` | SOFT | other | The still-to-make list omits Moving ends and Half brackets, although both are required practice pieces. It also calls the existing Band folder page a replacement page without identifying its earlier location. | List Number panels, Moving ends, Half brackets, Box outlines, copies of the day 143 Band folder page when needed, and the four slips. |

**Counts: 1 FIRM, 3 SOFT**

**Data fixes for the lead:** none.

**For the layer above:** none. The merged day 154 budget can accommodate the planned sequence. The unit's requirement to retain synthesis and remove only the second comparison report on the shorter path is feasible.

**For the layers below:** Day 153 has an ambiguous counting question with a defensible answer classified as wrong. Day 154 promises the return of a second marked paper that the receiving day does not name. See the days report.

**Checked / not checked:**

- Read `u08-4.md`, `opener.md`, `numbers.md`, `ends.md`, `halves.md` and `outlines.md` in full. Checked the plotted positions, scales, brackets, zero-length whisker and supplied readings against their intended uses.
- Checked `s08.md` in full, the relevant frame and scope lines, DEFAULTS, ENGINES, LESSON-DAY, UNIT-PLAN, the specified AGENTS rules and the applicable course CSV rows.
- Checked the preparation for F3 and F4 against `s08.md:90–91`. Histogram construction is taught earlier, while days 151–154 supply the remaining median, quartile, box-plot and interpretation work. The paper-strip report receives the required preparation without rehearsing its complete data set.
- Verified the mapped base lessons against [Median](https://im.kendallhunt.com/MS/teachers/1/8/13/preparation.html), [Comparing Mean and Median](https://im.kendallhunt.com/MS/teachers/1/8/14/preparation.html), [Quartiles and Interquartile Range](https://im.kendallhunt.com/MS/teachers/1/8/15/preparation.html), [Box Plots](https://im.kendallhunt.com/MS/teachers/1/8/16/preparation.html) and [Using Box Plots](https://im.kendallhunt.com/MS/teachers/1/8/17/preparation.html). The adaptation uses supplied paper measurements and avoids personal data.
- Both requested day-shape reports found zero engine deviations. The frame check returned zero failures.
- The filtered lesson check stopped because the sandbox had no usable temporary directory. The separate nonprinting `check_piece` and `new_piece_gates` checks returned no findings for all five pieces. Printed pagination was not verified.
- Error predictions are marked from memory in the source plan and register. Classroom timing remains an untested estimate. No finding depends on an unverified outside fact recalled from memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:math-grade-6:8.4": {"courses/math-grade-6/u08-4/ends.md": "0d636651657e8ed7", "courses/math-grade-6/u08-4/halves.md": "56f16ded6e20c516", "courses/math-grade-6/u08-4/numbers.md": "ee4419216755b6ce", "courses/math-grade-6/u08-4/opener.md": "3e53d62c1f2b3394", "courses/math-grade-6/u08-4/outlines.md": "c7efb8466546a87e", "docs/courses/math-grade-6/u08-4.md": "bd03a5c85d39736f"}} -->
