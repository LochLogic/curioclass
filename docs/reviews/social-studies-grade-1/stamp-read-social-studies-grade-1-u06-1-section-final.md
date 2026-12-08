STATUS: PASS
Line: section social-studies-grade-1 6.1 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-1/u06-1.md and its twelve pieces in courses/social-studies-grade-1/u06-1/ (opener, pictures-street-views-and-cards, cards-exits-56-58, cards-repairs-section-6-1, chart-three-places and its key, chart-two-places and its key, map-three-cities and its key, family, record). I judged them against s06.md, days.csv days 56 to 58, items.csv s06-X56 to s06-X58 and s06-E1 to s06-E5, sources.csv 56A to 58B and 67A, handbacks.csv, DEFAULTS.md and UNIT-PLAN.md. As found, the read was FAIL on eight FIRMs. The plan stated two facts that the checked sources do not support. One exit stem did not match its item row. The plan's day 58 model taught the held-out Source B answer. The plan disagreed with its pieces and with sources.csv on photographs and on who made the day 56 source. The map key had a direction fault. The unit record sheet had only four rotating sixes, so six of thirty children were never heard. All eight are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-1.md:14 | FIRM | claim not supported | Said "the city's own school-meal account says children eat prepared meals together" and "Nairobi: cool highland weather". The checked rows say the opposite: 67A says the page does not say how children eat, and 56E says the phrase "cool highland" was not found. | Rewritten. Sapporo has snowy winters (56A). City schools serve a school lunch, and the page does not say how children eat it (67A, held for day 67). Nairobi: long and short rains and two official languages, with no "cool". Done. |
| u06-1.md:30 | FIRM | copy of data | E57 mark read "Circle the one that is a greeting". items.csv s06-X57 and the card both say "circle the one that people made or learned". | Changed the plan to the item's words. Done. |
| u06-1.md:39, :88 | FIRM | gives an answer away; plan and piece disagree | Error B's right example and the day 58 model taught "Rain is why the walkway has a roof". That is the held-out Source B detail that s06-E4 and s06-E5 key, so the end items would reuse a worked example. The piece models light clothes instead. | Changed both lines to "Warm days are why people wear light clothes (a choice). Weather does not teach a word." Done. |
| u06-1.md:58, :123 | FIRM | plan and pieces disagree | The plan said "The photographs are ours to select" and listed licensed photographs as still to make. The pieces, and sources.csv 67D, use original drawings of real streets ("Photographs are not used"). | Changed both lines to drawings made from the checked sources, with no open photograph license verified. Done. |
| u06-1.md:65 | FIRM | plan, piece and source disagree | The source routine ran on "the Sapporo winter guide: who made it (the city)". The piece and sources.csv 56A use the encyclopedia page made by its editors. | Changed to "the Sapporo encyclopedia page (56A): who made it (encyclopedia editors) ... that Sapporo has snowy winters". Done. |
| map-three-cities.md:5 | FIRM | wrong fact in a key | The answer read "south for both, Nairobi also west", which implies Singapore is not west of Sapporo. Singapore is at about 104 E and Sapporo at about 141 E, so a child who says "southwest" for Singapore would be marked down. | Changed to "south for both; both are also west, Nairobi much farther west". Done. |
| record.md:13 | FIRM | cannot run as planned | The rotation named four sixes (24 children) across days 56 to 68. About six of thirty children were never heard. This contradicts "each child heard about once every five course days" in both the plan and s06.md. | Now five sixes: first 56, 61, 66; second 57, 62, 68; third 58, 63; fourth 59, 64; fifth 60, 65. Done. |
| record.md:17 | FIRM | contradicts the layer above | Said "Items 3, 4 and 6 are heard ... about two minutes a group". s06.md field 5 has items 3 and 6 heard, three minutes a group. | Changed to "Items 3 and 6 ... about three minutes a group", the same as the section 6.4 fix. Done. |
| u06-1.md:31 | SOFT | layer-above mismatch | E58 uses Sapporo and Nairobi, which follows items.csv s06-X58. s06.md's exit row names Sapporo and Singapore. | Listed for the layer above. |
| u06-1.md:58 | SOFT | wording | "Four sets of views" lists only three. | Change to "Three sets". |
| u06-1.md:66 | SOFT | supplies | Nine cards per table, but five children place two each (ten placements). | Say "a card or two", as d056 already does. |
| u06-1.md:77, :88 | SOFT | plan and piece drift | The plan's six sort cards are "from the three places", but the piece's are invented or unplaced (snow pile, river, beach). The model row names Singapore and Nairobi, but the piece models Singapore only. | Align the wording to the piece. |
| u06-1.md:124 | SOFT | stale | Says "this course has no sources.csv yet". Rows 56A to 56E and 67A are checked. | Point the "from memory" line at those rows. |
| family.md:14 | SOFT | wording | "Please do not share family beliefs" reads as an instruction to the family, and it leaves out background, which the unit note includes. | Use "No one has to share family beliefs or background." |

