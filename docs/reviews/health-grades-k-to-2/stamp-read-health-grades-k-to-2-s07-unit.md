STATUS: PASS
Line: unit health-grades-k-to-2 7

The contributor read checked the full unit 7 plan and its rendered facts against the course frame, scope and sequence, day rows 33 to 38, the relevant progression rows and their handoffs, and the health approach, standards and lens. The plan gives first graders a modeled request, supported rehearsal, a card-free try and independent evidence. The revised pictured check uses new situations. The plan passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/health-grades-k-to-2/s07.md:59 | FIRM | Assessment transfer | The first draft used the taught rough-game case again for the pressure item and repeated the classroom water-station example in the decision item. | Use repeated name-calling at a school art fair for the pressure item. Use choosing a seat at a class picnic for the independent decision. |

Counts: 1 FIRM found and fixed, 0 SOFT. No FIRM remains.

For the layer above:

- The frame's unit 7 row places `k-t-smoke-and-vapor` on the unit's third day. The scope and sequence and `days.csv` place it on course day 36, the unit's fourth day. The plan uses day 36. In the frame, group this retrieval with the choice and medicine retrieval on the fourth day.
- The scope and sequence marks the day 35 online case kept and makes that choice conditional on an explicit pre-K to 2 expectation. The CDC Safety and Mental and Emotional Health knowledge tables do not spell out the online ask. Keep the case as brief practice of the existing help steps, supported by the National Center for Missing & Exploited Children's elementary online safety sheet. Update the scope's source note to identify it as practice.
- The generated `plan_facts.py` view calls `~NHES.S1.2.3` begun in unit 7 and owned later. The frame's rows for units 6 and 7 put the full assessment in unit 6. The plan identifies unit 7 as medicine-safety practice. Use a neutral practice label when rendering a tilde code whose owner comes earlier.

For the layers below: none.

Checked:

- Verified the generated Day list and UTF-8 with LF. Checked retrieval on days 33, 34 and 36, withdrawal on day 37, and the day 39 record handoff and day 40 response.
- Checked all four owned indicators and the medicine sample against the prompts, look-fors, examples and error letters. Confirmed that the pictured part and both in-class hearing blocks fit with setup, collection and response. Day 38 uses the same-week classroom hearing slots already specified in the scope and sequence.
- Checked that practice uses fictional situations, adult-only pressure, seated paper movement and pictures of hazardous objects. The day 33 family note offers a school adult in English and Spanish.
- Checked the named health facts against the dated sources in field 10, including the 2021 HECAT pre-K to 2 tables and the current source pages used for medicine safety, vape avoidance, help with worries and checking with an adult before sharing information online. No facts were deferred as browser check or from memory.
- `python -X utf8 scripts/check_safety.py` passed. The runner owns the course gate.

Not checked: section plans, day files, item rows, live classroom timing and local school procedures. The unit 6 handoff comes from its plan and the course day rows. No unit 6 day page was available for its Tomorrow line.

The read found 1 FIRM. Fixed in the unit plan and re-checked: replaced the reused cases in field 5 and reviewed the updated prompts and answer keys against the same skills.

`unitplan.py check`: 0 failures on `s07.md`. The course invocation also reported the unfinished `s08.md` starter. Result after fixes: PASS for unit 7.

<!-- read-hashes {"unit:health-grades-k-to-2:7": {"docs/courses/health-grades-k-to-2/s07.md": "590871b931ecd0bc"}} -->
