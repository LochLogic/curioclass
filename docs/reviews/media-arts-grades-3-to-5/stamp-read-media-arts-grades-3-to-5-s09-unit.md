STATUS: PASS
Line: unit media-arts-grades-3-to-5 9

Cold contributor read of `docs/courses/media-arts-grades-3-to-5/s09.md` (Unit 9: Selling and telling, days 129 to 144) against `data/progressions/arts.csv` (`ma-g5-read`, `ma-g5-society`, `ma-g4-read`, `ma-g4-society`), `docs/courses/media-arts-grades-3-to-5/frame.md`, `docs/courses/media-arts-grades-3-to-5/scope-and-sequence.md`, `data/plans/media-arts-grades-3-to-5/days.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source pages for both studied works and the Minnesota Digital Library primary source set. The read found 3 FIRM faults (missing frame discipline word `ethics` in field 2, unflagged violent and horror posters on the linked Poster House exhibition page in field 2, and a mismatched artist URL for Daniel Anum Jasper instead of Sowwy in field 10) and 2 SOFT notes. All 3 FIRM faults were fixed in `s09.md`, trimmed cleanly inside the 1600-word cap, and re-verified with `unitplan.py check`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-3-to-5/s09.md:21 | FIRM | layer-alignment | Discipline words listed 5 of the frame's 6 unit words (`tell apart`, `steer`, `advertising`, `history`, `media literacy`), omitting `ethics` (required by `frame.md` Unit 9 and `ma-g5-society`). | Added **ethics** with its ethics card and sentence frame (fixed). |
| docs/courses/media-arts-grades-3-to-5/s09.md:22 | FIRM | sensitivity | Sensitive ground did not warn that the linked Poster House *Baptized by Beefcake* exhibition page also displays violent action and horror posters (*Aliens*, *Ticks*, *Conan*) alongside *House Party*. | Added an explicit teacher rule in Sensitive ground that the teacher opens and shows only *House Party* and never lets students browse the exhibition page (fixed). |
| docs/courses/media-arts-grades-3-to-5/s09.md:119 | FIRM | factual-source | Field 10 listed `https://www.erniewolfegallery.com/artists/d-a-jasper/` (Daniel Anum Jasper's page) under Sowwy's *House Party* instead of Sowwy's own gallery page. | Replaced the URL with `https://erniewolfegallery.com/artists/sowwy` (browser check) (fixed). |
| docs/courses/media-arts-grades-3-to-5/s09.md:29 | SOFT | seam-completeness | Field 3 "Comes back" lists the year 5 checks and Unit 12 warm-up but does not mention the band hand-off to Media Arts, grades 6 to 8, Unit 1 (`ma-g6-read`, `ma-g6-society`). | Optionally add Media Arts, grades 6 to 8, Unit 1 (`ma-g6-read`, `ma-g6-society`) on the next edit. |
| docs/courses/media-arts-grades-3-to-5/s09.md:109 | SOFT | safety-days | Safe use lists "pencils and tools kept away from faces" for days 133, 134, 138, 140 to 142, and 144, though students also write with pencils on days 135 to 137, 139, and 143. | Optionally widen the pencil rule day span to 129 to 144 on the next edit. |

Counts: 3 FIRM, 2 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv` (all 16 day rows verified word for word, 0 diffs), `data/progressions/arts.csv`, and `data/standards/ncas-performance-standards-words.txt`.
- Making arc, carried models (`look-describe-interpret`, `media-ethics-check`, eye-path card, `critique-protocol`), withdrawal before day 143 check, showing minutes (day 142: 5 + 20 + 7 + 4 + 4 = 40), check day minutes (day 143: 4 + 10 + 18 + 3 + 5 slack = 40), and respond day minutes (day 144: 4 + 26 + 6 + 4 = 40).
- All 4 end-of-unit items, look-fors, two-level samples, unseen work exclusions, goal map (days 129 to 142), error register (A to H), retrieval task (day 130), safety rules copied from frame, and English/Spanish family note.
- Live spot-checks of Wikimedia Commons (`File:Golden_Star_Oil_Stoves._(front).jpg`, BPL `10_03_001780a`, `CC BY 2.0`), Minnesota Digital Library (`discrimination-advertising-trade-cards`), Poster House (`baptized-by-beefcake...`, confirming Sowwy's *House Party*, 1990), and web confirmation of Sowwy (Daniel Laryea Sowah, born 1966, Tema, Ghana) and his Ernie Wolfe Gallery URL (`https://erniewolfegallery.com/artists/sowwy`).
- Style rules: 0 em dashes, 0 UK spellings, "Curio Class" in full, no brands in student or family text.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Added **ethics** to Field 2 Discipline words (`s09.md:21`) so all 6 words from `frame.md` Unit 9 are present.
2. Added the exhibition-page warning in Field 2 Sensitive ground (`s09.md:22`) so teachers show only *House Party* and never let students browse the Poster House exhibition page.
3. Replaced the mismatched `d-a-jasper` URL in Field 10 Sources (`s09.md:119`) with `https://erniewolfegallery.com/artists/sowwy` (browser check) and trimmed redundant wording outside fields 4 to 6 to stay within the 1600-word cap.

unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-3-to-5:9": {"docs/courses/media-arts-grades-3-to-5/s09.md": "3413d6b208d35ee2"}} -->
