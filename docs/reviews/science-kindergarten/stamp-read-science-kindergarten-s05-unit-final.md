STATUS: PASS
Line: unit science-kindergarten 05 (trusted final read)

Read docs/courses/science-kindergarten/s05.md in full against the frame (unit 5 row, its surface rule and safety cell, models carried), the scope and sequence (unit 5 section, year-end carry, shorter path), days.csv rows 44 to 54, the progression rows sk-sun-warms and sk-shade-design, and the K-PS3-1/K-PS3-2 dimension rows. Day span, sections, kinds, retrieval on day 44, assessed days 52 (K-PS3-1) and 53/54 (K-PS3-2) and their minutes (6 + 24; 4 + 6 + 20; 2 + 18 + 10) agree. The storyline runs from the sunny and shaded slide through four matched materials, then a cover built, tested and improved; the day 52 transfer uses a real published data set, checked here: Dzyuban, Hondula, Coseo and Redman, International Journal of Biometeorology 66(2), 345 to 356, CC BY 4.0. Its Table 3 has sun warmer than shade for bench, concrete, dirt/gravel and grass at both morning and afternoon looks, and asphalt has no shade value. Afternoon sun means are about 57 to 60 °C, so the expected answers are right. As found the read had four FIRMs: an unsafe omission, a contradiction with days.csv in W2's timing, a broken sample-answer table, and stale Day list notes. All four are fixed and the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:144 | FIRM | unsafe / layer above | The safety paragraph left out the frame's surface rule (back of the hand for a count of three, stop sooner if hot) and "sunlit metal is adult-only", which the frame, days.csv and sk-sun-warms ("no child touches metal in the sun") require. The anchor is a slide, often metal. | Added: "checks every proposed contact surface before each touch with the back of a hand for a count of three, stopping sooner if it feels hot. Sunlit metal, including a metal slide or bench, is adult-only." (done) |
| s05.md:70, 76, 95 | FIRM | contradicts days.csv; time | W2's spoken reason was "about 12 seconds"; days.csv day 52 says about 15 seconds. At 15 seconds, 5 children take 75 s, so the old 60 s W2 slot cannot run. | W2 set to about 15 seconds and 1.25 minutes per group; the group's four minutes are now W1 40 s + W2 75 + W3 90 + feedback 35 = 240 s (done). |
| s05.md:86-88 | FIRM | wrong content | The sample-answer rows for W1 to W3 were copies of the five-column item rows in a three-column table, so no Meets / Does not yet meet answer was given. | Rewrote them as sample answers keyed to the published captions and errors C and H (done). |
| s05.md:176, 178 | FIRM | mechanical field vs data | Day list notes for days 50 and 52 were stale: the day 50 note had the old 20-minute split ("ten minutes essential teaching, ten new-case evidence"); days.csv has 8 + 12 with groups 1 to 3. The day 52 note had "about 12 seconds" for 15. | Both notes restored from days.csv (done). |
| s05.md:63 | SOFT | source detail | "1003 infrared readings at six Phoenix bus stops": the paper studies six stops but the read could not confirm all six gave surface readings; the citation lists "and others" for one further author (Redman). | "1,003 surface readings at Phoenix bus stops"; name Redman. |
| s05.md:144 | SOFT | wording | "sunny dirt, concrete and pavement reached about 60 °C": the table supports dirt and concrete means near 60 °C; asphalt is not compared. | "sunny dirt and concrete averaged near 60 °C on summer afternoons". |
| s05.md:144 | SOFT | safety wording | "Dry construction needs no goggles" could be read to cover day 53, whose builds sit over sand, soil or water patches (goggle day in days.csv); the same paragraph's station rule covers it. | Add "(days 49 and 51 only)". |
| s05.md:80 | SOFT | wording | "exceeding 80 percent" has no clear meaning. | Drop the clause. |
| s05.md:19 | SOFT | stray line | Orphan "Three dimensions" heading with nothing under it in the prose file. | Leave to the generator or remove. |

Counts: 4 FIRM, 5 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Day span 44 to 54, school days 100 to 123, sections 5.1/5.2, kinds, codes and every Day list cell against days.csv (two notes stale, fixed).
- All four K-PS3-1 materials, morning and afternoon, relative words only; K-PS3-2 build with supplied tools, test against a matched open patch, improvement.
- Day 52, 53 and 54 minutes and the 20-minute route (12 + 14 + 20 + 10 = 56; 30 x 24 s = 12 min of build visits).
- Published data set: authors, journal, license, dates, materials, and the sign of every sun/shade difference.
- Safety against the frame and progression rows: surface rule, sunlit metal, goggles on 44 to 46, 48, 50, 53, 54, handwashing, scissors, never look at the sun, water breaks.
- Cost $9 = $3 + $2 + $4 matches the scope.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. s05.md:144, the surface touch rule and "sunlit metal is adult-only" added to Safety and set-up.
2. s05.md:70, 76, 95, W2 set to about 15 seconds and 1.25 minutes per group, and the day 52 group split rebalanced to 240 s.
3. s05.md:86-88, W1 to W3 sample-answer rows rewritten as Meets / Does not yet meet.
4. s05.md:176, 178, Day list notes for days 50 and 52 restored from days.csv.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:science-kindergarten:5": {"docs/courses/science-kindergarten/s05.md": "3870bc44a54ffaa5"}} -->
