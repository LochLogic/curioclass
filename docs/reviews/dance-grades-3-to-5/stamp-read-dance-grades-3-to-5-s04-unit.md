STATUS: PASS
Line: unit dance-grades-3-to-5 4

Cold contributor read of `docs/courses/dance-grades-3-to-5/s04.md` (Unit 4: Our dance on a stage, days 53 to 64) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/courses/UNIT-PLAN.md`. The unit plan matched `days.csv` word for word, covered all four grade 3 revising and staging standards (`DA:Cr3.1.3a`, `DA:Cr3.1.3b`, `DA:Pr6.1.3a`, `DA:Pr6.1.3b`), included the unit 3 leave-out fallback study, and fit 40-minute schedules. The read found 2 FIRMs (Field 2 `Carried` marked `performing-space` withdrawn on day 62 despite days 62 and 63 rehearsing and showing on the marked stage, and Field 8 `Unit controls` omitted day 61 critique day from costume/flashlight rules and days 60 to 62 from the kabuki costume/imitation rule) and 2 SOFTs. Both FIRMs were fixed in `s04.md` and `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-3-to-5/s04.md:24 | FIRM | contradiction | Field 2 `Carried` listed `performing-space` as withdrawn on day 62 ("from memory 63"), contradicting day 62 ("rehearsed on the marked stage") and day 63 ("End-of-unit family showing on the marked stage"). | Stated that `performing-space` (marked stage and audience zone) stays in use through day 63, while step cards (`stage-terms`, `try-a-change`, `feedback-loop`) are withdrawn on day 62 (map key on day 61) and kept cards/map/sketch are submitted on day 63. |
| docs/courses/dance-grades-3-to-5/s04.md:104 | FIRM | safety/sensitivity | Field 8 `Unit controls` omitted day 61 (critique day, when groups dance their ABA with the design choice kept on day 60) from costume-piece and flashlight controls, and omitted days 60 to 62 from the kabuki no-kimono/wig/face-paint/imitation control. | Updated all three controls to cover `days 59 to 64` / `(59 to 64)`. |
| docs/courses/dance-grades-3-to-5/s04.md:17, 116 | SOFT | source | *Triadic Ballet* figurine URL and a Japanese cultural body page for *Fuji Musume* are still marked to confirm. | Confirm both URLs before writing section 4.1. |
| docs/courses/dance-grades-3-to-5/s04.md:108, 110 | SOFT | wording | Family note states the kabuki/costume controls but does not explicitly add "no content note is needed" as Unit 1 does. | Optionally add "no content note is needed" in English and Spanish when next edited. |

Counts: 2 FIRM, 2 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Day list against `data/plans/dance-grades-3-to-5/days.csv` (0 mismatches across days 53 to 64).
- Standards (`DA:Cr3.1.3a`, `DA:Cr3.1.3b`, `DA:Pr6.1.3a`, `DA:Pr6.1.3b`), progression rows (`da-g3-revise`, `da-g3-stage`, and one hop `da-g2-*`/`da-g4-*`), and `plan_facts.py` retrieval last-use days (days 178 and 192).
- Day 54 retrieval schedule (3 + 5 + 10 + 15 + 4 + 3 = 40) with one ten-minute by-course-order reteach; day 63 family showing (3 + 5 + 24 + 5 + 3 = 40) and day 64 respond (3 + 5 + 25 + 4 + 3 = 40).
- Field 5 items, look-fors, two-level samples, Goal map (days 53 to 62), and 1-to-1 Error register (A to H).
- Field 8 floor rule and standing safety rules word for word from `frame.md` across days 53 to 64, unit controls, and no broken `TOOL-ASKS.md` links.
- Field 9 English and Spanish family notes (work dates, family yes for showing/photos/recordings, chosen name, unclaimed ids, 18+ rule) and house style (no em dashes, US spelling, "Curio Class" in full, under 1,600 words).

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Updated `docs/courses/dance-grades-3-to-5/s04.md:24` (`Carried`) to keep `performing-space` in use through day 63 while withdrawing step cards on day 62 (map key on day 61) and noting kept artifacts submitted on day 63.
2. Updated `docs/courses/dance-grades-3-to-5/s04.md:104` (`Unit controls`) to cover `days 59 to 64` for paper/card costume pieces, flashlights, and kabuki no-imitation controls.

unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-3-to-5:4": {"docs/courses/dance-grades-3-to-5/s04.md": "6db7431cd4376e46"}} -->
