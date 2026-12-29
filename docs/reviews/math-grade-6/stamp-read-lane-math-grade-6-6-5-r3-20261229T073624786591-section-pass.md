STATUS: PASS
Line: section math-grade-6 6.5

I read the complete section plan, all seven non-day pieces, the unit plan, applicable course rules and relevant ledger rows. The section covers 6.EE.C.9, preserves the independent assessment, and provides a coherent progression from choosing quantities to comparing relationships. The grids and plotted points agree with their intended mathematics. The section is ready for final read, subject to the separate day finding below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-5.md:91`, `cart.md:16-18` | SOFT | content | The plan says students recover “unprinted coordinates” from the two lower plots. Both correct pairs are among the four printed candidates. Students still have to identify which pairs belong to the marks, so this remains genuine matching work. | Change “recover the unprinted coordinates” to “read the marked coordinates from the scales and identify their matching rows.” |
| `u06-5.md:142` | SOFT | other | The claim that earlier grade 6 sections are planned only is stale. Days 27, 31, 33 and 55 already have written lessons in this checkout. | Replace the sentence with “Reconstruct the pairs locally even if earlier sections have not been taught.” |
| `rate.md:12-23` | SOFT | content | The table asks students to infer the rule and extrapolate beyond the displayed observations. “Use the same task” leaves the constant hourly rate implicit. | Change line 12 to “Invented for practice. The task pays the same amount for each hour, starting at zero dollars.” Keep the rate itself for students to determine. |

Counts: 0 FIRM, 3 SOFT.

Data fixes for the lead: none for the section plan or pieces. Day-level item tagging corrections are listed below.

For the layer above: `s06.md:265` prescribes 5 + 10 + 20 + 10 + 5 = 50 minutes at home. `DEFAULTS.md:8` and `LESSON-DAY.md:257-260` require 30 to 40 minutes for a teaching day. Replace the unit's home schedule with five opening minutes, ten modeling minutes, five guided minutes, fifteen independent minutes including explanation, and five exit minutes. Retain its separate assessment and response provisions. All three day pages already use this 40-minute allocation.

For the layers below: Day 112 needs to carry the planned science interpretation into the teacher's directions. See the days report.

Checked / not checked:

- Read all eleven section fields, the three day blocks, `opener.md`, `rate.md`, `cart.md`, `contrasts.md`, `records.md`, `grid-113.md` and `grid-114.md`.
- Checked unit ownership, retrieval, withdrawal of supplied models, assessment reservation, error letters V/P/Q/R, and the handbacks through day 117.
- Verified all three exit stems and answers against `items.csv` word for word. Checked the marked coordinates in the SVG source. Grid 113 has 32 vertical intervals and Grid 114 has 20, sufficient for the keyed constructions.
- Verified the cited base lessons against [Lesson 16](https://im.kendallhunt.com/MS/teachers/1/6/16/preparation.html), [Lesson 17](https://im.kendallhunt.com/MS/teachers/1/6/17/preparation.html) and [Lesson 18](https://im.kendallhunt.com/MS/teachers/1/6/18/preparation.html). The replacement of lesson 18's inverse and nonlinear work with linear comparisons follows `source-map.csv:104` and `frame.md:213`.
- Checked the science connection against `science-grade-6/s02.md:49,122,214`. No actual classroom observation record was available or assumed.
- Both requested `dayshape.py report` commands returned zero engine faults. The frame check returned zero failures. The filtered lesson checker reported zero failures on all seven pieces. Browser-based print checks were disabled because their implementation writes files.
- Error predictions are explicitly marked from memory in the source material. The timing estimates are untested. No independent factual conclusion here rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:6.5": {"courses/math-grade-6/u06-5/cart.md": "f3eba24529adf728", "courses/math-grade-6/u06-5/contrasts.md": "61323c6b68406501", "courses/math-grade-6/u06-5/grid-113.md": "1c31b7404c4d3836", "courses/math-grade-6/u06-5/grid-114.md": "8d6d96c10112242e", "courses/math-grade-6/u06-5/opener.md": "28f39e928179c41c", "courses/math-grade-6/u06-5/rate.md": "da690169f7774bce", "courses/math-grade-6/u06-5/records.md": "c8fd8e2f169cd1c7", "docs/courses/math-grade-6/u06-5.md": "978ba020a3fcb4fa"}} -->
