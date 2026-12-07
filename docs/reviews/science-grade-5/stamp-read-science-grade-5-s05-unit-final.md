STATUS: PASS
Line: unit science-grade-5 05 (trusted final read)

Read docs/courses/science-grade-5/s05.md in full, cold, against the frame's unit 5 row, the frame's seams and cross-subject lines, the scope's unit 5 section, coverage rows and cost row, days.csv days 84 to 99, and progression rows s5-sphere-interactions and s5-water-distribution. The storyline (Cascades rain shadow, then coasts, erosion tray, watershed, then reservoirs with a changed whole and an inset) is coherent. Safety for the day 89 tray matches the frame and days.csv. Minutes total 45 on every day, and points total 24. One FIRM: Q2a's model volumes gave other saline stores as 9.6 mL. The cited USGS (Shiklomanov) table gives about 9.4 (0.93 percent saline groundwater plus 0.006 percent saline lakes), so 9.6 came from subtraction, not the source. The frame and days.csv give the rounded about 965, 10 and 25 mL. This is fixed. Verdict as found: FAIL; after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:65, 69 | FIRM | data value not supported by source | "oceans about 965.4 mL, other saline stores about 9.6 mL, fresh stores about 25 mL" and endpoints "9.6, 25 and 965.4". USGS gives about 9.4 for other saline stores; the 9.6 is a subtraction remainder given false precision. Frame and days.csv day 93 give about 965, 10 and 25 | Use the frame's values: "about 965 mL ... about 10 mL ... about 25 mL", endpoints "10, 25 and 965", and the same in the Meets answer; "all 975 mL" still holds (done) |
| s05.md:65-71 | SOFT | taught before assessed | Q2b and Q2c switch the fresh-water whole to per 1,000 (687, 301, 12; lakes 2.6, rivers 0.06). Days 94 and 95 teach per 100 (69, 30, 1; 0.26, 0.006 on a 0 to 0.30 axis) | Keep per 100 on the test, or rehearse per 1,000 on day 96 |
| s05.md:61 | SOFT | claim | "All 24 points require modeling or ... an Earth-system idea": the endpoint-plotting points are graph mechanics | "Most points"; give the count |
| s05.md:86 | SOFT | exit kind | Day 92 exit "Points to every water reservoir" (recognize) for a grade 5 locate goal | Ask the child to label, and name each as salt or fresh |
| s05.md:97-104 | SOFT | sources | Error register cites "Anticipated from memory" throughout | "source to check" |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: none found beyond the SOFTs (sections should keep the per-100 and per-1,000 wholes explicit if the assessment keeps per 1,000).

Checked:
- Day span, sections, kinds, goals and codes; assessment day 98 and its 15, 25 and 5 minute budget; respond day 99; readiness day 84 with support inside day 86; retrievals on days 85, 89, 92 and 95
- Sensitivity controls (no home-water questions); safety for day 89; the $3 cost against the scope
- Facts: USGS percentages for oceans, ice, groundwater, the surface-and-other remainder, lakes 0.26 and rivers 0.006; 1972 Blue Marble; Cascades west-wet and east-dry; coastal temperature moderation; Seattle's Cedar and Tolt sources
- Exit and assessment items, point totals, minutes
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Field 5, Q2a evidence table, endpoints and Meets answer: model volumes are now about 965, 10 and 25 mL, matching the frame and days.csv.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-5:5": {"docs/courses/science-grade-5/s05.md": "4e5f8ab2f29340ec"}} -->
