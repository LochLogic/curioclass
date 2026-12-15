STATUS: PASS
Line: unit media-arts-grades-3-to-5 12

Read `docs/courses/media-arts-grades-3-to-5/s12.md` cold via `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `days.csv` (days 177 to 190), `data/progressions/arts.csv` (`ma-g4-present`, `ma-g4-sources`, `ma-g5-present`, `ma-g5-sources`, `ma-g6-present`, `ma-g6-sources`), `docs/courses/arts/APPROACH.md`, `docs/courses/arts/STANDARD.md`, and `docs/agents/lenses/arts.md`, and verified all three specific public domain work item pages live. The read found 4 FIRM faults (Field 2 `MA:Pr6.1.5a` omitting "recorded take" from the frame's format pair, Field 8 dropping the frame's exact "sound at a comfortable level" wording and day 184, Field 8 omitting days 177 and 179 from the pencils-away-from-faces range, and Field 10 linking the HTTP 403 Library of Congress HTML page instead of the opened `?fo=json` record) and 0 SOFT issues; all 4 FIRM faults were fixed in `s12.md` and re-verified cleanly.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/media-arts-grades-3-to-5/s12.md:12 | FIRM | alignment | `MA:Pr6.1.5a` summarized formats as `(live box frame or printed sheet)`, dropping "recorded take" named in `frame.md` and `days.csv` day 183. | Restored `(live box frame against recorded take or printed sheet)`. |
| docs/courses/media-arts-grades-3-to-5/s12.md:121 | FIRM | safety | Safe use omitted the frame's exact phrase `sound at a comfortable level` and missed day 184 in the audio day range. | Restored `; sound at a comfortable level` and updated the range to `(179, 180, 182, 184 to 190)`. |
| docs/courses/media-arts-grades-3-to-5/s12.md:121 | FIRM | safety | Pencils-away-from-faces listed `(178, 180 to 190)`, omitting days 177 and 179 where students write exit lines with pencils. | Expanded the day range to `(177 to 190)`. |
| docs/courses/media-arts-grades-3-to-5/s12.md:129 | FIRM | source | Cited `https://www.loc.gov/pictures/item/2003656157/` which returned HTTP 403 on HTML fetch, whereas `?fo=json` returned HTTP 200 alongside Art Institute of Chicago's HTTP 200 item page. | Changed the Library of Congress URL to the verified `?fo=json` endpoint `https://www.loc.gov/pictures/item/2003656157/?fo=json`. |

Counts: 4 FIRM, 0 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Day span (177 to 190), kinds, codes, Day list word-for-word match with `days.csv`, day 178 retrieval (`ma-g4-present`, `ma-g4-sources`), and day 184 same-year warm-up (`ma-g5-make`, `ma-g5-society`).
- Making arc (newscast production, interviews, voice-over, clock-minute hand-offs), three specific public domain works picked free of stereotypes, calaveras, crimes, executions, war, and disaster (*Dianshizhai Pictorial* "Launching the Railway" 1884 via MIT Visualizing Cultures / Yale scan, Posada *El último despedimento al relox de Catedral de México* 1905 via Art Institute of Chicago and LoC JSON, and *New York World's Fair, 1964/03/02* via Internet Archive / NARA) with every URL verified HTTP 200 today.
- Showing and check timing: day 188 (5 + 24 + 5 + 4 + 2 = 40 min), day 189 (4 + 10 + 18 + 3 + 5 = 40 min, self-check 5 while waiting), day 190 respond and portfolio (4 + 22 + 10 + 4 = 40 min), five look-fors, two-level samples, error letters A to J, and Goal map (days 177 to 187).
- Both Cn10 ids (`MA:Cn10.1.5a`, `MA:Cn10.1.5b`) with public and invented options marked the same, off-camera roles and printed news sheet leave-out line, consenting school adults only, all frame safety rules word for word across days 177 to 190, English and Spanish family note with 18+ consent and unclaimed ids, no commercial product or company names in student/teacher/family prose, and `APPROACH.md` compliance.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Restored "recorded take" in Field 2 `MA:Pr6.1.5a` (line 12).
2. Restored `sound at a comfortable level` and day 184 in Field 8 (line 121).
3. Expanded the pencils-away-from-faces range in Field 8 (line 121) to `(177 to 190)`.
4. Updated the Library of Congress Posada URL in Field 10 (line 129) to the verified `?fo=json` record.
unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-3-to-5:12": {"docs/courses/media-arts-grades-3-to-5/s12.md": "3a16c846493d5669"}} -->
