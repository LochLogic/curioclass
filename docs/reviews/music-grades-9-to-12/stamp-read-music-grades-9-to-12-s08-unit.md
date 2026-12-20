STATUS: PASS
Line: unit music-grades-9-to-12 08

Cold contributor read of `docs/courses/music-grades-9-to-12/s08.md` (Unit 8: Rondo, ternary and the score, Level 2, days 203 to 238) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, Level 1 Unit 3 (`s03.md`), and Level 2 Unit 7 (`s07.md`). Zero FIRMs were found; the plan matches all layers above, fills the kept day 208 Asian ternary candidate with He Luting's *The Cowherd's Flute* (1934, described and linked), frames Mozart's *Alla Turca* plainly as a European imitation of Ottoman music, and passes `unitplan.py check`. Two minor SOFTs are noted.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/music-grades-9-to-12/s08.md:34-37 | SOFT | field structure | Field 3 (`Where it sits`) has `Builds on:` and `Comes back:` but omits an explicit `Leads to:` label. | Add a `Leads to:` bullet pointing to the mid-year check (days 239 to 240) and Unit 9 (days 241 to 276). |
| docs/courses/music-grades-9-to-12/s08.md:94,104,113,116 | SOFT | timer rule | Goal map days 206, 216, 227, and 230 describe practice shapes as "Timed ... drill/check/sprint" without naming a grounded pace-cue purpose (UNIT-PLAN Rule 14). | Remove "Timed" or specify the pace-cue purpose on next edit. |

Counts: 0 FIRM, 2 SOFT.

For the layer above: none.
For the layers below: In section 8.1, day 208's no-device path must use a Curio Class pentatonic-ternary exemplar rather than copying He Luting's protected score (*The Cowherd's Flute*, 1934).

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, and `days.csv` (days 203 to 238, kinds 10/9/13/3/1, 3 owned `.IIa`/`.IIb` ids, day 204 retrieval of `mu-g9-read` and `mu-g9-document`, day 205 retrieval of `mu-g10-invent`, mid-unit day 220, end-of-unit days 226, 236, 237, planning cost `$10/class of 30`, verbatim Day list).
- Making arc: 4-step technique (Roman numerals, four cadences, consonant second voice, varied A return); 4 works (Mozart K. 331 III revisit from K to 2 Unit 10, Chopin Op. 28 No. 15, Gonzaga *Atraente*, kept candidate He Luting *The Cowherd's Flute*) with rights lines; step cards withdrawn before checks (days 222, 228, 230); day 221 showing (45 min: 5+24+12+4 = 45); no forced singing alone; PD Schumann *Album for the Young* / Curio Class original rondo printed score card named for day 236 no-device path.
- Exits and check items: all 3 owned codes assessed on exact `days.csv` days, new unseen score excerpt on day 236 (45 min: 3+5+35+2 = 45), day 237 check (45 min: 3+5+2+32+3 = 45), day 238 respond (45 min: 3+4+28+7+3 = 45), look-fors + two-level samples, neutral sketch supplied day 217 if Unit 7 left out, family note in English and Spanish under 150 words.
- Ladder check against Level 1 Unit 3 (`s03.md`) and Unit 7 (`s07.md`): `mu-g9-read`, `mu-g9-document`, and `mu-g10-invent` are taught to the depth Unit 8 assumes.
- House rules: US spelling, no em dashes, "Curio Class" in full, LF line endings, no "grade 10" for the level.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-9-to-12:8": {"docs/courses/music-grades-9-to-12/s08.md": "2fd049ae48da1c2e"}} -->
