STATUS: PASS
Line: unit dance-grades-3-to-5 2

Cold contributor read of `docs/courses/dance-grades-3-to-5/s02.md` (Unit 2: Where dances come from, days 17 to 32) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/courses/UNIT-PLAN.md`. The unit plan matched `days.csv` word for word, met all five grade 3 creating and connecting standards (`DA:Cr1.1.3a`, `DA:Cr1.1.3b`, `DA:Cn10.1.3a`, `DA:Cn10.1.3b`, `DA:Cn11.1.3a`), used Curio Class original unseen dances on day 31 with the invented-child option marked the same, and fit 40-minute schedules. The read found 2 FIRMs (a contradiction in Field 2 `Carried` withdrawing kept cards on day 27 when day 27 finishes them and day 30 submits/uses them, and missing days 28 to 29 in Field 8's Dancing Earth unit control) and 2 SOFTs. Both FIRMs were fixed in `s02.md` within the 1,600-word cap, and `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-3-to-5/s02.md:28 | FIRM | contradiction | Field 2 `Carried` listed `inspiration-list`, `movement-challenge`, `like-me-line`, and `dance-two-ties` as withdrawn on day 27, contradicting day 27 (finishing kept cards), day 30 (submitting kept cards and solving a new challenge card), and day 31 (printing the `like-me-line` stem). | Clarified that the step cards are withdrawn on day 27 (from memory days 28 to 31, with day 31 printing the `like-me-line` stem), while kept cards are finished on day 27 and submitted on day 30 (with a new challenge card on day 30). |
| docs/courses/dance-grades-3-to-5/s02.md:120 | FIRM | safety/sensitivity | Field 8 `Unit controls` listed "Dancing Earth watched only, no imitation/regalia (24 to 27, 30, 32)", omitting day 28 (run-through of the showing with research moves) and day 29 (response frames on studied dances). | Updated the day span to `(24 to 30, 32)`. |
| docs/courses/dance-grades-3-to-5/s02.md:21 | SOFT | source | Dancing Earth item page URL and Native-run source are still marked to confirm. | Confirm both URLs before writing section 2.1. |
| docs/courses/dance-grades-3-to-5/s02.md:58, 105 | SOFT | error alignment | Item `DA:Cn10.1.3b` wrong answer F pairs omitting the noticing line with moves disconnected from the researched fact, while Error F in Field 6 focuses on the noticing line being blank or unrelated to the danced moves. | Keep the wording aligned when writing section 2.1 items. |

Counts: 2 FIRM, 2 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Day list against `data/plans/dance-grades-3-to-5/days.csv` (0 mismatches across days 17 to 32).
- Standards (`DA:Cr1.1.3a`, `DA:Cr1.1.3b`, `DA:Cn10.1.3a`, `DA:Cn10.1.3b`, `DA:Cn11.1.3a`), progression rows (`da-g3-ideas`, `da-g3-connect`, and one hop `da-g2-*`/`da-g4-*`), and `plan_facts.py` retrieval last-use days (days 178 and 192).
- Day 18 retrieval schedule (3 + 5 + 10 + 15 + 4 + 3 = 40) with one ten-minute by-course-order reteach; day 30 showing (3 + 5 + 24 + 5 + 3 = 40), day 31 written (3 + 4 + 15 + 12 + 3 = 37 + 3 slack = 40), and day 32 respond (3 + 5 + 25 + 4 + 3 = 40).
- Field 5 items (Curio Class unseen descriptions on day 31, invented-child option marked the same), look-fors, two-level samples, Goal map (days 17 to 29), and 1-to-1 Error register (A to J).
- Field 8 floor rule and standing safety rules word for word from `frame.md` across days 17 to 32, unit controls, and no broken `TOOL-ASKS.md` links.
- Field 9 English and Spanish family notes and house style (no em dashes, US spelling, "Curio Class" in full, under 1,600 words).

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Updated `docs/courses/dance-grades-3-to-5/s02.md:28` (`Carried`) to separate step cards withdrawn on day 27 from kept cards finished on day 27 and submitted on day 30 (with a new challenge card on day 30 and the `like-me-line` stem printed on day 31).
2. Updated `docs/courses/dance-grades-3-to-5/s02.md:120` (`Unit controls`) to include days 28 and 29 in the Dancing Earth watched-only/no-imitation/no-regalia control (`24 to 30, 32`).

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-3-to-5:2": {"docs/courses/dance-grades-3-to-5/s02.md": "725ce01ca8ec91ed"}} -->
