STATUS: PASS
Line: prog science 5
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/science.csv, the 14 grade 5 rows in full, with the grade 1 to 4 rows they assume and the grade 6 to 8 rows they hand on to; data/standards/ngss-pes.txt (grade 5 and 3-5-ETS1 lines); `progression.py check science` (237 rows, 0 failures); the latest Codex read v95 and the fixes merged since.

Verdict: The thirteen grade 5 performance expectations and 3-5-ETS1-3 are each owned once, by rows that teach what the expectation asks at grade 5 depth (particles without atoms by name, weight without the mass distinction, no causes of seasons, no photosynthesis chemistry). The rows now carry v95's row-level fixes: physical volumes on a 1,000 mL model for the water graph, the same stick and a named timing method for shadows, the gas left as "part of the air plants take in", the plant-matter records each labelled for what they can establish, and the soil-handling roles. Every assumes resolves, skips say why, and every hands_on is picked up in grades 6 to 8. Fourteen rows over a 120-day course is reachable.

Earlier findings: of v95's ten FIRM rows, the five on the rows' own cells are fixed in the rows as they stand; the other five concern the frame, unit plans and days and are listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/science.csv | s5-conserve-weight | SOFT | safety wording | "so pressure cannot build" overstates; a balloon needs a little pressure to fill, and the teacher-only fitting and nonlatex balloon in the frame are not in the row | "seal only with a small nonlatex balloon the teacher fits, never a tight lid, so pressure stays low; eye protection for every mix" | frame.md:46 to :48 already says it |

For the lower layers:
- docs/courses/science-grade-5/s01.md:130, u01/d004.md:7 and :42 | dry soil at planting: eyewear, gloves and aprons for children, as the row says; the teacher handles dry soil at harvest.
- docs/courses/science-grade-5/s03.md:165 | the day 59 scale turn must give every child a weighing, as d059.md:27 to :29 does.
- docs/courses/science-grade-5/frame.md:22 | the 90-meeting offer does not fit the unit plans (106 meetings); revise the offer or write the folds.
- docs/courses/science-grade-5/s01.md:129 and :254, s02.md:164 | name one continuing reference stick and the timing method.
- docs/courses/science-grade-5/frame.md:147 | the grain-of-sand model: the grain is Earth's position and 1 cm is the Earth-Sun distance, as s04.md:109 builds it.

Counts: FIRM 0. SOFT 1. Lower-layer items 5.

<!-- read-hashes {"prog:science:5": {"data/progressions/science.csv#5": "d456380660656ab5"}} -->
