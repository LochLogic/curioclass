STATUS: PASS
Line: ss science-grade-3 (trusted final read)

Read cold, in full: docs/courses/science-grade-3/scope-and-sequence.md and data/plans/science-grade-3/days.csv (120 rows), against frame.md, the course's rows in frames.csv and course-list.csv, and the 15 grade 3 rows of data/progressions/science.csv, with the PE list. Units, order, names, spans (16, 17, 22, 20, 16, 20 = 111), course-level checks (34 to 36, 79 to 81, 118 to 120), school days, minute budgets, PE coverage and the frame's anchors, candidates and end-of-unit days all agree. The read found 6 FIRM: two readiness seams the frame and progression place (days 58/60 and 97/99) were denied in both the scope and days.csv, and four safety controls in days.csv (and two scope lines) fell short of the frame and progression (latex-free balloon, electromagnet controls, fan controls, mealworms never released). All six were fixed in the scope's home; the read now passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:23, :73; days.csv day 58, day 60 | FIRM | contradicts frame and progression | Frame (brief, seams table, unit 4 row) and progression s3-animal-groups place s1-parent-offspring readiness in day 58's last ten minutes and one-lesson support on day 60 (grade 2 day 6 is source-use practice only). Scope said "last used grade 2 ... no readiness check" and "day 58 is response only" (while scope :63 said day 58 gives unit 4 readiness); day 58 note said "No readiness check today", day 60 said retrieval | Day 58: assess = readiness, skills add s1-parent-offspring, note gives the ten-minute readiness after a 35-minute respond. Day 60 note: one-lesson support from day 58 readiness. Scope :23 and :73 rewritten to readiness day 58, support day 60 |
| scope-and-sequence.md:31, :93; days.csv day 97, day 99, day 108 | FIRM | contradicts frame and progression | Frame (brief, seams table, unit 6 row) and progression s3-weather-hazard place sk-forecast-severe readiness in day 97's last ten minutes, targeted support day 99, retrieval day 108. Scope said grade 2 day 11 "reteaches" and "no new readiness check is needed"; day 97 note said "no readiness check"; day 108 said the row was "maintained in grade 2 s2-fast-slow-events" | Day 97: assess = readiness, skills add sk-forecast-severe, note gives the warning/action picture-pair check after a 35-minute respond. Day 99: skills add sk-forecast-severe, note adds targeted support. Day 108 note: retrieve after day 97 readiness and day 99 support. Scope :31 and :93 rewritten to match |
| scope-and-sequence.md:35 | FIRM | contradicts frame | "The four ten-minute slots are inside days 1, 36, 58 and 81 ... support 2, 38, 60 and 83"; frame names five (adds 97/99) | Now "five ... days 1, 36, 58, 81 and 97 ... 2, 38, 60, 83 and 99" |
| days.csv day 23 | FIRM | safety | Supply "balloon" with no latex-free control; frame and progression require a latex-free, adult-inflated balloon | Supply "latex-free balloon"; safety "fragments: latex-free balloons only, adult inflates them ..." |
| days.csv day 24 | FIRM | safety | Electromagnet demonstration lacked the frame's normally open switch, five-second limit, one-minute cooling and stop-if-warm, everyone in impact-rated eye protection, one-meter viewing line and recorded-observation fallback | Safety text now carries all of these; supply adds "teacher demonstration: normally open switch" |
| days.csv day 110; scope-and-sequence.md:93, :175 | FIRM | safety | Fan roof test said "eye protection if anything can fly", with no guarded fan on a ground-fault outlet, taped cord, emptied rain jar, adult-only unplugging before collecting pieces or behind-the-line rule; the frame requires all, and eye protection for everyone | Day 110 safety and scope :93 and :175 now state the frame's full fan controls |
| days.csv 36 rows (days 18 to 58, 79, 80 and others with mealworms), day 39 note | FIRM | safety | "mealworms: humane care and no release without local permission" (and day 39 "no uncontrolled release") allows release; frame and progression say an adult keeps them or returns them to the supplier, never release | Replaced with "mealworms: humane care, an adult keeps them or returns them to the supplier, never released"; day 39 "never released". Scope :175 adds "mealworms never released" |
| days.csv day 69 | SOFT | precision | "Polar bear and wood frog judgments" on the tundra-matching day; the frame's tundra trio is hare, musk ox, tropical tree frog, with the wood frog studied separately in an interior wetland | Accepted; for the day's own read |
| days.csv day 1 | SOFT | precision | Readiness note adds sk-weather-watch "(last used grade 1)", which the frame's day 1 check does not name and the scope treats as taught on day 2 | Accepted |
| days.csv days 1 to 21 and others | SOFT | wording | Pendulum and magnet trials say "eye protection where anything can fly"; frame and progression say everyone wears impact-rated eye protection. Clips and washers can fly in every such trial, so the control applies | Accepted (recurring) |
| scope-and-sequence.md:9 | SOFT | precision | "Two-minute care ... slots through day 58", while days 79 and 80 also budget two minutes of living care | Accepted |

