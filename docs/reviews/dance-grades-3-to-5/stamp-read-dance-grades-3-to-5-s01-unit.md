STATUS: PASS
Line: unit dance-grades-3-to-5 1

Cold contributor read of `docs/courses/dance-grades-3-to-5/s01.md` (Unit 1: Space, time and energy, days 1 to 16) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/courses/UNIT-PLAN.md`. The unit plan matched `days.csv` word for word, met all six grade 3 performing standards (`DA:Pr5.1.3a` to `3c`, `DA:Pr4.1.3a` to `3c`), carried exact 40-minute schedules and word-for-word safety rules, and had 1 FIRM contradiction in Field 2 (`Carried` marked `phrase-recall` withdrawn on day 13 despite day 13 completing the recall card and day 14 submitting it) and 1 SOFT. The FIRM was fixed in `s01.md` and `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-3-to-5/s01.md:26 | FIRM | contradiction | Field 2 `Carried` listed `phrase-recall` (the recall card) as withdrawn on day 13, contradicting day 13 ("the recall card records the comment, the self-check and the improvement") and day 14 ("submit the recall card"). | Distinguished step cards (alignment/signal and `dance-elements`, carried through day 12 and withdrawn day 13) from `dance-warm-up` (every session) and the kept `phrase-recall` card (completed day 13, submitted day 14 while the sequence is recalled from memory). |
| docs/courses/dance-grades-3-to-5/s01.md:19-20 | SOFT | setting/source | *Songook Yaakaar* and *Walklyndon* imply stage performance rather than stating purpose ("for what") explicitly, and the *Walklyndon* repertory URL is still marked to confirm. | Confirm the *Walklyndon* repertory URL and add a brief purpose phrase for each work when section 1.1 is written. |

Counts: 1 FIRM, 1 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Day list against `data/plans/dance-grades-3-to-5/days.csv` (0 mismatches across days 1 to 16).
- Standards (`DA:Pr5.1.3a` to `3c`, `DA:Pr4.1.3a` to `3c`), progression rows (`da-g3-technique`, `da-g3-elements`, and one hop `da-g2-*`/`da-g4-*`), and `plan_facts.py` retrieval last-use days (day 162 for both).
- Day 2 retrieval schedule (3 + 5 + 10 + 15 + 4 + 3 = 40) with one ten-minute by-course-order reteach of both threads together; showing schedules on days 14 and 15 (3 + 5 + 24 + 5 + 3 = 40) and respond day 16 (3 + 5 + 25 + 4 + 3 = 40).
- Field 5 items, look-fors, two-level samples, Goal map (days 1 to 13), and 1-to-1 Error register (A to K).
- Field 8 floor rule and standing safety rules word for word from `frame.md` across days 1 to 16, unit controls, and no broken `TOOL-ASKS.md` links.
- Field 9 English and Spanish family notes (work dates, family yes, chosen name, content note, unclaimed ids, 18+ rule) and house style (no em dashes, US spelling, "Curio Class" in full, under 1,600 words).

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. Updated `docs/courses/dance-grades-3-to-5/s01.md:26` (`Carried`) to separate step cards withdrawn on day 13 from the kept `phrase-recall` card completed on day 13 and submitted on day 14 while recalling the sequence from memory.

unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-3-to-5:1": {"docs/courses/dance-grades-3-to-5/s01.md": "3e2a986aeea25663"}} -->
