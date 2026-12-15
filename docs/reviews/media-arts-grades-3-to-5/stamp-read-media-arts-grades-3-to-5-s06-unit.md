STATUS: PASS
Line: unit media-arts-grades-3-to-5 6

Cold contributor read of `docs/courses/media-arts-grades-3-to-5/s06.md` (Unit 6: Design it, test it, days 79 to 96) against `docs/courses/media-arts-grades-3-to-5/frame.md`, `scope-and-sequence.md`, `data/plans/media-arts-grades-3-to-5/days.csv`, `data/progressions/arts.csv` (`ma-g4-ideas`, `ma-g4-craft`, `ma-g3-ideas`, `ma-g3-craft`, `ma-g5-ideas`, `ma-g5-craft`), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source pages for Joseph Plateau's phenakistiscope disc and Noburō Ōfuji's *Mikanbune*. The plan had 3 FIRM findings (a `days.csv` code-day mismatch on day 92, a missing frame discipline word `equipment`, and omitted hands-on days in Field 8's safe-use lines) and 5 SOFT notes. All 3 FIRM findings (and one co-located SOFT on line 11) were fixed in `s06.md` and re-checked; `unitplan.py check` passes with 0 failures on `s06.md`. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `s06.md:12` | FIRM | agreement with days.csv | `MA:Pr5.1.4a` listed `making 89 to 93`, but `days.csv` day 92 does not carry `MA:Pr5.1.4a` in its `Codes` column (though its goal finishes the role record and runs rotating look-for day 3 of 3). | Changed to `making 89 to 91, 93; record 92` and noted day 92's omitted code under "For the layer above". (fixed) |
| `s06.md:19` | FIRM | agreement with frame | Field 2 `Discipline words` listed 5 of the frame's 6 words for Unit 6, omitting `equipment` (listed in `frame.md` Unit 6 `Words:` and `arts.csv` `ma-g4-craft`). | Added `**equipment** (stand card: "Our equipment is set for ___.");` to Field 2 and trimmed 20 redundant words across lines 11, 12, 17, 19, 129 to stay under the 1600-word cap. (fixed) |
| `s06.md:118` | FIRM | safety (Settled list) | Field 8 `Safe use` omitted hands-on days where risks are in students' hands: day 89 for flashlights, spinning discs, and brass fasteners (Making 1 build and test shot); day 93 for spinning discs and hand-washing; days 83 and 84 for blunt-tip scissors and non-toxic supplies (mockups/figures); days 87 and 88 for hand-washing after found objects; day 86 for capture-frame consent; and days 79, 81, 83, 84, 86, 94, 95 for pencils away from faces. | Updated day spans in Field 8 `Safe use` to cover every day each hazard is in students' hands (`80, 82, 86 to 96`; `86, 89 to 92, 96`; `79, 80, 82 to 85, 89 to 92, 96`; `80, 82 to 85, 87 to 93, 96`; `79 to 96`; `79, 86, 89 to 93, 96`). (fixed) |
| `s06.md:11` | SOFT | wording | `Teaching moves` listed `self-check` inside `(89 to 93)`, though self-checks run on days 94 and 95. | Removed `, and self-check` from the `(89 to 93)` clause while trimming to fit the word cap. (fixed) |
| `s06.md:22` | SOFT | models carried | `look-describe-interpret` (used on work-study days 79 and 81 per `frame.md` Models carried) is noted in Field 3 (`Builds on`) rather than Field 2 (`Carried`). | Section writer can keep `look-describe-interpret` visible on days 79 and 81. |
| `s06.md:113` | SOFT | clarity | Day 96 respond breakdown (`4 + 26 + 6 + 4`) does not label each segment (set-up, groups, clean-up, slack), and `Met students test replacement moves` omits `in pairs from the written move` from `days.csv`. | Section writer should label the four segments and keep pair work from the written move on day 96. |
| `s06.md:128` | SOFT | media source | Plateau's Wikimedia Commons link points to an animated GIF (`Phenakistiscope_Snakes_16_sections_-_animated.gif`) while the plan instructs printing still frames. | Section writer should extract still frames or link a static disc scan so no animated GIF flashes on screen. |
| `s06.md:3` | SOFT | header | Skeleton-generated header says `school days 37 to 79` (year 4 school days) while the Day list shows band school days `197 to 239` (197 - 160 = 37, 239 - 160 = 79). | No edit needed; noted for clarity. |

Counts: 3 FIRM, 5 SOFT.

For the layer above:
- `data/plans/media-arts-grades-3-to-5/days.csv` day 92: the goal says "the storyboard and role record finished" and the note runs "Rotating look-for, making day 3 of 3" (which covers `MA:Pr5.1.4a` and `MA:Pr5.1.4c` per day 90's note), but `MA:Pr5.1.4a` is omitted from day 92's `codes` column (`MA:Pr5.1.4b; MA:Pr5.1.4c; MA:Cr1.1.4`). Consider adding `MA:Pr5.1.4a` to day 92's `codes` column in a future layer-above pass.

For the layers below:
- Section 6.1 writer: keep `look-describe-interpret` explicit on work-study days 79 and 81; label the 4 + 26 + 6 + 4 respond-day minutes and pair work from the written move on day 96; print still frames (never play an animated GIF) for Plateau's disc; watch *Mikanbune* on the NFAJ page for any flashing before classroom playback.

Checked:
- Exact agreement of Day list table against `days.csv` days 79 to 96 (0 mismatches).
- Agreement with `frame.md` Unit 6 row, Seams, Models carried, Safety, Sensitivity, Course-level checks, and `scope-and-sequence.md` Unit 6 section.
- Standards coverage (`MA:Cr1.1.4`, `MA:Cr2.1.4`, `MA:Pr5.1.4a`, `MA:Pr5.1.4b`, `MA:Pr5.1.4c`) against `ncas-performance-standards-words.txt` and `arts.csv` (`ma-g4-ideas`, `ma-g4-craft`).
- Live web spot-check of both studied works: Joseph Plateau, *Phenakistiscope (Snakes, 16 sections)* (1833, 24 cm, Ackermann & Co., Cinémathèque française `AP-94-212`, Wikimedia Commons public domain) and Noburō Ōfuji, *Mikanbune* (*A Ship of Oranges*, 1927, surviving 1931 9.5mm 6-minute print, Kinokuniya Bunzaemon and Wind God plot ending in celebration and *kappore* dance, NFAJ `https://animation.filmarchives.jp/en/works/view/86030`).
- Time arithmetic for day 93 showing (5 + 21 + 7 + 4 + 3 = 40), day 94 check (4 + 5 + 21 + 5 + 5 = 40), day 95 check (4 + 10 + 18 + 4 + 4 = 40), day 96 respond (4 + 26 + 6 + 4 = 40), and day 80 opener/retrieval fit.
- Field 6 error register (A to J) mapped 1-to-1 to Field 5 wrong answers; Field 9 English and Spanish family notes (original work dates, 18+ self-consent, all 5 unclaimed ids); UTF-8, LF line endings, no em dashes, US spelling.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. `s06.md:12`: Aligned `MA:Pr5.1.4a` day list to `days.csv` (`making 89 to 91, 93; record 92`) and logged day 92's omitted code for the layer above.
2. `s06.md:19`: Added the frame's 6th discipline word `equipment` with its card and sentence frame, trimming 20 redundant words across lines 11, 12, 17, 19, 129 to keep the unit under the 1600-word cap.
3. `s06.md:118`: Added all missing hands-on days to Field 8's safe-use lines (days 83, 84, 86, 87, 88, 89, 93, and full 79 to 96 for pencils away from faces).

unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-3-to-5:6": {"docs/courses/media-arts-grades-3-to-5/s06.md": "04f913792e6bd406"}} -->
