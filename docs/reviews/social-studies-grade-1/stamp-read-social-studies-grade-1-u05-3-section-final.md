STATUS: PASS
Line: section social-studies-grade-1 5.3 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-1/u05-3.md in full and all eleven pieces in courses/social-studies-grade-1/u05-3/ (opener, exit cards 52, 53 and 55, repair and fresh-try cards, park photograph set and map page, Hollow Green and the feedback cards, the claim frame and word bank, the withheld day 54 packet, and their keys, including the built key block). I read them against s05.md, days.csv days 52 to 55, items.csv s05-X52, X53, X55 and E1 to E21, and sources.csv. I re-derived every direction on map C: north points right, so the mountain is west of the lake, the farmland is north of Reed and Reed is south of the fields. On Larch, north points down, so east is the left of the page. All keys hold. The minutes sum to 30 each day, including the day 54 split 5 + 4 + 5 + 4 + 3 + 3 + 6. Safety holds: a documented park, no homes, no child photographed. As found, there were two FIRM faults. The plan misstated item ownership against s05.md field 5. It also called map B's sources "settled" while the spoken population line for Los Angeles or Chicago has no source row. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u05-3.md:30 | FIRM | contradicts layer above | "unit plan field 5 names 5.1 as Owner of items 1 to 6". s05.md says 5.3 owns items 5 and 6. | Rewritten: 5.3 owns items 5 and 6 (s05-E17 to E19, s05-E20) and sits the whole check. |
| docs/courses/social-studies-grade-1/u05-3.md:134 | FIRM | claim the source does not support | Map B's sources were called "settled (48A to 48E, 44E)". The packet's spoken line "This city has more people than Washington, D.C." (Los Angeles or Chicago, also in s05-E16) rests on no source row. | Marked "source to check" in the plan. The data row is listed for the layer above. |
| courses/social-studies-grade-1/u05-3/cards-repairs-and-fresh-tries.md:56 | SOFT | could invite error P | Fresh try 5 says "a different park photograph; the child adds one place to their saved map". That reads as adding a feature from another park. | Change to "another photograph of the same park, showing a place not yet on the map". |
| docs/courses/social-studies-grade-1/u05-3.md:102 | SOFT | differs from layer above | Day 55's reflect runs 3 minutes plus a 2-minute exit. s05.md field 7 gives 5 minutes to reflecting and also asks for a day 55 exit, which cannot both fit. | Layer above: say "reflect 3, exit 2". |
| courses/social-studies-grade-1/u05-3/packet-day54.md:20, 28 | SOFT | differs from layer above | Map B uses Los Angeles or Chicago and a second city in the class's state; s05.md names New York City and the community. Map C has no ocean band and no ocean item, while s05.md item 3 asks "Which direction is the ocean from the lake?". The packet follows items.csv, which is right for this layer. | Layer above (below). |
| courses/social-studies-grade-1/u05-3/cards-repairs-and-fresh-tries.md:54 | SOFT | underspecified | Tamarack Lane (north points left) does not say where the mill, pond and gate sit, so "south of the pond" has no set answer. | Place the gate to the right of the pond; south is the page right. |
| u05-3.md days 52, 53, 55 | SOFT | checker | plan.py FAIL shape-note; course-wide, in the baseline. Day 52 also has a hand-back minutes note that comes from double-counted handbacks.csv rows; counted once (J 2 + E 1 + drawing 1 = 4), it fits the 5-minute part. | As the course decides. |

Counts: 2 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: (1) sources.csv: add a checked row for "Los Angeles (and Chicago) have more people than Washington, D.C.", or change s05-E12 and s05-E16 and the map B line to New York City, sourced at 44E, as s05.md item 3 has it. (2) s05.md field 5: either drop "Which direction is the ocean from the lake?" and the ocean band from the map C description, or add an item row and the band. Today items.csv has neither. (3) s05.md field 7: give day 55 as 5, 10, 10, 3 reflect, 2 exit. (4) handbacks.csv rows 149 to 152 count each repair twice (X51 and X51b).
For the layers below: d052 and d055 should name the fifth six (record.md rotation fix in 5.1).

Checked:
- The plan against s05.md and days.csv days 52 to 55: feedback, revision within five minutes on day 53, scoring after revision, day 94 save, covered models, the response split, item to letter (A, D, C, G, O, T).
- Packet maps A, B and C and the relief against the E1 to E21 stems and the built key. Each ask is one thing and new; the map C geometry was re-derived; the Tern Bay relief is new.
- Exits X52, X53 and X55 against the cards.
- Minutes for each day and the groups of six on day 54.
- Safety and sensitivity: no homes, no photos of children, the park labeled as another place if needed.
- unitplan, plan, printday, keypages and gate.

Not checked: day files.

The read found 2 FIRM. Fixed and re-checked: 1. u05-3.md:30, ownership line matches s05.md field 5. 2. u05-3.md:134, the Los Angeles or Chicago population line marked source to check.
Checks: unitplan.py PASS (u05-3.md). plan.py: baseline shape-note FAILs and notes only. printday.py and keypages.py: no FAIL. gate.py: 0 failing, no new failing lines, no "day N changed upstream". Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:5.3": {"courses/social-studies-grade-1/u05-3/cards-exits-52-55.md": "21eb85c45ae36f16", "courses/social-studies-grade-1/u05-3/cards-repairs-and-fresh-tries.md": "034207beb4dbfa4e", "courses/social-studies-grade-1/u05-3/key-map-another-place-and-feedback-cards.md": "821b776553b5e969", "courses/social-studies-grade-1/u05-3/key-packet-day54.md": "361d139167868992", "courses/social-studies-grade-1/u05-3/key-pictures-park-set-and-map-page.md": "586d8b90ff95cfdf", "courses/social-studies-grade-1/u05-3/key-sheet-claim-frame-unit5.md": "63c9e3ffcbb061e3", "courses/social-studies-grade-1/u05-3/map-another-place-and-feedback-cards.md": "447167e9cb943ba1", "courses/social-studies-grade-1/u05-3/opener.md": "8016d0a023a4b961", "courses/social-studies-grade-1/u05-3/packet-day54.md": "c58daf33af8d9612", "courses/social-studies-grade-1/u05-3/pictures-park-set-and-map-page.md": "bd34200cce41155e", "courses/social-studies-grade-1/u05-3/sheet-claim-frame-unit5.md": "cd1945fd4dbc0b3f", "docs/courses/social-studies-grade-1/u05-3.md": "f6a4737dbbc7d132"}} -->
