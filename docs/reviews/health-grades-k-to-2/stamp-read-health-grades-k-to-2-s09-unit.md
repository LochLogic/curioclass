STATUS: PASS
Line: unit health-grades-k-to-2 9

Contributor read by Codex, December 10, 2026. I read the rendered Unit 9 plan against the health progression and its handoff rows, the course frame, scope and sequence, day ledger, standards and health approach. The plan fits the grade 1 safety and goal work, samples all four owned indicators, and gives students feedback on a complete plan before the check. It passes the contributor read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|

Counts: 0 FIRM, 0 SOFT.

For the layer above:

- In the course frame, the Unit 9 row calls it the last non-sensitive unit of grade 1. The same frame and the scope and sequence make Unit 11 an ordinary unit. Replace “last of the grade 1 non-sensitive units” in row 9 with “before the removable Unit 10.”
- In `days.csv`, day 46 explicitly teaches water during active play, and the frame and progression name HECAT.PA.HBO4 for that work. Add HBO4 to day 46's PA tags. The unit plan already names the outcome with the water lesson.

For the layers below: none.

Checked:

- The scope and sequence is green and the unit plan layer is open. All five generated Day list rows match `days.csv` exactly. The plan is UTF-8 with LF endings.
- Retrieval on days 46, 47 and 48 follows the five assumed progression rows. The handoffs use the earlier progression and plan evidence. Unit 8 has no day file here to supply a Tomorrow line.
- The help card goes away before the day 47 exit ticket and the goal card before solo work on day 49. Day 49 and day 50 each fit 30 minutes. The five minutes in the day 50 ledger note are for immediate response. Full marking happens after class, and remaining response is on day 56.
- The goal assessment uses day 49 work after feedback. The helping scene, safe-play case and valuing case are new. Teacher look-fors, examples, error letters and access routes are present.
- Day 46 has a cleared, cone-marked area and seated or directing roles. Days 47 to 50 use paper at desks. The day 46 home task is bilingual, with the separate Unit 10 notices named on day 49. Personal goals can be kept private and the equivalent character route remains available.
- Health facts were checked on the named public sources. The published HECAT 2021 volume supplied the physical activity span pages. No fact remains marked browser check or from memory. The possible student errors are explicitly marked as predictions from memory.
- `python -X utf8 scripts/check_safety.py` reported all tools clean. The course-level `unitplan.py check` reports separate starter failures for Unit 10.

Not checked: section plans, days, items, local school procedures or live timings.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none required after the cold read.
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-k-to-2:9":{"docs/courses/health-grades-k-to-2/s09.md":"7f4222543c475e89"}} -->
