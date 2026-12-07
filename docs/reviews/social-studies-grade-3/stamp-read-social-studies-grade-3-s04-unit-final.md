STATUS: PASS
Line: unit social-studies-grade-3 04 (trusted final read)

Read cold: docs/courses/social-studies-grade-3/s04.md in full, against the frame's unit 4 row (five worked cases, sensitivity controls) and its seams, the scope's unit 4 section, days.csv days 72 to 89, the progression rows ss3-first-nations-region and ss3-primary-secondary, and the named codes. As found, the read was FAIL on two FIRM faults. First, the Day list no longer matched days.csv (day 87). Second, the goal map named the wrong nation for day 78: the Choctaw, who are outside the frame's five worked cases, where the exit is the Cherokee Removal card. Four other goal-map rows also disagreed with their exits. Both faults are fixed in s04.md. Several things agree with the layers above:
- The inquiry arc: the class finds whose land the school is on, and claims may stress knowledge, settlement or governing.
- The five worked cases on days 77 to 81, with the Eastern Band named on day 78.
- The primary and secondary sort, by the source's relation to the question.
- The day 88 coverage of all 9 codes plus D1.1.
- The minutes.
- The Native-content controls: each nation's own pages, no sacred material, no costumes, and no child asked to speak for a nation.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:270 | FIRM | data mismatch | The Day list's day 87 note lacked "compressible (shorter block)" from days.csv | Day list rows rebuilt from days.csv for this unit only (done) |
| s04.md:147 | FIRM | wrong content | The goal map's day 78 exit was "why the Choctaw lands are elsewhere". The day is the Cherokee worked case, E78 is the Cherokee Removal Exit Card, and the Choctaw Nation is not one of the frame's cases or its sensitivity study | Reworded to "Explains from an unused Cherokee card why present lands differ from the homeland and whether everyone left" (done) |
| s04.md:143, 144, 151, 155 | FIRM | self-contradiction | Goal-map exit shapes disagreed with the exits: day 74 (snow records vs E74's garden records), day 75 (a made-up map vs E75's unused regional map), day 82 (two nations vs E82's two invented groups) and day 86 (cards of one town vs E86's nation map and museum account) | The four rows reworded to match E74, E75, E82 and E86 (done) |
| s04.md:20 | SOFT | wording | "The local C3 file has identifiers only" is untrue | Replace with "Part wordings are our own words (data/standards/c3-indicators.txt)." |
| s04.md:80, 86 | SOFT | item shape | Q1 asks two things (a difference and who leads). Q7 asks four (two questions and two classifications) | Split Q1's leadership ask into Q8's evidence, or give it its own minutes |
| s04.md:199 | SOFT | teacher load | Marking after day 88 is set at 180 minutes for 30 children, heavy for a teacher with no prep time | Mark Q2 to Q4 at once in day 88's last five minutes, as unit 3 does |
| s04.md:74 | SOFT | source to check | Packet C names "Hoko and Ozette River" as summer camps. Ozette is usually named as one of the five permanent Makah villages, so check the wording on the Makah History page before printing | Confirm against the page; if it is not there, use "Hoko" alone |
| s04.md:242-246 | SOFT | check set | New York is "Not read directly" and Tennessee has no row, although the frame reads the check set unit by unit | Read both and record what each adds |
| s04.md:22 | SOFT | progression thread | ss3-primary-secondary says students use the four-part label (maker, date, audience, purpose) by the end of grade 3. Unit 4 ties sourcing to maker, date and question only, and does not say which unit adds audience and purpose | Name the unit (5 or 7) that completes the label |

Counts: 2 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: sections 4.1, 4.3 and 4.5 should follow the aligned goal-map rows (Cherokee, not Choctaw, on day 78), and day 87 is now marked compressible.

Checked:
- Header: span, weeks, sections and kind counts (11, 2, 3, 1, 1).
- Day list against days.csv for every field (after the fix).
- No readiness check; the retrieval rows on days 72 and 73 match the days.csv notes.
- The minutes table for days 72 to 86: each row totals 40. Day 87 totals 40; day 88 totals 5 + 30 (18 + 6 + 6) + 5; day 89 totals 40.
- Day 88 covers all 9 listed codes, with D1.1 from the day 87 revision.
- Facts: the Narragansett Indian Tribe (federally recognized in 1983, Chief Sachem and Tribal Council, Charlestown, Rhode Island); the Aquinnah tribe on southwestern Noepe; the Navajo Nation in Arizona, New Mexico and Utah; the 1854 Menominee treaty at the Falls of Wolf River.
- Scope order: 72, 73 to 74, 75 to 76, 77 to 81, 82, 83 with the biography, 84 with the candidate kept, 85, 86.
- The ELA RI.3.7 bridge on day 73.
- The frame's sensitivity lines.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s04.md Day list: day 87 rebuilt from days.csv.
2. s04.md goal map: the day 78 row is now the Cherokee case, not the Choctaw; rows 74, 75, 82 and 86 are aligned with their exits.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-3:4": {"docs/courses/social-studies-grade-3/s04.md": "a362288c268205aa"}} -->
