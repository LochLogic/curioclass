STATUS: FAIL
Line: unit health-grades-3-to-5 20

I read “Signs and helpers” cold in its stored and rendered forms against the grade 5 frame, scope, day rows, progression and subject guidance. As found, the starter had an accurate day list but lacked the instruction, retrieval, assessment and family materials needed to teach this optional body-safety unit. Five of six firm findings were fixed in the plan. The generated standards block still assigns Unit 20 two indicators that the frame assigns to units 12 and 3.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s20.md:65 (as found) | FIRM | Safety and family choice | The day notes require a first-page leave-out notice, advance bilingual notice and a disclosure procedure. The first page and family field give the teacher none of these. | Put the leave-out note first, supply the day 82 English and Spanish notes, identify the private home and school routes, and give the disclosure steps before any rehearsal. Fixed. |
| s20.md:38 (as found), rendered s20.md:17 and 18 (after fixes) | FIRM | Indicator ownership | Both assessment rows and the generated standards block assign ownership to Unit 20. Frame row 20 owns none, and the day 85 note explicitly makes both codes practice only. | The written plan now labels the check as feedback. Correct the shared renderer to show S4.5.4 owned in unit 12 and S3.5.1 in unit 3. The generated conflict remains open. |
| s20.md:10 (as found) | FIRM | Skill instruction | The model, cases, facts, source notes, handoffs and withdrawal of the step card are writer prompts. A child could be asked to perform a skill without having rehearsed it. | Teach the three decision facts, model Lee's telling line, rehearse Kit's in pairs, withdraw the card on day 84, and identify prior and returning skills and dated sources. Fixed. |
| s20.md:26 (as found) | FIRM | Retrieval | Field 4 says there is no retrieval. Day 84 retrieves g4-v-body-safety for five minutes whether or not unit 13 ran. | Give the no-blame and keep-telling bridge, a fictional prompt, two sample replies and a teaching move for a miss. Fixed. |
| s20.md:38 (as found) | FIRM | Assessment and exit | Neither assessment row contains an item. There is no independent day 84 exit, error key or means to judge the day 85 skill, facts and valuing evidence. | Add the day 84 choice with a reason, goal map, five day 85 prompts owned by 20.1, step guide, samples, accommodations and error letters. Fixed. |
| s20.md:57 (as found) | FIRM | Time and response | The starter reserves no time for written rehearsal, the check, private marking or the required retry in the next lesson. | Budget both 30-minute meetings, list their print materials, allow 60 minutes after class to mark 30 sheets, and count a four-minute retry once at the next lesson's exit. Fixed. |
| s20.md:5 (as found) | SOFT | Calendar label | The header's days 118 and 123 are correct within grade 5, but its wording makes them appear inconsistent with ledger days 418 and 423. The title also repeats the unit number. | Use the frame title and label both sets of school-day numbers in the header. Fixed. |

Counts: 6 FIRM, 1 SOFT.

For the layer above: The curriculum sources agree. In the shared renderer, change the ownership lookup in scripts/unit_skeleton.py at lines 1705 to 1713 to use the frame's indicator owners for this course. Bare codes on practice-only days 84 and 85 must not confer ownership. Re-render field 2 to read “practiced here, owned in unit 12” for NHES.S4.5.4 and “practiced here, owned in unit 3” for NHES.S3.5.1, then re-read the rendered unit.

For the layers below: none.

Checked:

- Compared both complete day-list rows against the CSV fields, including notes. Both match word for word. Section 20.1 spans days 84 and 85. The end check is on day 85. Day 88 excludes the sensitive unit.
- Checked the grade 4 and grade 6 progression handoffs, the two practice indicators, both violence-prevention outcomes, the return to unit 18 when omitted and the day 82 family notice.
- Read the health guidance and field requirements. Checked the limits on disclosure, written rehearsal, home and school help, the no-blame message and an alternative that requires no personal information. There is no course DEFAULTS.md.
- Checked the three facts against the named sources, including HECAT 2021 Violence Prevention, grades 3 to 5, and the national child abuse hotline's description of guidance. The federal child-welfare prevention page remains marked “browser check” in field 10. CDC and child traumatic stress network materials opened.
- Checked five distinct fictional cases, the model, supported rehearsal, feedback, card withdrawal, both self-checks, the independent exit and unseen check. Each of the three facts has one application item. The valuing item credits a fact-based reason. Each teacher-judged prompt has look-fors and two sample answers.
- Day 84 uses 5 + 7 + 8 + 4 + 4 + 2 = 30 minutes, with 15 pairs working together. Day 85 uses 5 + 2 + 7 + 9 + 4 + 3 = 30 minutes, with independent responses collected together. Marking is 30 sheets × 2 minutes after class. The next lesson's exit holds the retry.
- Initial unitplan.py output for rendered s20.md: writer prompts at lines 26, 27, 28, 29, 32 and 33 (plus 15 more), Spanish family note missing at line 101, and missing goal map. Final output: PASS docs/courses/health-grades-3-to-5/s20.md. No u20 section file was named.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Header and fields 2 and 9 now give the leave-out, disclosure and family procedures.
2. Fields 2, 3 and 10 now give a modeled skill, rehearsal, withdrawal, handoffs and sources.
3. Field 4 now gives the five-minute bridge and retrieval.
4. Fields 5 and 6 now contain the exit and assessment prompts, scoring examples and error register.
5. Fields 5, 7 and 8 now allocate class time, print materials, after-class marking and the next-lesson retry.

unitplan.py check: 0 failures on s20.md. Result after fixes: FAIL. The generated field 2 ownership claim remains.

<!-- read-hashes {"unit:health-grades-3-to-5:20": {"docs/courses/health-grades-3-to-5/s20.md": "18f7181a2b4ebd24"}} -->
