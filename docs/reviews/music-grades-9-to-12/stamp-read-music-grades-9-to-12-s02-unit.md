STATUS: PASS
Line: unit music-grades-9-to-12 02

Read `docs/courses/music-grades-9-to-12/s02.md` cold with `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `data/plans/music-grades-9-to-12/days.csv`, `data/progressions/arts.csv`, `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, `docs/agents/lenses/arts.md`, `docs/courses/UNIT-PLAN.md`, `data/standards/ncas-performance-standards-words.txt`, and `music-grades-6-to-8` (`s10.md`, `s11.md`). The unit plan matches the layers above on day span (days 13 to 48, 36 days), kinds (13 understanding, 8 fluency, 11 application, 2 check, 2 respond), all five owned NCAS codes, day 12 readiness check and day 48 Unit 3 readiness check, mid-unit (day 32) and end-of-unit (days 42, 44, 47) assessments, `MU:Cn10.0.C.Ia` invented-listener option, kept African candidate on day 41 (Akin Euba, *Scenes from Traditional Life*), living-composer date for Gabriela Lena Frank ("As of December 2026"), and 45-minute timing. One FIRM was found on the day 47 sitting item (using generic "e.g." collections instead of naming the concrete performable public domain exemplars with teacher preparation notes) and fixed in `s02.md`; `unitplan.py check` passes with 0 failures.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:79 | FIRM | no-device-exemplar | Day 47 sitting item (`MU:Pr4.1.C.Ia`) lists generic examples (`e.g., short Schumann *Album for the Young* or Grieg *Lyric Pieces* score cards`) instead of naming the concrete legally usable performable exemplars and teacher preparation notes required by `frame.md` (Devices). | Named two specific public domain score-card exemplars: Robert Schumann, *Album for the Young*, Op. 68, No. 1 "Melody", and Edvard Grieg, *Lyric Pieces*, Op. 12, No. 1 "Arietta", with teacher preparation notes for no-device live performance. |
| s02.md:28 | SOFT | alignment | Discipline words bullet lists 5 words (`motif`, `mood`, `passage`, `model`, `aim`), omitting `image` from `frame.md`'s 6-word list. | Add `image` to the discipline-words bullet when next edited. |
| s02.md:82 | SOFT | assessment-samples | Samples at two levels illustrate `MU:Pr4.1.C.Ia`, `MU:Re7.1.C.Ia`, and `MU:Cr2.1.C.Ia` but do not include explicit Meets/Not yet sentences for `MU:Cn10.0.C.Ia` (invented/own listener) or `MU:Cr1.1.C.Ia` (idea-bank note). | Add one clause each for the log tastes/invented-listener sentence and the idea-bank note in the Meets/Not yet samples. |
| s02.md:103 | SOFT | wording | Goal map day 27 says "Timed-free whole-class listening-and-point round". | Change "Timed-free" to "Untimed". |
| s02.md:151 | SOFT | sources | Miyagi (`komuso.com`) and Euba (`africandiasporamusicproject.org`) links are site homepages pending browser check. | Replace with direct work/composer archive URLs during the browser check noted in field 10. |

Counts: 1 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: Note for Level 3 (`docs/courses/music-grades-9-to-12/s12.md`, day 355): Akin Euba's *Scenes from Traditional Life* (1970) is kept here in Level 1 Unit 2 (matching "an image or story"); `s12.md` currently also lists the same work and should select a different African abstract/extended work when Level 3 is read so no work repeats inside the course. Section 2.1 should also complete the browser checks for Miyagi, Frank, and Euba and prepare teacher performance notes for the Schumann and Grieg score cards.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `arts.csv` (`mu-g9-choose`, `mu-g9-invent`), and `ncas-performance-standards-words.txt` (all 5 `.Ia` codes, days 13 to 48, kinds, critique day 39, revision day 40, day 12 readiness check, day 48 Unit 3 readiness check, day list verbatim).
- Grade 8 seam (`music-grades-6-to-8/s10.md`, `s11.md`): `mu-g8-choose` (day 165) and `mu-g8-invent` (day 191) are taught to the depth Unit 2's readiness check leans on.
- Making arc: four-step motif/register/timbre technique, four works across four regions (Mussorgsky, Miyagi, Frank living as of December 2026, Euba kept candidate day 41), step cards withdrawn before checks, `MU:Cn10.0.C.Ia` invented-listener option present across fields 2, 5, 9, and goal map, no forced singing alone, 45-minute arithmetic (days 33, 39, 47, 48).
- House rules: US spelling, no em dashes, "Curio Class" in full, LF line endings, no "grade 9" for Level 1.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. `docs/courses/music-grades-9-to-12/s02.md` line 79: named Robert Schumann's *Album for the Young*, Op. 68, No. 1 "Melody", and Edvard Grieg's *Lyric Pieces*, Op. 12, No. 1 "Arietta", as the two concrete unseen public domain score-card exemplars (with teacher preparation notes for no-device live performance) for the day 47 sitting.

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:music-grades-9-to-12:2": {"docs/courses/music-grades-9-to-12/s02.md": "7b91c708f1fad66b"}} -->
