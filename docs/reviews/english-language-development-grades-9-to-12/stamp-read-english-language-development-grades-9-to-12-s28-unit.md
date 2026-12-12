STATUS: FAIL
Line: unit english-language-development-grades-9-to-12 28

I read s28.md in full with plan_facts.py, the frame and scope for Unit 28, its 16 days.csv rows, the progression and handoffs, the three named standards and the specified ELD guidance. As found, this was a starter with 25 writer placeholders and no runnable assessment. The day list matched. Six hard gaps are repaired. The remaining gap is evidence that the proposed day 494 text is unseen. The frame requires a search including section plans and items.csv before adoption, outside this cold read. Locations below refer to the original file.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s28.md:40-45,85 | FIRM | unseen text | The day 494 description says checked unused but supplies no selection or evidence. A repeated text could invalidate all four interpretive prompts. | Check the Block Island cod episode identified in field 10 across docs/ and data/, including section plans and items.csv, with authority to read those files. If clear, confirm the passage in fields 5 and 10. Otherwise replace it and rekey I1 to I4. |
| s28.md:45-57 | FIRM | assessment | All five assessment rows lack items. Neither the interview nor the revised product can be judged against the stated parts. | Supply four interpretation prompts, one interview heard once, six writing cues, look-fors, paired samples per entry point, access and advancement rules. |
| s28.md:11-18 | FIRM | language ladder | No worked bridge from the host to the two audiences or usable supports for independent performance. | Model Twain's time shift, build and revise together, change interview to email, specify each support and removal date. |
| s28.md:22-36 | FIRM | retrieval | The ten-minute retrieval has no prompts or repair, leaving students without grade 11 unable to enter the task. | Map both unit 19 handoffs and give two five-minute attempts with models and retries plus the three-minute return on 487. |
| s28.md:59,89 | FIRM | daily evidence | No goal map or merged section fields for the only section. There are no exit tasks to show whether the next step is reachable. | Add 13 practice and exit pairs, keyed tickets, teacher moves, access and a timed run for each teaching day in the merged plan. |
| s28.md:65-77 | FIRM | response | No error interpretations, marking plan or response moves. Day 496 cannot group or reteach from the blank assessment. | Link misses to single-error repairs, allocate teacher time separately and plan four rotations with a paper path. |
| s28.md:81-87 | FIRM | privacy and access | The required pre-unit bilingual note and instructions for keeping personal writing optional during partner feedback are missing. | Provide both versions, the adult student's choice, private folders, labels-only partner planning, invented alternatives and sensitivity guidance. |
| s28.md:1-7 | SOFT | heading | The starter repeats the unit number and leaves the section-length question in the heading block. | Name The personal statement with the host and minutes. Keep 28.1 intact and list the optional break after 487 for the lead. |

Counts: 7 FIRM, 1 SOFT.

For the layer above: In days.csv day 482 replace "levels 3 and 4: the frames" with "levels 3 and 4: hear the teacher model the frames, then work from the story map alone" to clarify the owner-year rule in days 481 and 490 and scope line 12. No change to the assessed demand. On day 494 change "Unseen content, written by Curio Class" to "Unseen public-domain passage selected by Curio Class, with original prompts" to match the goal and frame. Neither clarification blocks teaching.

For the layers below: none.

Late leans

- g12-la-narrate to ela:e12-lit-structure (week 9), (d) stands as written. Day 482 teaches the before/after contrast and tone on the current ELA unit 1 text ahead of ELA unit 3.
- g12-si-narrate to ela:e12-presentation (week 18), (d) stands as written. Days 485 and 489 teach and rehearse the interview and unsent email using the concurrent seminar, without requiring ELA unit 8.

Checked:
- Days 481 to 496, section 28.1, counts 4/2/7/2/1, all 16 day rows exactly against CSV, skills, codes, retrieval only, no mid-unit assessment, check 494 and 495, respond 496, mid-year return 558 to 559 and unit 34 handoff. No separate tools, supplies or safety columns.
- Language, entry points, withdrawal, home-language planning, privacy, accommodations, samples and error keys. Checked passages in [Twain, chapter 9](https://www.gutenberg.org/files/245/245-h/245-h.htm) and [Franklin, Block Island episode](https://www.gutenberg.org/files/20203/20203-h/20203-h.htm). The Franklin source supports the key. Prior classroom use remains unverified.
- Each of 13 teaching rows totals 45. Ten trios × 6 minutes = 60 across two days. Day 494 takes 9 + 30 + 6 = 45, day 495 takes 5 + 30 + 10 = 45. Feedback outside class takes 30 × 3 = 90. Response takes 5 + 4 × 8 + 8 = 45.
- Initial unitplan.py check on s28.md reported TODO(writer) at rendered lines 11, 27, 28, 29, 30 and 20 more from 33, missing Spanish at 126, FAIL (7), plus FAIL exit-kind for the absent goal map. Final output was PASS docs/courses/english-language-development-grades-9-to-12/s28.md. No u28 section lines.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:
1. Field 5 supplies the assessment tasks and keys for all three entry points. The passage clearance finding remains open separately.
2. Field 2 carries the models and timed withdrawal through independent work.
3. Fields 3 and 4 restore handoffs, retrieval, repairs and the host note.
4. Field 5 and U3 to U11 supply the goal map, daily evidence and merged teaching plan.
5. Fields 6 to 8 route errors to timed repairs and supply the paper path.
6. Fields 9 and 10 and U6 and U9 provide both notes, privacy controls and source records.

unitplan.py check: 0 failures on s28.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:english-language-development-grades-9-to-12:28": {"docs/courses/english-language-development-grades-9-to-12/s28.md": "228917caa9d7c209"}} -->
