STATUS: PASS
Line: delta unit:health-grades-3-to-5:2
RIPPLE: none

Day 5's outcome code changed from HBO6 to HBO5 beside HBO1, in the field 2 table and the copied day list. The HECAT 2021 personal health and wellness module, page 1, was opened. HBO 1 is hygiene habits, HBO 5 is preventing infectious diseases and HBO 6 is preventing chronic diseases. Day 5 is about washing hands before lunch, so HBO1 and HBO5 are right and HBO6 was wrong. The unit's words "hygiene and prevention" now fit the codes. The day list row matches days.csv day 5, and the frame's unit 2 row lists HBO1, HBO5 and HBO6. HBO6 stays on day 9 only. The file on disk matches the packet.

| Where (file:line) | FIRM or SOFT | Finding | Exact fix |
|---|---|---|---|
| docs/courses/health-grades-3-to-5/s02.md:15 | SOFT | "Hygiene and prevention" does not say prevention of what, which is how the wrong code slipped in. | "Serves hygiene and preventing the spread of illness (HECAT.PHW.HBO1 and HBO5)." |

Counts: FIRM 0, SOFT 1.

For the layer above: data/progressions/health.csv:61 lists HBO1 and HBO6 for g3-phw-influences-on-health. Day 5 still serves HBO1 and day 9 HBO6, so there is no contradiction. The owner may wish to add HBO5.

For the lower layers: u02-1.md:7 names only HBO1 for day 5, and sources.csv row 2B still says the day 5 mapping is referred to the lead. Both SOFT, in the section 2.1 report.

Checked: HECAT PHW page 1 outcome list, and expectations PHW1.5.8 to 1.5.10, which tag germ spread and infectious disease with HBO 5. Unit days: 5+10+7+3+5 = 30 for days 5 to 8, day 9 3+6+15+3+3 = 30.

<!-- read-kind delta -->
<!-- read-hashes {"unit:health-grades-3-to-5:2": {"docs/courses/health-grades-3-to-5/s02.md": "04203a7aa313091e"}} -->
