STATUS: FAIL
Line: unit computer-science-grade-1 2

I read the unit 2 plan for days 7 to 12 with its rendered facts and checked it against the frame, scope and sequence, day rows, progression and named standards. The read found four firm faults. Three were repairable in the unit plan. The required facts view still inserts the full text of four standards in field 2, contrary to the frame's instruction to state each action in the plan's own words.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:8 (rendered field 2), frame.md:44 | FIRM | Standards wording | The generated block reproduces the statements for E1-ALG-PS-01, E1-ALG-IM-03, E1-ALG-ML-02 and E1-SOC-HU-15 verbatim. They reappear after the plan is edited. | In the shared computer science unit-plan renderer, print the four IDs and let the authored field describe their actions. Remove the generated statement sentences and “Parts, by verb: whole standard.” |
| s02.md:12 | FIRM | Tower trace | With the brick flat and the cube centered, both orders give the same total height. Pressing an overhang tests balance but gives no defined shorter tower. The day 8 row and frame both call for “a tall steady tower, a short wobbly one.” | Use a common base and the same cube, thin brick and removal cards in two orders. The taller cube remains centered in one run. The thinner brick remains overhanging in the other. |
| s02.md:13 | FIRM | Day 10 build | The directions began with each child drawing steps for one part. Children could complete the exchange without deciding what the parts were. Both days.csv and the frame require that “each pair splits a new class job into its parts and step-cards.” | Have partners split the whole job together before each child sketches steps for one part. Pass the combined plan to the next pair to test. |
| s02.md:99 and s02.md:101 | FIRM | Short-period response | The 25-minute path sent the fifth spoken group to day 14. The only response schedule there used 3 + 8 + 12 + 5 + 2 = 30 minutes. | Hear the group during the three-minute retrieval, model for 5, repair in pairs for 9, gather fresh evidence for 4 and pack for 4. |
| s02.md:49 | SOFT | Item 4 picture cues | Only the book and fish sequences explicitly show earlier examples. A child could circle the two panels with a collection of examples. | When drawing the four sequences, show comparable prior inputs and outputs in all four, including repeated switch settings and keyed sums. Let the relationship in each sequence distinguish the answers. |

Counts: 4 FIRM, 1 SOFT.

For the layer above: Have the shared facts renderer emit the owned IDs alone in field 2 for computer science. Verify the merged view against frame.md lines 43 to 45 and STANDARD.md's quoting rule. The authored unit already explains each action using the children's tasks.
For the layers below: none.

Checked:

- Compared each of the six day-list rows word for word with all six printed CSV columns. Checked the skills, section, calendar, kinds, retrieval rows, days 11 and 12 observations, day 13 check and day 14 response. The plan claims no unit 2 cross-subject prerequisite or readiness check.
- Followed the three kindergarten prerequisites, four grade 2 handoffs, and the plans and attribute cards reused on days 16, 20 and 23. Traced the worked tower, the unseen star and frog sequences, both packing and labeling orders, and the attribute guesses. Checked the six unplugged days, practice codes, family note, class-only jobs, pretend login and fictional feelings cards.
- Solved the embedded exits and assessment items, checking the keys, separate marks for parts and order, teacher look-fors and paired examples. The mid-year check samples both unit 1 safety and responsible use. The earlier hardware record carries forward unscored.
- Checked the observation load for 30 children. Fifteen explanations at 20 seconds take 5 minutes on each observation day. Day 13 allows 3 + 5 + 18 + 4 = 30 minutes. Five groups at 3 minutes use 15 of the 18 independent minutes. In 25 minutes, four groups use 12 of 13 independent minutes, with the fifth heard before reteaching on day 14.
- Confirmed both dated day 11 uses in the primary research. The Speciale abstract describes the Turin loan records. The cited Lee supplement did not open in this read. Figure 3 and section 4.1 of the main paper confirm the cat-image example. The archived teaching sequence remains provisional as the frame specifies. [Speciale et al., 2023](https://arxiv.org/abs/2303.11746) and [Lee et al., 2022, figure 3](https://openaccess.thecvf.com/content/CVPR2022/papers/Lee_Autoregressive_Image_Generation_Using_Residual_Quantization_CVPR_2022_paper.pdf#page=6)

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Field 2, day 8. Both builds use the same cards and reset to the same base. Brick, remove, cube ends tall and steady. Cube, remove, brick ends low and rocks under pressure.
2. Field 2, day 10. Each pair decides the parts, writes the rows and gets a trial by a different pair. Passing plans onward also works with 15 pairs.
3. Field 7. The shorter observation and response schedules each total 25 minutes. They preserve the observations, fifth spoken group, fresh response evidence and four-minute cleanup.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:computer-science-grade-1:2": {"docs/courses/computer-science-grade-1/s02.md": "875c944cb4eac878"}} -->
