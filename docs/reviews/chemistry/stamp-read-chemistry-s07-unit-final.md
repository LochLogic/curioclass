STATUS: PASS
Line: unit chemistry 07 (trusted final read)

Read cold: docs/courses/chemistry/s07.md in full, judged against the frame (unit 7 row, seams, the cross-subject and writing-load lines, course-level check 2), the scope and sequence (unit 7 section, coverage, checks, materials and costs, shorter path), days.csv days 87 to 102, and the progression rows chem-energy-device-design and s6-insulator-design, plus the HS-PS3-3 and HS-ETS1-2 dimensions. The plan agrees with the layers above on span (days 88 to 99), sections, kinds, codes, the day 87 readiness and day 89 repair, the day 98 end and day 99 respond, the protected build-test-refine days and the safety controls (oven gloves, teacher-only cuts, reflected light, shade breaks, goggles, no flame or glass). The design storyline is sound and every calculation in the exits and items checks out. The read found one FIRM: U6 called day 91 a Fluency day, but days.csv says Understanding. It is fixed. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:184 | FIRM | contradicts days.csv | U6 labels day 91 "Fluency", but days.csv day 91 kind is Understanding (the header count also says understanding 4). | Change "Fluency: I can compare output" to "Understanding: I can compare output" (done). |
| s07.md:20 | SOFT | mechanical table | The three-dimensions "table" is one row with no header row, so it will not render. It lists HS-ETS1-2 only and omits HS-PS3-3 (SEP6, PS3.A, PS3.D, ETS1.A, CCC5, eta), although data/standards/ngss-pe-dimensions.csv has them. | Add a header row and an HS-PS3-3 row from the dimensions file, or regenerate the table. |
| s07.md:58 | SOFT | scoring clarity | Item 2 says "Ten transfer points, one each" but lists seven components. It reaches ten only if each of the four sub-problems earns a point. | Write "four points, one per sub-problem, then one each for:". |
| s07.md:57 | SOFT | owner column | The Item 1 build, retest and refinement components are taught in 7.2, but the owner column says section 7.1. | Owner "sections 7.1 and 7.2". |
| s07.md:108-109 | SOFT | supplies | Day 93 reads a device cup and a control cup, but the per-group kit lists one thermometer. The scope's minimum route names two thermometers per thermal group. | List two thermometers per group, or one moved between cups at matched times. |
| s07.md:203-204 | SOFT | time | Days 93 and 96 give 25 minutes of outdoor exposure but count no minutes for moving to the solar-test site and back. | Name the transit within the five safety minutes, or set the site at the room's door or window. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none
For the layers below: Section plans for 7.2 should carry two thermometers per group (or a timed shared reading) for the matched control, and transit minutes to the outdoor site on days 93 and 96.

Checked:
- Day span, sections, kinds and counts, codes and goals per day against days.csv 88 to 99. The day list matches the data.
- Readiness on day 87 (last ten minutes) with repair in day 89's first ten minutes, as the frame, scope and progression require. Retrieval on day 88 of Biology criteria and unit 5 accounting, with the World History steam-engine recall.
- End day 98 (10 select, 30 transfer, 10 review) and respond day 99. Course-level check 2 on days 100 to 102 does not re-score the portfolio.
- Arithmetic: exits 91 (2006 J and 2675 J), 93 (2090 J and 836 J), 94 (5000 = 2000 + 3000), 96 (0.20 and 0.15). Items: 560/2000 = 0.28 against 0.20, 1440 J, 60 J surplus, two tokens, and 24 points with 20/24 at 83 percent.
- Safety against the frame row and the days.csv safety column. Cost against the scope ($87 and $24.30).
- HS-PS3-3 boundary (output against a given input, provided materials) and the HS-ETS1-2 decomposition.
- Sources: the OpenStax Chemistry 2e license (CC BY-NC-SA 4.0) was confirmed on its page.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s07.md:184 (U6, day 91): "Fluency" changed to "Understanding" to match days.csv.
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:chemistry:7": {"docs/courses/chemistry/s07.md": "9780aca2e963ba7e"}} -->
