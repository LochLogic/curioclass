STATUS: PASS
Line: prog science 3
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/science.csv, the 15 grade 3 rows in full, with the K to 2 rows they assume and the grade 4, 5 and 8 rows they hand on to; data/standards/ngss-pes.txt (grade 3 and 3-5-ETS1 lines); `progression.py check science` (237 rows, 0 failures); the latest Codex read v8 and the fixes merged since.

Verdict: The fourteen grade 3 performance expectations and 3-5-ETS1-1 (with 3-PS2-4 in s3-design-problem) are each owned once, by rows that teach what the expectation asks at grade 3 depth, with clear boundaries (forces compared, never measured; no genes; no climate causes; no mean before grade 6). The rows now carry the fixes v8 asked of them: teacher notes for trays, pendulum, magnets, static, lamp, mold, insects kept or returned (never released), the fan roof test and weather readings; the fossil claim limited to shells preserved in place; the wolf data used qualitatively; below-zero readings handled in words. Every across-band assumes says why it skips, and every hands_on is picked up. Fifteen rows is heavy but reachable next to grade 4's fourteen.

Earlier findings: of v8's FIRM rows, those on the rows' own safety notes and content are fixed in the rows as they stand; the rest concern the frame, scope, DEFAULTS and the shorter-year path and are listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/science.csv | s3-animal-groups, s3-inherited-traits, s3-weather-hazard | SOFT | handoff wording | the rows name specific course days for readiness checks (day 58, 60, 36, 38, 43); day numbers belong to the scope, and they drift when the scope moves | keep the handoff kind in the row and leave the day to the scope | scope-and-sequence.md |

For the lower layers:
- docs/courses/science-grade-3/frame.md:15, :85, :136, scope-and-sequence.md:23, :35, :63, :73 | readiness for s3-animal-groups is both reserved and cancelled; settle it to the row's handoff.
- docs/courses/science-grade-3/frame.md:136, scope-and-sequence.md:71 | hunting success "out of ten" from a sourced study; the row uses the wolf result qualitatively.
- docs/courses/science-grade-3/frame.md:44 to :47 | class-log averages must keep the original values and never average a log with lost readings.
- docs/courses/science-grade-3/frame.md (life cycles) | remove any release of classroom insects.
- docs/courses/science-grade-3/frame.md:16 to :18, :184 to :186 | the 90-meeting claim does not match the folds the unit plans allow (110 meetings).
- docs/courses/science-grade-3/DEFAULTS.md:10 | the five-minute setup cap disagrees with the planting time the frame and scope reserve on day 18.

Counts: FIRM 0. SOFT 1. Lower-layer items 6.

<!-- read-hashes {"prog:science:3": {"data/progressions/science.csv#3": "6ca4b0dbd1d8d92b"}} -->
