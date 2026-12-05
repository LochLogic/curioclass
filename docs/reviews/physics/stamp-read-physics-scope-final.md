STATUS: PASS
Line: ss physics (trusted final read)

Read in full: docs/courses/physics/scope-and-sequence.md and data/plans/physics/days.csv (160 rows). Judged them against docs/courses/physics/frame.md, the physics rows of frames.csv, course-list.csv and calendar.csv, the 20 `phys-` rows of data/progressions/science.csv, DEFAULTS.md, the science rubric and lens, and the NGSS and literacy code files. Unit count, order, names, day spans, weeks, course-level check and respond days, totals, minutes, readiness and support days, seams, anchors and end-of-unit assessments all agree with the frame. Every owned row is taught before it is assessed. All the arithmetic holds. The read found 5 FIRM: four places where days.csv left out safety controls that the frame and the progression rows require, and one sentence where the scope contradicted days.csv. All five are fixed in the scope's home. Verdict after fixes: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv days 22, 23, 24, 26, 27 | FIRM | safety vs frame/progression | Frame unit 2 and phys-collision-safety-design require latex-free foam, a secured inert test block, impact eye protection and hands kept clear. The rows listed "teacher-cut foam and card" with no latex-free control and no test block. | supplies: "toy cart; secured inert test block; low fixed barrier; teacher-cut card or latex-free foam (household stand-in); ..."; safety adds "test block: secured to the cart; foam: latex-free only; impacts: impact eye protection, clear lane and hands kept clear" |
| days.csv day 55 | FIRM | safety vs frame | Frame unit 4 requires weak covered magnets, teacher-mounted on guided carts with stops that contain travel and keep them apart, plus eye protection and hands out of the travel path. The row had none of these. | supplies: "two weak covered classroom bar magnets; card spacers; guided toy carts with teacher-set stops; meter stick; eye protection"; safety adds the mounting, stops, eye protection and hands-out controls ahead of the existing magnet clause |
| days.csv days 68 to 71 | FIRM | safety vs frame/progression | Frame unit 5 and phys-electromagnetism require "stop if anything warms" and "connect the sensitive meter only to the separate, unpowered induction coil", with a covered bar magnet. The rows left these out. | safety: "...current limiting, disconnect between trials and stop if anything warms; meter: connect the sensitive meter only to the separate, unpowered induction coil; ..."; supplies "covered classroom bar magnet" |
| days.csv day 79 | FIRM | safety vs frame | Frame unit 6 requires impact-rated eye protection from setup through take-down, one person gripping each end throughout, and bringing the ends together until slack before letting go. The row had only "low tension on a clear floor, no release toward faces", and its supplies listed no eye protection. | supplies add "impact-rated eye protection"; safety now states all of the frame's controls |
| scope-and-sequence.md:13 | FIRM | scope vs days.csv | Says "the row IDs in `skills` identify that sample". On readiness days 30, 46, 76, 92, 127 and 145 the checked rows appear only in the note, not in `skills`. (Adding them to `skills` was tried. It makes sequence.py's rule 2 count them as uses by the earlier unit, so it was reverted.) | "the row IDs named in that day's note identify that sample" |
| scope-and-sequence.md:185 | SOFT (done with the FIRM fixes) | safety summary | The course safety paragraph did not name the controls above. | Adds latex-free foam and the secured block; covered, guided, stopped magnets with eye protection; stop-if-warm and meter isolation; the wave-spring controls |
| scope:70, 102, 118, 126, coverage table HS-PS2-3; days.csv days 25, 99, 100, 102, 105, 117 | SOFT | spelling | UK spellings: prioritised, fibre, ageing, synthesise, ionisation | Accepted (not in lines edited). Sweep at the next edit. |
| scope:144 | SOFT | precision | Day 64 is described as "force laws and orbit prediction", but its codes are HS-ESS1-4 and HS-PS3-2. HS-PS2-4 is not sampled. | Accepted |
| days.csv days 30, 46, 76, 92, 127, 145 | SOFT | style | "Last 10 minutes :" has a stray space. Day 31's note has a run-on retrieval sentence. | Accepted |
| days.csv day 47 | SOFT | completeness | The frame asks for recorded magnet motion at the opening observation. Day 47's supplies are blank. | Accepted (unit plan) |

Counts: 5 FIRM, 5 SOFT.

For the layer above: none. (Side note, not a frame fault: calendar.csv's unit 2 label still reads "a bicycle helmet liner or a mode...", which differs from the frame's design problem. That label is generated from an older frame text.)

For the layers below:
- Unit plans s02, s04, s05 and s06 should carry the restored controls: latex-free foam and the secured block; guided, stopped, covered magnets with eye protection; meter isolation and stop-if-warm; the wave-spring grip and slack release with impact-rated eye protection.
- Unit 4's opening day should use recorded magnet motion, as the frame says.

Checked:
- Units: 18+12+16+16+11+16+14+18+18+10 = 149. Course-level days: checks 63, 64, 107, 108, 156, 157, 158 (7) and respond days 65, 109, 159, 160 (4). Total 160 days, numbered 1 to 160 with no gaps. 160 x 50 = 8,000 minutes; 5 a week over 32 weeks. Stretch and section values match the scope's section ranges.
- Weeks (day/5 rounded up) match the scope, the frame and calendar.csv for every unit and check, including weeks 13, 22 and 32.
- Readiness falls on days 1, 30, 46, 76, 92, 109, 127 and 145, with support on days 2, 32, 48, 78, 94, 111, 129 and 147, for the eight units the frame names. Units 2 and 5 use retrieval.
- All 20 owned rows and 20 PE codes are taught, then assessed at days 17, 29, 45, 61, 75, 91, 105, 126, 143/144 and 154. No ~ codes. Every code, including the RST and WHST codes, exists in the standards files.
- Minute splits total 50 on every assessment and course-check day, and 40 on the 40-minute variant. Speaking rotation: 30 pupils x 30 s = 15 min, plus transitions = 18 min.
- Per-unit day breakdowns in the prose all sum to the unit lengths.
- Costs: R $330.30 + C $69 + P $447 = $846.30, plus $33 for the course-level days = $879.30. One child: $81.95 + $1.10 = $83.05. 31 eye protectors x $9.50 = $294.50. No-kit printing: $480 for the class, $16 for one child. Shorter path: 150 x 50 = 7,500 minutes, saving 500.
- Facts: T squared = a cubed only in years and astronomical units; Sun's lifetime about 10 billion years; roughly 11-year sunspot cycle; Earth about 4.6 billion years old; ocean crust under about 200 million years old; layered interior; nucleosynthesis beyond iron.
- Checks: sequence.py check physics: 0 failures (2 notes on days 4 and 138, both there before). frame.py check: physics 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 5 FIRM. Fixed in the scope and re-checked:
1. days.csv days 22, 23, 24, 26, 27: latex-free foam, secured inert test block, impact eye protection, hands kept clear.
2. days.csv day 55: weak covered magnets on guided carts with stops, eye protection, hands out of the travel path.
3. days.csv days 68 to 71: stop if anything warms; meter only on the separate, unpowered coil; covered magnet.
4. days.csv day 79: the frame's full wave-spring controls and impact-rated eye protection.
5. scope-and-sequence.md:13: readiness sample rows are named in the day's note, matching days.csv.

SOFT fixes applied: the course safety paragraph (scope:185) now states the restored controls. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:physics": {"docs/courses/physics/scope-and-sequence.md": "51de2dca561358d9", "data/plans/physics/days.csv": "6c5f93037c6dd88d"}} -->
