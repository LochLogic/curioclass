STATUS: PASS
Line: unit physical-education-grades-6-to-8 10

Read cold: s10.md in full, a merged one-section document with U3 to U11, both raw and through plan_facts.py; the frame's unit 10 row and the lines naming unit 10 (grade outcomes, seams, models carried, cross-subject, sensitivity, the mid-year check); the scope's unit 10 section, "How the band runs", course-level checks, the shorter path and "A shorter period"; days.csv days 121 to 135; the progression rows g7-fitt-principles, g7-effort-aerobic and g7-skill-fitness-use, with one hop to the grade 6 rows they assume and to days 175 to 239, where the plan says training returns; and the context pages. The plan agrees with the layers above:
- Kinds 3/3/3/2/1, codes, cues and settings match.
- Retrieval sits on days 122 and 123 with no readiness check.
- Day 129 holds the carried closure watch and the conduct record, and conduct closes on day 131.
- S2.8.11 is covered in full: a FITT part, overload, progression, specificity and a second activity each get their own prompt.
- The 64-session drops (124, 125, 126, 128) and the fold of 125 into 127 match.
- Effort ratings stay private, there are no maximum tests, and heat steps are in place.

The cue card goes on day 128, or on day 127 on the short path, before the check. Every minute total adds up. No FIRM found. Verdict: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/physical-education-grades-6-to-8/s10.md:44 | SOFT | item | Item 1 looks only for "the planned small overload", but the frame's carried station is "changed by one principle (overload or progression)". | Make it "Watch for the planned small overload or progression step." |
| docs/courses/physical-education-grades-6-to-8/s10.md:57 | SOFT | key | Item 4c accepts "progression" with a reason, which blurs the key against error F. | Keep "overload" as the key and file the other answer under F, or ask about "this one increase" only. |
| docs/courses/physical-education-grades-6-to-8/s10.md:46 | SOFT | item | Item 3's 45-second hold is short for judging a pace kept "for the time set". | Name the time set, for example two minutes, if the rotation allows it. |
| docs/courses/physical-education-grades-6-to-8/s10.md:126 | SOFT | source | The CDC heat URL (extreme-heat/...) differs from unit 9's (heat-health/...), and the talk-test page could not be opened by an automated read. | Browser check both URLs and make the two units agree. |

Counts: 0 FIRM, 4 SOFT.

For the layer above: none
For the layers below: none. The merged document holds U3 to U11, so there is no separate section plan.

Checked:
- Header kinds and school days (grade 7 days 39 to 56) against days.csv; the day list rendered from days.csv.
- Codes, cues, settings and check content against the frame and the scope, including the per-part prompts for S2.8.11.
- Retrieval rows and days against days.csv; no readiness check is needed on day 132, and unit 11 retrieves on day 135.
- The 64-session and ten-days-short folds.
- The skill arc and the day the cue card is withdrawn.
- Every item and exit: one ask, a new case (cycling, tennis, a hill walk, Mina, softball), look-fors with two samples, and error letters.
- Minutes:
  - 45-minute days: 4+6+5+24+3+3, day 122 at 8/22, day 131 at 5/23/5.
  - The half sheet: 120+70+45+65 = 300 s.
  - Day 131 rotation: 6 x 3.5 = 21 min. Day 122 baseline: 1.5 + 0.5 + 6 = 8 min.
  - 35-minute variants all sum to 35.
- Safety, privacy, heat and room-with-nothing against the frame and APPROACH; standards grepped.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:10": {"docs/courses/physical-education-grades-6-to-8/s10.md": "ea82ec6f0d207705"}} -->
