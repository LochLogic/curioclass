STATUS: PASS
Line: unit physical-education-grades-9-to-12 20

I read s20.md in full with plan_facts.py, the frame and scope and sequence, day rows, progression handoffs, named indicators, PE guidance, course defaults and unit fields. As found, the starter failed. Its 34 writer placeholders left section 20.1 without instruction or usable checks. The initial checker flagged the placeholders, missing Spanish note and missing goal map. The table uses original file lines. The completed merged plan passes this contributor read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s20.md:91-101 | FIRM | Safety and access | Resistance and mat work have no operating controls, accessible alternative or private recording procedure. | Specify inspection, clearance, weather, unloaded practice, supervision, medical restrictions, no-gear options and private summaries. Supply both family texts, the adult choice and safety sources. |
| s20.md:10-22 | FIRM | Skill progression | No baseline cue, watched first trial, grade 11 bridge, change of conditions or withdrawal precedes the skill check. | Model steady alternation on 255, bridge the term log, change pace with one-cue feedback, remove the card on 261 and repeat the cue in the student's session. Name the returns. |
| s20.md:50-56,63-68 | FIRM | Ownership | The rows claim ownership on plain-code days and assign conduct ownership to elective units. The frame and progression give grade 12 no new indicators. | Retain the day codes, describe the seven sampled parts as reuse and assign the items to section 20.1 only. |
| s20.md:30-41 | FIRM | Prerequisites | No usable fallback items, keys, repair or retrieval for the two entry paths. | Check the three grade 10 rows only for students without grade 11 on 254, repair inside 255 and retrieve all three grade 11 links on 256. |
| s20.md:45-70 | FIRM | Assessment | Both check days lack tasks, keys and scoring evidence. | Supply S, K1 to K6 and C with samples, error letters, product revision windows, accommodations and the group swap. Mark C once from practice. |
| s20.md:72,101-103 | FIRM | Daily evidence | The only section lacks teaching steps and exits linking the twelve goals to independent evidence. | Complete the goal map and merged U3 to U11, including a fresh task and two samples per teaching day. |
| s20.md:78-87 | FIRM | Response | No error register or way to act on marks before the next readiness check. | Map A to H to contrasts and retries, time marking separately and reserve the last ten minutes of 269 for unit 21. |

Counts: 7 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:
- All 15 day rows matched days.csv word for word. Section 20.1 spans 255 to 269 with 1 Understanding, 2 Fluency, 9 Application, 2 Check and 1 Respond. No u20 section diagnostics.
- Both grade 12 skills, three grade 11 links, fallback, SEL goal steps, short paths, mid-year transfer and unscored year-end review. The generated ownership gloss is superseded in field 2 by the progression. The five-minute note is per watched group.
- Baseline watch takes 6 × 2 = 12 minutes within moving practice. On each check day 3 × 5 = 15 minutes cover 15 students while 15 write. The swap covers 30. The day totals 5 + 5 + 15 + 15 + 3 + 2 = 45 with 23 moderate minutes available even to writers. Response uses 35 + 10 = 45.
- Draft, written feedback and revision before scoring, unaided cue, private growth, one conduct mark, look-fors, samples and new cases.
- Space, equipment, weather, medical access, privacy, adult choice and source limits. Checked the Nova Scotia school safety guide, Fitness Activities, pp. 53 to 55. Specialist safety and sensitivity reads remain separate.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:
1. Fields 8 to 10 and U9 to U10 now give safety controls, accessible alternatives, bilingual family guidance and sources.
2. Fields 2 and 3 now specify the skill sequence, bridge and handoffs.
3. Fields 2 and 5 distinguish grade 12 reuse from original indicator ownership.
4. Field 4 now supplies the day 254 fallback, repair and day 256 retrieval.
5. Field 5 now specifies both rotations and the teacher's scoring guide.
6. Field 5 and U3 to U11 now connect each teaching day to practice and independent evidence.
7. Fields 6 and 7 now link marks to repairs and protect the next readiness slot.
unitplan.py check: 0 failures on s20.md. Result after fixes: PASS.
<!-- read-hashes {"unit:physical-education-grades-9-to-12:20": {"docs/courses/physical-education-grades-9-to-12/s20.md": "4d802e7f5d353fd4"}} -->
