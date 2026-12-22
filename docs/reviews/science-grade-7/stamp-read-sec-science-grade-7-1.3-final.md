STATUS: PASS
Line: section science-grade-7 1.3

Read in full: docs/courses/science-grade-7/u01-3.md, DEFAULTS.md and s01.md; all of courses/science-grade-7/u01-3 (d013 to d017, opener, checkpoint, pieces, mat, water, sort, treatments, claim); the section's rows in days, items, wrongs, handbacks, materials and sources. Read around it: days 10, 11, 12 and the opening of 18, and gas-grid.md.

Checked: part minutes sum to 50 on all five days and match the plan; the day 13 stem, answer and table match between the unit plan, section plan, items.csv and checkpoint.md after the 2026-12-21 change; exits 14 to 17 agree in plan, items and days, and are not answered earlier; density arithmetic on day 16 (1.0 and 1.0, 1.2 and 1.5, 0.90 and 0.94); six pieces kept in the regrouping model; every hand-back lands in its named part with its minutes; marking times. The OpenSciEd 7.1 Teacher Edition was opened: page 297 backs drops at room temperature and 1.0 g/mL; page 309 backs two gases that stay gases at room temperature. The flame results on Water comparison are labeled invented, as required. The checker gave 0 failures for all 13 files.

Verdict: the plan, pieces and days are correct and teachable. One FIRM remains, in data/plans, which a reader may not edit: a source row describes the day 17 claim sheet as the day 12 sheet.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| data/plans/science-grade-7/sources.csv:28 | FIRM | N20 points to u01-3/claim.md, whose title is "Claim and evidence for day 17", but is titled for day 12 and lists day 12. N19 already holds the real day 12 sheet. Contradicts the piece, d017 and materials.csv. | none, for the lead |
| docs/courses/science-grade-7/u01-3.md, days 14 and 17 | SOFT | The hand-back lines omit the written claims s01-P12-1 (in, day 14) and s01-P17-1 (out, day 17). Both are in handbacks.csv and the day files. | none |
| courses/science-grade-7/u01-3/water.md:10 | SOFT | Day 15 calls the water observations invented; day 17 presents the same pattern as reported. Allowed by the plan (only days 16 and 17 have a source row), but a student may ask. | none |
| docs/courses/science-grade-7/s01.md, section list | SOFT | Section 1.3 has a different title question from the section plan. | none |

RIPPLE: none (the N20 correction changes no student or teacher text)

## For the lower layers

Nothing further. Day 14 has its own report.

## Fixed and re-checked

No files edited.

## For the lead

File data/plans/science-grade-7/sources.csv, row N20. Two cells change:
- title: old `Claim and evidence for day 12`, new `Claim and evidence for day 17`
- days: old `12`, new `17`

Leave N19 (u01-2/claim.md, day 12) as it is. With this applied, no FIRM remains in the section.

## Lead note, 2026-12-22

The one FIRM was the data row above (sources.csv N20). The lead applied the exact fix given, day 12 to day 17 in the title and days, and the reader stated that no FIRM remains with it applied.

<!-- read-hashes {"section:science-grade-7:1.3": {"courses/science-grade-7/u01-3/checkpoint.md": "d8a05262e2d67592", "courses/science-grade-7/u01-3/claim.md": "b94e69e86b61046a", "courses/science-grade-7/u01-3/mat.md": "6456799867a33072", "courses/science-grade-7/u01-3/opener.md": "56d21d6fa82dd5b6", "courses/science-grade-7/u01-3/pieces.md": "bbdab40f75b2bc60", "courses/science-grade-7/u01-3/sort.md": "091b03fd33a1bcf9", "courses/science-grade-7/u01-3/treatments.md": "014ec2debba3f8b8", "courses/science-grade-7/u01-3/water.md": "f912c6f085b05f5b", "docs/courses/science-grade-7/u01-3.md": "a492e12f07963687"}} -->
