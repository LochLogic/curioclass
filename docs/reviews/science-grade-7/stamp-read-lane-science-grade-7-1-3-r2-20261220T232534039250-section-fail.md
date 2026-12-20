STATUS: FAIL
Line: section science-grade-7 1.3

I read `u01-3.md` and `s01.md` in full, the applicable course rules, and the relevant planning records. The five planned days preserve the intended progression from property comparisons to competing particle accounts. The investigation and explicit teaching blocks have credible minutes and individual checks. The section is not ready for a final read. Its required section pieces are absent, the planned day 14 error example discloses evidence reserved for that day's exit, and the day 16 exit omits conditions needed to support its key.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u01-3.md:45–48,73,85–86,99,114,148` | FIRM | lost | `courses/science-grade-7/u01-3/` does not exist. There is no section opener, checkpoint sheet, model material or observation record to read. The plan explicitly leaves several of these unfinished. In particular, day 16 requires students to calculate and compare densities, but no supplied masses and volumes exist in the section. `LESSON-DAY.md:32–40,402–417` requires the section opener and science data sheet. | Supply `opener.md` and the section's reusable pieces. Include the exact C13 profiles and conditions from `s01.md:91`, the day 14 model materials, day 15 competing-model cards and records, day 16 mass-volume and condensation records for all three liquids, and day 17 separately identified output observations and comparison table. Identify any material reused from another section by its existing path. Keep invented readings labeled and provide the corresponding teacher answers. |
| `u01-3.md:22,34,84` | FIRM | key | Field 4 assigns the B contrast to day 14 and gives the answer that S differs from both inputs. S is the distinctive recovered solid on E14. Field 3 explicitly withholds the P, W and S case from practice, and `ledger.csv:164` reserves it for the exit. Showing that contrast on day 14 supplies the conclusion students must reach independently. | Move the S-specific contrast to day 15's return of E14, where line 84 already places it. If a B example is needed before E14, use the earlier unchanged-mixture example without P, W or S. |
| `u01-3.md:24` | FIRM | key | E16 reports amounts that dissolve without establishing that they are solubility limits at the same temperature. It also leaves the purity of M and the recovered solid unspecified. A mixture losing a volatile component can leave a solid with a different property profile without a reaction. The categorical key excludes a defensible objection to the evidence. The [MS-PS1-2 evidence statement](https://www.nextgenscience.org/sites/default/files/evidence_statement/black_white/MS%20PS%20Evidence%20Statements%20Dec%202020%20asterisks.pdf#page=2) calls for comparisons of pure substances. The [American Chemical Society's identification lesson](https://www.acs.org/middleschoolchemistry/lessonplans/chapter5/lesson5.html) also requires matched dissolving conditions. | Specify that M is pure, the recovered solid is isolated and pure, and no other substance entered. Give both melting points at one atmosphere and both maximum dissolved masses per 100 mL of water at 20 degrees Celsius. Retain 150, 300, 5 and less than 1. Ask which explanation the evidence supports and credit the changed property profile. |
| `u01-3.md:7` | SOFT | content | The quoted second action drops “from that comparison” from `parts.csv:3`. That link matters because the checkpoint explicitly distinguishes property evidence from bubbles. | Quote the local part exactly as “Decide from that comparison whether a chemical reaction took place.” |
| `u01-3.md:22` | SOFT | key | E14(b) permits any unanswered particle question, while the key describes questions about forming S. A student asking how many unchanged P particles remain has answered the printed question. | Explicitly accept other unresolved particle questions, including the amount of either input remaining and which input contributed particles to the gas. |
| `u01-3.md:35,84,87` | SOFT | handoff | Error C means gas has no mass. Tracing an arrow shows movement across a boundary but leaves the mass misconception largely untested. The unit register at `s01.md:141` calls for tracking mass. | During the E14 small group, revisit the day 6 vessel and collector mass record. Have students connect the decrease in vessel mass and increase in collector mass to the arrow. Keep the B contrast as the single day 15 warm-up repair. |
| `u01-3.md:45–47` | SOFT | other | The instrument judgments point to `TOOL-ASKS.md`, which is absent in this course. The card and record options also lack explicit fit judgments under `UNIT-PLAN.md:121–126`. | State that the section uses no key digital tool. Judge the printed comparison table and cards against their intended jobs, and mark the supplied records as a partial fit because students cannot gather the measurements. Remove the nonexistent reference unless an actual tool request is filed. |
| `u01-3.md:54,75,88,101` | SOFT | timing | Six speakers at 45 seconds use 270 of 300 seconds. That leaves 30 seconds for changing speakers, displaying work, recording names and completing any separate wall update. The arrangement is possible with advance preparation but has little recovery time. | Display the selected work before Share and allow 35 seconds per speaker. Six times 35 seconds is 210 seconds, leaving 90 seconds for transitions, recording and the closing annotation. |
| `u01-3.md:113–115` | SOFT | content | Day 17 names flame observations without distinguishing a gas burning from a gas supporting another material's combustion. The cited source reports different flame responses. Treating both as gases burning would introduce a factual error when the table is made. | Record the observed responses separately. Use wording such as “the flame brightened” and “the gas ignited with a pop.” Explain that a brighter flame alone does not establish that the surrounding gas burned. Keep the gases unnamed. |

Counts: 3 FIRM, 6 SOFT

**Data fixes for the lead:**

- `materials.csv:11`, `question board`. Change `used_days` from `2 4 5 6` to `2 4 5 6 14 17` for the uses specified in this section. Retain any other uses established by neighboring sections.
- `materials.csv:18`, `record sheet`. Extend `used_days` to include `13 14 15 16 17`. Include the formative checkpoint, individual exit evidence and private feedback in its note.
- Add the following section material rows when the pieces are supplied. The names below are proposed item-level choices.

| material | made_day | used_days | kept_in | per | note |
|---|---:|---|---|---|---|
| six-property checkpoint | 13 | 13 14 | teacher folder | student | U and V profiles from s01 field 5, formative only, returned with a private comment |
| provisional particle cards and mat | 14 | 14 15 | group envelope | group | Ten teacher-cut sets, one mat per trio, regroupable pieces without atom labels, two minutes for collection |
| competing water records | 15 | 15 | group folder | group | Heating and electrical-treatment observations, invented for practice |
| heating and density sort | 16 | 16 17 | teacher folder | group | Water and two supplied liquids, matched conditions, mass and volume, class table retained |
| heating and electrolysis comparison | 17 | 17 | student notebook | student | Separate electrical outputs, observations and conditions, evidence and limitation |

- No section 1.3 rows currently match in `items.csv` or `wrongs.csv`. When the questions are entered, preserve C13 as partial formative evidence, use the revised E16 conditions, and retain the planned error mappings C13 E, E14 B/C, E15 D/I, E16 A/E and E17 H. Do not create a second scored end-of-unit item for this section.
- No changes requested to `days.csv`, `parts.csv`, `source-map.csv` or the progression.

**For the layer above:** none. The unit plan and day allocations permit the fixes without changing the goals, grade boundaries or assessment ownership.

**For the layers below:** none independently established. No section 1.3 day files were present. The day writer must preserve the C13 return on day 14 and the E17 hand-off to day 18, and use the corrected evidence and keys above.

**Checked / not checked:**

- Read the complete section and unit plans, applicable frame and scope lines, `DEFAULTS.md`, specified engine and planning rules, `LESSON-DAY.md`, and relevant CSV rows. Checked the absence of matching item, wrong-answer, hand-back, material and source rows for these days.
- `dayshape.py shape` and both requested verbose reports completed. Neither report named section 1.3 or days 13 to 17. Other sections had findings.
- `lesson.py check` stopped with `FileNotFoundError` because the read-only sandbox provided no usable temporary directory. No section-specific FAIL appeared before termination. The fallback `frame.py check science-grade-7` returned zero failures.
- Checked the planned minutes and one-adult workload. Day 13 is a Check day, exempt from the teaching-day warm-up, Show and exit requirements.

| Day | Part arithmetic in minutes | Individual work | One-adult feasibility |
|---|---|---:|---|
| 13 | 5 + 30 + 10 + 5 = 50 | 40 | Five minutes to distribute and read, five to collect. Thirty sheets at five seconds each use 150 seconds of each five-minute allowance. Marking happens before day 14. |
| 14 | 5 + 10 + 5 + 10 + 10 + 5 + 5 = 50 | 10 | The checkpoint response totals 15 minutes once. Thirty visible sheet checks at five seconds each use 150 of the 600 Teach seconds. Ten trios work concurrently, with two minutes inside Groups for collection. |
| 15 | 5 + 8 + 15 + 12 + 5 + 5 = 50 | 12 | Thirty short prediction scans at six seconds each use 180 of 480 Launch seconds. The card collection leaves 13 minutes of group modeling. Independent gallery notes provide work during the small group. |
| 16 | 5 + 5 + 17 + 13 + 5 + 5 = 50 | 13 | Thirty drawing scans at four seconds each use 120 of 300 Launch seconds. Ten trios sort concurrently. Individual annotations occupy the rest of the class during the E15 group. |
| 17 | 5 + 6 + 12 + 15 + 7 + 5 = 50 | 15 | Teach and Together total 18 minutes. Three simultaneous board rounds with 30 responses scanned at two seconds each use 180 of 720 Together seconds. Fifteen pairs work concurrently. |

- Days 14 to 17 provide 50 independent minutes out of 200, or 25%, exceeding the investigation run floor of 20%. Day 17 also meets the explicit engine's 13-minute individual floor. The four teaching days name individual retrieval, a permitted Show method, a teacher response and a previous-exit group.
- The timing estimates above are my feasibility assumptions, untested in a classroom. The missing sheets prevent verification of reading load, calculation burden, actual transitions and printed answer space.
- Verified the heating and electrolysis references against the [OpenSciEd 7.1 Teacher Edition, printed pages 297 and 309](https://d16dnhlej6sizh.cloudfront.net/assets/portal/1670347273-7.1%20Teacher%20Edition.pdf#page=305) and the [unit overview](https://openscied.org/instructional-materials/7-1-chemical-reactions-matter/). The cited edition supports the condensate-density comparison and differing room-temperature gas observations. The edition identifies its license as CC BY 4.0.
- The section keeps hazardous tests on paper, requires no personal disclosure and delays the settled atomic explanation. No physical apparatus procedure or rendered figure was available to inspect.
- The error examples are marked from memory in the plan and unit register. Their prevalence was not independently verified. I used no earlier review reports or workspace memory for this verdict.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:science-grade-7:1.3": {"docs/courses/science-grade-7/u01-3.md": "410d4cf896e247f0"}} -->
