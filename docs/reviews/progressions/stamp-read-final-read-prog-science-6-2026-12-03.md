STATUS: PASS
Line: prog science 6
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/science.csv, the 14 grade 6 rows in full, with the grade 4 and 5 rows they assume and the grade 7, 8 and high school rows they hand on to; data/standards/ngss-pes.txt (MS lines owned at grade 6); `progression.py check science` (237 rows, 0 failures); the latest Codex read v91 and the fixes merged since.

Verdict: The grade 6 rows own their middle school expectations once each (MS-PS3-3, -4, -5, MS-PS1-4, MS-PS4-3, part of MS-PS4-2, MS-ESS1-4, MS-ESS2-1 to -6, MS-ESS3-2, MS-LS1-1), following the base program's unit order, with the later-owned starts (MS-LS1-2 and -3, MS-ETS1-1, -2 and -4) named. The content is correct at middle school depth, the boundaries are clear (no latent heat values, no mineral naming, no binary counting), and the teacher notes cover water temperature, dry ice, disaster sensitivity and microscopes. The row-level fixes since v91 are in: MS-PS3-5 now has a whole-object motion record, the state-change rule no longer claims particles always speed up, and the digital-signals handoff has its readiness day. Every assumes resolves and every hands_on is picked up.

Earlier findings: v91's FIRM rows. The MS-PS4-3 storage point goes beyond the performance expectation, which asks only that digitized signals encode and transmit more reliably; not a fault. The water-cycle sentence ("energy from the sun drives evaporation and lifts water vapor; gravity pulls precipitation, runoff and groundwater downhill") is the MS-ESS2-4 framing at grade depth; SOFT at most. The MS-ESS3-2 forecast point is real but partial: the row maps frequency and names forecastable hazards; SOFT below. The rest concern unit plans, days, the frame and ELA alignment and are listed below.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/science.csv | s6-hazard-forecast | SOFT | standards wording | the row never says students use the frequency data to make a forecast, though MS-ESS3-2 leads with it | add "Students use the frequency and location data to forecast where and how often a hazard is likely, and say what a warning can and cannot do (likelihood, not an exact earthquake prediction)." | s05.md forecast task |
| data/progressions/science.csv | s6-water-cycle-energy | SOFT | content precision | "lifts water vapor" could be read as the sun lifting vapor directly | "drives evaporation; moving air carries the vapor" | none |

For the lower layers:
- docs/courses/science-grade-6/s06.md:69 | the no-microscope route cannot award the safe-focusing point.
- docs/courses/science-grade-6/s02.md:192 | the no-kit route cannot award the MS-PS3-3 construction and revision points; label the records honestly.
- docs/courses/science-grade-6/scope-and-sequence.md:117, frame.md:147 | the ELA tie is the 2011 Japan tsunami (ELA day 141), not Galveston.
- data/plans/science-grade-6/days.csv:71, s03.md:196 and :244 | day 70 cannot observe drops with dry proxies; change the goal or the supplies.
- docs/courses/science-grade-6/frame.md:144, s02.md:233 | RST.6-8.9 needs a text compared with investigation evidence.
- docs/courses/science-grade-6/frame.md:147 | unit 5 does not meet WHST.6-8.8 (no search, credibility or citation task).
- docs/courses/science-grade-6/frame.md:251, days.csv:158 and :159 | the accessibility design close is assigned to a row whose notes do not name it.
- docs/courses/science-grade-6/s04.md:52 | the plate-pattern retrieval key accepts answers that do not show the belt pattern.

For the owner (from v91, unchanged): whether to name the accessibility design application in s6-cells-body-systems.

Counts: FIRM 0. SOFT 2. Lower-layer items 8.

<!-- read-hashes {"prog:science:6": {"data/progressions/science.csv#6": "dfe5a1ce9d5a1cd2"}} -->
