STATUS: PASS
Line: unit english-language-development-grades-9-to-12 26

I read docs/courses/english-language-development-grades-9-to-12/s26.md in full, both raw and with its data facts from plan_facts.py. I judged it against the frame (row 26, the progression handoff rows 231 and 236, the cause chain model row, the host table rows 447 and 448, and the grade 11 year-end check), the scope section for unit 26, the grade 11 checks and the shorter path, the days.csv rows 431 to 452, and the progression rows g11-ma-explain, g11-si-explain and g10-ma-explain, plus g12-ma-explain one hop on. Context came from APPROACH, the lens, the rubric, UNIT-PLAN and DEFAULTS.
- The day list matches days.csv word for word (22 rows, checked by script), and so do the kinds (5/4/10/2/1).
- The retrievals on 432 and 438, the frame withdrawal days (435 for levels 5 and 6, 449 for levels 3 and 4 and the cloze), the end-of-unit assessment on 450 and 451 and the respond day on 452 all match.
- The year-end return (478 to 480) and the unit 31 retrieval on 531 are right.
- The I, T and W items all compute correctly against their keys and samples (midlines, amplitudes, periods).
- The minutes add to 45 on every day stated.
- The solstice figures were checked against the cited NWS page: "about 15 hours" and "near nine hours" at mid-latitudes.
Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s26.md:54 | SOFT | check item, new case | Item I is set on daylight across a year, the same story as the unit's main worked model, Daylight (lines 11 and 13). Its period answer, "a year", is the line already taught: "The period of the daylight model is one year." UNIT-PLAN rule 4 asks for a new story, not only new numbers. | Set I on another public periodic record (not daylight or tide), with its source credited, and rewrite the I rows of the teacher key to match. |
| s26.md:149 | SOFT | sources | "Sensitivity read ... covers the cards, register prompts and family note" reads as if the read has already been done. | Change "covers" to "is still to run on" before use. |
| s26.md:111 | SOFT | time | "On 438 take 3 oral minutes for the return" does not say which part of the day gives up those 3 minutes. | Add "from the 12 for partner rounds". |
| s26.md:117-120 | SOFT | error register | No letter names a home-language transfer reason, though APPROACH field 6 says errors often have one. | Where one applies, add it as a reason, for example for C. |

Counts: 0 FIRM, 4 SOFT.

For the layer above:
- days.csv day 432 note, and the scope "Why this order" for day 112: "the math is Algebra II's from its day 113". Algebra II's days.csv first teaches alg2-periodic-modeling on its day 126 (amplitude and midline) and day 128 (period). Its daylight and tide tables come on its days 133 and 134, after ELD unit 26 ends on day 132. The goals for days 432, 439 and 444 ("from the Algebra II pages" / "from the Algebra II unit") cannot be met from host pages inside the unit. Suggested change to the day 432 note: "the math is Algebra II's from its day 126 (its daylight and tide tables come on its days 133 and 134, after this unit), so the worked sets are Curio Class strips in the host's daylight and tide contexts". In the goals for 432, 439 and 444, change "from the Algebra II pages/unit" to "set in the Algebra II unit's contexts". The plan already handles this: it uses invented strips and supplies every graph and step.
For the layers below: none (no u26-* section plan exists; unitplan.py lists none).

Late leans:
- g11-ma-explain leans on math:alg2-periodic-modeling (host week 26): (a) the demand is already lowered in the plan. Line 11 says "Until the host teaches periodic modeling, supply every graph and step", and the parts are named, not computed, so the row stands without the host lesson.

Checked:
- Header days, weeks and kinds against the scope and days.csv. The day list against days.csv by script.
- Ids and own words against wida-2020-words.txt. The key language use, the forms and the words against frame row 26 and the progression rows.
- Frame withdrawal days for each entry point. The retrievals on 431, 432 and 438 (Retrieval only, no readiness check, as the frame says).
- Handoffs: unit 15 and unit 23 in; unit 27, the year-end check on 478 to 480 and unit 31 on 531 out.
- Items I, T and W: math, look-fors, two samples per level, timing on 450 and 451 (2+6+36+1 and 2+24+2+15+2).
- Daily minutes, the shorter-year fold days 446 to 448 against the scope, respond day 452 (4+32+9), marking time (90 minutes).
- APPROACH fields: entry points; notes for newcomers, long-term learners and learners with disabilities; the language-or-learning-need line; home language; family note in English and Spanish; host-teacher note in the week of 449; C16 line.
- Sensitive ground, the NWS source, and no prior use of the check content in docs/ or data/ (grep).
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s26.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-development-grades-9-to-12:26": {"docs/courses/english-language-development-grades-9-to-12/s26.md": "754f11dd135b8935"}} -->
