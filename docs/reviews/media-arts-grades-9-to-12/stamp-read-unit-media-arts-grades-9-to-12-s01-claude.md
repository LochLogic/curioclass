STATUS: PASS
Line: unit media-arts-grades-9-to-12 01

I read docs/courses/media-arts-grades-9-to-12/s01.md in full, along with its merged view (plan_facts.py). I judged it against the frame (course brief, seams, models carried, Units row 1, safety and recording rules), the scope and sequence (unit 1 and the retrieval table), the days.csv rows for days 1 to 12 and the rows that unit 1's "Comes back" line names (14, 44, 80, 87, 118), UNIT-PLAN.md, the arts APPROACH and STANDARD, and AGENTS.md "Reads and stamps". `unitplan.py check` prints PASS for s01. The plan agrees with the layers above. The header counts (U6, F1, A3, C1, R1) match days.csv, and the day list matches it word for word. The readiness check's four items match the frame (shot names, a three-panel storyboard, the critique steps and two roles), with the picture-only form kept. The unit claims no grade 8 or Level 1 id (12 of 160 days, 7.5 percent). The facts are right: Méliès lived 1861 to 1938, and *A Trip to the Moon* (1902) is public domain in the United States and in France (life plus 70, expired 2009). The Level 1 range line matches the other Level 1 units (Yamamura for Japan, Patel for Canada). The arithmetic holds: the screening is 5 + 6 teams × 4 min (24) + 5 + 5 = 39 of 45, and the respond day is 3 + 27 + 10 + 5 = 45. The recording, consent and 18-and-over rules, the content note on the umbrella violence, and the safety list all follow the frame. Verdict: PASS, with four SOFTs.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:15, 106 | SOFT | source | The public domain line cites the LOC and MoMA home pages, with "exact item URLs browser check". The claim is true, but the holder's item page is not named, and the frame asks for facts confirmed "on the holder's own page". | Replace `https://www.loc.gov/` with the Library of Congress item page for *A Trip to the Moon* once checked in a browser, and drop MoMA unless its item page is named. |
| s01.md:26 | SOFT | handoff | "Unit 4 retrieves `revision-log` and `critique-protocol` (days 80, 87)". Day 87 has no retrieval: its note only says the critique card carries the steps. Day 80's retrieval is on unit 3's aesthetic standards and the revision log. | Change to "Unit 4 retrieves `revision-log` (day 80) and uses `critique-protocol` again on its criteria day (day 87)". |
| s01.md:45 | SOFT | other | The "Retrieval tasks" table has a row for day 11, which is the bridge check, not a retrieval. Unit 1 has no retrieval rows. | Delete the table and its lead-in line, or replace the row with "None: unit 1 holds the readiness check only; day 11's bridge record tells unit 2's day 14 opener which cards to retrieve." |
| s01.md:17 | SOFT | other | "No solo-only presenting (home students show to family)" is unclear. It reads as a ban on a student presenting alone. | Change to "A student working alone at home shows to a family member; in class every team presents together." |

Counts: 0 FIRM, 4 SOFT.
Data fixes for the lead: none
For the layer above: none
Checked / not checked:
- Checked: header counts and the day list against days.csv; readiness items against the frame; screening and respond-day minutes; the model cards carried against the frame's "Models carried"; the Méliès dates and public domain status; the Level 1 range against s03 (Yamamura, Patel); the family note and content note against APPROACH "Content notes"; the consent and 18-and-over wording; safe use against the frame's list; `unitplan.py check` PASS.
- Not checked: the live LOC and MoMA item pages (not opened); whether the umbrella scene is within the excerpt the teacher shows.
The read found 0 FIRM. This is a no-edit final: nothing was changed.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:1": {"docs/courses/media-arts-grades-9-to-12/s01.md": "273859cca133c934"}} -->
