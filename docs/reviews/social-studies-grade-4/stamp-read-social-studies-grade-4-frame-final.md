STATUS: PASS
Line: frame social-studies-grade-4 (trusted final read)

Read cold: docs/courses/social-studies-grade-4/frame.md in full, against its frames.csv and course-list.csv rows, all 17 grade 4 rows of data/progressions/social-studies.csv (no grade 4 exclusions in social-studies-excluded.csv), the grade 3 rows it assumes and the grade 5 and 6 rows it hands on to (one hop), the social studies lens, DEFAULTS.md, the AGENTS.md read and rules bullets, and every named Massachusetts and C3 code. The frame agrees with frames.csv (7 units, 160 days, 40 minutes, 5 a week, 32 weeks, year), places every owned row exactly once with every grade 4 Massachusetts standard owned, and its seams, handoffs, models and facts hold. As found, one FIRM: the Seams note said grade 4 "teaches no money ... content", while unit 6's row of the Units table teaches a worker's pay split between needs, wants and saving, so the frame contradicted itself. Fixed in place; the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| frame.md:94 | FIRM | self-contradiction | "teaches no money or slavery-trade content" contradicts unit 6 (line 126), which teaches the worker's pay split between needs, wants and saving | Replace with "teaches no banking content and no slave-trade routes (unit 6's pay split between needs, wants and saving is a light touch, no added day)" (done) |
| frame.md:134 | SOFT | check on a candidate | Check 2 asks a cause and effects "on unit 4's exchange between the hemispheres", which the frame's unit 4 names only as a check-set candidate, not as content taught (the lower layers do keep it, s04 day 68) | Add the exchange to unit 4's "What students learn", or ask the cause and effects on unit 4's voyages and the Native nations they met |
| frame.md:125 | SOFT | precision of fact | "Mexico's former northern boundary over today's seven states, including only part of Colorado" reads as if those seven were the whole extent; the pre-1848 boundary also took in small parts of today's Wyoming, Kansas and Oklahoma | Add "(and small parts of Wyoming, Kansas and Oklahoma)" after "seven states" |
| frame.md:134 | SOFT | label | Check 2 is labeled "mid-year" but falls on days 104 to 106, about week 21 of 32 | Say "after unit 5 (about week 21)" |
| frame.md:59-72 | SOFT | seams | ss3-timeline is an `assumes` of ss4-exploration, ss4-westward-growth and ss4-states-and-statehood, but the seam row names only unit 3 (the models table carries the rest) | Add "unit 4, ss4-exploration; unit 5, ss4-westward-growth; unit 6, ss4-states-and-statehood" to the ss3-timeline seam row |
| frame.md:12 | SOFT | count | "five region sub-topics run through units 6 and 7", but 4.T4d.2 and 4.T4e.2 sit in unit 5 | "run through units 5 to 7" |
| frame.md:106 | SOFT | wording | compass-directions "Introduced or first used: Unit 6 ... used on every map from unit 1" says first used in two places | "Unit 1 (every map); owned in unit 6 (ss4-state-maps)" |
| frame.md:3 | SOFT | US spelling | "catalogue id" | "catalog id" |

Counts: 1 FIRM, 7 SOFT.

For the layer above:
- Optional precision, not a fault: ss4-mexico-lands notes, after "Only part of present-day Colorado lay inside that boundary.", add "Small parts of today's Wyoming, Kansas and Oklahoma did too." The row as written is not false.

For the layers below:
- s04 day 68 keeps the exchange between the hemispheres candidate; the frame's unit 4 content line does not name it (see SOFT on line 134).
- s06 day 125 and scope-and-sequence line 18 carry the personal finance touch; now consistent with frame line 94.

Checked:
- frames.csv: 7 units, 160 days, 40 minutes, 5 a week, 32 weeks, year; 5 x 32 = 160.
- Unit days 16 + 22 + 18 + 20 + 24 + 26 + 24 = 150; checks 2 + 2 + 2 = 6 check days and 1 + 1 + 2 = 4 respond days; 150 + 10 = 160.
- Day ranges: U1 1-16, U2 17-38, check 1 39-41 (week 8 to 9), U3 42-59, U4 60-79, U5 80-103, check 2 104-106, U6 107-132, check 3 133-136 (week 27 to 28), U7 137-160; every cross-subject day range matches.
- Only unit 6 exceeds 25 days and holds the mid-unit assessment.
- All 17 owned rows placed once (2, 2, 2, 2, 3, 4, 2); each unit's owned standards equal its rows' standard fields; all 43 MA.4 codes (T1.1 to T4e.5) owned; every named C3 code exists and fits; no `~` codes.
- No intra-grade `assumes`; every grade 3 `assumes` appears in the seams (ss3-timeline only for unit 3, SOFT); ss4-mexico-lands assumes none, stated.
- Every `hands_on` matches the grade 5 and 6 rows' `assumes` (ss5 colonial-encounters, colonial-regions, revolution-causes, republic-growth, civil-rights-research, new-england-industry, sourcing-corroboration, native-sovereignty-removal, slavery-expansion, slavery-colonies, civil-war, constitution, informed-action; ss6 timeline-deep-time, paleolithic-neolithic); ss3 founding-ideas, levels-of-government, rules-rights, deliberation, sea-trade and money-saving are assumed by grade 5 rows as stated.
- Models table matches the rows' model_in and model_out.
- Facts: about 15,000 years ago; L'Anse aux Meadows; Mexica capital 1521; Coronado 1540 to 1542, Cartier's third voyage 1541 to 1542; growth 1791 to 1898 (MA.4.T4.2); Alaska 1867; Hawaiian overthrow 1893, annexation 1898, petitions; Puerto Rico 1898; Texas 1836, war 1846 to 1848, Gadsden Purchase; Navajo Long Walk 1864; Johnstown Flood 1889; Chinese Exclusion Act 1882; Civil War 1861 to 1865; D.C. has no voting member of Congress.
- Sensitivity controls match the row notes: no role play; Native nations named in the present; sacred knowledge left out; no student recounts a family disaster; action is the students' choice; paper path, no device or account.
- No em dashes; "Curio Class" in full; no product names.
- `frame.py check`: 0 failures for this course.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. frame.md:94 (Seams, after the Handed on table): "teaches no money or slavery-trade content" now reads "teaches no banking content and no slave-trade routes (unit 6's pay split between needs, wants and saving is a light touch, no added day)".

`frame.py check`: 0 failures. Status flipped to PASS.

Final message to the lead: STATUS: PASS. 1 FIRM found, 1 fixed (frame line 94 said grade 4 teaches no money content while unit 6 teaches a pay split between needs, wants and saving); 7 SOFT. For the layer above, one optional precision: ss4-mexico-lands could note that small parts of Wyoming, Kansas and Oklahoma also lay inside Mexico's former boundary. The row is not false.
<!-- read-hashes {"frame:social-studies-grade-4": {"docs/courses/social-studies-grade-4/frame.md": "60128ceaebc698e7"}} -->
