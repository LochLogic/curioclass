STATUS: PASS  
Line: section biology 1.1

I read the complete section plan, all 11 non-day pieces, the unit plan, the applicable course rules and the supporting data rows. The section preserves the readiness work, the five starting models, both evidence-based revisions and the transfer questions. Its investigation sequence leads coherently into the explicit explanation lesson. No hard fault stands in the section plan or pieces. The day-level paper handoff needs correction before the complete submission goes forward.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u01-1.md:5-7 | SOFT | other | The header links the unit but omits the course, day range, counts by kind and planning disclaimer specified in UNIT-PLAN.md:237-238. | Add “Biology. Unit 1, days 1 to 3. Two Understanding days and one Application day. A plan, not a lesson.” Retain the unit link. |
| docs/courses/biology/u01-1.md:24-30 | SOFT | content | The combined readiness 1 entry gives the A error but omits the B error attached to X1 in wrongs.csv:3. The quoted E2 and E3 stems also omit their opening practice label from items.csv:5-6. The general label instruction and B repair are present elsewhere. | Add “The gut supplies all muscle cells directly” as the B error for X1. Restore the full opening label on both quoted exit stems. |
| docs/courses/biology/u01-1.md:62 | SOFT | engine | Sorting observations and predictions is a relevant teacher move, but the plan leaves the individual scan and retry implicit. The day supplies both at d001.md:43. | Add “Read every jot for a tentative prediction and a reason. If many give a prediction as a measurement, separate the columns and have everyone mark again.” |
| docs/courses/biology/u01-1.md:64-65,81-82 | SOFT | engine | Both investigation days put Partners before On your own without explicitly giving the reason requested by ENGINES.md:72. Their actual tasks make the reason recoverable. | Explain that day 1 pairs challenge tentative links before individual sensory retrieval, and day 2 pairs establish the evidence-supported wall revision before individual redraws. |
| courses/biology/u01-1/opener.md:27-29 | SOFT | other | “Keep the light cue, readiness panels, foldout and evidence cards separate” can be read as a direction to distribute separate printed sheets. The plan at line 47 and the day 1 print line use a combined page. | Say which files are reference masters. Specify the combined student sheet, the separate B slip and the notebook-paper foldout. |
| courses/biology/u01-1/record.md:8-17 | SOFT | other | The detailed record has multiple look-fors and assessment columns. There is no accompanying quick class list of the kind described in LESSON-DAY.md:244-246. The existing record still supports the required observations. | Supply a one-page alternative with 30 student rows and one column per exit, using shown, with help and not yet. Keep the detailed record. |

Counts: 0 FIRM, 6 SOFT

Data fixes for the lead: none.

For the layer above: none.

For the layers below: Day 1 and day 2 send home a sheet that the materials register requires students to retain. See the days report. Align the daily source credits and student supports there as well.

Checked / not checked:

- Read all sections of `s01.md` and `u01-1.md`, the applicable frame and scope lines, DEFAULTS.md, the specified planning and engine rules, and all 11 pieces. Checked the relevant days, items, wrongs, parts, errors, handbacks, materials, ledger, hard-to-see, source-map and sources rows.
- Checked the five model views against s01.md:26 and the revisions against lines 145-147. The artery and absorption evidence supports the planned changes. The board allows the four opening questions and two later questions.
- The readiness and exit prompts preserve the reserved cases. The day 1 ordering does not require a particular muscle cell to belong to the stomach. The record separates readiness evidence from later assessment points.
- Both verbose day-shape reports produced no finding for section 1.1. The 27 flagged plan days were elsewhere in biology.
- The full lesson check stopped because no writable temporary directory was available. The print-disabled `lesson_course.py biology 1 3` check reported zero failures for all 11 pieces and three days. `frame.py check biology` reported zero failures. Printed dimensions were not checked.
- Verified the physiology against [Blood Vessels and Circulation](https://pressbooks.bccampus.ca/dcbiol120312094thed/chapter/unit-4-blood-vessels-and-circulation/), [Your Digestive System and How It Works](https://www.niddk.nih.gov/health-information/digestive-diseases/digestive-system-how-it-works), [Carotid Sheath, Pharynx and Larynx](https://anatomy.ttuhscep.edu/nervous_system/deepneck_ans.html), [Sensory Perception](https://pressbooks-dev.oer.hawaii.edu/anatomyandphysiology/chapter/sensory-perception/) and [Motor Responses](https://pressbooks-dev.oer.hawaii.edu/anatomyandphysiology/chapter/motor-responses/).
- The [original leaf study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3398560/) presented a browser challenge. The registered [Passos review](https://apct.sede.embrapa.br/pab/en/article/download/16280/10471#page=7) was inaccessible at its recorded URL. The indexed [Passos review excerpt](https://apct.sede.embrapa.br/pab/en/article/download/16280/10471/70887#page=7) and [studies of stomatal movement](https://apigw.eurekamag.com/research/000/991/000991808.php) support delayed reopening in peas. The original conductance series and figures remain **browser check**, as sources.csv:2 records. No numerical series was adopted here.
- The anticipated error examples are marked from memory in the plan and register. No verdict rests on an assumed frequency of those errors. Classroom timing is a feasibility calculation, not an observed trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:1.1": {"courses/biology/u01-1/absorption.md": "b657b07f203df693", "courses/biology/u01-1/artery.md": "e6df80decea2ae68", "courses/biology/u01-1/board.md": "87197145873a7d7c", "courses/biology/u01-1/family.md": "a7113a341e0bad8b", "courses/biology/u01-1/foldout.md": "e0f03c0b25ee0664", "courses/biology/u01-1/light.md": "346deb5fecd201b9", "courses/biology/u01-1/opener.md": "18bdb134b9561614", "courses/biology/u01-1/panel.md": "2430049ddb7a49b3", "courses/biology/u01-1/readiness.md": "02555361463db04b", "courses/biology/u01-1/record.md": "c98107a77b268ebf", "courses/biology/u01-1/runner.md": "6a69a45b46b98b4e", "docs/courses/biology/u01-1.md": "1ea2bf233e58b0c7"}} -->
