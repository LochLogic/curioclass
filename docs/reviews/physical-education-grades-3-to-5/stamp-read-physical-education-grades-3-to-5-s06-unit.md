STATUS: FAIL
Line: unit physical-education-grades-3-to-5 6

Unit 6 failed as found. The eight-day schedule matched days.csv, but the starter left the teaching sequence, checks and response as writer prompts. I read s06.md with its rendered facts against the frame, scope and sequence, day rows, progression, standards and PE planning guidance. The corrected file passes the mechanical check. Its rendered field 2 still assigns the safety standard to a later owner, contradicting the frame and the day 61 row. The locations below refer to the plan as found unless labeled otherwise.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:10 | FIRM | Skill sequence | The placeholder title and teaching prompts supply no usable sequence from first watched swing to independent play or handoff. | Use the frame title, model and watch each tool, establish the day 55 baseline, withdraw the cue card on day 59 and trace the skills into the later units and checks. |
| s06.md:35 | FIRM | Retrieval | Days 55 and 56 name prior skills but give the teacher no task or way to act on a miss. | Open with a self-toss catch on day 55 and a tee swing on day 56. Slow the toss or model the finish and watch a retry. Retrieve SEL's four steps on day 57. |
| s06.md:45 | FIRM | Assessment and errors | Four blank items and an empty error register leave no observable answer, scoring decision or reason for a retry. | Write the five-toss long-tool item, carried three-hit paddle observation, named and demonstrated reset, and one conduct observation. Supply criteria, samples, access options and matching error letters. |
| s06.md:48 and rendered s06.md:16 after fixes | FIRM | Standards ownership | The stored item and the rendered standard say the safety expectation is begun here and owned later. The frame assigns SHAPE.S3.5.4 to Unit 1 and day 61 calls it review. | Correct the stored item to swing-space and line safety in review. Correct the generated field 2 ownership label as specified below. Only the stored correction was possible here. |
| s06.md:52 | FIRM | Daily evidence | The goal map is an instruction to the writer. The six teaching days have no exit shapes to check against their goals. | Give days 55 to 60 one production task each with a changed case, an observable response and a separate practice shape. Use the final wall closure as the carried paddle evidence. |
| s06.md:66 | FIRM | Time and response | There is no marking rotation for 30 children and no day 62 response tied to their marks. | Budget six four-minute visits on day 61, take the paddle mark on day 60, and assign day 62 retries from the teacher's cue marks, including the one-child path. |
| s06.md:70 | FIRM | Safe delivery and sources | The day rows mention a hoop and a line, but the plan leaves feeder position, retrieval, actual swing clearance, access and the evidence possible without a bat unresolved. The source and sensitivity fields are blank. | Specify side feeds beyond reach, an empty ball path, tools-down collection, heat and wet-weather controls, adaptations and a pending long-tool observation where required. Name the sources and the outstanding safety and sensitivity reads. |
| s06.md:74 | FIRM | Required family note | Field 9 contains a writer instruction in place of the bilingual active-break note required by the PE approach. | Provide the same gentle sock-tracking activity and voluntary reset in English and Spanish. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: Correct the shared source of the field 2 facts displayed by plan_facts.py. For day 61's ~SHAPE.S3.5.4, render “Review of Unit 1: keeps the swing space and waiting line safe.” The frame's Unit 1 and Unit 6 rows, scope assessment pattern, and days.csv day 61 already agree. The renderer regenerates the conflicting ownership text on every read.

For the layers below: none.

Checked:

- Verified section 6.1, days 55 to 62, school days, kinds, goals, codes, assessed and retrieval days, supplies and safety notes. Compared every cell of all eight day-list rows verbatim with days.csv.
- Traced g3-strike-tools and g3-calm, their grade 2 inputs, the Unit 2 tracking retrieval, the SEL handoff, the grade 4 and 5 returns, and the grade 3 year-end carry. Checked the four named standards, including the distinction between ownership and review.
- Checked the skill and cue sequence, the baseline, the six exits, the four assessment rows, look-fors and samples, privacy, class and home access, the short path, equipment and the PE fields. There is no course DEFAULTS.md. The activity uses dry land and has no named cultural sport or dance.
- Checked 30 children in 35 minutes. Day 60 allows 30 × 24 seconds for the wall closure. Day 61 allows 6 × 4 minutes for marking plus 11 minutes for setup, warm-up, cool-down and closure. The 35-minute response belongs to day 62.
- Initial unitplan.py diagnostics named rendered s06.md lines 27, 28, 29, 30 and 33 for writer prompts, line 34 for 19 more, and line 113 for the missing Spanish note. It reported FAIL on s06.md (7) and a separate missing Goal map failure. The final run printed PASS for s06.md. Neither run reported a Unit 6 section file.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2 and 3 now give the first watched tries, baseline cue, card withdrawal, changing game and handoffs.
2. Field 4 now supplies both retrieval prompts and the teacher's response to a miss. Field 2 locates the SEL retrieval.
3. Fields 5 and 6 now contain the four scored items, contrasting samples, accommodations and diagnostic errors.
4. Field 5 now maps each teaching day to its exit and practice.
5. Field 7 now budgets the paddle closure, check and response, with a retry for each error.
6. Fields 8 and 10 now specify the safe setup, restricted-space and injury paths, materials, sources and outstanding checks.
7. Field 9 now includes the home activity in both languages.

The ownership finding is partly corrected. Field 2 names Unit 1 as the safety owner and field 5 scores the review, but the rendered field 2 still says “owned and assessed later.”

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-3-to-5:6": {"docs/courses/physical-education-grades-3-to-5/s06.md": "a00e702058b20bc7"}} -->
