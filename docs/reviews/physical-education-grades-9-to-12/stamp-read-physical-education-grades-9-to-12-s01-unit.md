STATUS: PASS
Line: unit physical-education-grades-9-to-12 1

I read the full one-section plan with its rendered facts against the frame, scope and sequence, day rows, progression handoffs, five indicators, course defaults, PE guidance and unit plan rules. The first read found three faults. All three were repairable in the plan. The revised assessment covers the five indicators and fits the scheduled sessions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:215 | FIRM | Conduct | Silence during the watch rules out the exchange required in field 5. | Stop form coaching only. Withdraw the card after two minutes and observe both roles in the remaining ten. |
| s01.md:194 | FIRM | Time | A second five-minute repair could take the same five-minute warm-up as R1 or R2. | Reserve those warm-ups for readiness. Coach the exit cue in later moving practice. |
| s01.md:75,112,181 | FIRM | Error register | One miss inferred effort from activity type while D addressed common speed. The entry miss did not include the promise H required. | Give D a same-pace claim and define H by actual loss of space. |

Counts: 3 FIRM, 0 SOFT.

For the layer above:

- The rendered last-use table places g7-effort-aerobic in grade 8 at PE grades 6 to 8 day 202 via g8-fitness-test-track. Rule 2 therefore calls for retrieval. The frame Seams row, scope and day 1 still specify readiness. Align those references by moving the effort row to day 2 retrieval and keeping FITT in day 1 readiness. Pending that decision the plan keeps both requested day 1 items and includes an unmarked day 2 effort prompt.
- Replace the day 5 neck-pulse note in days.csv with a self-check at the wrist and an invented paper count option. The current note omits sitting or lying down before a neck check. [Pulse](https://medlineplus.gov/ency/article/003399.htm) explains the precautions. The plan teaches wrist only. The generated table retains the source note.

For the layers below: none.

Checked:

- All 13 generated day rows match days.csv. The ten teaching days each have a distinct practice and exit. The short path preserves feedback, practice and conduct evidence.
- Recalculated four rates per case. Day 11 gives 72, 136, 156 and 96 against 100 to 140. Day 12 gives 68, 124, 126 and 88 against 95 to 133. The second case requires acting on effort despite an in-range estimate. The cases use fictional adults. Personal readings stay private.
- Checked the baseline, 15 pairs at 40 seconds each, the two assessment rotations, activity minutes, response and the one-child path. Reviewed the safety and access measures, bilingual note and source limits. The built-tool safety scan passed.
- Error predictions A through M are from memory. The inherited day 5 note is marked from memory in the day list. The full federal guidelines PDF was unavailable. The [student guidelines](https://www.cdc.gov/physical-activity-education/guidelines/) supplied the adolescent guidance. No unresolved browser check supports a required fact.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2 and 5 and U6 now distinguish form coaching from conversation and allow ten seconds per pair to shift attention.
2. U4 protects the two readiness repairs and keeps assessment warm-ups neutral.
3. Fields 5 and 6 and U3 now match each miss to its error letter.

unitplan.py check: 0 failures on s01.md. Result after fixes: PASS. The separate s02.md starter still has placeholders, no Spanish note and no goal map.
<!-- read-hashes {"unit:physical-education-grades-9-to-12:1": {"docs/courses/physical-education-grades-9-to-12/s01.md": "638f0c6f7a62a39f"}} -->
