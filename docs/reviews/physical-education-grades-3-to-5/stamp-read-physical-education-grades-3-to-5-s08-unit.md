STATUS: FAIL
Line: unit physical-education-grades-3-to-5 8

I read s08.md in full with its generated facts, the unit's eight ledger rows, its frame and scope, the progression handoffs, the three named standards and the PE planning requirements. As found, the day list was accurate, but the file was a starter. A teacher had no retrieval prompt, independent assessment items, marking guide or plan for safe partner turns. Seven faults were fixed in the plan. Two statements supplied by the facts renderer still contradict the approved course records.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:68 (as found) | FIRM | Partner and space safety | The supplies prompt gave no way to run a two-hand turn safely, decline contact or adapt the task in a crowded room. | Field 8 now gives the layout for 30, a no-contact turn, a freely released hold, floor and weather adjustments and permitted moving or resting roles. |
| s08.md:44 (as found) | FIRM | Assessment and daily evidence | The day 79 items and their scoring criteria were blank. The six teaching days had no exits. | Field 5 now has a four-beat performance in each dance, one private comparison, one observed partner exchange, scoring examples and six exits with different practice cases. |
| s08.md:56 (as found) | FIRM | Marking and response | There was no way to collect the checks for 30 children or use the marks to assign day 80 practice. | Fields 6 and 7 now link four errors to responses and budget five groups of six on day 79. |
| s08.md:10 (as found) | FIRM | Skill progression | The title repeated the unit number. The hook, baseline, cue instruction, withdrawal and handoffs were blank. | Use the scope title and question, watch four beats on day 73, model new figures before partner practice, remove the card on day 78 and name the grade 4 retrievals. |
| s08.md:35 (as found) | FIRM | Retrieval | Day 73 named two prior experiences but gave no prompt or response to a miss. | Field 4 now retrieves the grade 2 three-move sequence and a dance pathway separately in the instant activity, with a demonstration and retry for each. |
| s08.md:76 (as found) | FIRM | Cultural sourcing | The day list named two candidates, but the plan gave no source, terms of use or directions for handling an unconfirmed version. | Field 10 now distinguishes documented features from pending cultural checks, identifies both community-source questions, and gives original practice phrases and a sourced swap. |
| s08.md:72 (as found) | FIRM | Family note | The required English and Spanish note was blank. | Field 9 now offers a four-beat home activity and a dance swap in both languages. |
| s08.md:15 (final rendered view) | FIRM | Generated standard status | The rendered field calls ~SHAPE.S3.5.3 begun here and owned later. Scope unit 5 owns it and the day 79 ledger note identifies it as review. | Have the shared facts renderer resolve the owner before labeling a tilde code. Render “review from unit 5” here and retain the grade 4 ownership of the two motor codes. |
| s08.md:20 (final rendered view) | FIRM | Generated model | The renderer says the frame names no model. The frame's Models carried table, line 268, lists unit 8 under cue-words, and g3-dance-steps carries it in and out. | Have the shared facts renderer include units in the model table's list of later uses. Render cue-words for unit 8. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: none. The frame, scope, day rows and progression already supply the correct facts. Both outstanding fixes belong to shared rendering.

For the layers below: none.

Checked:

- All eight displayed day rows match days.csv word for word. Section 8.1 spans days 73 to 80. Day 73 retrieves and takes the baseline, day 79 checks, and day 80 responds. The grade 3 year-end check precedes the unit. The short path drops day 75.
- The skill and code columns agree with the scope. The grade 2 sequence feeds the grade 3 phrase. Grade 4 retrieves it on days 126 and 146. The private grade 3 sheet travels forward. Dance class supplies movement elements.
- The day 79 ledger calls for “a four-count pattern to the beat in each dance” and “one way the two dances differ in formation or step.” Scope unit 8 calls for “a four-count pattern in each; one difference; kindness in the line”. The independent items sample all three outcomes. Every teaching-day exit and check has an observable response and contrasting examples.
- Each five-minute rotation allows two minutes for both patterns and partner conduct, two minutes for six private responses at 20 seconds each, and one minute to record and switch. Five rotations take 25 minutes. Entry and warm-up (5), cool-down (3) and closure (2) bring the total to 35. Day 80 has its own 35-minute allocation.
- Checked space, contact choice, disability and injury roles, body talk, weather and the no-equipment path. The unit uses dry land. Field 10 names the sources consulted for dance formations and the remaining sensitivity check for the specific versions. No band DEFAULTS.md is present.
- The initial unitplan.py check reported writer placeholders, missing Spanish and a missing goal map for s08.md. The final check printed PASS docs/courses/physical-education-grades-3-to-5/s08.md. Neither run named a unit 8 section file.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Field 8 supplies the partner, space, weather and access controls.
2. Field 5 supplies the day 79 items, six exits, look-fors and examples.
3. Fields 6 and 7 connect the teacher's marks to timed assessment and response.
4. The title and fields 2 and 3 now show how the grade 3 phrases develop and return.
5. Field 4 supplies both retrieval prompts and responses to a miss.
6. Field 10 gives the cultural sources, their limits and the swap instructions.
7. Field 9 supplies the bilingual family note.

unitplan.py check: 0 failures on s08.md. Result after fixes: FAIL. The two generated field 2 statements persist after rendering the corrected plan.
<!-- read-hashes {"unit:physical-education-grades-3-to-5:8": {"docs/courses/physical-education-grades-3-to-5/s08.md": "a97f8d88d8cb7085"}} -->
