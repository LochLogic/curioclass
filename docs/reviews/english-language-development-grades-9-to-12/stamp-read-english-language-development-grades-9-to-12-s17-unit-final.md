STATUS: FAIL
Line: unit english-language-development-grades-9-to-12 17

I read docs/courses/english-language-development-grades-9-to-12/s17.md in full, with its data facts. I checked it against the frame's unit 17 row and the host table lines for e10-w-informative, e10-sl-presentation, e10-ri-unfolding-ideas, e10-l-syntax-style and e10-sl-seminar, the scope's unit 17 section and grade 10 checks, days.csv days 279 to 300 (and 308, 318 to 320, 338), progression rows g10-la-inform and g10-si-inform with one hop, and ela-texts.csv rows g10-u6-01, g10-u6-03 and g10-u7-01 to g10-u7-04. The day list, kinds (6/4/9/2/1), SI days, the If-later swap (founding texts to 287, sea-level sources from 288), retrieval on 280, practice that returns on 286, the 5 and 6 frame off after 285, the 3 and 4 frame and the 1 and 2 cloze off on 297, the change of audience on 293 and the self-check on 297 all match. I checked the verbatim source lines on the web: the National Park Service coastal dunes sentence ("much-needed protection ... against severe wave, wind, and storm events"), the geological survey's first sentence and its overtopping result, and the city's 05/09/2024 notice (elevate the Battery wharf, rising seas, tidal flooding and low-level coastal storms, ferry use, accessibility, historic resources). The *Dune Dispatch* source text appears nowhere else in docs/ or data/. As found, the read had one FIRM, a timing fault on day 293. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s17.md:16 | FIRM | time | Day 293 gives 30 briefings × 30 seconds = 15 minutes with no handovers. With about 5 seconds per handover the briefings take 17.5 minutes, so 5 + 17.5 + 17 + 8 = 47.5, more than 45. | Now: "30 seated briefings × 30 seconds plus handovers = 18, 14 for newsletter writing" (5+18+14+8 = 45). Fixed. |
| s17.md:71-72 | SOFT | item | Items 1 and 2 each hold two asks (1a and 1b, 2a and 2b). | Number them as separate items. |
| s17.md:16 | SOFT | wording | "Allow eight minutes per writer on 296 and again on 297" is unclear. It reads as peer reading in pairs, but 297 is the self-check day. | "On 296 partners read each other's work for 8 minutes each; on 297 the 8 minutes go to the self-check revision." |
| s17.md:47 | SOFT | wording | The day 283 retrieval (e10-sl-seminar) sits under the "(days.csv)" column header, but days.csv's retrieves column does not name it. The frame does name it. | Relabel the column "The row and task". |
| s17.md:32 | SOFT | where it sits | "Unit 18 weighs conflicting interpretations from 301." The actual return of g10-la-inform is the three-minute practice on 308. | "Unit 18 returns the synthesis form for three minutes on 308." |
| s17.md:162 | SOFT | sources | "Avoid its inconsistent conversion" does not say which conversion. | Name the figure and the page. |

Counts: 1 FIRM, 5 SOFT.

For the layer above: none.
For the layers below: no section plan u17-*.md exists yet. ELA grade 10's g10-u7-04 (the news piece) is still to write. s17's two proposed paragraphs on the Battery wharf, held to page 1 of the city notice, should be agreed with the ELA writer before day 288.

Late leans:
- g10-la-inform on ela:e10-w-informative (ELA grade 10 unit 7, week 26, overlap): (d) stands. ELD's own model carries days 279 to 287 on unit 6 texts already read, and the pairing starts on 288 (week 26), as the frame sets.

Checked:
- Day list against days.csv. unitplan.py PASS.
- Frame row 17, scope section, progression frames per level and withdrawal days.
- Retrieval minutes on 280: 3+10+4+10+13+5 = 45.
- End test keys and samples at three entry points; timing on 298 (8+36+1) and 299 (2+24+17+2); marking 90 minutes; respond 4+32+7+2 = 45.
- Anthony's "women as well as men" and the preamble's "secure". Spanish false friend *actual*; *mientras que*.
- Family note in English and Spanish; disclosure steps; no flood-risk prompts; the Declaration's slur excluded.
- APPROACH fields 2 to 10.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s17.md field 2, day 293 minutes: the briefings now have handovers budgeted (18 minutes) and the writing is cut to 14.
unitplan.py check: 0 failures on s17.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-9-to-12:17": {"docs/courses/english-language-development-grades-9-to-12/s17.md": "2581ba07c40835a3"}} -->
