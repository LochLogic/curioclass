STATUS: PASS
Line: unit music-grades-9-to-12 03

Read `docs/courses/music-grades-9-to-12/s03.md` cold with `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `data/plans/music-grades-9-to-12/days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, `data/standards/ncas-performance-standards-words.txt`, and `music-grades-6-to-8` (`s09.md`, `s11.md`). The unit plan matches the layers above on day span (days 49 to 78, 30 days), kinds (8 understanding, 8 fluency, 10 application, 3 check, 1 respond), all three owned NCAS codes, day 48 readiness check and day 50 retrieval opener, mid-unit (day 64) and end-of-unit (days 68, 76, 77) assessments, Javanese gamelan listening-only and family/18+ leave-out controls (with unclaimed ids named in English and Spanish), kept living-composer candidate on day 54 (Jessie Montgomery, *Strum*, "As of December 2026"), and 45-minute timing. Two FIRMs were found (missing named-revisit note for Jessie Montgomery from Music, grades 3 to 5 Unit 7; unnamed Baroque binary exemplar on the day 76 sitting) and fixed in `s03.md`; `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s03.md:23 | FIRM | alignment | Jessie Montgomery is already studied in `music-grades-3-to-5` Unit 7 (*Starburst*, 2012), so `frame.md` requires naming *Strum* as a revisit of that maker at a new depth. | Added the named-revisit note on line 23 (`named revisit: Music, grades 3 to 5 Unit 7 hears *Starburst*, here *Strum* is studied for layered cyclical ostinati`). |
| s03.md:74 | FIRM | no-device-exemplar | Day 76 sitting item (`MU:Re7.2.C.Ia`, `MU:Pr4.2.C.Ia`) lists generic examples (`e.g., a short Baroque binary dance and a folk/blues cyclical Curio Class score card`) instead of naming concrete legally usable performable exemplars with teacher preparation notes (`frame.md` Devices). | Named Johann Sebastian Bach, *Musette in D*, BWV Anh. 126 (public domain binary dance) and a Curio Class original twelve-bar cyclical score card, with teacher preparation notes for no-device live performance. |
| s03.md:21,148 | SOFT | sources | *Ladrang Pangkur* archive links (`grinnell.edu`, `wesleyan.edu`) and Handy links (`digitalcollections.nypl.org`, `repository.duke.edu`) are institution/collection homepages rather than specific item URLs (gamelan marked for browser check in field 10). | Replace with direct recording/score item URLs during the browser check. |
| s03.md:26 | SOFT | alignment | Discipline words bullet lists 5 words (`form`, `binary`, `cyclical`, `phrase`, `cadence`), omitting `draft` from `frame.md`'s 6-word list. | Add `draft` to the discipline-words bullet when next edited. |
| s03.md:45,51 | SOFT | pacing | Day 50 holds both the 10-minute day 48 readiness reteach (when needed) and the 10-minute Unit 2 retrieval opener, leaving 25 minutes for studying *St. Louis Blues* (matches `days.csv`, tight but workable). | Note the 20-minute opener split explicitly in Section 3.1's day 50 plan so the listening map stays focused. |

Counts: 2 FIRM, 3 SOFT.

For the layer above: none.
For the layers below: Section 3.1 should resolve the direct archive recording URL for *Ladrang Pangkur* (naming the specific Kraton Yogyakarta recording and its rights line), confirm Montgomery's *Strum* page, and write teacher preparation notes for the Bach *Musette in D* and Curio Class cyclical score cards.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `arts.csv` (`mu-g9-read`, `mu-g9-document`), and `ncas-performance-standards-words.txt` (all 3 codes, days 49 to 78, kinds, critique day 65, revision day 66, day 48 readiness check, day 50 retrieval opener, day list verbatim).
- Grade 8 seam (`music-grades-6-to-8/s09.md`, `s11.md`): `mu-g8-read` (day 192) and `mu-g8-document` (day 191) are taught to the depth Unit 3's readiness check leans on.
- Making arc: phrase/cadence/form technique, four works across the Americas, Southeast Asia, and Europe (Handy lyrics not sung, *Ladrang Pangkur* listening only with leave-out, Petzold PD, Montgomery living as of December 2026 and named revisit), step cards withdrawn before checks, no forced singing alone, 45-minute arithmetic (days 65, 76, 77, 78).
- House rules: US spelling, no em dashes, "Curio Class" in full, LF line endings, no "grade 9" for Level 1.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/music-grades-9-to-12/s03.md` line 23: added the named-revisit note for Jessie Montgomery (Music, grades 3 to 5 Unit 7 hears *Starburst*; here *Strum* is studied for layered cyclical ostinati).
2. `docs/courses/music-grades-9-to-12/s03.md` line 74: named Johann Sebastian Bach's *Musette in D*, BWV Anh. 126 (public domain binary dance) and a Curio Class original twelve-bar cyclical score card (with teacher preparation notes for no-device live performance) as the day 76 sitting exemplars.

unitplan.py check: 0 failures on s03.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-9-to-12:3": {"docs/courses/music-grades-9-to-12/s03.md": "03baac02570ae77f"}} -->
