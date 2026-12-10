STATUS: FAIL
Line: unit health-grades-3-to-5 6

I read s06.md in full, both as written and with its facts rendered, against the grade 3 frame and scope, the two day rows, the progression handoffs, the named standards and the shared health and unit-plan requirements. The read found three hard faults. Two were fixed on day 25. The generated standards labels still contradict the course's teaching and assessment order.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:12 (field 2, rendered lines 17 and 18) | FIRM | Standards ownership | The renderer says both indicators begin here and are owned and assessed later. The frame places the NHES.S3.5.1 assessment in unit 3. Unit 4 already practices NHES.S4.5.4 before unit 6, and grade 4 unit 12 owns it. | Have the shared renderer describe a tilde as practice toward the indicator. Give ownership timing only when it comes from the owning row. |
| s06.md:32 | FIRM | Retrieval key | The key required a different trusted adult, but the case never identified the first adult. A child answering “her teacher” could give the same answer for either adult. | Name the teacher and the teacher's response before asking whom else Luz could tell. |
| s06.md:20 | FIRM | Skill model | Field 4 promised to model choosing another adult that day. Luz's worked example stopped at her first request, before the step Nell's exit required. | Continue Luz's model through a request to her aunt after the teacher takes no action. |
| s06.md:60 | SOFT | Exit look-for | “A reason based on the case” can include the teacher being at the bus stop without explaining why Nell can seek help again. The existing sample does give that reason. | Specify that the reason connects Nell's next move to the driver's failure to help or to her right to tell about unwanted touch. |

Counts: 3 FIRM, 1 SOFT.

For the layer above: The lead should correct the shared field 2 renderer. For this unit, label NHES.S3.5.1 as practice of the indicator owned in unit 3 and NHES.S4.5.4 as further practice after unit 4 toward ownership in grade 4 unit 12. The frame, scope and progression rows already give the correct sequence.

For the layers below: none.

Checked:

- The day list matched all six printed columns of both days.csv rows word for word. Section 6.1 has understanding on day 25 and the end-of-unit assessment on day 26. Day 25 retrieves g2-v-body-safety in five minutes and works if the earlier unit was left out. Grade 4 unit 13 takes the next handoff. The grade 3 course-level checks exclude the sensitive content.
- The day 23 English and Spanish notes cover preview, leave-out and decision-making. The two freed days extend unit 4. Practice uses fictional cases and printed telling lines. Students can participate privately. The plan gives the four school disclosure steps and identifies where a home educator can seek help.
- Both days serve HECAT.V.HBO8 and HECAT.V.HBO9. I checked the skill model, boundary practice, card withdrawal, the day 25 exit and all five day 26 items, including their prompts, owners, look-fors and sample answers. The check uses two unseen scenes with staged continuations, one item per fact and a valuing item judged on its reason.
- The cited [CDC violence prevention module](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_v.pdf) supports the two outcomes and the no-blame fact. The [2021 peer education guide](https://www.missingkids.org/content/dam/netsmartz/itc/downloadable/Peer%20Education%20Kit.pdf#page=8) supports the picture-request example. The [2023 activity pack](https://www.blacktown.nsw.gov.au/files/assets/public/v/1/community/cp-week-activity-book-2023.pdf#page=10) did not open for this read. I verified the advice on unsafe secrets and repeated telling against [Childhelp's guidance](https://childhelp.org/safe-vs-unsafe-secrets-how-to-talk-to-kids-about-the-difference/).
- Day 25 totals 5 + 8 + 7 + 3 + 4 + 3 = 30 minutes. Day 26 totals 6 + 2 + 16 + 3 + 3 = 30 minutes with 15 pairs rehearsing at once, followed by individual work. Marking 30 sheets at 90 seconds each takes 45 minutes after class. The private retry has three minutes at the next lesson's exit.
- Checked the tools, paper supplies, home task, two private self-checks and the provision for the later dated expert read. There is no course DEFAULTS.md. The unit-plan checker printed PASS for s06.md and no lines for unit 6 section files.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:

1. Field 4 identifies Luz's teacher as the first adult, so the key can distinguish a different helper.
2. Field 2 models Luz telling her aunt. In the same practice block, partners identify Kit's boundary and how to respect it before rehearsing the printed telling line.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL. Both incorrect ownership labels still appear when the plan is rendered.

<!-- read-hashes {"unit:health-grades-3-to-5:6": {"docs/courses/health-grades-3-to-5/s06.md": "491ff6ba313111eb"}} -->
