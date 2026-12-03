STATUS: PASS
Line: prog science 1
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/science.csv, the 10 grade 1 rows in full, with the K rows they assume and the grade 2 to 4 rows they hand on to; data/standards/ngss-pes.txt (grade 1 and K-2-ETS1 lines); `progression.py check science` (237 rows, 0 failures); the latest Codex read v90 and its triage.

Verdict: The nine grade 1 performance expectations (1-PS4-1 to 4, 1-LS1-1 and 2, 1-LS3-1, 1-ESS1-1 and 2) and K-2-ETS1-2 are each owned once, by rows that teach what the expectation asks, at grade-fit depth (relative words, observation before mechanism, no wave or orbit model). Every assumes resolves to a kindergarten row and every hands_on is picked up in grades 2 to 5. Each named activity carries a teacher note for its real hazards (room-wide eye protection for bands and rulers, adult-cut string and cups with the cup resting outside the ear, plastic mirrors, secured battery compartments, no sun viewing, allergy and mold checks), and family-sensitive topics use plants and animals only. Ten rows is a reachable year next to K's eleven.

Earlier findings: all seven FIRM rows of v90 are about the frame, scope, unit plans, days or the course safety page disagreeing with a row; under the rubric they are lower-layer items, listed below. None names a fault in a row's own cells.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |
| data/progressions/science.csv | s1-parent-offspring | SOFT | prerequisite | assumes sk-forecast-severe for the obtaining-information practice, a practice link rather than a content prerequisite; the notes explain it, so it stands | none needed; a later edit may move it to notes only | none |

For the lower layers:
- docs/courses/science-grade-1/s04.md:109 and :112, courses/science-grade-1/safety.md:20 | band and ruler eye protection must cover everyone in the room from setup through clean-up, as the row says.
- docs/courses/science-grade-1/s06.md:115, u06-1/d049.md:39, days.csv:19 | child cutting needs room-wide eye protection or adult precut parts.
- docs/courses/science-grade-1/frame.md:135 | unit 4 examples: tuning fork as a labeled picture only; any rice sealed under a cover.
- docs/courses/science-grade-1/s06.md:115, days.csv:50 | the receiver cup rests lightly outside the ear, as the row says.
- docs/courses/science-grade-1/frame.md:134, s03.md:53 and :55, s07.md:27 | parentage must be documented (labels or dated photographs), never inferred from a nearby tree or invented pictures.
- docs/courses/science-grade-1/s01.md:109, u01-1/d004.md:31, u01-2/d005.md:37 | the moon and star fallback must be dated photo records, not invented diagrams.
- docs/courses/science-grade-1/s05.md:54 and :62, u05-2/d043.md:43, d046.md:35 | the material test sorts clear and blurred views, not patch brightness.

Counts: FIRM 0. SOFT 1. Lower-layer items 7.

<!-- read-hashes {"prog:science:1": {"data/progressions/science.csv#1": "3763dff7b54a5688"}} -->
