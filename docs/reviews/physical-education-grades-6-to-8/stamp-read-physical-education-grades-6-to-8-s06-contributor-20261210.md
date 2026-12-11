STATUS: FAIL
Line: unit physical-education-grades-6-to-8 6

I read Unit 6, Dances in many styles, with its rendered facts, frame, scope and sequence, calendar, progression links and PE guidance. Its 14 day rows matched the calendar exactly. As found, the rendered plan assigned retrievals to a response-only day. The skill key, cue recall, access to the beat and shorter-period timings also needed corrections. Those four faults are fixed in the plan. The generated retrieval table still conflicts with the calendar.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:26, rendered field 4 | FIRM | Retrieval placement | The table places g5-review-experiences, g4-reasons-strengths and g5-goal on day 79. Its note mentions those rows to explain a later retrieval. Its retrieval cell is empty. | Have the shared renderer use the structured retrieves cells for this course. Show g5-gym-dance-sequence and g5-review-experiences on day 67 only. Remove the three day 79 placements. Open. |
| s06.md:45 | FIRM | Skill key | A dancer could rush through each phrase, wait for beat one and receive the highest transition mark. The key gave no separate decision about performing the sequence to the beat. | Judge the four phrases in the requested order against the pulse. Keep the three-join scale for baseline growth. Fixed. |
| s06.md:30 and s06.md:52 | FIRM | Short-period timing | Fifteen pair watches of 32 seconds fill eight minutes. The short opening has four. The written showing and check schedules also total 45 minutes, ten beyond a 35-minute class. | Use ten 24-second trio watches in the short opening. Give six groups 3½ minutes each on the showing and skill days, and budget the knowledge sheet separately. Fixed. |
| s06.md:50 and s06.md:80 | FIRM | Access to the beat | The timing tasks offered an audible pulse, and the day 72 key required voice. A dancer who counts accurately by signing could miss the exit solely because of the response mode. | Offer a visible, unnumbered pulse and score spoken or signed counts against movement at the join. Fixed. |
| s06.md:16 and s06.md:50 | FIRM | Cue recall | Field 2 required each dancer to recall the cues. The assessment only invited recall, so the teacher could omit it entirely. | Give every dancer unaided cue recall in day 77 closure, separate from the movement mark. Fixed. |
| s06.md:12 | SOFT | Footwork wording | In the original partner phrase, “close” leaves a novice unsure which foot bears weight before the next side step. | For the first four beats, say “Step right, touch the left foot beside it, step left, touch the right foot beside it.” |

Counts: 5 FIRM, 1 SOFT.

For the layer above: Correct the shared retrieval-table renderer used by plan_facts.py. For this course, show a retrieval only on a day whose retrieves cell names the row. In days.csv, day 67 has the two grade 5 retrievals, day 79 has none, and day 81 has g5-goal and g4-reasons-strengths. The scope and calendar already agree.

For the layers below: none.

Checked:

- Compared all six printed cells on each of the 14 days against days.csv, plus the section, kinds, skill ids, codes, checks, retrievals, supplies and safety notes. Checked the 11 teaching-day exits, observed examples, item ownership, feedback and response.
- Checked the two owned progression rows, their two prerequisites and five onward links, the four named SHAPE codes, the dance and SEL handoffs, and the year-end checks on days 94 and 95.
- Day 77's calendar goal says “End-of-unit check, day 1: a four-phrase sequence to the beat in the rotation, the baseline cue "transition".” The frame's Unit 6 row calls for a “four-phrase sequence to the beat” and the baseline cue “transition.” The revised key collects both observations in one showing.
- Checked the watched first tries, cue-card withdrawal on day 74, actual participation records, private conduct marks, partner spacing, optional contact, dry-land, indoor and no-equipment options, medical accommodations, body privacy and the bilingual home activity.
- Verified the source details behind the candidate dance. The original classroom partner phrase remains available pending the sensitivity read. [Ciénaga community account, PDF page 32](https://www.mincultura.gov.co/direcciones/patrimonio-y-memoria/Documents/plan-especial-de-salvagurdia-cumbia.pdf#page=32) and [Colombian education guide, annex 5](https://www.colombiaaprende.edu.co/sites/default/files/files_public/rural-adultos/2_Coleccion_Avanzada_Educacion_para_Jovenes_Adultos_Mayores/2_Modelos_Educativos_Flexibles/2-3_MEF_Grupos_Creativos_Juveniles/7_Documentos_y_guias_de_trabajo_CLEI5/INCUBANDO-C5.pdf#page=132).
- Recalculated for 30 dancers. Five 32-beat runs at 80 beats per minute take two minutes per group, leaving two minutes per group in the full rotation and 90 seconds in the short rotation. Both knowledge-day schedules include five minutes for the sheet. Checked the day 72 and day 75 folds on the relevant reduced paths.
- The final checker printed `PASS docs/courses/physical-education-grades-6-to-8/s06.md`. It printed no line naming a Unit 6 section file. Rendering the facts again reproduced all three incorrect day 79 placements.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 scores the whole sequence and the baseline cue independently. Fields 6 and 7 give a repair for rushing within a phrase.
2. Fields 4 and 5 fit the shorter baseline, showing, skill check and knowledge check into the shorter period.
3. Field 5 supplies a visible pulse and accepts signed counts against the same beat.
4. Field 5 gives every dancer a cue-recall task after the showing.

unitplan.py check: 0 failures on s06.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-6-to-8:6": {"docs/courses/physical-education-grades-6-to-8/s06.md": "69a87d5e11a5a1ee"}} -->
