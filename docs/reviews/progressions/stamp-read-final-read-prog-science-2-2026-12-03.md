STATUS: PASS
Line: prog science 2
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/science.csv, the 12 grade 2 rows in full, with the K and grade 1 rows they assume and the grade 3 to 5 rows they hand on to; data/standards/ngss-pes.txt (grade 2 and K-2-ETS1 lines); `progression.py check science` (237 rows, 0 failures); the latest Codex read v7 and the fixes merged since.

Verdict: The eleven grade 2 performance expectations (2-PS1-1 to 4, 2-LS2-1 and 2, 2-LS4-1, 2-ESS1-1, 2-ESS2-1 to 3) and K-2-ETS1-3 are each owned once, by rows that teach what the expectation asks at grade-fit depth. The rows now carry every fix v7 asked of them: the safety notes (photograph-only glass, guarded adult fan, mold handled by a gloved adult, counted large pieces, room-wide goggles), the narrowed claims for the towel and deck tests and for irreversible change, the seed and pollen wording, and the grade 6 water-cycle boundary. Every assumes resolves, the grade-skipping handoffs say why, and every hands_on is picked up. Twelve rows is a reachable year.

Earlier findings: v7's 17 FIRM rows: the eleven that named a row's own cells are fixed in the rows as they stand; the other six concern the frame, scope, unit plans and days and are listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/science.csv | s2-heat-cool-change, s2-water-where | SOFT | prerequisite | assumes name grade 1 rows for a practice link (claim-evidence-reasoning, reading sources), not content; the notes say so | none needed | none |

For the lower layers:
- docs/courses/science-grade-2/frame.md:47, :137, :148 to :152 | repeat the old row text (hot plate in the room, chalk pollen, display glass, "return anything moved", mold, unsupported towel and deck claims, mutual dependence); bring them to the rows.
- docs/courses/science-grade-2/s02.md:137 | "untreated soil" to sterilized bagged soil or damp play sand.
- docs/courses/science-grade-2/s01.md:125 | the sand tray protection must cover everyone in the room.
- docs/courses/science-grade-2/s05.md:68 | the control look-for must require the matched sunlit, watered plant.
- docs/courses/science-grade-2/frame.md:19, :94, :103, scope-and-sequence.md:83 | readiness checks move to after the day 11 and day 66 hooks (days 10 and 65 are response days).
- docs/courses/science-grade-2/scope-and-sequence.md:181, s06.md:136, days.csv:63 | the 66-meeting path keeps day 62 for seed comparison and the first pollen trial.

Counts: FIRM 0. SOFT 1. Lower-layer items 6.

<!-- read-hashes {"prog:science:2": {"data/progressions/science.csv#2": "37a2b9b756ecbf16"}} -->
