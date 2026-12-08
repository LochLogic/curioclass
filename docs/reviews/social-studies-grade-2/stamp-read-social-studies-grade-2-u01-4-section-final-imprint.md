STATUS: PASS
Line: section social-studies-grade-2 1.4 (trusted final read)

I read the section plan docs/courses/social-studies-grade-2/u01-4.md in full, along with its 14 pieces: opener, packet-assessment, key-assessment, blank-response-page, cards-exits-13-14-16, key-exits-13-14-16, cards-fresh-tasks-day-16, cards-nested-outlines, cards-room-photograph, blank-purpose-cards, blank-count-and-graph-sheet, blank-familiar-place-map, blank-feedback-slip and blank-self-check-strip. I judged them against s01.md, the days.csv rows for days 13 to 16, and the items.csv, wrongs.csv and sources.csv rows they claim. The Vermont imprint change is right and consistent everywhere: J. H. Colton & Co., 172 William Street, New York, 1855. The packet transcript, the key note, s01-E15 to s01-E17 and sources.csv 15A all agree, and every printed form a child might copy is credited. Day minutes add up (35, 35, 33 = 3+22+5+3, 30), and day 15's items take 8+6+4+4 = 22 minutes. The safety rules hold: no homes, no child pacing, no children in photographs. As found, the read had two FIRMs. The blank map sheet had a single key line, but days.csv day 14 requires both counted kinds in the key. Field 11 still said the Vermont imprint was "source to check" and that no sources.csv row existed, which contradicts 15A. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-2/u01-4/blank-familiar-place-map.md:20 | FIRM | piece vs layer above | The key had one "______ = ______" line. days.csv day 14 and plan day 14 require both counted kinds in the key, and s01-E14 scores the matching key symbol. | Added two more key lines (fixed). |
| docs/courses/social-studies-grade-2/u01-4.md:123 | FIRM | contradicts data | Said the Vermont imprint was "source to check" and that "none exists yet" for sources.csv rows. 15A now exists and was checked on 2026-12-08. | Replaced with the confirmed imprint and a pointer to 15A (fixed). |
| courses/social-studies-grade-2/u01-4/packet-assessment.md:26 | SOFT | transcript | The read-aloud "transcript" shortens the imprint. It drops "according to Act of Congress" and "No.", and expands "& Co." to "and Company". 15A records the exact words. | Read the exact words aloud, or label the line "read-aloud form of the imprint". |
| courses/social-studies-grade-2/u01-4/packet-assessment.md:24-26 | SOFT | credit | s01.md field 5 asks for the page credit "Vermont map, J. H. Colton, 1855, public domain, from Wikimedia Commons". No piece prints it. | Print it at the packet foot or on the teacher key, away from the crop children read for E15. |
| docs/courses/social-studies-grade-2/u01-4.md:28-30, 57, 69, 91 | SOFT | labels | The plan calls the exits "E13, E14, E16" and refers to "from E12", which is the course-wide habit for naming exits by day. The same pieces use s01-E13 to s01-E17 as assessment item ids (the X13/X14/X16 exits are different items). | Name the exits X13, X14 and X16 to match items.csv. |
| docs/courses/social-studies-grade-2/u01-4.md:71 / blank-purpose-cards.md:14 | SOFT | self-agreement | The plan lists "the trail map", but the purpose card prints "Park map". | Make the plan and the card use the same name. |
| courses/social-studies-grade-2/u01-4/cards-exits-13-14-16.md:12 | SOFT | piece | The heading says "a courtyard and its graph", but the card has no graph. | Change it to "a courtyard and its key". |
| courses/social-studies-grade-2/u01-4/cards-nested-outlines.md:18 | SOFT | content | The North America outline shows "borders of three countries" only. A real-shape outline has more countries, which undercuts the "several countries" repair. | Change to "with its country borders shown by thin lines". |

Counts: 2 FIRM, 6 SOFT.

Items whose printed task or key changed: none. The blank map sheet gained key lines; no stem or key changed.

For the layer above:
- s01.md day 14 exit row says "a new invented park map missing a key", but items.csv s01-X14 is a zoo map. Align the row to the zoo map.
- s01.md field 10 still lists "Vermont imprint" under "not reached", and field 5 still calls the maker, address and year unverified. Update both to the 2026-12-08 reading in sources.csv 15A.
- s01-E17 (owned by 1.2): s01.md item 5 says "if the map does not identify ... where it was drawn, say unknown". The key credits only New York. Consider also crediting "published in New York; where it was drawn is not printed".
- sources.csv 15A records the imprint words but not the title words ("Colton's Map of the State of Vermont") that the packet reads aloud. Add them.
- s01.md field 7 fresh tasks (dam, "This square is a pond. It is lovely", Mexico, room route, graph recount, globe vs paper) differ from items s01-P16-1 to s01-P16-7. Nothing covers I or O (made-map group) or H and Q. Align one to the other.

For the layers below: none.

Checked:
- Plan fields 1 to 11 against s01.md, days.csv 13 to 16 (goals, codes, notes, check_min) and the item, wrong and source rows.
- The two built key blocks match the items and wrongs.
- Vermont imprint consistency across packet, key, items and sources.
- Day minutes, safety, sensitivity, reading load and accommodations.
- The K u03-3 and grade 1 u05-3 connections, and the 2.MD.D.10 wording.

Not checked: day files. I could not open the Commons page to see the map title, so it is taken from the lead's note.

The read found 2 FIRM. Fixed and re-checked:
1. blank-familiar-place-map.md: the key table now has three lines, room for both counted kinds.
2. u01-4.md field 11: the Vermont "source to check" and "no sources.csv rows" claims are replaced with the confirmed imprint and 15A.

Checks:
- unitplan.py: u01-4.md PASS.
- plan.py: 3 shape-note lines for u01-4 days 13, 14 and 16. They are course-wide (27 in all) and already in the baseline. SOFT: add a "Shape" note for each exit day.
- gate.py: 0 failing findings against the baseline, 0 new.

Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:1.4": {"courses/social-studies-grade-2/u01-4/blank-count-and-graph-sheet.md": "f9551f6aa3e98cde", "courses/social-studies-grade-2/u01-4/blank-familiar-place-map.md": "f71a2cdf0c3f8ea6", "courses/social-studies-grade-2/u01-4/blank-feedback-slip.md": "5953e5f3e9bd3b92", "courses/social-studies-grade-2/u01-4/blank-purpose-cards.md": "c2de6df259074c18", "courses/social-studies-grade-2/u01-4/blank-response-page.md": "47b87417e7d898e7", "courses/social-studies-grade-2/u01-4/blank-self-check-strip.md": "7dc3b739cf3b1088", "courses/social-studies-grade-2/u01-4/cards-exits-13-14-16.md": "79d0d4c6e84dc2ac", "courses/social-studies-grade-2/u01-4/cards-fresh-tasks-day-16.md": "eb0627e4c2e1926c", "courses/social-studies-grade-2/u01-4/cards-nested-outlines.md": "ef62c597c0056293", "courses/social-studies-grade-2/u01-4/cards-room-photograph.md": "669ba61ab9f7fac0", "courses/social-studies-grade-2/u01-4/key-assessment.md": "bf43d2b669c2a04e", "courses/social-studies-grade-2/u01-4/key-exits-13-14-16.md": "e0cdb47b5b86fbae", "courses/social-studies-grade-2/u01-4/opener.md": "6bc590ffc230c6ea", "courses/social-studies-grade-2/u01-4/packet-assessment.md": "e9372058bb529059", "docs/courses/social-studies-grade-2/u01-4.md": "0fa5fca956e1e279"}} -->
