STATUS: PASS
Line: unit social-and-emotional-learning-grades-9-to-12 15

I read s15.md in full with plan_facts.py, the frame, scope and sequence, day rows, SEL progression and adjacent handoffs, named standards and shared guidance. As found, FAIL. The starter had the right eight teaching days but left the instruction and evidence unwritten. The initial check flagged 23 writer markers (rendered lines 11, 29 to 32 and 18 more from 35), Spanish missing at rendered line 119 and no goal map. Locations below refer to the original source.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s15.md:7-23 | FIRM | Teaching sequence | Neither group has a model, rehearsal sequence or independent transfer for its grade 11 skills. | Name both sections, model on 150 and 154, rehearse twice per group and withdraw on 153 and 157. Tie the five handoffs to their later retrieval days. |
| s15.md:11-18,69 | FIRM | Safety | The day 150 disclosure note alone leaves the pressure roles and private alternatives unspecified. | Reserve pressure for paper or the teacher, use invented cases only, allow private responses and carry reporting and home routes. |
| s15.md:36-37 | FIRM | Retrieval | Only one of three and one of two required rows have prompt slots. Neither opening can run. | Ask all three prior moves in Studio Turns on 150 and both in Poster Crew on 154. Model misses during rehearsal. |
| s15.md:41-51 | FIRM | Evidence | The starter labels 157 as the assessment and omits the widened Check. Neither has usable items or keys. | Begin individual rehearsal evidence on 157. Finish on 158 with the decision page and SA4 and SM4 samples. Add the goal map, look-fors and contrasting answers. |
| s15.md:57-65 | FIRM | Response | “None” leaves out the shared Respond on 159 and no errors route to a repair. | Map A to G to four step groups on 159, separate marking time and dispose of the sheets. |
| s15.md:69-79 | FIRM | Required materials and family access | The offer sheets, private cue, bilingual family activity and leave-out information required above have no plan. | Specify the paper kit, record the invented sources, and provide both languages, private price comparison and leave-out instructions. |
| s15.md:1 | SOFT | Title | The heading repeats Unit 15. | Use the frame title, Weighing evidence for choices. |

Counts: 6 FIRM, 1 SOFT.

For the layer above: none
For the layers below: none

Checked:
- Eight day rows match days.csv word for word. Two Understanding, four Fluency, two Application. Check and Respond sit on separate course rows.
- Five grade 11 rows, grade 10 and 12 links, seven codes including both earlier samples, section ownership, core link and hidden-fee rehearsal.
- Safety, disclosure, private alternatives, invented scenarios, paper records and family choices. No external factual claim needed verification.
- For 30 students, 10 pairs × 2 minutes on 157 and at most 5 × 2 on 158. Day 157 totals 5 + 2 + 8 + 20 + 5 = 40. Day 158 totals 5 + 12 + 4 + 4 + 10 + 5 = 40. Day 159 totals 5 + 24 + 8 + 3 = 40. Estimates only. The five minutes in the generated time hint refer to the opening in days.csv.
- No section file findings from unitplan.py.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:
1. Header and fields 2 to 3 now name the sections, steps, practice, release and seams.
2. Fields 2 and 5 specify disclosure, safe roles and private participation.
3. Field 4 supplies five prompts across two openings with repair on a miss.
4. Field 5 separates Application from Check, supplies the items and keys, and caps remaining pairs.
5. Fields 6 and 7 link errors to the shared response and time marking separately.
6. Fields 8 to 10 supply paper materials, bilingual practice and source records.
unitplan.py check: 0 failures on s15.md. Result after fixes: PASS.
<!-- read-hashes {"unit:social-and-emotional-learning-grades-9-to-12:15": {"docs/courses/social-and-emotional-learning-grades-9-to-12/s15.md": "fa006d72d597ac64"}} -->
