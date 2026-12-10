STATUS: FAIL
Line: unit physical-education-grades-k-to-2 13

I read unit 13 in full with its generated facts, the frame, scope and sequence, daily rows, progression handoffs and PE planning guidance. The day list matched exactly and the end-of-unit assessment fit both periods. As found, five faults affected what children could practice or show, and two generated statements contradicted the course records. The five teaching and assessment faults are fixed. The two generated statements still appear on a fresh rendering.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:6 (rendered line 15) | FIRM | Standard ownership | The rendered facts say kindness begins here and is owned later. Unit 10 teaches SHAPE.S3.2.5 on day 106 and assesses it on days 110 and 111. Day 142 reviews it. | Render “review of SHAPE.S3.2.5, owned by unit 10” for this day’s tilde code. The authored field already gives the correct owner. |
| s13.md:6 (rendered line 20) | FIRM | Carried model | The rendered facts say the frame names no model. Frame line 217 carries cue words into every later motor unit. Both unit 13 progression rows name `cue-words`. | Resolve the frame’s “every later unit” entry against the unit’s progression rows and render `cue-words` in field 2. |
| s13.md:93 | FIRM | Equipment and first practice | The empty-room instruction supplied paper for the check after empty-hand rehearsal. A child following that route could first handle the scarf during the scored task. | Give pairs a paper scarf from the first sweep on day 137, then give each dancer one during the check. |
| s13.md:69 | FIRM | Assessment before practice | Item 1 requires one repeating pattern using two dances. Day 143 ran three separate dances in succession, and day 144 specified practicing each to its own beat. Neither practice asked children to join figures from two dances within one phrase. | Rehearse the transition from La Raspa heels to a scarf sweep on one beat on day 144, then try a different pair of figures. |
| s13.md:51 | FIRM | Prompt and scoring | Item 3 asked for any two levels. A middle and a high shape answer that prompt, but the day 145 goal and scoring guide require a high and a low shape. | Ask for one high shape and one low shape in either order. Keep the shape itself the child’s choice. |
| s13.md:53 | FIRM | Access to conduct evidence | Field 8 offered solo dancing. Field 5 required a partner exchange from every dancer and gave the solo dancer no way to show the same kindness in the circle. | Let a child offer the next turn to the teacher from their own spot in the circle. Keep one observation on day 142 or short-path day 144. |
| s13.md:14 | FIRM | Motor content | The frame’s unit 13 row and `g1-dance-moves` include sliding. The plan’s line practice specified stepping and gave children no slide to try. | Model the slide on day 137, observe an individual try, then use it in the scarf dance in spaced lines. |
| s13.md:36 (rendered lines 66 and 70) | SOFT | Check timing | The same three-minute note appears twice without its per-group qualifier. Field 7 gives the usable budget. | Render the note once with “two to three minutes per group of five.” |
| s13.md:109 | SOFT | Source credit | The La Raspa link names the host of the PDF. The title page names Mexico City’s federal education authority as issuer. | Credit Autoridad Educativa Federal en la Ciudad de México, activity 18, and retain the existing link. |

Counts: 7 FIRM, 2 SOFT.

For the layer above: The lead should correct the shared generation of field 2 to identify unit 10 as the owner of SHAPE.S3.2.5 and carry `cue-words` into unit 13. The frame, scope, daily rows and progression already supply those facts. Regenerate and re-read field 2.

For the layers below: none.

Checked:

- Compared all six printed columns on all 12 days, 136 to 147, word for word with days.csv. Checked section 13.1, day kinds, daily skills and codes, end flags and the 64-session substitutions. The day 136 retrieval and unscored baseline, grade 1 year-end carry and grade 2 handoff agree with the parent records.
- Traced the first teacher-watched tries, changing conditions, the three dances, cue card removal on day 143 and the day 144 closure. Checked each teaching-day exit and each assessment prompt, movement criterion, meeting and missing example, section owner and response.
- Checked both groups of 15. Each day has three groups of five at three minutes each, leaving seven of the 16 focus minutes for movement and transitions. Each group’s three minutes include marking. Setup and instant activity, warm-up, focus, cool-down and closure total 3 + 4 + 16 + 4 + 3 = 30 minutes.
- Checked clearance, the hard-floor and wet-weather options, equipment and heat, dry-land use, partner choice, injury guidance, private marks, body language, disability access and the English and Spanish family note. The cultural swap requires an open-to-teach source and a sensitivity read before classroom use.
- Checked the three named indicator entries. The Dutch archive documents Seven Jumps in both places, the teaching guide shows the circle and standing balance, and the Mexican activity describes alternating heels and partner work. [Dutch song archive, example 2](https://www.liederenbank.nl/genre_detail.php?lan=nl&zoek=danslied), [Seven Jumps guide, p. 11](https://folkways-media.si.edu/docs/folkways/artwork/EA00050.pdf#page=11), [Mexican family activity kit, activity 18](https://www.imss.gob.mx/sites/all/statics/pdf/guarderias/kit-acvtividades-socioemocionales.pdf#page=108).
- After the edits the checker printed `PASS docs/courses/physical-education-grades-k-to-2/s13.md`. It printed no unit 13 section-file findings. A fresh `plan_facts.py` render still printed both incorrect field 2 statements.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 8 now supplies paper scarves for practice and assessment.
2. The day 144 goal map now teaches the two-dance transition before item 1.
3. Field 5 now asks for both levels that item 3 scores.
4. Field 5 now gives a solo dancer an observable turn exchange in the circle.
5. Field 2 now teaches and uses the slide in the scarf line dance.

unitplan.py check: 0 failures on s13.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:13": {"docs/courses/physical-education-grades-k-to-2/s13.md": "89b4040564635255"}} -->
