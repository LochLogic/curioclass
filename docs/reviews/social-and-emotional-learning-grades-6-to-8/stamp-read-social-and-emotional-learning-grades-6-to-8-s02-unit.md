STATUS: PASS
Line: unit social-and-emotional-learning-grades-6-to-8 2

As found, unit 2 failed its contributor read. Its day list matched the course, but the file was a starter: a teacher had no prompts to give, no answers to judge and no schedule for hearing 30 individual rehearsals. I compared the complete plan and its rendered facts with the frame, scope and sequence, day rows, progression handoffs, six named standards and SEL planning requirements. The corrected plan passes. Locations in the table refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:1, 7, 11-18 | FIRM | Teaching sequence | The title repeats “Unit 2.” The section names, models and withdrawal points are placeholders. The plan expects six skills without giving the teacher their steps. | Use the frame's title and groups. Model each skill pair on days 11, 14 and 17, coach with cards the following day and remove them for individual work on days 13, 16 and 19. |
| s02.md:22-23 | FIRM | Handoff | The unit leaves blank which earlier moves students can use and how this unit supplies the next unit and the mid-year check. | Identify the six grade 5 handoffs, unit 1 retrievals, the ELA evidence link, unit 3's day 22 scale bridge, the day 30 written sample and the later grade 7 and 8 returns. |
| s02.md:36-44 | FIRM | Retrieval | All nine openings name a skill but leave the prompt and the response to a miss unwritten. | Give a character case, a prompt per retrieved skill and a model for the missed step, all within the five-minute opening. |
| s02.md:48-57 | FIRM | Assessment | Day 20 promises a written page and individual evidence from a pair rehearsal. Its three rows contain no items, answers or scoring criteria, and there is no rehearsal strip. | Supply three unseen cases with seven separately scored prompts, a look-for and two sample answers for each, and two distinct unseen rehearsal strips with individual look-fors and samples. |
| s02.md:53-55 | FIRM | Section ownership | All three check rows belong to 2.3 in the starter. Section 2.1 teaches feeling words and the think-feel-do chain. | Assign SA3 and SA5 to 2.1. Keep SA4 and the honest-option rehearsal with 2.3, while administering the written items on day 20. |
| s02.md:59 | FIRM | Daily evidence | The missing goal map leaves no way to judge roles and strengths on day 16 or verify the private interest steps on day 19. | Map each teaching day to its practice and fresh exit. Use separate SA1 and SA2 prompts on day 16 and a covered, steps-only SA9 checklist on day 19. |
| s02.md:65-73 | FIRM | Marking and response | The sole error row is blank. The plan schedules no time to observe each pair or mark the page and gives the teacher no repair for day 21. | Link sample misses to step-level errors, observe nine pairs on day 19 and six on day 20, budget 60 minutes after class for written marking, and use the class sheet for up to four groups on day 21. |
| s02.md:77-87 | FIRM | Teacher and family materials | The roles map, private page and family activity depend on unwritten materials. Day 21 directs the teacher to send English and Spanish notes, but field 9 provides neither. | Specify the paper materials and privacy controls, give both family notes with the mild-to-strong word activity and leave-out IDs, and record the original scenes and sensitivity checks. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:

- All 11 day-list rows match the day, school day, kind, goal, codes and note in days.csv word for word. Checked section membership, per-day skills, retrievals and assessment flags separately. The file has no separate supplies, tools or safety columns.
- Checked the six grade 6 progression rows, their grade 5 and grade 7 neighbors, the named CASEL codes, the four-step stop-think-choose card, the 1 to 5 feelings scale and the core link. The course has no DEFAULTS.md.
- Checked the nine teaching-day exits, supports, test keys, invented pressure, private SA9 evidence, disclosure route, family activity and sources against the SEL standard, approach and lens. Nothing requires a student's own feelings, conduct, language or family history.
- For 30 students the full path uses 13½ minutes for nine pairs on day 19 and nine minutes for six on day 20. On day 20 a student's 14 minutes of page work and 1½-minute pair slot fit the 20-minute work block. The once-weekly path marks all 15 pairs during Application and gives the page and the response separate minutes.
- Initially, unitplan.py reported TODOs at rendered s02.md lines 11 and 31 to 34, then line 37 (“and 26 more”), no Spanish family note at line 126, and no goal map. Final checker line: `PASS docs/courses/social-and-emotional-learning-grades-6-to-8/s02.md`. No unit 2 section-file line appeared.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Header and field 2 now give the unit title, section names, six skill models, paired practice and the first unaided days.
2. Field 3 links prior instruction to specific retrievals, the following unit and the course-level sample.
3. Field 4 supplies all nine retrieval openings and repairs.
4. Field 5 supplies the written check, watched rehearsal, scoring samples and access options.
5. Field 5 assigns each assessed skill to its teaching section.
6. Field 5 maps all nine teaching days and locates the day 16 and day 19 evidence.
7. Fields 6 and 7 give error-specific repairs, marking minutes and the full and once-weekly response schedules.
8. Fields 8 to 10 specify paper materials, bilingual family wording, source records and sensitivity checks.

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.
<!-- read-hashes {"unit:social-and-emotional-learning-grades-6-to-8:2": {"docs/courses/social-and-emotional-learning-grades-6-to-8/s02.md": "3c6f7ee8417081c5"}} -->
