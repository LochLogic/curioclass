STATUS: PASS
Line: prog science K
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/science.csv, the 11 grade K rows in full, with the grade 1 rows they hand on to;
data/standards/ngss-pes.txt (K and K-2 lines); data/progressions/science-excluded.csv; `progression.py check science`
(237 rows, 0 failures); the three earlier reads (g1, v5, v89) and the triage t78 behind fix PR #435.

Verdict: All ten kindergarten performance expectations and K-2-ETS1-1 are owned once, at K, by rows that teach what
each asks; K-2-ETS1-2 and -3 are owned in grades 1 and 2. No row assumes anything (correct for K), and every hands_on
is picked up in grades 1 to 3. The content is correct and fitted to the grade (relative words, spoken and visual
vocabulary, observation before explanation). Every named activity carries a teacher note for its real hazards
(goggles and soft balls, hot surfaces and the sun, plants and allergens, litter, outdoor weather with the 30-minute
lightning and thunder rule), and severe weather is handled with care for children who have lived through a disaster.
Eleven rows over a 29-week course is a reachable load next to grade 1's ten.

Earlier findings: of the v89 read's 7 FIRM rows, the two that touched the rows themselves (the push or pull wording
and the lightning restart rule) are fixed in PR #435. The other five concern unit plans, days, a key and minute
counts; under the rubric they are lower-layer items, listed below for those pages' own reads, and do not fail this
read.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| none | | | | | | |

For the lower layers:
- docs/courses/science-kindergarten/s02.md:101 | W3 look-for: the rain chart supports "more recorded rain dates", not "wetter month".
- docs/courses/science-kindergarten/frame.md:25, scope-and-sequence.md:17 and :87 | day 52 observation minutes disagree with s05.md:47 and days.csv:53.
- docs/courses/science-kindergarten/frame.md:135 | unit 4 sentence about why the town is where it is; the row asks for tracing a present water source to its use.
- docs/courses/science-kindergarten/s05.md:61 | the no-sun fallback cards do not cover sand, soil, rock and water.
- docs/courses/science-kindergarten/s04.md:158, u04-2/d037.md:17 | the fictional-town fallback has no step back to the local source.

Counts: FIRM 0. SOFT 0. Lower-layer items 5.

<!-- read-hashes {"prog:science:K": {"data/progressions/science.csv#K": "cce26ac701748c1c"}} -->
