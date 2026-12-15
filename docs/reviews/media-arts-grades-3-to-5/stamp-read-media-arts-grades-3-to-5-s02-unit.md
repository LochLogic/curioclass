STATUS: PASS
Line: unit media-arts-grades-3-to-5 2

Cold contributor read of `docs/courses/media-arts-grades-3-to-5/s02.md` (Unit 2: Ideas in motion, days 15 to 32) against `docs/courses/media-arts-grades-3-to-5/frame.md`, `scope-and-sequence.md`, `data/plans/media-arts-grades-3-to-5/days.csv`, `data/progressions/arts.csv` (`ma-g3-ideas`, `ma-g3-craft`, `ma-g2-ideas`, `ma-g2-craft`), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source pages for both works studied. The read found 3 FIRM faults (missing place of origin on the zoetrope strip; unsupported plot and production claims plus a non-supporting Wikipedia citation for *La Mort du Gandji*; incomplete safe-use coverage for clear space/surface, spinning/recording days, and pencils away from faces) and 2 SOFT notes. All 3 FIRM faults were fixed in `s02.md`, word count was kept under the 1600-word cap, `unitplan.py check` passes on `s02.md`, and the changed sections were re-read cleanly.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-3-to-5/s02.md:15 | FIRM | works / setting | *Print, Zoetrope Strip, Dog Catching Ball* omitted place of origin (required by APPROACH.md "Works and their settings") and listed only `PD-old-100-1923` without the Creative Commons Public Domain Mark 1.0 shown on the opened Wikimedia Commons page. | Fixed: stated `place unrecorded, held at Cooper Hewitt, New York, United States` and added `PDM 1.0` alongside `PD-old-100-1923` in fields 2 and 10. |
| docs/courses/media-arts-grades-3-to-5/s02.md:16,20,122,124,128,130 | FIRM | fact / source | Claimed *La Mort du Gandji* was "made at the National Film Board of Canada" and showed "frogs facing a monster, ending in the king's downfall and death", none of which was supported by the opened sources (`asifa.net`, `clapnoir.org`), and cited `en.wikipedia.org/wiki/Moustapha_Alassane`, which does not mention the film. | Fixed: removed the non-supporting Wikipedia citation, added the opened MUBI film database page (`https://mubi.com/en/us/films/la-mort-de-gandji`), restricted fields 2, 9, and 10 to facts confirmed on ASIFA, Clap Noir, and MUBI (Niger, 1965, 4-minute animated fable of a toad king and courtiers in an African bush village; title signals the king's death), kept the content note, and marked the full ending pending browser check of the 403 IFFR and Africultures pages. |
| docs/courses/media-arts-grades-3-to-5/s02.md:118 | FIRM | safety | Safe-use paragraph omitted clear table surfaces and walkways (APPROACH.md criterion 9), omitted days 24 to 26 for hand-spun strips/fasteners and days 24 and 28 for recording consent, and omitted the "never near a face" rule for found sticks and pencils (field 5 uses a tapped pencil for sound). | Fixed: added `Clear table surfaces and clear walkways; device cords taped down or none (days 15 to 32)`, expanded recording consent to `days 24 to 32`, expanded `Brass fasteners shown before use; strips spun by hand` to `days 15, 24 to 29, 32`, and added `found sticks and pencils kept away from faces` on sound days (`days 20, 21, 23, 25 to 29, 32`). |
| docs/courses/media-arts-grades-3-to-5/s02.md:19 | SOFT | discipline words | Frame lists six words (`develop, method, test, plan, role, tool handling`); field 2 teaches five in depth, omitting `method` (still within APPROACH.md's 3 to 5). | Optional for section/day writers: weave `method` into day 23's material choices or add a sixth card if desired. |
| docs/courses/media-arts-grades-3-to-5/s02.md:22 | SOFT | carried | Names `storyboard`, `production-roles`, `critique-protocol`, and `media-ethics-check`, but does not mention `look-describe-interpret` used as review on study days 15 and 19. | Optional for section/day writers: note `look-describe-interpret` on study days 15 and 19. |

Counts: 3 FIRM, 2 SOFT.

For the layer above:
- `data/plans/media-arts-grades-3-to-5/days.csv`: Section `2.1` spans 18 days (days 15 to 32), over the 15-day section guideline. If split before section plans are written, a natural break is after day 22 (2.1: days 15 to 22, techniques, works, and crew roles; 2.2: days 23 to 32, planning, testing, making, showing, checks, and respond).
- `docs/courses/media-arts-grades-3-to-5/frame.md` (Unit 2 row and For the lead item 5): Both festival/archive pages for *La Mort du Gandji* (IFFR and Africultures) returned 403 (`browser check`). ASIFA, Clap Noir, and MUBI confirm title, 1965 date, 4-minute length, Nigerien maker, and toad-king allegory, but a browser check of the IFFR/Africultures pages is still needed to confirm the full ending and archive link before day 19 is written.

For the layers below:
- None (no `u02-*.md` section plans exist yet; `unitplan.py check` reported no `u02-*.md` issues).

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv` (days 15 to 32, kinds, codes, goals, notes, seams, retrieval on day 16, showing on day 29, checks on days 30 and 31, respond on day 32).
- Progression rows `ma-g3-ideas`, `ma-g3-craft`, `ma-g2-ideas`, `ma-g2-craft` and NCAS standards words (`MA:Cr1.1.3`, `MA:Cr2.1.3`, `MA:Pr5.1.3a`, `MA:Pr5.1.3b`, `MA:Pr5.1.3c`).
- Live source pages: Wikimedia Commons (`1958-46-1-e`, 200 OK), ASIFA (200 OK), Clap Noir (200 OK), MUBI (200 OK); Cooper Hewitt, IFFR, Africultures confirmed 403 (`browser check`).
- Time arithmetic for showing (day 29: 5 + 21 + 7 + 4 + 3 = 40), check days (day 30: 4 + 5 + 21 + 5 + 5 = 40; day 31: 4 + 10 + 18 + 4 + 4 = 40), rotating look-fors (days 25 to 27: 10 students x 1.5 min = 15 min/day), and respond day (day 32: 4 + 26 + 6 + 4 = 40).
- Formatting: UTF-8, LF line endings, no em dashes, US spelling, "Curio Class" in full, word count under 1600.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Added place of origin (`place unrecorded, held at Cooper Hewitt, New York, United States`) and `PDM 1.0` to *Print, Zoetrope Strip, Dog Catching Ball* (fields 2 and 10).
2. Replaced unsupported plot/production claims and non-supporting Wikipedia citation for *La Mort du Gandji* with verified facts from ASIFA, Clap Noir, and MUBI, keeping the content note and marking the full ending and 403 archive pages for browser check (fields 2, 9, and 10).
3. Added clear surfaces/walkways, expanded day spans for recording consent and hand-spun strips/fasteners, and added the "kept away from faces" rule for found sticks and pencils (field 8), and tightened redundant phrasing in fields 2, 7, 9, and 10 (also labeling day 32's minute breakdown) to stay under the 1600-word cap.

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-3-to-5:2": {"docs/courses/media-arts-grades-3-to-5/s02.md": "7065242081d0f5fe"}} -->