Counts: 6 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: day files 18 to 30, 33, 34, 36 to 55, 58, 60, 97, 99, 108 and 110 changed upstream and need re-reads against the fixed rows (the gate's 41 index-reports status lines). Day 58, 60, 97, 99 and 108 pages must carry the readiness and support work. Day 24 and 110 pages must carry the full electromagnet and fan controls; day 23 the latex-free balloon; every mealworm day "never released". sequence.py now notes "unit 4 (rule 2): s1-parent-offspring wants retrieval (last used grade 2)": its heuristic counts grade 2 day 6, which the frame and progression rule is source-use practice only. Kept as the frame has it; the lead may want the heuristic or grade 2 day 6 tagged.

Checked:
- 120 rows numbered 1 to 120 with no gaps; stretch 1 to 6 and C match the scope's units and sections; kinds are valid; each end and course check comes after its teaching.
- Unit days 16+17+22+20+16+20 = 111, plus 6 check and 3 respond days = 120; 120 x 45 = 5,400 minutes; 4 a week across 30 weeks (frames.csv 6, 120, 45, 4, 30).
- school_day = ceil(day x 1.25) on all 120 rows; the scope's unit, check and week spans hold (e.g. 58 -> 73, 97 -> 122, 117 -> 147; weeks 9, 20/21, 30).
- check_min totals are 45 on all 21 assessment days; the station turns of six groups of five fit (6 x 4 = 24, 6 x 5 = 30).
- All 15 owned rows are taught and assessed: 16 PEs, all present in ngss-pes.txt, with no ~ codes. End days are 14/15, 31/32, 55 to 57, 75 to 77, 95/96 and 115/116; responses come once, on 16, 33, 58, 78, 97 and 117.
- Seam retrievals: days 17, 25, 37, 43, 47, 59, 64, 82, 98, 103, 108 and 109. Readiness: 1, 36, 58, 81 and 97; support: 2, 38, 60, 83 and 99.
- Candidates sit inside their days: 42 (15 min), 72/73, 86 (20 min) and 108 (15 min). Planting is on day 18 and pollination on days 27 and 29.
- Facts: Wadi Al-Hitan, Egypt whale fossils; Svalbard fossil tree stumps from a near-equator time; the wolf-elk hunting result leveling off near four wolves; hydrangea color set by the soil; flamingo color set by diet; Manaus, Cairo and Utqiagvik; Tucson monthly averages above freezing.
- sequence.py check: 0 failures before and after the fixes. frame.py check: science-grade-3, 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. Day 58 readiness and day 60 support for s1-parent-offspring (days.csv days 58 and 60; scope :23, :73).
2. Day 97 readiness, day 99 support and day 108 retrieval for sk-forecast-severe (days.csv days 97, 99 and 108; scope :31, :93).
3. Readiness and support day lists made five (scope :35).
4. Latex-free balloon (days.csv day 23).
5. Full electromagnet controls (days.csv day 24; scope :175).
6. Full fan controls (days.csv day 110; scope :93, :175), and mealworms never released (36 safety cells plus the day 39 note; scope :175).
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures, 1 new note (unit 4 rule 2, above). Gate: 41 new failing lines, all index-reports "status: day N changed upstream since its read mark", plus the 3 baseline UK-spelling lines in unit plans. These lines are the expected re-read flags for the days below whose rows these fixes changed, with no other new failure, but the gate exits 1, so the brief's "0 new failing lines" does not hold. Result after fixes: PASS on the read; the gate needs the lead's call.

Ripple (2026-12-06, owner's call): days flagged as changed upstream by these fixes were checked against their new rows; see docs/reviews/science-grade-3/scope-final-ripple-2026-12-06.md.

<!-- read-hashes {"ss:science-grade-3": {"docs/courses/science-grade-3/scope-and-sequence.md": "eaca2df86119fdb4", "data/plans/science-grade-3/days.csv": "416ab03d7a3077ff"}} -->
