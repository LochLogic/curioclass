STATUS: PASS
Line: unit english-language-arts-grade-7 03 (trusted final read)

Read docs/courses/english-language-arts-grade-7/s03.md in full, cold. I judged it against:
- the frame's unit 3 row, its cross-subject leans and check 2;
- the scope and sequence's unit 3 section, its binding crowded-day budgets and its retrieval table;
- the days.csv rows for days 60 to 86 and 109 to 110;
- the progression rows e7-authors-shape, e7-research-questions, e7-present-salient, e7-word-choice-info, e7-word-strategies and e7-produce-publish.

Sound as found:
- The Day list matches days.csv, and the sections and counts by kind agree.
- Every U6 day row adds to 50 minutes, and days 73, 84 and 86 match their CSV splits.
- The assessment passages and reference cards key correctly: pan in panacea, epi in epidemiological, cautious and reckless as antonyms, "report is to evidence as needle is to tool".
- Facts checked against their sources:
  - CDC History of Smallpox: reviewed October 23, 2024; the Intensified Eradication Program began in 1967; the world was declared free on May 8, 1980.
  - CDC Cholera Causes page: dated May 29, 2025, and both reserved paragraphs exist.
  - Jenner's 1798 dedication on pages iii to iv contains "as local circumstances would admit".
  - The 1790 Thomas Martin edition of Montagu's letters is the Gutenberg text named.

Three faults were FIRM:
1. Day 61's minutes departed from the binding CSV and scope budget.
2. The day 60 retrieval row dropped three of the six grade 6 rows that days.csv and the scope place on day 60.
3. The sensitivity study left out sources the frame names for unit 3.

All three are fixed. Verdict as found: FAIL. After fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:338 | FIRM | contradicts days.csv and scope (binding budget) | Day 61 gave 5 minutes to words and 15 to supported reading. The CSV and scope bind 3 words and 17 supported reading. | Changed to "3 for words ... 17 for supported reading". |
| s03.md:51 | FIRM | contradicts days.csv and scope | The day 60 row quoted only three rows and said e6-technical-words, e6-produce-publish and e6-present-claims "wait". days.csv and the scope's last-use table retrieve all six on day 60. | Quoted the CSV task in full. Added brief prompts for the technical word, the typed revision and the talk order inside the same ten minutes, with days 63, 76 and 82 retrieving them again. |
| s03.md:259 | FIRM | sensitivity control vs frame | The frame names, for unit 3, a national African American history museum's pages, scholarship by Black historians on Onesimus and on slavery in New England, and the style guidance on "enslaved people". The plan's study list named only a Boston museum and the Wampanoag page. | Added the three named source kinds ("source to check"). Tied the Wampanoag page to Native nations' losses "stated as fact and not as a lesson in blame". |
| s03.md:22-29 | SOFT | vocabulary | The weekly lists depart from the scope's weeks 13 to 18. Week 15's list is missing, week 16 has 4 words, week 14 has 12, and there is no week 18 row. | Give eight words per scope week and mark the replacements. |
| s03.md:358 | SOFT | alignment | days.csv day 81 says "prepare a display of salient findings", but the plan starts the display on day 82. | Begin the display plan on day 81 within the 20-minute block. |
| s03.md:242 | SOFT | source | The Mather link is an IIIF annotation endpoint, not a readable page. The Kittredge page 422 locator was not re-verified here. | Link the Wellcome item page and confirm page 422. |
| s03.md:61-69 | SOFT | cold check | The Label Committee is 267 words; days.csv says a 250-word passage. | Trim it to about 250 words, or leave it as within tolerance. |
| s03.md:226 | SOFT | marking load | 600 marking minutes plus 100 minutes of recording review after class is heavy for a teacher with no prep time. | Note a sampling option for the recordings. |

Counts: 3 FIRM, 5 SOFT.

For the layer above: The days.csv day 83 note should say "uses day 83 recordings for other students' formal and informal evidence" in place of "uses the day 82 rehearsal/shared-device records for other students". Day 82 is an Understanding (first-teaching) day, and its rehearsals may not be scored (unit-lens scoring rule). The plan already scores only day 83 performances and recordings.
For the layers below: Section 3.6 should follow the plan's day 83 evidence route and not score day 82 rehearsals. Sections 3.1 and 3.2 should follow the corrected day 60 and day 61 timings.

Checked:
- Day span, sections, kinds, codes, assessed days and the Day list against days.csv
- Scope binding budgets (days 61, 84, 86); the U6 minutes on every day
- Retrieval rows against the scope's last-use table
- Frame sensitivity notes and the study list
- Item keys and minutes on days 73, 83, 84 and 85; the reference kit
- Primary and federal sources: CDC smallpox history, the CDC cholera pages, Jenner 1798, Montagu 1790
- unitplan.py check

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. U6 day 61: words 3 and supported reading 17.
2. Field 4, day 60 row: all six retrievals.
3. Field 10, line 259: the frame's sensitivity sources added.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-7:3": {"docs/courses/english-language-arts-grade-7/s03.md": "2f300a78a383e0b7"}} -->
