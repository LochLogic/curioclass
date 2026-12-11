STATUS: FAIL
Line: unit physical-education-grades-6-to-8 6

I read Unit 6, Dances in many styles, with its rendered facts, the frame, scope and sequence, calendar, linked progression rows and PE guidance. The original plan had a baseline that did not fit the opening, a knowledge item about a predicted change, and an exit that required a calm step. All three are fixed. The rendered plan still assigns retrieval to a response-only day and claims a whole conduct standard that the frame places in Unit 4.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:26, rendered field 4 lines 56 to 58 | FIRM | Retrieval placement | The facts table schedules g5-review-experiences, g4-reasons-strengths and g5-goal on day 79. Its retrieval cell is empty. Scope line 143 reserves all of day 79 for response and places reasons to move on day 81. | In the facts renderer, use scheduled retrievals for the current day. A forward reference in a response-day note must not generate an assignment. Unit 6 should display just the two day 67 retrieval rows. Open. |
| s06.md:18, rendered field 2 line 16 | FIRM | Standard ownership | The rendered field labels SHAPE.S3.8.1 “whole standard.” Frame line 306 calls it review. Day 76 records it with a tilde, but day 78 closes that mark with a bare code. | Mark the carried day 78 code as review in days.csv and display it in field 2 as a review from Unit 4. Keep the observation on day 76 and the close on day 78. Open. |
| s06.md:10 and 95 | FIRM | Time and baseline | The original day 67 rotation took 24 minutes. Even without marking, 30 individual 32-beat performances at 80 beats per minute take 12 minutes. The scope places retrieval and the baseline in the opening. The original eight minutes for instant activity and warm-up together also cut into the separate five-minute warm-up. | Observe two dancers at once during the retrieval. Restore the separate warm-up, focus, cool-down and closure within each 45-minute budget. Fixed. |
| s06.md:44 | FIRM | Knowledge check | Day 78 asks for “one way self-expression changed how a person joined in.” The original item asked “How could expressing an idea through that move change how much Ari joins in?” Full credit was possible for a prediction without explaining a change that happened. | Give two observations of Ari in a new case. Ask for a reason linking the expressive choice to the observed change and score that link. Fixed. |
| s06.md:64 | FIRM | Optional calm step | The scope says “Calm steps are offered.” The exit required the student to show the sequence “after a private calm step,” making the step a condition of the showing. | Offer the step before the small-group showing. Judge the showing alone. Fixed. |
| s06.md:45 | SOFT | Transfer | Item 3 verifies participation from experience, but a student can carry the same preference and reason straight over from the private record. | Give the new activity break one concrete condition, such as a shared space with no equipment, and accept any experience-based choice that fits. |

Counts: 5 FIRM, 1 SOFT.

For the layer above: In data/plans/physical-education-grades-6-to-8/days.csv, day 78, replace only SHAPE.S3.8.1 with ~SHAPE.S3.8.1. In the rendered facts, label that code as review from Unit 4. Generate the field 4 retrieval table from scheduled tasks, excluding the forward reference on day 79. After regeneration, verify that only g5-gym-dance-sequence and g5-review-experiences appear, both on day 67.

For the layers below: none.

Checked:

- All 14 printed rows match the six displayed days.csv columns word for word. Checked section 6.1, kinds, goals, skills, codes, assessed days, both grade 5 retrievals, grade 7 handoffs, the grade 6 year-end check and shorter paths. No course DEFAULTS.md was present.
- Checked the four named indicators, all PE unit fields, the first watched tries, changing partners and formations, cue-card withdrawal on day 74, each teaching-day exit and all four assessment items with their examples and section owner.
- Verified 15 pairs × 32 seconds = 8 minutes on day 67. On days 76 and 77, six groups × 4 minutes = 24 minutes. On day 78, 4 setup and cleanup + 5 instant activity + 5 warm-up + 23 dance stations + 3 cool-down + 5 knowledge = 45 minutes. Day 79 also totals 45.
- Checked spacing, dry floors, partner changes, water and heat, medical restrictions, body talk, privacy, a room without equipment and both family notes. The original partner dance can be taught while the cultural choice awaits its sensitivity read.
- Verified the Ciénaga description of partners dancing without touching and the education guide's short steps in several directions. The sources do not establish that the class's partner switches belong to that form. [Ciénaga account, PDF page 32](https://www.mincultura.gov.co/direcciones/patrimonio-y-memoria/Documents/plan-especial-de-salvagurdia-cumbia.pdf#page=32) and [Incubando, annex 5, PDF page 132](https://www.colombiaaprende.edu.co/sites/default/files/files_public/rural-adultos/2_Coleccion_Avanzada_Educacion_para_Jovenes_Adultos_Mayores/2_Modelos_Educativos_Flexibles/2-3_MEF_Grupos_Creativos_Juveniles/7_Documentos_y_guias_de_trabajo_CLEI5/INCUBANDO-C5.pdf#page=132).
- The final checker line was `PASS docs/courses/physical-education-grades-6-to-8/s06.md`. It printed no Unit 6 section-file lines. Re-rendering after the edits reproduced both open findings.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Fields 2, 4 and 7 now place both retrieval and an individual transition mark inside day 67's opening. Field 7 gives the check and response days their full warm-up and closure. The short path fits the activity record inside rehearsal on day 76.
2. Field 5, item 2 now asks students to explain the change between two observed rounds of participation. Its scoring guide distinguishes an explanation from naming the move.
3. Field 5, day 76 now offers the calm step before the showing. The exit measures the four-phrase performance.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-6-to-8:6": {"docs/courses/physical-education-grades-6-to-8/s06.md": "b9215d99e35399b2"}} -->
