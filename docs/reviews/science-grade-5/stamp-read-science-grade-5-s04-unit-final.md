STATUS: PASS
Line: unit science-grade-5 04 (trusted final read)

Read docs/courses/science-grade-5/s04.md in full, cold, against the frame's unit 4 row, the frame's seams, models, cross-subject and course-level check lines, the scope and sequence's unit 4 section, earlier-row table, coverage rows and materials lines, days.csv days 61 to 84, and progression rows s5-gravity-down, s5-shadows-sky and s5-star-brightness. As found, the storyline, models, exits and the end-of-unit assessment were sound and the numbers checked out: the bar counts, the light readings dropping to a quarter at double distance and a ninth at triple, the daylight complements, point totals of 36 with 32 of them (89 percent) needing a practice with an idea, and 45 minutes on every day. The read found four FIRM faults: a mechanical kind count that does not match days.csv, a leftover earlier-row line that calls readiness day 61 a retrieval, a monthly shadow timing rule that overrides the frame's choice of method, and a missing frame safety control for the dimmed-light days. All four are fixed. Verdict as found: FAIL; after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:5 | FIRM | mechanical field vs data | "Days by kind: understanding 7, ... application 7" but days.csv gives understanding 8 (62, 63, 67, 71, 72, 73, 75, 77) and application 6 (64, 65, 68, 69, 70, 76) | "understanding 8, fluency 3, application 6" (done) |
| s04.md:45 (old) | FIRM | contradicts days.csv / self | Leftover one-row earlier-row table with no header, listing only s1-daylight-seasons as "readiness check, day 61; retrieval, day 61"; day 61 is readiness, not retrieval. The generated table is empty in every other unit | Deleted the stray row (done) |
| s04.md:108 | FIRM | contradicts frame, scope, days.csv | "Monthly readings use the same stick, location and standard-clock time" requires the clock method. The frame and scope allow either solar noon or the clock method, labeled and kept for the whole series, and day 68 says "the series' labeled timing method" | "use the same stick, location and the series' labeled timing method (local apparent solar noon, or a fixed standard-clock time adjusted an hour where daylight saving applies); retain dates and the method label" (done) |
| s04.md:168 | FIRM | safety control missing | Frame row 4 and days.csv 75 and 76 require "Set both positions before dimming" and keeping viewers stationary; field 8 left both out | Added "Set both positions before dimming; viewers stay stationary." to the days 75, 76 row (done) |
| s04.md:108 | SOFT | fidelity to frame | Frame's scale picture has the sun as a grain of sand. Here the grain marks Earth's position, "sizes not to scale" (this follows the day 77 note). At 1 cm per Earth-sun distance the sun would be about 0.09 mm, a fine sand grain, so the frame's picture is true to scale | Consider letting the grain stand for the sun, as the frame does |
| s04.md:157 | SOFT | cost | "about $30" while the scope estimates $10 added for unit 4 (flashlights and cord 8, paper 2) | "about $10 added, within the $30 allowance" |
| s04.md:96 | SOFT | data realism | Day 68 exit puts 10:00 and 14:00 shadows due west and east with a north noon shadow; at northern midlatitudes in the unit's winter weeks they point roughly northwest and northeast (Q1 and day 78 do this correctly) | Use "northwest" and "northeast" |
| s04.md:100 | SOFT | one ask | Day 72 exit hides a planted record-versus-locator conflict inside a question about spin alone: two asks | Split, or state the conflict as the task |
| s04.md:93 | SOFT | new case | Day 65 exit repeats the right-edge, leftward-fall case of days 62 and 64 | Use a bottom or left site |
| s04.md:138-139 | SOFT | sources | Error register rows B and C cite "From memory" | "source to check" |

Counts: 4 FIRM, 6 SOFT.

For the layer above: none (optional: frame row 4's grain-of-sand picture and the days.csv day 77 note "sizes not to scale" frame the model differently; the owner may want to pick one).
For the layers below: per-day part minutes in s04's exit table differ from the days.csv "Parts:" notes on several days (for example day 64: 4, 7, 20, 7, 4, 3 in s04 against 10, 7, 14, 7, 4, 3 in the note; day 72: four fresh-evidence minutes against six). Day 81: s04 gives 5, 20, 20 against the note's 5, 20, 15, 5 ("Earlier Earth review"). Day 70 note's D70 table (9, 15, 13 hours) is the practice set, separate from the exit's 12, 14, 12; fine, but sections should keep them apart.

Checked:
- Day span, sections, kinds, goals, codes, assessed days 79 and 80, respond day 81, readiness day 61, support inside day 63, retrievals on days 62 and 75, against days.csv and the scope
- Seams, handoffs, models carried, cross-subject bridges (bar graphs, travel times, no number over 1,000,000, W.5.1)
- Safety against frame row 4, the course safety line and the days.csv safety column
- Every exit and assessment item: one ask, new case, kind; data arithmetic, point totals, minutes; error letters
- Facts: inverse-square readings, nearest star about 4.2 to 4.4 light-years, 1 cm per Earth-sun distance putting the nearest star about 2.7 km away, daylight values, moon's monthly return
- unitplan.py check

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Line 5: Days by kind corrected to understanding 8, application 6.
2. Field 4: stray earlier-row line deleted.
3. Field 5 notes: monthly shadow timing now follows the series' labeled method.
4. Field 8, days 75 and 76: "Set both positions before dimming; viewers stay stationary." added.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-grade-5:4": {"docs/courses/science-grade-5/s04.md": "7438673139a3d76e"}} -->
