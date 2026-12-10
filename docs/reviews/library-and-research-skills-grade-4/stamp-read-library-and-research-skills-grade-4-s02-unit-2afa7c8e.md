STATUS: FAIL
Line: unit library-and-research-skills-grade-4 02

I read Unit 2, *Notes that answer*, from the plan and its rendered facts, against the frame, scope and sequence, seven day rows, progression handoffs and library requirements. As found, the day list was accurate, but the starter left the teaching decisions, check and scoring instructions unwritten. Seven findings were fixed in the plan. One factual contradiction survives in the rendered standards field, so the unit still needs a contributor re-read before its final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:18 (current rendered view) | FIRM | Standard ownership | The generated field says ~AASL.VI.B.2 begins here and is owned later. The frame, scope and progression agree that grade 2 owns it. The corrected authored prose and generated text now give opposite answers. | Render this code as “Revisited from grade 2 (`g2-credit-line`), practiced in the day 11 source list.” Derive the direction of each carried code from its owner. |
| s02.md:47 (as found) | FIRM | Assessment | Day 12 had no prompts or scoring criteria. A teacher could collect no independent evidence of the five named codes. | Supply the otter passage, paired sources, three pages, two-sentence comparison source and two honest-use cases. Give a separate prompt and key for each judgment, with contrasting samples for open responses. |
| s02.md:11 (as found) | FIRM | Inquiry and handoff | The host, teaching moves, supporting questions and skill-card handoff were writer prompts. The plan did not tell a teacher how students move from modeled notes to an independent, shared answer. | Specify the day 7 photo and model, day 8 comparison, day 9 credit lesson, day 10 feedback rounds and card-free day 11 inquiry, with host, audience, search try, conclusion and reflection. Place the course and grade handoffs. |
| s02.md:36 (as found) | FIRM | Retrieval | Three openings were assigned, but each prompt and action on a miss was blank. | Give the log/book, cover and two-note tasks on days 8, 9 and 10, their keys, and ten-minute repairs inside the day's instruction. Bring back the search plan inside day 11. |
| s02.md:55 (as found) | FIRM | Daily evidence | The required goal map was absent. There was no new exit case in the plan to distinguish a correct performance from a miss. | Map all five teaching days. Provide fresh exit cases and keys for days 7 to 10 and evidence from the day 11 notebook, share and self-check. |
| s02.md:61 (as found) | FIRM | Scoring and response | The only error letter was empty. A teacher could neither mark the papers consistently nor form day 13 groups and supply the day 14 counts. | Tie each wrong response to a specific error, score each step on the class sheet after class, give each group a repair and reserve time for a fresh individual try. |
| s02.md:73 (as found) | FIRM | Materials, source record and safety | The teaching materials and source record were blank. The unit supplied no usable account of its makers or directions for the adult handling an unsafe result or disclosure. | Name the printed sets, classroom quantities, makers, science source and remaining production work. Specify closed search, privacy, adult response and a private repair for copying. |
| s02.md:77 (as found) | FIRM | Family choice | Neither language gave families the home activity or the standards left unclaimed if the unit is omitted, as the subject requires. | Give the question, note, grouping and credit routine in English and Spanish, with the three owned codes in each note. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: The curriculum records agree. In `scripts/unit_skeleton.py:1769`, look up the owner of a carried library code before generating its label. For this unit, render VI.B.2 as revisited from grade 2 and IV.A.3 and IV.B.3 as begun here and owned in grade 5. The grade 2 owner is at `data/progressions/library.csv:21`, and the grade 4 placement is at `scope-and-sequence.md:77`.
For the layers below: none.

Checked:

- The seven day-list rows match the six displayed CSV columns word for word. Section 2.1 spans days 7 to 13, with three understanding days, one fluency day, one application day, one check and one respond day. Checked per-day skills, codes, retrievals and the end-assessment flag.
- Checked the frame's seams, all three grade 4 skills, the three incoming and four outgoing progression rows, the six named AASL phrases, and fields 2 to 10 against the shared and library field guides. Checked private credit repairs, printed search, the stop rule, privacy, disclosure response and the makers represented.
- Checked the otter answers against the source text and student prompts. The log and book offer different evidence. The independent log directly challenges the page's claim about the same time and place. Each open assessment item has look-fors and two sample responses. The plan permits large print, verbatim reading and a scribe while the student makes the judgments.
- Day 10 takes 5 + 10 + 4 + 5 + 5 = 29 working minutes. Day 11 takes 13 + 4 + 3 + 3 + 4 = 27. On day 12, 30 students work simultaneously for 12 + 7 + 8 = 27 of 29 working minutes. Marking is budgeted separately at 30 × 2 = 60 minutes after class. Day 13 uses 3 + 10 + 10 + 6 = 29 minutes. The day 14 sheet carries the counts and day 29 checks fresh work.
- Cross-checked the otter passage against the overview and physical characteristics in the federal species account. The observation counts, names and cases on the check are fictional. [Southern Sea Otter](https://www.fws.gov/species/southern-sea-otter-enhydra-lutris-nereis)
- As found, `unitplan.py check` named s02.md at rendered lines 32, 33, 34, 35, 38 and 39 (plus 21 more writer prompts), and at line 125 for the missing Spanish note. It printed `FAIL s02.md (7)` and a separate missing-goal-map failure. After edits it printed `PASS docs/courses/library-and-research-skills-grade-4/s02.md`. Neither run named a Unit 2 section file.

**Late leans**

- g4-primary-secondary / ela:e4-firsthand-secondhand: stands as written. Library teaches the comparison on its own log and book on day 8. ELA first teaches its version in week 24.
- g4-primary-secondary / social-studies:ss4-primary-source: stands as written. Day 8 teaches the distinction on the beaver case before social studies reaches it.
- g4-evidence-notes / ela:e4-research: stands as written. Day 7 models choosing evidence and grouping notes. Day 11 can serve the ELA project when both are in step.
- g4-evidence-notes / science:s4-energy-resources: stands as written. The finished science question is an optional day 11 host. The closed beaver set supplies the whole inquiry.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Field 2 now gives the host, modeled questions, card transfer and withdrawal, and the independent inquiry. Field 3 gives the handoffs and course-level returns.
2. Field 4 now supplies the three retrievals, repairs and day 11 search-plan return.
3. Field 5 now gives the full day 12 assessment with prompts, keys, scoring examples, accommodations and timings.
4. Field 5 now maps every teaching day's goal to its practice and exit evidence.
5. Fields 6 and 7 connect scored errors to day 13 repairs and the day 14 record.
6. Fields 8 and 10 give the materials, source provenance, sensitivity controls and outstanding packet work.
7. Field 9 now gives families the activity and omission information in both languages.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL. The generated ownership statement remains incorrect.

<!-- read-hashes {"unit:library-and-research-skills-grade-4:2": {"docs/courses/library-and-research-skills-grade-4/s02.md": "2afa7c8edcc66573"}} -->
