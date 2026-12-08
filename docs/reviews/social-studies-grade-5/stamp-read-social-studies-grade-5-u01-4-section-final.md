STATUS: PASS
Line: section social-studies-grade-5 1.4 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-5/u01-4.md in full and every non-day piece of courses/social-studies-grade-5/u01-4/: assessment.md, assessment-sources.md, claim-components.md, exit-box-10.md, exits.md, key-assessment.md, key-exits.md, key-maps.md, key-readiness-next.md, key-retries.md, map-display.md, opener.md, readiness-next.md, retries.md and sources-10.md to sources-12.md, plus map-assessment.svg and map-exit-12.svg for Q4 and X12. They were judged against s01.md, days.csv days 10 to 14, items.csv, sources.csv rows s01-10 to s01-14, DEFAULTS.md and UNIT-PLAN.md. As found, the facts are sound:
- colony footprints and numbering against both overlays (Massachusetts with Maine as one colony);
- oats, wheat and tobacco as examples;
- northern enslavement shown by the 1774 Cambridge record;
- Providence land-use rights negotiated with Narragansett sachems.

Every day is 40 minutes, and day 13 is 5 + 1 + 34. Three hard faults are fixed:
- s01-X11a printed on the half-slip, against the days.csv note.
- Q4a had one answer line for thirteen separately scored locations.
- The day 14 retry s01-R14i, named in days.csv and keyed in key-retries.md, was missing from the plan and from retries.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-5/u01-4/exits.md:41 | FIRM | contradicts days.csv; same item on two pages | The day 11 half-slip printed s01-X11a. The days.csv day 11 note says X11a is in the student-page Exit box and "the half-slip holds s01-X11b only". d011 prints X11a in the Exit box too. | Removed X11a from the half-slip and replaced it with "The four made-up records and s01-X11a are in the covered student-page Exit box. Keep them visible for this slip." The plan's day 11 exit line and X11a heading now name the Exit box. |
| courses/social-studies-grade-5/u01-4/assessment.md:61 | FIRM | record step with no place to record | Q4a scores 13 locations separately but gave one answer line. The map-assessment.svg footprints are too small to write names in: Rhode Island is about 32 px and Delaware about 30 px wide on a 760 px page. | Added a numbered two-column response table (1 to 13) under Q4a, as exit-box-10.md has. The stem is unchanged. |
| docs/courses/social-studies-grade-5/u01-4.md:63 (field 3); courses/social-studies-grade-5/u01-4/retries.md:78 | FIRM | contradicts days.csv; item with no page | days.csv day 14 shows s01-R14i and key-retries.md keys it; it is the only retry for error A (Q1b, Q5). The plan's retry list and retries.md stopped at R14h. | Added the s01-R14i exit data, word for word from items.csv, to field 3 and an R14i block to retries.md. |
| courses/social-studies-grade-5/u01-4/opener.md:65-97 | SOFT | duplicate | The "Data handoff for the fresh reader" block is printed twice. | Delete the second copy. |
| docs/courses/social-studies-grade-5/u01-4.md:257, 259 | SOFT | stale note | Says "Sources.csv is absent" and that wage examples remain to check. Rows s01-10-* to s01-14-* (including s01-11-wage) are checked. | Next edit: drop both clauses. |
| courses/social-studies-grade-5/u01-4/map-assessment.svg | SOFT | passable by pointing | Q4d asks for a northern enslavement symbol, but card 5 has only one labor symbol, so circling the only mark passes. | Add Middle and Southern labor marks (see For the layer above). |
| courses/social-studies-grade-5/u01-4/assessment-sources.md:48, 19, 15 | SOFT | answer on the card | Card 5's crop line repeats X10b and sources-10 (oats, wheat, tobacco) almost word for word. Cards 3 and 1 print Q2a's and Q1b's keyed contrasts. | See For the layer above. |
| courses/social-studies-grade-5/u01-4/exits.md:27 | SOFT | weak exit | The day 10 "Growing conditions" notes nearly state X10b's three links. | Give conditions without the crop-climate pairing. |
| docs/courses/social-studies-grade-5/u01-4.md:57 (X12) | SOFT | weak exit | The stem names wheat and enslaved labor, so the exit tests only drawing a key. | Next item revision. |

