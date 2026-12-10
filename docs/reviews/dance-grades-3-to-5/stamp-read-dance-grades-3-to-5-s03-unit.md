STATUS: PASS
Line: unit dance-grades-3-to-5 3

Cold contributor read of `docs/courses/dance-grades-3-to-5/s03.md` (Unit 3: Patterns, forms and styles, days 35 to 50) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/courses/UNIT-PLAN.md`. The unit plan matched `days.csv` word for word, covered every part of all six grade 3 creating and responding standards (`DA:Cr2.1.3a`, `DA:Cr2.1.3b`, `DA:Re7.1.3a`, `DA:Re7.1.3b`, `DA:Re8.1.3a`, `DA:Re9.1.3a`), used Curio Class original unseen phrases and work cards on day 49, carried exact 40-minute schedules and word-for-word safety rules including the 3-spin cap and kathak leave-out swap, and had 0 FIRMs and 2 SOFTs. `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-3-to-5/s03.md:20-21 | SOFT | source | Aditi Mangaldas's exact piece URL and the Irish step dance cultural body archive URL are still marked to confirm. | Confirm both URLs before writing section 3.1. |
| docs/courses/dance-grades-3-to-5/s03.md:125, 127 | SOFT | wording | Family note covers the kathak non-devotional sensitivity and leave-out swap but does not explicitly add "no content note is needed" as Unit 1 does. | Optionally add "no content note is needed" in English and Spanish when next edited. |

Counts: 0 FIRM, 2 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Day list against `data/plans/dance-grades-3-to-5/days.csv` (0 mismatches across days 35 to 50).
- Standards (`DA:Cr2.1.3a`, `DA:Cr2.1.3b`, `DA:Re7.1.3a`, `DA:Re7.1.3b`, `DA:Re8.1.3a`, `DA:Re9.1.3a`), progression rows (`da-g3-form`, `da-g3-respond`, and one hop `da-g2-*`/`da-g4-*`), cross-subject `ela:SL.3.1`, and `plan_facts.py` retrieval last-use days (days 162 and 178).
- Day 36 retrieval schedule (3 + 5 + 10 + 15 + 4 + 3 = 40) with one ten-minute by-course-order reteach; day 48 showing (3 + 5 + 24 + 5 + 3 = 40), day 49 written+show (3 + 4 + 15 + 12 + 3 = 37 + 3 slack for second read-aloud = 40), and day 50 respond (3 + 5 + 25 + 4 + 3 = 40).
- Field 2 `Carried` withdrawal on day 46 (step cards withdrawn before day 47 run-through and days 48 to 49 checks; no contradiction with check stimuli).
- Field 5 items (Curio Class original unseen phrases and work cards on day 49), look-fors, two-level samples, Goal map (days 35 to 47), and 1-to-1 Error register (A to K).
- Field 8 floor rule and standing safety rules word for word from `frame.md` across days 35 to 50, unit controls (3-spin cap, no hard shoes/soft bare-foot stamping, no bells/costume/devotional gestures), and no broken `TOOL-ASKS.md` links.
- Field 9 English and Spanish family notes (work dates, kathak leave-out swap, family yes, chosen name, unclaimed ids, 18+ rule) and house style (no em dashes, US spelling, "Curio Class" in full, under 1,600 words).

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-3-to-5:3": {"docs/courses/dance-grades-3-to-5/s03.md": "9c5ccb947bdb7b1e"}} -->
