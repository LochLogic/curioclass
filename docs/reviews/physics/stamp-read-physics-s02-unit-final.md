STATUS: PASS
Line: unit physics 02 (trusted final read)

I read docs/courses/physics/s02.md in full, cold. I judged it against the frame's unit 2 row (design problem, anchor, safety and sensitivity), the scope's unit 2 section, days.csv days 19 to 30 (with supplies and safety), and progression row phys-collision-safety-design (one hop to chem-energy-device-design and s8-collision-forces). Spans, sections, kinds, codes, retrieval on day 19, the assessment on day 29 (35/10/5 minutes), and the response plus unit 3 readiness on day 30 all match.

I found two FIRM faults. First, the frame's anchor is a crash-test recording paired with a labeled dummy deceleration trace from the same test, with the stopping interval marked. The plan dropped it and opened only on a classroom card demonstration and a death-rate graph, and it gave no source for that recording. Second, the frame and days.csv require an inert test block secured to the cart and the cart directed away from people. These controls were missing from field 8's supplies and set-up.

Everything else holds. The design cycle is complete (criteria, sub-problems, test, evaluate, refine, retest). The item 1 data are self-consistent: average forces of 40 and 12 newtons sit below the supplied peaks, and the travels fit the contact times. Every key, point total (24, 83 percent) and minute budget is right. The road-death rates (5.50, 2.08, 1.11, and 1.10 provisional for 2025) match federal figures. Both FIRMs were fixed in s02.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/physics/s02.md:14 | FIRM | contradicts frame (anchor) | The frame's anchor (a crash-test recording with the restrained dummy, plus a labeled dummy deceleration trace from the same test, stopping interval marked, injury risk named only with a supplied criterion) was replaced by a classroom card demonstration. | Open day 19 on one recorded federal frontal crash test with the paired dummy deceleration trace and the frame's question, then keep the card demonstration. (Done.) |
| docs/courses/physics/s02.md:175 | FIRM | unsourced fact (anchor) | The crash-test recording and trace had no named source. | Name the federal vehicle crash test database (public domain) as "source to check", with test number, channel and interval chosen and verified before use. (Done.) |
| docs/courses/physics/s02.md:161, 163 | FIRM | safety control missing (frame, days.csv) | The supplies and set-up omit the inert test block secured to the cart and the cart directed away from people. | Add "one cart with an inert test block secured to it", "secure the barrier and the test block" and "with the cart aimed away from people". (Done.) |
| docs/courses/physics/s02.md:107, 108, 115 | SOFT | wording | British spellings ("centimetres", "metres"). | Change them to "centimeters" and "meters". |
| docs/courses/physics/s02.md:85 | SOFT | clarity | The item 2 feedback and revision chain (days 24 to 28) is hard for a teacher with no prep time to follow. | Give it as a four-row table: entry, day made, day of feedback, day revised. |
| docs/courses/physics/s02.md:64 | SOFT | assessment | Item 1d's key that D "meets the stated limits" sits exactly at the 25-newton maximum. The key already says there is no margin, but a student who rejects D on margin should not lose the point. | Add "accept rejecting D for zero margin if justified" to the 1d look-fors. |

Counts: 3 FIRM (two linked to the anchor), 3 SOFT.

For the layer above: Progression row phys-collision-safety-design says s8-collision-forces gets a readiness check at first use. The frame (and the plan) treat it as retrieval, because it is checked in unit 1. Suggested change to the row's notes: replace the "Handoff kind ... readiness check ... one-lesson reteach" sentence for s8-collision-forces with "checked earlier this year in Physics unit 1: retrieval".
For the layers below: none (no section plans exist yet)

Checked:
- Spans, sections, kind tally (4/6/1/1), codes, assess slots and the retrieval and readiness notes against days.csv
- Unit 3 readiness items and their 2 + 4 x 2 minutes against the frame seam rows
- Item 1 arithmetic (impulse -1.2; 40 and 12 newtons; pass or fail for A to D), the exits on days 22 and 27, retrieval (F = 35), and points and minutes (20 + 4, 35 + 10 + 5; day 30 is 5 + 15 + 15 + 5 + 10)
- HS-PS2-3 elements, scope candidate days 20, 25 and 28, and the frame's sensitivity rules (no injury narratives, quiet switch)
- Safety and supplies against the frame and days.csv; cost $66 matches the scope
- The federal 2025 fatality-rate estimate (1.10, April 1, 2026) checked on the web

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. s02.md:14: day 19 now opens on a recorded federal frontal crash test with a labeled dummy deceleration trace from the same test. Students mark the stopping interval and read the peak deceleration and stopping time. Injury risk is named only with a supplied criterion. The teacher card demonstration follows.
2. s02.md:175: field 10 now names the federal vehicle crash test database as "source to check" for the recording and dummy channel.
3. s02.md:161 and 163: field 8 now has the inert test block secured to each cart, secured the day before, and the cart aimed away from people.
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physics:2": {"docs/courses/physics/s02.md": "0ec46dde0034bf76"}} -->
