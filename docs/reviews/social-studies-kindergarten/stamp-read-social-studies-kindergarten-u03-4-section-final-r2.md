STATUS: PASS
Line: section social-studies-kindergarten 3.4 (trusted final read)

Read cold in full: the section plan docs/courses/social-studies-kindergarten/u03-4.md and its eleven pieces (opener, address strips and rings, state and street map pairs, exit cards 27/28/30, response rows, School Garden, day 30 table cards, the course check 1 cards for days 31 to 33 and their two keys), against s03, the days.csv rows 27 to 33, parts.csv (MA.K.T2.3 "Name", MA.K.T2.4 "With help, find" quoted correctly), sources.csv 22C, 27A to 27D and 32A, and items.csv rows s03-X27 to s03-X30e, s03-E1 to s03-E7 and sc1-E1 to sc1-X33f. The two real addresses are right (Massachusetts State House, 24 Beacon Street, Boston; Washington State Legislative Building, 416 Sid Snyder Avenue Southwest, Olympia) and sourced. The exits, response rows and keys match the item rows. Day minutes: 27 and 28 are 2+6+10+2, 29 is 2+8+8+10+2 = 30 (days.csv check_min), 30 is 2+8+10. No home address is asked, and every practice place is labeled invented. As found: 1 FIRM, fixed; 5 SOFT.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u03-4.md:23 | FIRM | contradicts itself and s03 | Field 3 says item 7 is heard "at the wonder wall close"; day 29 (lines 81 to 82) and s03 field 5 hear it in the ten-minute closing claim, and the wonder wall close is a separate two minutes. | Fixed: "and item 7 in the closing claim." |
| courses/social-studies-kindergarten/u03-4/opener.md:16 | SOFT | count | "Day 29 has four parts" but lists five. | "five parts". |
| docs/courses/social-studies-kindergarten/u03-4.md:53 | SOFT | clarity | "the parts below add to 20", but day 29 adds to 30 (stated at line 81). | Add "except day 29, which runs 30". |
| docs/courses/social-studies-kindergarten/u03-4.md:70 | SOFT | omission | Day 28's four revision minutes leave out s03's "each child marks a place near school on it and the thing next to it" (item 3's familiar-place part). | Add that clause after "the redrawn map is scored (item 4)". |
| courses/social-studies-kindergarten/u03-4/response-rows.md:20 to 30 | SOFT | timing clarity | Rows 3 and 4 sit among the day 29 rows but are heard in the rotating groups of days 26 to 28 or scored from records; day 29 has no minutes for them. | Add under each: "Heard in the rotating groups of days 26 to 28 (row 4: scored from records); not in day 29's minutes." |
| courses/social-studies-kindergarten/u03-4/cards-exit-27-28-30.md:16; u03-4.md:26 | SOFT | data copy | Mark "circle the street, then the state"; items.csv s03-X27 says "put a token on". The key is unaffected. | Follow the item row once the layer above settles it (s03 also says circle). |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: s03 field 5 item 2's with-help prompt "What does each help us see together?" differs from items.csv s03-E2e "Why does each map have a different middle?" (the response row follows the item row); s03 field 5 E27 "circle" vs s03-X27 "put a token on". Pick one wording for each.
For the layers below: d028 should include the item 3 marking (a place near school and the thing next to it) in the four revision minutes. Not opened.

Checked:
- Plan fields against s03 (fields 2, 5, 6, 7, 10) and days.csv 27 to 30 (kinds, codes, check_min, notes on practice vs scored).
- E27, E28, E30 and the "other parts" against s03 and items.csv; keys credit every right answer.
- Response rows, School Garden and keys against s03-E1 to s03-E7; withheld from teaching (rule 4).
- Address facts against sources.csv 27A/27B; the map source claims against 22C.
- Course check 1 cards and keys against the sc1 rows.
- Safety and sensitivity: no home address, the school as the shared case, outdoor work under supervision, nothing printed with an identifiable child.
- Minutes for 30 children on day 29 (30 x 15 s = 7.5 of 8; 30 x 20 s = 10 of 10) and on day 30.
- unitplan.py, plan.py, gate.py.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. u03-4.md:23, item 7 is now in the closing claim, not the wonder wall close.
Checks: unitplan.py PASS (u03-4.md); plan.py 0 failures; gate.py 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:3.4": {"courses/social-studies-kindergarten/u03-4/cards-address-strips.md": "76b9ecdccc4852ba", "courses/social-studies-kindergarten/u03-4/cards-day30-tables.md": "f9e767414615a627", "courses/social-studies-kindergarten/u03-4/cards-day31-32.md": "26a902c4c00a2a6b", "courses/social-studies-kindergarten/u03-4/cards-day33-fresh-tries.md": "0a8c4b06cc6e71c3", "courses/social-studies-kindergarten/u03-4/cards-exit-27-28-30.md": "db386ebf8c40cb14", "courses/social-studies-kindergarten/u03-4/key-cards-31-32.md": "a8aeefd74a0b6ccd", "courses/social-studies-kindergarten/u03-4/key-cards-33.md": "f22fdf623521de82", "courses/social-studies-kindergarten/u03-4/maps-state-and-street.md": "c094a3c32769439c", "courses/social-studies-kindergarten/u03-4/opener.md": "f44eacfd1b3babde", "courses/social-studies-kindergarten/u03-4/response-rows.md": "5665c71259ced399", "courses/social-studies-kindergarten/u03-4/school-garden.md": "0fba33c04b0c87ee", "docs/courses/social-studies-kindergarten/u03-4.md": "a71de63d95db8ad0"}} -->
