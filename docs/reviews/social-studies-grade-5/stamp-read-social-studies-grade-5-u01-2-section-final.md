STATUS: PASS
Line: section social-studies-grade-5 1.2 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-5/u01-2.md in full and every non-day piece of courses/social-studies-grade-5/u01-2/ (exits.md, key-exits.md, opener.md, sources-4.md, sources-5.md, sources-6.md), judged against s01.md, days.csv days 4 to 6, items.csv, sources.csv rows s01-04 to s01-06, DEFAULTS.md and UNIT-PLAN.md. As found, the facts hold: Pequot War 1636 to 1638, Mystic 1637, English allied with Mohegan and Narragansett, Underhill 1638, Easton 1675, Metacom as the Wampanoag leader the English called King Philip, and survivors displaced or enslaved. Sensitivity controls hold: plain, non-graphic language and no reenactment. Every day is 40 minutes. Two hard faults: the X6 key in the plan did not match its data row, and the day 6 Exit box item s01-X6b, which days.csv names as the evidence for "Mashantucket Pequot" and "other New England nations today", was absent from the plan. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-5/u01-2.md:47 | FIRM | copy of data not word for word | The X6 key ("Both named nations maintain environmental programs now...") differs from the items.csv s01-X6 answer. | Replaced it with the items.csv answer word for word. |
| docs/courses/social-studies-grade-5/u01-2.md:45 (field 3) and :113 | FIRM | contradicts days.csv | days.csv day 6 shows "Mashantucket Pequot = s01-X6b; other New England nations today = s01-X6b" (items.csv practice row, Exit box). The plan never gives X6b, so those goal parts have no evidence. | Added s01-X6b to Exact exit data, word for word from items.csv, with its key. The day 6 exit line now gives X6 on the half-slip and X6b in the covered Exit box. The 1.1 record.md row now records X6b. |
| docs/courses/social-studies-grade-5/u01-2.md:142, 144 | SOFT | stale note | Says sources.csv rows are still to make and Metacom's identification is "source to check". Rows s01-04-* to s01-06-* are checked, and sources-5 prints the checked line. | Next edit: drop both sentences. |
| docs/courses/social-studies-grade-5/u01-2.md:33, 39 (X4, X5) | SOFT | weak exit | The stems state most of the keyed content (burned, massacre, survivors; reclaiming land, slavery). | Next item revision: ask for the explanation without stating it. |
| docs/courses/social-studies-grade-5/u01-2.md:58 | SOFT | order | The day 5 B repair uses a "fresh government label" before day 6 teaches government records. | Use a present-tense homeland line (as R5-2 does). |
| docs/courses/social-studies-grade-5/u01-2.md:28 | SOFT | owner | The section claims Q1, but s01.md's Owner column says 1.1. The fault is above. | See For the layer above. |

Counts: 2 FIRM, 4 SOFT.

Items whose printed task or key changed: none. Only plan copies changed; no piece prints a changed stem or key.
For the layer above:
- s01.md Owner column: set Q1 to section 1.2 (with 1.1 teaching disease and land).
- s01.md X4 to X6 prose does not match items.csv: X6 has no Narragansett-and-Aquinnah management wording, and X6b is missing. Rewrite it from the rows.
- days.csv day 6 shows s01-X6b, a practice row, so plan.py reports "neither an exit". Make the X6b row an exit or name only exits in shows.
For the layers below: d006 already uses X6b in the Exit box; nothing changes there.

Checked:
- Plan against days.csv days 4 to 6 (goals, codes, shows, opens_min 20) and s01.md fields 2, 5, 6 and 10.
- Every exit (X4, X5, X6, X6b) against items, wrongs and the built key.
- War dates, allies, sources and makers against sources.csv.
- Present-tense government records.
- No graphic detail, reenactment or invented Native speaker.
- Minutes per part.
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u01-2.md: the X6 key now matches items.csv.
2. u01-2.md: added the s01-X6b exit data and the day 6 exit line.
Checks: unitplan.py PASS (u01-2.md). plan.py shows no line naming u01-2.md; the day 6 X6b line is the days.csv shows fault, on baseline. printday.py and keypages.py report no FAIL. gate.py reports 0 new failing lines and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:1.2": {"courses/social-studies-grade-5/u01-2/exits.md": "49a789717c6a9d1f", "courses/social-studies-grade-5/u01-2/key-exits.md": "552fe195b7cd56d3", "courses/social-studies-grade-5/u01-2/opener.md": "a101e324509482b3", "courses/social-studies-grade-5/u01-2/sources-4.md": "30c42dbf9278c2d4", "courses/social-studies-grade-5/u01-2/sources-5.md": "0564816fd7b93a2e", "courses/social-studies-grade-5/u01-2/sources-6.md": "6d5d806ef33d886f", "docs/courses/social-studies-grade-5/u01-2.md": "730ef731dc77584f"}} -->
