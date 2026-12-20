STATUS: PASS
Line: unit music-grades-9-to-12 09

Cold contributor read of `docs/courses/music-grades-9-to-12/s09.md` (Unit 9: Function and setting, Level 2, days 241 to 276) against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, Level 1 Unit 4 (`s04.md`), and Level 2 Unit 8 (`s08.md`). Zero FIRMs were found; the plan matches all layers above, fills the kept day 246 European march candidate with Schubert's *Marche Militaire* No. 1, D. 733 (public domain), records Reena Esmail as living as of December 2026, keeps *Enta Omri* listening-only with no lyrics sung, and passes `unitplan.py check`. Three minor SOFTs are noted.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/music-grades-9-to-12/s09.md:36-39 | SOFT | field structure | Field 3 (`Where it sits`) has `Builds on:` and `Comes back:` but omits an explicit `Leads to:` label. | Add a `Leads to:` bullet pointing to Unit 10 (days 277 to 318). |
| docs/courses/music-grades-9-to-12/s09.md:108,110,124 | SOFT | timer rule | Goal map days 249, 251, and 267 describe practice shapes as "Timed ... drill/loop" without naming a grounded pace-cue purpose (UNIT-PLAN Rule 14). | Remove "Timed" or specify the pace-cue purpose on next edit. |
| docs/courses/music-grades-9-to-12/s09.md:25,159 | SOFT | source URL | Umm Kulthum's *Enta Omri* links `https://timeline.music/` and `https://atlasforatlas.com/` (marked `archive browser check`), which look like placeholder domains. | Replace with verified holding-archive or scholarly URLs during the browser check pass. |

Counts: 0 FIRM, 3 SOFT.

For the layer above: none.
For the layers below: In section plans for days 241 to 243 and 245, ensure no-device rooms use a Curio Class original or public domain exemplar rather than copying protected reductions of Umm Kulthum, Still, or Reena Esmail (Schubert on day 246 is public domain).

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, and `days.csv` (days 241 to 276, kinds 11/6/14/3/2, 5 owned `.IIa`/`.IIb` ids, day 242 retrieval of `mu-g9-express` and `mu-g9-revise`, day 243 retrieval of `mu-g10-document`, mid-unit day 260, end-of-unit days 270, 271, 274, 275, planning cost `$5/class of 30`, verbatim Day list).
- Making arc: 3-step technique (modulation to V, passing/neighbor tones and ornament, scoring for class ranges); 4 works (Umm Kulthum *Enta Omri* listening only, William Grant Still *Afro-American Symphony*, Reena Esmail *TaReKiTa* living as of December 2026, kept candidate Schubert *Marche Militaire* No. 1 D. 733) with rights lines; step cards withdrawn before checks (days 261, 263, 264); day 270 showing (45 min: 5+36+4 = 45, showing only); no forced singing alone; PD European dance/character-piece printed score card named for day 275 no-device path.
- Exits and check items: all 5 owned codes assessed on exact `days.csv` days, new unseen excerpts on day 275 (45 min: 3+5+35+2 = 45), respond days 261 and 276 (45 min each), look-fors + two-level samples, neutral draft packet supplied day 257 if Unit 8 left out, family note in English and Spanish under 150 words.
- Ladder check against Level 1 Unit 4 (`s04.md`) and Unit 8 (`s08.md`): `mu-g9-express`, `mu-g9-revise`, and `mu-g10-document` are taught to the depth Unit 9 assumes.
- House rules: US spelling, no em dashes, "Curio Class" in full, LF line endings, no "grade 10" for the level.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-9-to-12:9": {"docs/courses/music-grades-9-to-12/s09.md": "8a666c59a1b9165a"}} -->
