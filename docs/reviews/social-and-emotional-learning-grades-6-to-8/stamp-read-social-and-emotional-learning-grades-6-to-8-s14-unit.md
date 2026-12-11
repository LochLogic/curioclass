STATUS: PASS
Line: unit social-and-emotional-learning-grades-6-to-8 14

The cold read found an unfinished starter for *Values that cost*. Its 11 day rows matched the ledger, but a teacher could neither teach the planned progression nor administer or respond to its assessment from the starter. I read the unit in full with its rendered facts, frame, scope and sequence, day rows, eight standards, progression handoffs and SEL planning requirements. The findings below use the starter's line numbers. All nine were fixed in s14.md and re-checked.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s14.md:1 | FIRM | Teaching and safety | The unit had a placeholder title. Fields 1 and 2 gave no section names, worked scenes, skill steps, model withdrawal or teacher direction for the sensitive cases. | Name the three groups, model all eight skills, withdraw the cards on days 141, 144 and 147, and give explicit privacy, pressure-role, disclosure and health boundaries. |
| s14.md:22 | FIRM | Handoffs | Field 3 left the prior learning, its strength, and the later uses blank. | Trace the grade 7 groups through unit 13's decision steps to the grade 8 returns, the day 159 sample, grade 9 and the core-course link. |
| s14.md:36 | FIRM | Retrieval | The openings and conditional bridge were named, but every prompt and response to a miss was blank. | Supply the earlier-depth invented case for each opening, the step to re-model and the ten-minute bridge when unit 4 was omitted. |
| s14.md:55 | FIRM | Assessment | None of the four written parts or the watched refusal had an item, key, look-fors or contrasting samples. | Write four unseen cases and a separate two-turn refusal, with a keyed example, a diagnostic miss and an accessible response route for each. |
| s14.md:55 | FIRM | Ownership | All four written rows assigned ownership to 14.3, which teaches only RS6 and SA7. | Give SA2 to 14.1, SA4 and SA6 to 14.2, and both parts of RS6 to 14.3. The Check still runs on day 148. |
| s14.md:60 | FIRM | Evidence across the unit | No goal map or usable evidence directions covered the nine teaching days, the SA1 and SO7 observations, or the private SA9 and SA7 pages. | Map each day's verb, exit and practice. Provide the day 141, 144 and 147 cases, keep private-page content off the sheet, and place the two extra written parts on the once-weekly path. |
| s14.md:70 | FIRM | Response and time | A blank error register and marking plan left no way to see all 30 refusals, mark written evidence or choose a day 149 repair. | Add the eight error-specific repairs, divide 15 pairs across days 147 and 148, set aside marking time and group by the most frequent missing steps. |
| s14.md:82 | FIRM | Materials and sources | A teacher had no list of the cards and private pages to put in students' hands. The plan supplied no case or source record to go with them. | Identify the paper supplies, teacher key and fidelity sheet. Name the original scenes, curriculum sources, outstanding print work and sensitivity checks. |
| s14.md:86 | FIRM | Family note | The promised English and Spanish note, its optional home activity and the leave-out information were absent. | Give both versions, the refusal steps, the class cue, an optional adult example and the eight omitted skill IDs. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:

- Compared all 11 day rows word for word with days.csv. Verified section boundaries, kinds, goals, skills, codes, retrievals, evidence dates, core and health links, and the mid-year sample.
- Checked the eight grade 8 SEL rows and their corresponding grade 7 and grade 9 rows. Checked the named CASEL codes, the frame's card words, SEL STANDARD, the lens, APPROACH and the shared unit fields. No course DEFAULTS.md was present.
- Solved the assessment cases against the samples and section owners. Checked that the second push stays hidden until the first refusal, private pages stay with students, and disclosure goes through the school's reporting route and counselor.
- For 30 students, nine pairs × two minutes = 18 minutes on day 147. Six pairs × two minutes = 12 teacher minutes during independent writing on day 148. Each called pair uses two minutes of its own 20-minute writing block. Four short answers fit the remaining 18 minutes. Marking after class is 30 × two minutes = 60 minutes. Day 149 uses 5 + 8 + 12 + 5 = 30 minutes.
- The initial unitplan.py check reported unresolved writer markers, a missing Spanish family note and a missing goal map for s14.md. After fixes it printed `PASS docs/courses/social-and-emotional-learning-grades-6-to-8/s14.md`. Neither run named a unit 14 section file.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Header and field 2 now name *Values that cost*, its three sections, teaching steps, independent trials and safety boundaries.
2. Field 3 identifies the handoffs, including unit 15 and the day 159 return.
3. Field 4 gives retrieval prompts, responses to misses and the conditional unit 4 bridge.
4. Field 5 supplies all four written parts and the watched refusal with scoring evidence.
5. Field 5 assigns each assessed part to the section that taught it.
6. Field 5 maps the nine teaching days, private evidence, Application observations and short-path evidence.
7. Fields 6 and 7 connect errors to repairs and allocate rehearsal, marking and response time.
8. Fields 8 and 10 identify the paper materials, original scenes, sources and print work.
9. Field 9 supplies the bilingual family note and leave-out list.

unitplan.py check: 0 failures on s14.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-and-emotional-learning-grades-6-to-8:14": {"docs/courses/social-and-emotional-learning-grades-6-to-8/s14.md": "625eb7cb3fe7370b"}} -->
