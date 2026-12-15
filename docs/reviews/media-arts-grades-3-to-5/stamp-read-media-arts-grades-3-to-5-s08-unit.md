STATUS: PASS
Line: unit media-arts-grades-3-to-5 8

Cold contributor read of `docs/courses/media-arts-grades-3-to-5/s08.md` (Unit 8: Show it to the school, days 113 to 126) against `data/progressions/arts.csv` (`ma-g4-present`, `ma-g4-sources` and one hop to grade 3 and grade 5), `docs/courses/media-arts-grades-3-to-5/frame.md`, `scope-and-sequence.md`, `data/plans/media-arts-grades-3-to-5/days.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source pages for both works studied. The read found 2 FIRM faults (one 403 URL cited without "browser check" and four writing days omitted from the pencil-away-from-faces safety rule) and 3 SOFT notes. Both FIRM faults were fixed in `s08.md`, `unitplan.py check` passes with 0 failures on `s08.md`, and the unit is ready for final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-3-to-5/s08.md:16,127 | FIRM | source | `https://torontobiennial.org/artist/skawennati/` returns HTTP 403 on an automated read, so citing it without "browser check" violates the source-check rule. | Marked `torontobiennial.org/artist/skawennati/` as `browser check` in Fields 2 and 10 while keeping the opened `skawennati.com/bio/` (200 OK) page; fixed. |
| docs/courses/media-arts-grades-3-to-5/s08.md:117 | FIRM | safety | `found sticks and pencils kept away from faces (114, 117, 118, 120 to 126)` omitted days 113, 115, 116, and 119, when students hold pencils for written exits and cards. | Expanded the rule's day span to `(113 to 126)` so every day pencils are in children's hands is listed; fixed. |
| docs/courses/media-arts-grades-3-to-5/s08.md:17 | SOFT | range | Year 4 range line lists Ethiopia, Japan, United States, and Mexico beside France and Canada, omitting Belgium (Plateau, Unit 6). | Add Belgium to the Year 4 range list on next edit. |
| docs/courses/media-arts-grades-3-to-5/s08.md:23 | SOFT | clarity | `Carried` says `screening-plan` is withdrawn day 123 and `source-log` day 121, the same days students finish their own kept cards. | Clarify that the teacher model or step card is withdrawn while students finish their own kept cards from memory. |
| docs/courses/media-arts-grades-3-to-5/s08.md:112 | SOFT | clarity | Day 126 respond minutes are written `4 + 24 + 8 + 4` without labels for each block. | Label the four blocks (for example set-up 4, groups 24, portfolio reflection 8, clean-up 4) in section 8.1. |

Counts: 2 FIRM, 3 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Day span (113 to 126, 14 course days, section 8.1), kinds (5 understanding, 6 application, 2 check, 1 respond), goals, codes, and Day list match `days.csv` word for word.
- All five NCAS grade 4 codes (`MA:Pr4.1.4`, `MA:Pr6.1.4a`, `MA:Pr6.1.4b`, `MA:Cn10.1.4a`, `MA:Cn10.1.4b`) are taught before assessment, mapped to Field 5 items and look-fors, and paired with two-level samples and a 1-to-1 Error register (A to J).
- Time arithmetic holds inside 40 minutes for day 124 (5 + 24 + 5 + 4 + 2 slack = 40), day 125 (4 + 10 + 18 + 3 + 5 slack = 40, with 5-minute self-check during table turns), and day 126 (4 + 24 + 8 + 4 = 40).
- Live source pages verified (200 OK): `jeanpainleve.org/seahorse` (1934, 16 min, Darius Milhaud, all rights reserved -> described and linked), `jeanpainleve.org/chronology`, `cyberpowwow.net/about.html` (1997 to 2004, Gathering Sites, described and linked), `cyberpowwow.net/gallery.html`, `skawennati.com/bio/`, `korkahnawake.org/about`. `torontobiennial.org/artist/skawennati/` returned 403 and is marked `browser check`.
- Cn10 public/invented options, no online access in class, family yes and chosen name, 18-or-older rule, English and Spanish family notes, health steps, and frame safety rules all verified.
- UTF-8, LF line endings, no em dashes, US spelling, "Curio Class" in full, no product or company names, word count under the 1600-word cap.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. Marked `torontobiennial.org/artist/skawennati/` as `browser check` in Fields 2 and 10 (lines 16 and 127) and trimmed redundant wording to stay under the 1600-word cap.
2. Expanded the pencil-away-from-faces safety clause in Field 8 (line 117) from `(114, 117, 118, 120 to 126)` to `(113 to 126)`.
unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-3-to-5:8": {"docs/courses/media-arts-grades-3-to-5/s08.md": "291a04685de0df59"}} -->
