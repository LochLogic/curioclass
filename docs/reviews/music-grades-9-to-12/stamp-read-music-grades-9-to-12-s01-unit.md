STATUS: PASS
Line: unit music-grades-9-to-12 01

Read `docs/courses/music-grades-9-to-12/s01.md` cold with `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `data/plans/music-grades-9-to-12/days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, and `music-grades-6-to-8` grade 8 unit plans (`s09.md` to `s12.md`). The unit plan aligns with the layers above on day span (days 1 to 12, 12 days), kinds (7 understanding, 4 fluency, 1 check), bridge status (no claimed NCAS ids, 7.5 percent of Level 1), day 1 readiness look and day 12 Unit 2 readiness check, safe use, and verbatim day list. One FIRM was found on the day 12 bridge-record chord item (reusing studied *Maple Leaf Rag* without specifying an unseen passage and combining two asks against `days.csv`) and fixed directly in `s01.md`; `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:50 | FIRM | assessment-item | Day 12 third bridge-record item reuses studied *Maple Leaf Rag* (read on days 8 and 9) without specifying an unseen passage and combines two asks (chord numeral plus form landmark) when `days.csv` day 12 asks only for a chord named. | Replaced with an unseen four-bar Curio Class original chord score card (performed live in no-device rooms with teacher preparation notes) asking to label one boxed I, IV, or V chord; aligned look-for 4 on line 52 and the check summary on line 54. |
| s01.md:19 | SOFT | alignment | Discipline words bullet lists 5 words (`staff`, `meter`, `beat`, `solfege`, `chord`), omitting `clef` from `frame.md`'s 6-word list (though taught on day 2). | Add `clef` (and optionally `key signature` from day 6) to the discipline-words bullet when next edited. |
| s01.md:54 | SOFT | pacing | Day 12 rotating pair sight-singing fits inside 30 minutes (e.g., 6 groups of 5 at 2 minutes each while others complete the chord sheet), but the rotation math is not stated explicitly. | State the small-group/pair rotation arithmetic explicitly in the check paragraph. |
| s01.md:62 | SOFT | wording | Goal map day 3 says "timed-free naming strip". | Change "timed-free" to "untimed". |
| s01.md:103 | SOFT | sources | Library of Congress source gives the homepage URL (`https://www.loc.gov/`) rather than the specific *Maple Leaf Rag* item page. | Replace with the direct Library of Congress item URL when section 1.1 is built. |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: Section 1.1 should write the unseen four-bar Curio Class original chord score card (with teacher preparation notes for no-device rooms) and the direct Library of Congress item URL for *Maple Leaf Rag*.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, and `days.csv` (days 1 to 12, kinds, bridge status, day 1 readiness look, day 12 unscored bridge record and Unit 2 readiness check, day list verbatim).
- Making arc: four-step notation/rhythm/solfege/chord technique, Scott Joplin *Maple Leaf Rag* (1899, US PD, named revisit from Music K to 2) and Curio Class originals, step cards withdrawn day 10 before day 12 check, no forced singing alone, 45-minute arithmetic.
- Field 4 readiness items covering all eight grade 8 rows (`mu-g8-*`) and grade 8 seam in `music-grades-6-to-8` (`s09.md` to `s12.md`); field 5 items, look-fors, two sample answers, and goal map; field 8 safe use; field 9 English/Spanish family note with 18+ rule; house rules (US spelling, no em dashes, "Curio Class" in full, LF line endings, no "grade 9" for Level 1).

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/music-grades-9-to-12/s01.md` lines 50, 52, 54: replaced the day 12 chord/landmark item on studied *Maple Leaf Rag* with a single-ask chord-naming item on an unseen four-bar Curio Class original chord score card (with teacher preparation notes for no-device live performance) and aligned look-for 4 and the check description.

unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-9-to-12:1": {"docs/courses/music-grades-9-to-12/s01.md": "1b6337ff4e5f0a2c"}} -->
