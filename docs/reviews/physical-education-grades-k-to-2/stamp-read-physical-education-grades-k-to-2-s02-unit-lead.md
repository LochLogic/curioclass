STATUS: PASS
Line: unit physical-education-grades-k-to-2 2

Lead read of s02.md (Still and in place, days 14 to 23) with its rendered facts, against the frame's unit 2 row, Required access and check table, the scope's unit 2 section and assessment pattern, days.csv rows 14 to 23, and the k-balance and k-in-place progression rows with their grade 1 hand-ons. The three contributor reports were read first. Their unit-plan FIRMs (day 21 conduct watch, hard-floor third balance, sight-or-sound space check, day 16 picture game in a room with nothing) are all fixed in the current file. The one FIRM every contributor left standing, the generated gloss on ~SHAPE.S3.2.4 ("begun here; the full expectation is owned and assessed later"), is not text in s02.md: scripts/unit_skeleton.py adds it to any code carrying "~", and days.csv day 19 marks this review use with "~". The authored s02.md line 13 correctly says the full indicator was assessed in unit 1, matching the frame and scope. That fault belongs to the data and tooling above and is listed there; it does not fail the unit plan. Verdict as found: no FIRM in s02.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:7 | SOFT | Cues | Field 2 names the balance cue but never states the in-place cue "stay in your bubble" in words, though the progression row and day 17 goal do. | Add: Say "stay in your bubble" on day 17. |
| s02.md:41 | SOFT | Exit freshness | The knowledge picture shows the same hands-and-feet shape children practiced; it is a new drawing but not a new support pattern. | Optionally draw a knee-and-hand shape so the child must read the picture. |

Counts: 0 FIRM, 2 SOFT.

For the layer above: The rendered field 2 calls ~SHAPE.S3.2.4 "begun here; the full expectation is owned and assessed later", which contradicts the frame (unit 1 owns and assesses S3.2.4; unit 2 reviews it). Either (a) in data/plans/physical-education-grades-k-to-2/days.csv day 19, change codes to "SHAPE.S1.2.5; SHAPE.S1.2.4; SHAPE.S3.2.4" and mark the review in the note, then drop the "~" in s02.md items 4 and the indicator table; or (b) in scripts/unit_skeleton.py near line 1772, when a "~" code's owning unit comes before this unit, render "(review; owned and assessed in unit N)" instead. Also keep "per group" in the generated check-day time line ("three minutes" is per group).
For the layers below: none

Checked:
- Day list matches days.csv word for word (script compare of school day, kind, goal, codes, note); section 2.1 owns days 14 to 23 and all items.
- Day 14 retrieval of k-own-space and k-share-space matches the retrieves column; unscored baseline on day 14; no readiness check (scope: none in course).
- Items: item 1 three balances for three counts (frame, progression); item 2 four in-place moves carried from day 21 closure (scope assessment pattern); item 3 knowledge picture; item 4 conduct S3.2.4 review from day 21 practice. Each has look-fors, meets and needs-practice samples, error letters A to I, day 23 responses.
- Arc: teacher-watched first tries days 14, 15, 17; statue game day 16; beat change day 18; cards withdrawn before day 20; sequence day 20; check day 22.
- Time: day 21 closure 6 x 45 s = 4.5 of 5 min; day 22 focus 6 x 2.5 + 2 = 17; day 22 and 23 phases sum to 30.
- Safety: soft surface rule and hard-floor wall version (frame Required access), wall or chair support, spacing, weather, water and shade, private marks, injury roles, disclosure steps named.
- Comes back: days 43, 44, 84, 91, 94, 136, 137 confirmed in days.csv. Codes match shape-pe-2024.txt. APPROACH unit fields present. No DEFAULTS.md exists. US spelling, no em dashes.
- unitplan.py check: s02.md PASS; no section-file lines for unit 2.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:2": {"docs/courses/physical-education-grades-k-to-2/s02.md": "7f75dcaf29181e49"}} -->
