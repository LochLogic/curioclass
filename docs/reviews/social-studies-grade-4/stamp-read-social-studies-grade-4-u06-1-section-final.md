STATUS: PASS
Line: section social-studies-grade-4 6.1 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-4/u06-1.md in full and every piece in courses/social-studies-grade-4/u06-1/ (opener, family, record, source-index, teacher-key, key-teacher, cards-107 to 110, practice-107 to 110, exit-107 to 110 and their stimuli, the five regional atlas strips and island-reference), against s06.md (readiness table, exits E107 to E110, error register, goal map, Day list), DEFAULTS.md, AGENTS.md and the social studies lens. Days, kinds, goals, codes, exits, keys and minutes (40 each day) agree with the unit plan. All 50 state/capital pairs, the five-region grouping and the seven island positions and statuses are right. As found, the plan dropped the day 108 home-region retrieval that s06.md field 4 and days.csv assign to day 108: one FIRM, now fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u06-1.md:89 | FIRM | contradicts layer above (readiness) | s06.md field 4 and the days.csv note for day 108 assign a retrieval on grade 3 ss3-home-region ("Find our state. Name its region and two other states in it.", with a five-minute atlas pairing and a recheck on 113). The plan's day 108 never runs it. | Done: the 9-minute Teaching first block now opens with a 2-minute individual paper retrieval on a blank United States political outline, with a supplied-state fallback, an atlas pairing in the first five Locator work minutes for a miss, and a recheck on 113. |
| docs/courses/social-studies-grade-4/u06-1.md:10 | SOFT | code claim | Names D2.Geo.3.3-5 for day 110, but days.csv lists no such code for any 6.1 day. | Drop the sentence or route the code through days.csv. |
| courses/social-studies-grade-4/u06-1/atlas-northeast.md:16; atlas-southeast.md:26 | SOFT | precision | Boston is given as 42.3 N (actual 42.36, rounds to 42.4). Richmond is given as 37.6 N, 77.5 W (actual 37.54, 77.44). Both are inside the generalized-locator tolerance. | Use 42.4 N, 71.1 W and 37.5 N, 77.4 W next time the strips are edited. |
| courses/social-studies-grade-4/u06-1/practice-109.md:12-22; practice-110.md:12-16 | SOFT | page fit | Two lines for checks of 14 or 15 entries. The atlas pages print every capital, so "missing entry" practice can be copied. The blank strips live only in the day files. | Point the practice sheets to the day's strip table, or print the strips with the capital column blank. |
| courses/social-studies-grade-4/u06-1/exit-108-stimulus.md:10 | SOFT | weaker exit | The coordinate index stays out during E108 (days.csv design), so X108a can be answered by lookup. X108b carries the inference. | None needed; noted. |
| courses/social-studies-grade-4/u06-1/key-teacher.md:75,78 | SOFT | data copy | The built key's shape notes for X109a/X109b say "Recognize". The plan and the s06.md goal map say produce. | Item-row change; see For the layer above. |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: wrongs.csv (or items.csv) shape notes for s06-X109a and s06-X109b: change "Recognize one complete..." and "Recognize the second..." to "Produce one complete..." and "Produce the second...", to match s06.md's goal map (exit kind produce) and the section plan.
For the layers below: d108.md has no home-region retrieval; add it to Teaching first as the plan now says. The gate now prints a NOTE that the plan's day 108 block names 113: that is the intended recheck day, from s06.md field 4.

Checked:
- Plan against s06.md: Day list, exits E107 to E110 word for word, errors X/A/K/L/B/M on their days, readiness rows 107 and 108, family note, tools None.
- Minutes: 107 (5+8+7+12+3+5), 108 (5+9+15+3+6+2), 109 (5+8+18+3+6), 110 (5+8+17+8+2), each 40.
- Pieces: all 50 capitals and their locators; the anchor grouping (9/14/12/4/11); island positions and status labels, with no electorate inferred for Midway or Wake.
- Keys in key-teacher.md against stems; invented people and places marked made up.
- Family note is bilingual and has no disclosure ask. Consent retrieval never claims universal voting.

Not checked: day files (d108 opened only to confirm the finding).

The read found 1 FIRM. Fixed and re-checked:
1. u06-1.md day 108: added the 2-minute home-region retrieval inside the 9-minute Teaching first block. Day total unchanged at 40.

Checks: unitplan.py PASS for u06-1.md; plan.py prints no line naming 6.1 files; printday.py and keypages.py report no FAIL; gate.py: 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:6.1": {"courses/social-studies-grade-4/u06-1/atlas-midwest.md": "8fbf4ee12354e4f1", "courses/social-studies-grade-4/u06-1/atlas-northeast.md": "dafbe2f95980830a", "courses/social-studies-grade-4/u06-1/atlas-southeast.md": "9d2decd67dec27cb", "courses/social-studies-grade-4/u06-1/atlas-southwest.md": "1e472ce95cd94ae2", "courses/social-studies-grade-4/u06-1/atlas-west.md": "7874877ddbe8ace6", "courses/social-studies-grade-4/u06-1/cards-107.md": "2e392c5be7854fd8", "courses/social-studies-grade-4/u06-1/cards-108.md": "4cc11612998e8f81", "courses/social-studies-grade-4/u06-1/cards-109.md": "2eee86e77db6e423", "courses/social-studies-grade-4/u06-1/cards-110.md": "4edf73f033fdb943", "courses/social-studies-grade-4/u06-1/exit-107-stimulus.md": "4ad762dbfd2b6e87", "courses/social-studies-grade-4/u06-1/exit-107.md": "f6a16c5f5ba08c30", "courses/social-studies-grade-4/u06-1/exit-108-stimulus.md": "7b483005fede40f0", "courses/social-studies-grade-4/u06-1/exit-108.md": "5058a8ea377d1c39", "courses/social-studies-grade-4/u06-1/exit-109-stimulus.md": "b83f1eb01f8cabd7", "courses/social-studies-grade-4/u06-1/exit-109.md": "dce207c4ba1247e0", "courses/social-studies-grade-4/u06-1/exit-110-stimulus.md": "a653c10586e73f53", "courses/social-studies-grade-4/u06-1/exit-110.md": "eec693a5153040c4", "courses/social-studies-grade-4/u06-1/family.md": "e831f40265c5c484", "courses/social-studies-grade-4/u06-1/island-reference.md": "54d820f60302ca1d", "courses/social-studies-grade-4/u06-1/key-teacher.md": "df213a5d785b7299", "courses/social-studies-grade-4/u06-1/opener.md": "3bbe2a9e1319deb3", "courses/social-studies-grade-4/u06-1/practice-107.md": "0f6cbe10506650b5", "courses/social-studies-grade-4/u06-1/practice-108.md": "34eef0962a90353b", "courses/social-studies-grade-4/u06-1/practice-109.md": "5a82cdc9b92c75e5", "courses/social-studies-grade-4/u06-1/practice-110.md": "9cb783f3e2c9b704", "courses/social-studies-grade-4/u06-1/record.md": "588782a77ed861e9", "courses/social-studies-grade-4/u06-1/source-index.md": "2256a49f1dc2af49", "courses/social-studies-grade-4/u06-1/teacher-key.md": "30de044a14391fce", "docs/courses/social-studies-grade-4/u06-1.md": "5b47ddf4f06c07e6"}} -->