Counts: 8 FIRM, 6 SOFT.

Items whose printed task or key changed: none. The plan's copy of s06-X57 now matches the item, and no item row or card changed.

For the layer above:
- days.csv day 56 goal and s06.md (hook, field 5) say "present-day photographs". The pieces and sources.csv 67D use original drawings of real places, because no open license is verified. Owner call: change the goal to "present-day pictures drawn from checked sources", or fund licensed photographs.
- s06.md field 5 E58 row: change "Sapporo and Singapore" and "a covered rainy walkway" to Sapporo and Nairobi (raincoats and umbrellas), matching s06-X58. Singapore is kept for item 2.
- s06.md field 5 Source A caption and field 10: "schools serve prepared meals that children eat together" is not supported by 67A. Change it to "serve a school lunch". Drop "cool highland weather" for Nairobi, which 56E does not support.
- s06.md field 5 E57 row (circle "a custom or the weather"; the spoken ask needs an environmental feature) differs from s06-X57. Align one to the other.
- handbacks.csv rows 166 and 167 route one repair (A) twice, once for each item row. plan.py reads this as 8 minutes in a 5-minute part. Count it once.

For the layers below:
- d056 to d068 name the rotating six under the old four-group rotation. Use the new record order: 56 first, 57 second, 58 third, 59 fourth, 60 fifth, 61 first, 62 second, 63 third, 64 fourth, 65 fifth, 66 first, 68 second.

Checked:
- Plan fields 1 to 11 against s06.md and days.csv (days, kinds, goals, codes, items 1 and 2, retrieval on 56, no readiness check).
- Each exit against items.csv; distractor letters against the register.
- Facts against sources.csv 56A to 56E and 67A, and city latitudes and longitudes.
- Day minutes: 56, 57 and 58 each total 30; turns for 30 children fit.
- Safety and sensitivity: no child disclosure, no "exotic" framing, invented towns labeled.
- Family note in English and Spanish.

Not checked: day files (only grepped to confirm the rotation finding).

The read found 8 FIRM. Fixed and re-checked:
1. u06-1.md:14: unsupported meal and climate claims rewritten from 56A, 67A and 56E.
2. u06-1.md:30: E57 mark now matches s06-X57.
3. u06-1.md:39 and :88: walkway-roof model replaced by light clothes.
4. u06-1.md:58 and :123: photographs changed to drawings.
5. u06-1.md:65: source routine now names 56A and its editors.
6. map-three-cities.md:5: direction answer corrected.
7. record.md:13: five-six rotation.
8. record.md:17: items 3 and 6, three minutes a group.

Checks: unitplan.py PASS for u06-1.md. plan.py shows only notes for days 56 to 58 (goal pieces shown only by end items, and the day 57 double-counted hand-back) plus the course-wide "FAIL shape-note" lines for days 56, 57 and 58, which every section in the course has and which were there before this read. printday.py check: every check item prints on its own day. keypages.py check: 0 lines. gate.py: 0 failing findings, 0 new orphans, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:6.1": {"courses/social-studies-grade-1/u06-1/cards-exits-56-58.md": "e5d9edb81c5c5307", "courses/social-studies-grade-1/u06-1/cards-repairs-section-6-1.md": "2d088459eabba268", "courses/social-studies-grade-1/u06-1/chart-three-places.md": "760927780d1a8543", "courses/social-studies-grade-1/u06-1/chart-two-places.md": "aa1ebc3c273a5196", "courses/social-studies-grade-1/u06-1/family.md": "59712a96e4e74800", "courses/social-studies-grade-1/u06-1/key-chart-three-places.md": "1f670ac56b363ebc", "courses/social-studies-grade-1/u06-1/key-chart-two-places.md": "abae115f723a7315", "courses/social-studies-grade-1/u06-1/key-map-three-cities.md": "a9031ae86c6fc2cc", "courses/social-studies-grade-1/u06-1/map-three-cities.md": "96c686a6e22ca603", "courses/social-studies-grade-1/u06-1/opener.md": "12f9c6677a1802ca", "courses/social-studies-grade-1/u06-1/pictures-street-views-and-cards.md": "d5a936e8906f26cf", "courses/social-studies-grade-1/u06-1/record.md": "4683e47d65ff2c85", "docs/courses/social-studies-grade-1/u06-1.md": "769d9d46d4a7a9c4"}} -->
