STATUS: PASS
Line: unit music-grades-9-to-12 04

Read `docs/courses/music-grades-9-to-12/s04.md` cold with `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `data/plans/music-grades-9-to-12/days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, `data/standards/ncas-performance-standards-words.txt`, and `music-grades-6-to-8` (`s10.md`, `s12.md`). The unit plan matches the layers above on day span (days 81 to 116, 36 days), kinds (10 understanding, 7 fluency, 14 application, 3 check, 2 respond), all five owned NCAS codes, day 80 readiness check, day 82 retrieval opener, day 116 Unit 5 readiness check, mid-unit (day 98) and end-of-unit (days 108, 109, 114, 115) assessments, Margaret Bonds's day 81 content note (1963 Birmingham church bombing, spiritual words not sung, no role play, 18+ self-receipt), Louis W. Ballard's listening-and-program-note-only rule (no Quapaw/Cherokee imitation), Caroline Shaw ("As of December 2026: living and active"), kept Asian candidate on day 86 (Toru Takemitsu, *Rain Tree*), and 45-minute timing. One FIRM was found on the day 115 sitting item (unnamed exemplars using "e.g.") and fixed in `s04.md`; `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:91 | FIRM | no-device-exemplar | Day 115 sitting item (`MU:Re8.1.C.Ia`) lists generic examples (`e.g., a short romantic character piece score card and a vocal canon exemplar`) instead of naming the concrete legally usable performable exemplars and teacher preparation notes required by `frame.md` (Devices). | Named two unseen Curio Class original score-card exemplars (a short character-piece score card and a secular two-part vocal canon score card, each played twice or performed live in no-device rooms with teacher preparation notes). |
| s04.md:28 | SOFT | alignment | Discipline words bullet lists 5 words (`interpretation`, `aim`, `genre`, `criteria`, `medium`), omitting `final version` from `frame.md`'s 6-word list. | Add `final version` to the discipline-words bullet when next edited. |
| s04.md:47,53 | SOFT | pacing | Day 82 holds both the 10-minute day 80 readiness reteach (when needed) and the 10-minute Unit 3 retrieval opener, leaving 25 minutes for studying Bonds's *Montgomery Variations* (matches `days.csv`, tight but workable). | Note the 20-minute opener split explicitly in Section 4.1's day 82 plan. |
| s04.md:162 | SOFT | sources | Bonds, Ballard, Shaw, and Takemitsu links are organization/publisher homepages pending browser check. | Replace with direct work/program-note URLs (including confirming "One Sunday in the South" on the archive page) during the browser check noted in field 10. |

Counts: 1 FIRM, 3 SOFT.

For the layer above: none.
For the layers below: Note for Level 3 (`docs/courses/music-grades-9-to-12/s14.md`): Unit 14 studies Toru Takemitsu's *November Steps* (1967), a different work from *Rain Tree* (1981) kept here; `s14.md` should note Takemitsu as a revisit at a new depth when Level 3 is read. Section 4.1 should complete the browser checks on Bonds, Ballard (with Quapaw and Cherokee Nation pages), Shaw, and Takemitsu, and write teacher preparation notes for the two day 115 Curio Class sitting score cards.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `arts.csv` (`mu-g9-express`, `mu-g9-revise`), and `ncas-performance-standards-words.txt` (all 5 codes, days 81 to 116, kinds, critique day 101, revision day 102, day 80 readiness check, day 82 retrieval opener, day 116 Unit 5 readiness check, day list verbatim).
- Grade 8 seam (`music-grades-6-to-8/s10.md`, `s12.md`): `mu-g8-express` (day 166) and `mu-g8-revise` (day 189) are taught to the depth Unit 4's readiness check leans on.
- Making arc: triad/I-IV-V/expression-marking technique, four works (Bonds with day 81 content note, Ballard listening/program note only, Shaw living as of December 2026, Takemitsu *Rain Tree* kept candidate day 86), step cards withdrawn before checks, no forced singing alone, 45-minute arithmetic (days 99, 108, 115, 116).
- House rules: US spelling, no em dashes, "Curio Class" in full, LF line endings, no "grade 9" for Level 1.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/music-grades-9-to-12/s04.md` line 91: named two unseen Curio Class original score-card exemplars (a short character-piece score card and a secular two-part vocal canon score card, with teacher preparation notes for no-device live performance) for the day 115 sitting.

unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-9-to-12:4": {"docs/courses/music-grades-9-to-12/s04.md": "b133a912136d5e02"}} -->
