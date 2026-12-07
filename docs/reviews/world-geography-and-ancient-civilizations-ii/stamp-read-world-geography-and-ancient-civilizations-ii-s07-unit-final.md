STATUS: PASS
Line: unit world-geography-and-ancient-civilizations-ii 07 (trusted final read)

Read cold: docs/courses/world-geography-and-ancient-civilizations-ii/s07.md in full, judged against the frame (unit 7 row, the seam on map tools and longitude, the map-key and latitude-longitude models, and the math 7 cross-subject line), the scope and sequence (unit 7, with no claim day and the math lean), days.csv days 78 to 86, progression rows ss7-europe-geo and ss7-time-zones (with assumes ss6-mena-maps), the lens, STANDARD.md, DEFAULTS.md and the codes MA.7.T4a.1 to MA.7.T4a.4. Days, sections, kinds, codes and the day list agree with data. The compelling question is answered inside day 85, as the scope sets. There is a fallback for signed arithmetic. A contested choice carries more than one account (Greenwich against Janssen's neutral meridian). Day 85's minutes add to 50 (5 + 7 + 6 + 14 + 12 + 6). All time arithmetic is right: London Sunday 22:00 gives Tokyo Monday 07:00, Cairo Monday 00:00 and Mexico City Sunday 16:00. Noon at 16:00 Greenwich time is 60 degrees west, and at 10:00 is 30 degrees east. Wednesday 04:00 gives Seoul 13:00 Wednesday and New York 23:00 Tuesday. The other facts also check: the 1884 conference, Final Act II and IV, Janssen as French delegate, Harrison's 1759 watch, the date-line direction, and the coordinates of Vienna, Budapest and Lisbon. As found: FAIL, on one FIRM, fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/world-geography-and-ancient-civilizations-ii/s07.md:58 | FIRM | contradicts days.csv sections | The Owner column gives "section 7.1" for MA.7.T4a.4, which is taught on days 82 to 84 (section 7.2). | Fixed: it now says "section 7.2". |
| docs/courses/world-geography-and-ancient-civilizations-ii/s07.md:68 | SOFT | wording | The heading "Daily exit tickets, section 7.1" covers days 78 to 84. | Change it to "Daily exit tickets, days 78 to 84". |
| docs/courses/world-geography-and-ancient-civilizations-ii/s07.md:130 | SOFT | teacher load | It allows 45 teacher minutes to mark 30 students on a 45-minute, many-part assessment with a sourced claim (1.5 minutes each). That is unrealistic. | Allow about 3 to 4 minutes a student, as units 5 and 6 do. |
| docs/courses/world-geography-and-ancient-civilizations-ii/s07.md:58 | SOFT | one ask | Item 4a bundles six demands: zones, the 15-degree model, Greenwich, the date line, longitude history and a calculation. | Split it into 4a (zones and lines) and 4b (longitude by clock), keeping the times as 4c. |
| docs/courses/world-geography-and-ancient-civilizations-ii/s07.md:72 | SOFT | error fit | The day 78 wrong answer "A mountain symbol means a capital" does not match the river-against-mountain task. | Use "The Alps symbol is a river" (A). |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Day span 78 to 86, sections 7.1 and 7.2, kinds (4, 2, 1, 1, 1), and the day list against days.csv (compared by script).
- Frame unit 7 row; the cross-subject math 7 fallback (lines 44 and 84); the frame's science 5-ESS1-2 assumption (day 82 teaches Earth's turning).
- Each exit and assessment item has a new case, is taught first, and has the right verb.
- Time zone, longitude, date line, coordinate and scale (3 x 120 = 360 km) arithmetic.
- Minute arithmetic for day 85.
- unitplan.py check.

Not checked: section plans, days, items. The population-cell counts and the Danube basin total were not re-fetched (no network); each has a named source.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Owner column for the MA.7.T4a.4 row (s07.md:58).
unitplan.py check: 0 failures on s07.md. Result after fixes: PASS.

<!-- read-hashes {"unit:world-geography-and-ancient-civilizations-ii:7": {"docs/courses/world-geography-and-ancient-civilizations-ii/s07.md": "5c994dd2ff7703c5"}} -->
