STATUS: PASS
Line: section social-studies-grade-1 8.1 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-1/u08-1.md in full and its eleven pieces (opener, worker cards Pilar/Noor/Hal, bread and jam chains, goods and services cards, class store flyers, My Earning Page, My Flyer Page, exit cards 81 to 84, repair cards, record sheet, family note), against s08.md, days.csv rows 81 to 84, items.csv s08-X81 to s08-X84 and s08-E1a to s08-E2c, wrongs.csv, handbacks.csv and sources.csv 81A to 84A. Days, kinds, goals, codes, item ownership (items 1 and 2), collection and revision days (item 1: collected 83, revised 84; item 2: collected 85, revised 86) and exits E81 to E84 agree with the data. Minutes add to 30 on each day. Pieces are read-aloud, invented people are marked, no family disclosure is asked. No FIRM found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u08-1.md:81 | SOFT | layer above | Day 81 retrieval uses "cares for a baby at home; builds a fence" where s08 field 4 says "A person cooks at home; another drives a bus" (the day file follows the section). Same task and same A response. | Accept the section case in s08 field 4, or change both section and day 81 together. |
| docs/courses/social-studies-grade-1/u08-1.md:15, :145 | SOFT | source | Says the federal labor glossary is "not yet read"; sources 81A and 81B were read 2026-11-20. 81B's note says the page does not support "often stated as a yearly amount", which the teacher page states in general (true in common use, and the unit plan says it). | Replace "not yet read" with "checked against 81A and 81B, read 2026-11-20; 'often stated as a yearly amount' is from memory, source to check". |
| docs/courses/social-studies-grade-1/u08-1.md:60-61 | SOFT | minutes | K and L repair "Opening of 85, 3 minutes"; the repair card, handbacks.csv and day 85 give 2. | Change to 2 minutes. |
| courses/social-studies-grade-1/u08-1/cards-bread-and-jam-chains-day-82.md:24 | SOFT | content | The fruit grower "sells it to the jam maker", but the jam maker is a wage worker, so the fruit is really sold to the maker's employer. | "sells it to the jam kitchen". |
| courses/social-studies-grade-1/u08-1/record.md:13 | SOFT | rotation | Six groups named "six" (36 children) for about 30; the sixth group is heard once and the others twice. | Name five groups of about six, or say the sixth group is used only when the class is over 30. |
| docs/courses/social-studies-grade-1/u08-1.md (days 81 to 84) | SOFT | check | plan.py "shape-note" FAIL on each exit day: no "Shared shape" note. Same on every section in the course (83 lines), in the baseline. | Course-wide pass, not this read. |

Counts: 0 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: s08 field 4 day 81 retrieval case to match the section and day file (or the reverse). sources.csv 81B note and s08 field 2 disagree on "often stated as a yearly amount": settle one wording.
For the layers below: none

Checked:
- Plan vs s08, days.csv 81 to 84, items X81 to X84 and E1a to E2c, wrongs letters, handbacks rows 81 to 85.
- Every piece: cases invented and marked, arithmetic (9 tokens vs 7+6=13; 3 tokens times 3 hours = 9), exit cases unused in teaching or repairs, no packet case reused.
- Pay word facts against 81A and 81B notes.
- Safety and sensitivity: paper tokens only, no home questions, unpaid work not ranked.
- Minutes for each day and part.
- unitplan.py, plan.py, gate.py.
Not checked: day files.

The read found 0 FIRM. Fixed and re-checked: none
Checks: unitplan.py PASS for u08-1; plan.py only the course-wide shape-note lines; gate.py 0 failing, no new failing lines, no "changed upstream". Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:8.1": {"courses/social-studies-grade-1/u08-1/cards-bread-and-jam-chains-day-82.md": "0e91d25937579b58", "courses/social-studies-grade-1/u08-1/cards-class-store-flyers-day-84.md": "aeafbd1124d6881a", "courses/social-studies-grade-1/u08-1/cards-exits-81-84.md": "615c31adbd617ac3", "courses/social-studies-grade-1/u08-1/cards-goods-and-services-day-83.md": "308ccee28c6e195e", "courses/social-studies-grade-1/u08-1/cards-pilar-noor-hal-day-81.md": "a555818c030a3972", "courses/social-studies-grade-1/u08-1/cards-repairs-section-8-1.md": "ea1a3d78e40c5a2a", "courses/social-studies-grade-1/u08-1/family.md": "81de6f10c392ffa7", "courses/social-studies-grade-1/u08-1/opener.md": "7748c2cae4b56430", "courses/social-studies-grade-1/u08-1/record.md": "c6360fbf158dd234", "courses/social-studies-grade-1/u08-1/sheet-my-earning-page-day-81.md": "ffc32570c1f19a22", "courses/social-studies-grade-1/u08-1/sheet-my-flyer-page-day-84.md": "4b55842e0636bb45", "docs/courses/social-studies-grade-1/u08-1.md": "f2a1a922b29499a0"}} -->
