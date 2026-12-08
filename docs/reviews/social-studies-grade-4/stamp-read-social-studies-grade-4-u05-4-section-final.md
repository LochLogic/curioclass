STATUS: PASS
Line: section social-studies-grade-4 5.4 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-4/u05-4.md and its 20 pieces in courses/social-studies-grade-4/u05-4/ (opener, choice-notes, teacher-key, cards-091 to 094, practice-091 to 094, exit-091 to 094, exit-091 to 094 sources, exit-094-stimulus and its schematic). I judged them against s05.md, the unit's days.csv rows (91 to 94), the items.csv rows s05-X91-1 to s05-P94-3 and E4/E5, the scope, frame, DEFAULTS, UNIT-PLAN and the social studies lens. Days, kinds, goals, codes, exits, Q4/Q5 ownership, R93 retrieval, the minutes (5+8+17+5+5 = 40 each day) and the sensitivity controls (no role play, non-graphic captivity summary, no family questions, enslaved people named as people) all agree with the layers above. Facts checked: Article VIII/IX, Gadsden 1853 to 1854, the Massachusetts 1641 law, Belinda Sutton's 1783 petition, Missouri and Kansas-Nebraska, and the war years 1861 to 1865. Found: one FIRM. The opener gave a day 102 marking time that contradicts the unit plan. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-4/u05-4/opener.md:40 | FIRM | contradicts layer above | "Day 102 marking takes about sixty minutes for thirty", but s05.md field 7 and the days.csv day 102 note say four minutes a child, 120 for thirty. | Replaced with "Day 102 marking takes about four minutes per child, 120 minutes for thirty, untested." (done) |
| docs/courses/social-studies-grade-4/u05-4.md:125 | SOFT | exit could be copied | cards-094.md prints "Civil War: 1861 to 1865". X94-2 asks for those years, and nothing tells the teacher to take the cards away before the exit. | Add to the Day 94 exit line: "cards-094 collected first." |
| courses/social-studies-grade-4/u05-4/exit-093.md:11 | SOFT | weak exit | The caption "Equiano recounts kidnapping and enslavement" is most of X93-1's key, so a child can copy it. The unit plan designs the item this way. | None needed. The unit plan's shape stands. |
| courses/social-studies-grade-4/u05-4/exit-094-stimulus.md:12 | SOFT | credit | "Map shapes: United States Geological Survey" is printed on a plain three-box schematic that uses no map shapes. | "Original schematic, ours." |
| courses/social-studies-grade-4/u05-4/teacher-key.md:95 | SOFT | key narrow | The P93-1 answer requires the Massachusetts counterexample. "Legal in northern colonies too" or "in all thirteen" should also be credited. The item is unscored. | Item row answer: "No; it was legal in northern colonies too (for example Massachusetts)." |

Counts: 1 FIRM, 4 SOFT.

Items whose printed task or key changed: none
For the layer above: none
For the layers below: none

Checked:
- The plan against s05.md: E91 to E94, the Q4/Q5 rows, R93, error routes, teaching packets and the Gadsden return on 91.
- Day rows against days.csv: kinds, goals, codes, the exit ids and the part minutes.
- Key blocks against items.csv, and every exit and practice item for one ask, give-aways and kind against verb.
- Facts and sources on every card, sensitivity and family questions, and print loads.
- unitplan.py (u05-4 PASS), plan.py (no FAIL naming 5.4), printday.py, keypages.py, gate.py.

Not checked: day files. I also did not read the progression rows in data/progressions/social-studies.csv in depth.

The read found 1 FIRM. Fixed and re-checked:
1. u05-4/opener.md: the day 102 marking time now reads four minutes a child, 120 for thirty, as the unit plan says.

Checks: unitplan.py PASS for u05-4.md. plan.py: no failing line names 5.4 or days 91 to 94. printday.py and keypages.py: no FAIL. gate.py --course social-studies-grade-4: 0 new failing findings, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:5.4": {"courses/social-studies-grade-4/u05-4/cards-091.md": "8d0eaeaf23239e22", "courses/social-studies-grade-4/u05-4/cards-092.md": "8d6a09053db3f81d", "courses/social-studies-grade-4/u05-4/cards-093.md": "7b7d523fa179713d", "courses/social-studies-grade-4/u05-4/cards-094.md": "b3274f7890281ec9", "courses/social-studies-grade-4/u05-4/choice-notes.md": "b500f44d2928584b", "courses/social-studies-grade-4/u05-4/exit-091-sources.md": "aa7f0d39d40f312c", "courses/social-studies-grade-4/u05-4/exit-091.md": "80a2d11d9ff78e10", "courses/social-studies-grade-4/u05-4/exit-092-sources.md": "845ec8c7c86ec78d", "courses/social-studies-grade-4/u05-4/exit-092.md": "0492f8eaeb2dbba3", "courses/social-studies-grade-4/u05-4/exit-093-sources.md": "db162d53288fb670", "courses/social-studies-grade-4/u05-4/exit-093.md": "1accbb34a3df14af", "courses/social-studies-grade-4/u05-4/exit-094-sources.md": "ae4caebcc3cc9047", "courses/social-studies-grade-4/u05-4/exit-094-stimulus.md": "c0e2370d08f25274", "courses/social-studies-grade-4/u05-4/exit-094.md": "2e473da17f2c0d7a", "courses/social-studies-grade-4/u05-4/opener.md": "7fc219c0ae5e723c", "courses/social-studies-grade-4/u05-4/practice-091.md": "7f8fd7a32bf0794e", "courses/social-studies-grade-4/u05-4/practice-092.md": "9a2ff5f13cee5c53", "courses/social-studies-grade-4/u05-4/practice-093.md": "e56b7b00daef134d", "courses/social-studies-grade-4/u05-4/practice-094.md": "777286d30fe0564d", "courses/social-studies-grade-4/u05-4/teacher-key.md": "5545c0ad89c1a1c8", "docs/courses/social-studies-grade-4/u05-4.md": "dda837d3e0a68852"}} -->
