STATUS: FAIL
Line: unit health-grades-3-to-5 10

I read s10.md in full, both on disk and with its generated facts, against the course frame, scope and sequence, day ledger, progression and health planning requirements. As found, the day list was accurate, but the starter contained no usable assessment or rehearsal plan. Eight faults are fixed in the unit file. A ninth remains visible to teachers reading field 2 with its generated facts: two indicators already owned in grade 3 are labeled as owned later. The contributor read stays FAIL.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s10.md:16 as found, rendered field 2 | FIRM | Indicator ownership | The rendered labels for ~NHES.S4.5.1 and ~NHES.S3.5.1 say both begin here and will be assessed later. The frame assigns them to units 4 and 3 respectively, and progression rows g3-meh-feelings-say and g3-s-which-helper own the unprefixed codes. | The prose now names both owners. Change the shared generator as specified below, then re-render. |
| s10.md:45 as found | FIRM | Assessment | The only item was a placeholder. There was no way to demonstrate either half of NHES.S4.5.3, apply the emergency facts or score a reason for a choice. | Supply six unseen section 10.1 items with independent responses, look-fors, two samples and access options. |
| s10.md:10 as found | FIRM | Teaching and safety | The hook, instruction, limits and card sequence were placeholders. The day list named the safety controls but supplied no model of asking, listening or calling for a teacher to use before scoring. | Teach June's ask on day 40, rehearse both roles on day 41 and model the paper call on day 42. Specify disclosure steps, a private route, card withdrawal and both self-checks. |
| s10.md:35 as found | FIRM | Retrieval and handoffs | Neither grade 3 retrieval had a prompt or repair. The table presented the later SEL retrieval as a second health opener. Field 3 gave no destination for the evidence. | Use one five-minute helper and I-statement opener with same-day repair. Place the SEL return in field 3 with the grade 5 returns and day 44 handoff. |
| s10.md:49 as found | FIRM | Daily evidence | The required goal map and all three teaching-day exits were missing. | Pair each day's goal verb with an independent new case, its look-for and two samples, and a different practice task. |
| s10.md:63 as found | FIRM | Observation and response | There was no way to allocate the 30 performances to one teacher, record a missed step, or schedule the retry promised in the ledger. | Allocate 10 observations to day 42 and 20 to day 43. Budget the concurrent written check, after-class marking and day 44 exit. Give each error a repair. |
| s10.md:75 as found | FIRM | Sourced health facts | The plan provided no dated source for stress signs, calming choices, emergency urgency or what the call-taker needs. | Identify the three facts, their cases and dated pediatric or emergency sources. Specify the print materials and the expert, sensitivity and safety work still due. |
| s10.md:71 as found | FIRM | Family task | The family field was blank, contrary to the bilingual day 43 home task in the ledger. | Give the same fictional-character task in English and Spanish with a chosen trusted adult and a school-adult option. |
| s10.md:5 as found | FIRM | Calendar | The header labeled 48 to 63 as school days while the band ledger and the plan's own table use 198 to 213. | Use the frame's unit title and distinguish grade 4 weeks 10 to 13 from band school days 198 to 213. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: The curriculum rows give the correct owners. In scripts/unit_skeleton.py:1769, resolve a health practice code against the progression's unprefixed owner before labeling it. For Unit 10 render “practiced here, owned in grade 3 unit 4” for ~NHES.S4.5.1 and “practiced here, owned in grade 3 unit 3” for ~NHES.S3.5.1. Keep the later-owner wording for a genuine later owner. Verify the two labels with plan_facts.py.

For the layers below: none.

Checked:

- All four displayed rows match days.csv word for word for day, school day, kind, goal, codes and note. Checked section 10.1, the skills, retrieval and assessment columns, weeks, and the day 44 and 45 check and response arrangements.
- Compared the three placed progression rows and their named one-hop handoffs with the frame and scope. Verified the three NHES codes and the three HECAT outcomes. Unit 10 carries the core help practice independently of the removable units.
- Traced the taught ask, listening reply and emergency message into unseen individual work. Checked the step-card withdrawal, both self-checks, one facts-in-use item per fact, valuing scored on the reason, access and teacher-only scoring.
- Checked the emergency and worry facts against National 911 Program guidance (2023) and the American Academy of Pediatrics (2020 and 2024). Reviewed the paper-phone, fictional-place, private-disclosure and family routes.
- For 30 students, day 42 uses five pairs at 90 seconds plus 90 seconds for moves, or 9 minutes. Day 43 uses ten pairs at 90 seconds, or 15 of the 22 individual-work minutes. Directions, individual work and collection total 3 + 22 + 5 = 30. The day 44 retry is counted once.
- Before edits, unitplan.py reported s10.md rendered lines 27, 28, 29, 30 and 33 as placeholders, line 34 plus 16 more placeholders, line 109 missing the Spanish note, and a separate exit-kind failure for the absent goal map. After edits it printed `PASS docs/courses/health-grades-3-to-5/s10.md`. No diagnostic named a Unit 10 section file.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now checks the full skill with six scored items.
2. Field 2 now teaches the skill, withdraws the card and gives the safety controls.
3. Fields 3 and 4 now distinguish the health opener from the later handoffs.
4. Field 5 now supplies three teaching-day exits and their goal map.
5. Fields 6 and 7 now allocate observations, marking and each error repair.
6. Fields 8 and 10 now supply the paper materials and source the decision facts.
7. Field 9 now gives the bilingual home task.
8. The header now identifies the unit and its band school days.

unitplan.py check: 0 failures on s10.md. Result after fixes: FAIL. One generated ownership fault remains.

<!-- read-hashes {"unit:health-grades-3-to-5:10": {"docs/courses/health-grades-3-to-5/s10.md": "e2fc4c38c98d7a46"}} -->
