STATUS: FAIL
Line: unit computer-science-grade-1 2

I read Unit 2, Plans in parts, with its generated facts, the grade 1 frame and scope, the day rows, the progression handoffs and the computer science planning rules. The six-day teaching sequence and the mid-year check fit the calendar. The read found six hard faults. Five were repairable in s02.md. The required facts view still inserts the full wording of all four owned standards, contrary to the computer science quoting rule.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:8 (generated field 2) | FIRM | Standards wording | The facts view inserts four complete CSTA statements before the authored activities. STANDARD.md lines 42 to 49 require IDs and task-specific wording in plans. | In the shared computer science facts output, show each ID with its action in Curio Class wording. Keep the stored statements in the standards reference. |
| s02.md:48 | FIRM | Independent scoring | Item 3b asks a child who selected a decoy such as washing the shelf to order packing steps inside that choice. Blank rows do not tell the child which job parts to sequence. The frame requires separate evidence for finding parts and ordering steps. | Capture 3a first, then give every child the same two pictured part headings and four shuffled steps for 3b. |
| s02.md:97 | FIRM | Evidence for marking | The teacher records oral answers during class and scores the paper later, but loose step and activity cards can move when the sheets are collected. The paper then loses the child's answer. | Fix the card placements to each child's answer rows as they work. Have the child leave a crayon mark for the private-picture choice. |
| s02.md:50 | FIRM | Answer key | Item 5's key says both boxes have triangles. The item specifies two different shapes, which could equally be squares and rectangles. A wrong box alone also cannot identify the feature a child used. | Specify both outlines in both boxes, test a new outline, and use error E only when there is evidence of reasoning by shape. |
| s02.md:20 | FIRM | Handoff | The plan labels the kindergarten handoffs strong. The frame's kindergarten seams mark this handoff weak because several constructs repeat. | Use the frame's weak designation and name what the retrieval tasks extend. |
| s02.md:12 | FIRM | Practice claim | Explaining which tower tips supports IC3. The task also claims ESR1 without asking children to consider whom the change affects. | Have children use their result to explain which order would help the next builders keep their tower standing. |
| s02.md:61 | SOFT | Answer cue | Seeing the consequence prompt in 9b can suggest “ask” before a child commits to the rule choice in 9a. | Keep 9b under a flap until the child marks 9a. Added to the collection instructions already being fixed. |
| s02.md:71 | SOFT | Exit evidence | The pencil-case exit gives the desired result. It shows whether a child can modify the plan, but reveals little about the child's prediction. | On the exit card, let the child choose a change and show the predicted end state before trying it. |

Counts: 6 FIRM, 2 SOFT.

For the layer above: Change the shared facts renderer for computer science field 2 to emit the IDs and task-based actions only. For this unit those actions are splitting a class job, explaining what a reordered step changes, recognizing choices and pictures made from examples, and sorting jobs by what people and computers do well. Verify the four stored statements no longer appear in the rendered plan. The frame, scope, day rows and progression support the unit as written.

For the layers below: none.

Checked:

- All six day-list rows match days.csv word for word. Section 2.1 has four Understanding days, one Fluency day and one Application day. The six retrieval openings, two observation days, day 13 check, day 14 response and shorter paths agree with the scope. No readiness sitting or cross-subject prerequisite is due.
- Traced both tower orders, the one-step change, the hidden-star and frog items, and the two packing sequences. Checked the four owned skills, their kindergarten and grade 2 links, the saved plans for days 16 and 20, and the attribute cards for day 23.
- Solved the exits and assessment, checked error letters and teacher-judged examples, and distinguished each child's earlier order explanation from the unscored hardware record. Tested the revised 3b scoring with a child who missed 3a.
- For 30 children, 15 explanations at 20 seconds take 5 minutes on each observation day, within 14 minutes of pair work. On day 13, settling, reading, individual work and collection take 3 + 5 + 18 + 4 = 30 minutes. Five spoken groups take 15 of the 18 individual-work minutes. In 25 minutes, four groups take 12 of the 13 available minutes. The fifth is heard before reteaching on day 14.
- All six teaching days use paper or objects. The review covered supplies, access, invented login details, fictional feelings cards, the family note and the provisional base mapping. The Turin library abstract supports the loan-history example. The image supplement could not be opened here. Figure 3 and section 4.1 of the authors' main paper confirm the cat example. [Speciale et al., 2023](https://arxiv.org/abs/2303.11746) and [Lee et al., 2022](https://openaccess.thecvf.com/content/CVPR2022/papers/Lee_Autoregressive_Image_Generation_Using_Residual_Quantization_CVPR_2022_paper.pdf#page=6).

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:

1. Items 3a and 3b now record the child's part choice before opening the common ordering packet.
2. Fields 7 and 8 preserve paper answers for after-class scoring.
3. Item 5 and its key now specify the example shapes and score the observable answer.
4. Field 3 now follows the frame's kindergarten handoff.
5. Field 2 now gives ESR1 a task on day 8.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL. The four verbatim statements still appear in the regenerated facts view.

<!-- read-hashes {"unit:computer-science-grade-1:2": {"docs/courses/computer-science-grade-1/s02.md": "14d9226b9f281016"}} -->
