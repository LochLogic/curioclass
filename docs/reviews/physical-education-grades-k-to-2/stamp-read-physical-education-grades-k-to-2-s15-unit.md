STATUS: FAIL
Line: unit physical-education-grades-k-to-2 15

I read Circuit sequences with its generated facts against the frame, scope and sequence, ten day rows, progression handoffs, seven named indicators and PE planning guidance. The cold read found three FIRM faults. The teaching move for stretching is now explicit. Two generated statements still contradict the course records, so the unit is waiting for correction before its final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s15.md:14 (rendered lines 13 to 19) | FIRM | Indicator ownership | The generated text says six indicators begin here and will be owned later. Units 1, 2, 6, 8 and 9 already own them. The written plan identifies the owners correctly. | Render all six as used again in grade 2. Reserve the later-ownership label for an indicator whose owner actually comes later. |
| s15.md:91 (rendered lines 133 to 134) | FIRM | Equipment | The generated supplies field says “none named.” The day 162 note specifies cones, tape lines and mats. A suitable soft surface is required for the hands-down task. | In the generated field, distinguish tools from supplies. List the cones, tape lines and mats from the notes and retain the frame's soft-surface alternatives. |
| s15.md:12 | FIRM | Teaching before assessment | Day 164 modeled when and how to stretch. It asked why, but supplied neither explanation in the teaching move before the children had to give one. | On day 164, explain after warm-up that warm muscles stretch more easily, and at cool-down that slow stretching helps the body settle. |
| s15.md:47 | SOFT | Transfer | The day 169 playground game could be the same game of tag used for the day 165 exit. | Give the child a distinct situation, such as a slow stretch after hiking up a hill, and retain the single request for a reason. |
| s15.md:46 | SOFT | Scoring | The hold has examples for a steady finish and an immediate step away. Teachers must infer how to mark a child who holds for one count. | Describe one steady count followed by a step as “partly.” Use the same threshold at baseline and check. |

Counts: 3 FIRM, 2 SOFT.

For the layer above: In frame.md line 27, distinguish indicators introduced before ownership from indicators reused after ownership, as scope-and-sequence.md line 18 does. In the shared facts renderer, use the owner grade for the six reused indicators and include the equipment named in the day notes. The existing progression owners and day rows supply the needed facts.

For the layers below: none

Checked:

- All ten day-list rows match days.csv word for word. Section 15.1 owns days 161 to 170 and all four assessment rows. Retrieval on days 161, 162 and 164, the shortened paths, grade 1 and grade 3 handoffs, and the grade 2 course-level checks agree with the governing records.
- The teacher watches the first solo sequence. Children change speed and direction, perform a partner's routine and put away the cue card on day 168. The eight teaching-day exits have observable criteria and contrasting responses. Day 169 repeats the baseline landing and hold on a fresh route. The teacher carries one private conduct observation from practice.
- Six groups of five at three minutes each use 18 minutes. Five 30-second turns and a 30-second change fit each visit. Setup, warm-up, cool-down, closure and put-away use the other 12 minutes. The 20-minute version allows six two-minute visits. Day 170 holds the response.
- Checked warm-up before stretching, one-way lanes, clear mats, standing finishes on hard floors, indoor and equipment-free alternatives, heat and hydration, private effort and pulse, permitted movement and deferred observations. The unit stays on dry land. The plan names its safety source to check before classroom use. The course DEFAULTS.md is absent.
- Before and after the edit, unitplan.py printed `PASS docs/courses/physical-education-grades-k-to-2/s15.md`. It printed no Unit 15 section-file findings. Regenerating the facts after the edit reproduced both discrepancies.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:

1. Field 2, line 12, now teaches the warm-up and cool-down reasons on day 164, before the corresponding exit and check. The ownership and equipment findings remain in the generated fields.

unitplan.py check: 0 failures on s15.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:15": {"docs/courses/physical-education-grades-k-to-2/s15.md": "84b5b2cadc7d5641"}} -->
