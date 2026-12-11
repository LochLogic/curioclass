STATUS: PASS
Line: unit health-grades-6-to-8 15

I read `s15.md` with its facts from data against the course frame, scope and sequence, ledger, progression and linked rows, standards and health guidance. Section 15.1 teaches care routines and compares the reach of habits, gives written feedback on day 72 and takes its first scores on the shared day 73 assessment. The contributor read passes with one upstream wording issue.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/health-grades-6-to-8/days.csv:70`, `docs/courses/health-grades-6-to-8/frame.md:348` | SOFT | Day placement | The day 69 goal and the frame's first teaching day list asthma, while the day 69 note says asthma is only the one-line school plan on day 70. The scope and sequence and day 70 note support the latter placement. | Drop “asthma, ” from the day 69 goal's and the frame's first-day list of examples. Keep the one-line asthma route on day 70. |

Counts: 0 FIRM, 1 SOFT.

For the layer above: Align the asthma wording as listed. The plan follows the specific day 69 and 70 notes and the scope and sequence.

For the layers below: none.

Checked:

- Days 69 to 72 and the generated Day list, retrieval on days 69 and 71, the science and PE handoffs and the course assessment and response on days 73 and 74.
- Both owned NHES indicators, the carried strengths part, three HECAT outcomes, distinct practice and assessment cases, card withdrawal, teacher look-fors and sample answers.
- Each 45-minute allocation, written feedback and revision before the assessment, private self-checks and teacher marking with the carried performance records.
- Dated health sources and survey definition, fictional cases, alternative participation, bilingual family note, school staff and plan responsibilities. No source needs a browser check. The invented error examples are marked from memory. Local school procedures still need local confirmation.
- `python -X utf8 scripts/check_safety.py` passed. The course `unitplan.py` run reports a pass for `s15.md` and failures on the separate `s16.md` starter. The runner owns the course gate.

Not checked: section plans, days, items. The separate dated health expert read and classroom materials are still to come.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s15.md. Result after fixes: PASS.

<!-- read-hashes {"unit:health-grades-6-to-8:15": {"docs/courses/health-grades-6-to-8/s15.md": "6433d999450b5b52"}} -->