Counts: 3 FIRM, 6 SOFT.

Items whose printed task or key changed: s01-Q4a (response table added; stem and key unchanged), s01-R14i (now printed on retries.md; stem and key unchanged), s01-X11a (no longer on the half-slip; stays in the Exit box). No key changed.
For the layer above:
- s01.md Owner column: set Q4, Q5 and Q6 to section 1.4.
- s01.md card 5 says corn in New England. items.csv s01-Q4b, X10b and the pieces use oats, so align s01.md.
- items.csv s01-Q4b repeats X10b's case (oats, wheat, tobacco) and day 10's teaching (UNIT-PLAN rule 4). Give card 5 a different crop example per region, or a new climate fact, and update the key.
- items.csv s01-Q4d and s01.md card 5: put labor symbols in all three regions, so finding the northern one is a judgment. The key then names Massachusetts (and accepts New York or New Jersey if they are marked as northern).
- Q2a and Q1b keys are printed on cards 3 and 1. Consider asking for the comparison in the child's words from card details.
- days.csv day 14 shows R14a to R14i (practice rows), so plan.py reports "neither an exit". Mark them or drop them from shows.
- s01.md X10 to X12 prose differs from items.csv. Rewrite it from the rows.
For the layers below: d013 should point Q4a answers to the new table. d014 can cut R14i from retries.md instead of hand-copying it. d011 already uses an X11b-only half-slip.

Checked:
- Plan against days.csv days 10 to 14: kinds, codes, opens_min 23, 20 and 15, day 13 minutes 5 + 1 + 34, and day 14 at 5 + 20 + 5 + 10.
- Owned Q4, Q5 and Q6, and every exit and retry, against items and the built keys.
- Both numbered overlays against the SVG footprints. The single labor mark sits in southern Massachusetts.
- Labor meanings: Family=B, wage=D, bound term=A, enslaved=C.
- Sensitivity: no auction, role play, labor simulation or home-money ask, and people are kept apart from goods.
- Unit 2 readiness keys.
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. exits.md: removed the s01-X11a duplicate. u01-4.md day 11 exit line and X11a heading updated.
2. assessment.md: added the Q4a numbered response table.
3. u01-4.md field 3 and retries.md: added s01-R14i.
Checks: unitplan.py PASS (u01-4.md). plan.py shows no line naming u01-4.md; the day 14 R14 lines are the days.csv shows fault, on baseline. printday.py and keypages.py report no FAIL. gate.py reports 0 new failing lines and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-5:1.4": {"courses/social-studies-grade-5/u01-4/assessment-sources.md": "6008d536b6b48a42", "courses/social-studies-grade-5/u01-4/assessment.md": "ffd6954dccab72e3", "courses/social-studies-grade-5/u01-4/claim-components.md": "319c58ec0f3fc144", "courses/social-studies-grade-5/u01-4/exit-box-10.md": "ab5414f3769a8a42", "courses/social-studies-grade-5/u01-4/exits.md": "bbe355fdda8f0e6f", "courses/social-studies-grade-5/u01-4/key-assessment.md": "84ab1b7a6fc0d920", "courses/social-studies-grade-5/u01-4/key-exits.md": "4e226f55a9e16ed2", "courses/social-studies-grade-5/u01-4/key-maps.md": "8c7f0dfeba5745e6", "courses/social-studies-grade-5/u01-4/key-readiness-next.md": "c3018255d1a38a61", "courses/social-studies-grade-5/u01-4/key-retries.md": "6a1f5a8eab85e041", "courses/social-studies-grade-5/u01-4/map-display.md": "c1b826481cc66ee4", "courses/social-studies-grade-5/u01-4/opener.md": "b948a277d1accd2c", "courses/social-studies-grade-5/u01-4/readiness-next.md": "0d75d40d048c782c", "courses/social-studies-grade-5/u01-4/retries.md": "bf53098b6644fa96", "courses/social-studies-grade-5/u01-4/sources-10.md": "c637d83c81fc6b86", "courses/social-studies-grade-5/u01-4/sources-11.md": "7b3c410af7fe7b5d", "courses/social-studies-grade-5/u01-4/sources-12.md": "88d01b49b7e82df8", "docs/courses/social-studies-grade-5/u01-4.md": "3202485f92508e12"}} -->
