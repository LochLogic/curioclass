STATUS: PASS
Line: unit physical-education-grades-6-to-8 18

Read s18.md with plan_facts.py against the grade 8 frame, scope and sequence, all eight day rows, both progression rows and their adjacent handoffs. The first read found two timing conflicts. Both are fixed. The leader directs a small group on 236. The teacher closes that record once on 237, watches the planned routine and checks all four leadership links separately.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s18.md:60 | FIRM | Activity time | The day 232 instant activity called for four brisk minutes but used two for recall and six for easy baseline work by everyone. | Slow only the group being watched for its one minute. The other five groups step briskly. |
| s18.md:70 | FIRM | Short periods | The 35-minute version gave two minutes for the three-minute leadership model and left the full unit 15 practice after warming up inside a three-minute start on 237. | On 232 use three minutes to model, ten to practice and one to retry. On 237 give unit 15 three minutes at the moving stations after the warm-up. |

Counts: 2 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:

- All eight Day list rows match days.csv exactly. Retrieval on 231 and 232 fits all three handoffs. No readiness check. The shorter year retains both instructions, the baseline, practice and the independent lead.
- Checked the four ids and limits against the local paraphrases and national standards page. Checked the plan against the PE approach, standard, lens, course defaults and unit fields. The original sequence samples three earlier skills. Partners withdraw support before the independent round on 235.
- On 236 six groups run together. Five turns of three minutes give all 30 a lead and six half-minute observations per round. On 237 six rotations of 230 seconds take 23 minutes. The five-minute picture task fits the 45 minutes. The short rotation uses six times 210 seconds, or 21 minutes.
- Checked individual posture comparison, feedback before judgment, cue repairs, private records, both family notes, room limits, medical alternatives and dry-land supervision. Read the cited school safety and heat guidance. The nine anticipated errors are from memory. No fact awaits a browser check.
- PASS docs/courses/physical-education-grades-6-to-8/s18.md. Only the separate s19.md starter failed the course unit plan command. check_safety.py reported all tools clean.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 now gives each student five brisk minutes during the six baseline watches on 232.
2. Field 5 now budgets the complete demonstration and private practice in short sessions, including the 237 rotation.

unitplan.py check: 0 failures on s18.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:18": {"docs/courses/physical-education-grades-6-to-8/s18.md": "0d0b009c2ff9a6d4"}} -->
