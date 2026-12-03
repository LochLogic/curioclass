STATUS: PASS
Line: prog science 12
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/science.csv, the 40 grade 12 rows in full (19 Earth and Space Science, 21 Environmental Science), with the grade 6 to 11 rows they assume; the CUR-ESS and CUR-ENV outcome lists; `progression.py check science` (0 failures); the latest Codex read v109 and the fixes merged since.

Verdict: The two electives are capstones. Each row claims its own CUR outcome and only a partial (~) link to the high school expectation already owned in grades 9 to 11, and each "goes past" sentence names what is new (running a model and hindcasting, logarithms for decay time, discharge and recurrence intervals, Simpson's index, age-structured projection). Neither elective assumes the other, as both may be taken in grade 12 in either order. Field safety is specific in the rows (bank-side sampling with a pole, adults at approved sites, skip after rain or thunder, tick checks, gloves). Sensitive ground (heat and housing history, family size) is handled with "no side required" and "no policy prescriptions". Every assumes resolves.

Earlier findings: v109's thirteen FIRM rows. In the rows, five are wording that needs tightening and are SOFT below: the dating example, the kick-net and lightning gaps in two field rows, and the partial HS-ESS3-1 and HS-LS2-1 links on the population and heat rows. The rest (float speed called discharge, a head-only flow rate, the Greenland record as a failed global hindcast, forecasts scored after the outcome is known, re-counting one plot as site uncertainty, cover recorded as counts, the groundwater first-use order, the Mars stream table) are course and plan items, listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/science.csv | ess-geologic-time-numbers | SOFT | content precision | "(a lava flow above, a dyke cutting through)" can be read as two younger features bracketing a bed, which gives only a minimum age | "(a dated layer below and a dated lava flow above, or a dated bed a dyke cuts and the dyke itself)" | earth-and-space days.csv day 27 |
| data/progressions/science.csv | env-water-quality | SOFT | safety specification | stream animals are handled but how they are collected is unstated | add: "Kick-net sampling only in approved slow water below the knee with an adult in the water beside the group; otherwise use the bank-side sample or photographs." | environmental-science unit on water |
| data/progressions/science.csv | env-field-sampling | SOFT | safety specification | no lightning stop or adult-with-group rule; blistering plants not named | add: "An adult stays with each group; stop at the first thunder; learn to recognise local poison ivy, oak or similar plants and avoid them." | frame.md:13 |
| data/progressions/science.csv | env-heat-justice | SOFT | standards trace | ~HS-ESS3-1 is claimed for the reverse direction (people shaping a hazard); the row's own text says so | drop ~HS-ESS3-1, keep CUR-ENV.18 (owner call) | day 125 label |
| data/progressions/science.csv | env-human-population | SOFT | standards trace | ~HS-LS2-1 and ~HS-ESS3-1 are retrieved, not advanced, by a demographic projection | drop both partial links or name them as retrieval (owner call) | day 95 label |

For the lower layers:
- docs/courses/earth-and-space-science, days.csv day 27 | bracket with one older and one younger dated feature.
- docs/courses/earth-and-space-science, streams unit | a surface float gives surface speed; discharge needs area and mean velocity (about 0.8 of surface speed), as the row says.
- docs/courses/earth-and-space-science/frame.md:191 | groundwater flow rate needs path length and area as well as head and permeability.
- docs/courses/earth-and-space-science, day 117 | a regional abrupt change is not a failed global hindcast; compare global records.
- docs/courses/earth-and-space-science, days 83 to 86 | score the forecast reasoning made before the outcome, not the revision after it.
- docs/courses/earth-and-space-science/frame.md:140, unit 8 | the stream-table delta goes beyond the row's "published images and maps"; keep it as an analogue model, not a data source, or drop it.
- docs/courses/environmental-science/frame.md:198, scope-and-sequence.md:166 | site uncertainty needs several plots per site, not one plot re-counted; record both counts and cover.
- docs/courses/environmental-science, day 45 and day 72; earth-and-space-science day 66 | the frames' "learn groundwater first in Earth and Space" does not hold; say neither course assumes the other.

Counts: FIRM 0. SOFT 5. Lower-layer items 8.

<!-- read-hashes {"prog:science:12": {"data/progressions/science.csv#12": "e483e384aa84b847"}} -->
