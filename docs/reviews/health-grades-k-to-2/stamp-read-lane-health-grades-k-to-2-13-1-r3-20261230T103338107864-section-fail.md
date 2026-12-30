STATUS: FAIL  
Line: section health-grades-k-to-2 13.1

I read the full section plan, all 28 non-day pieces, the unit plan, the relevant course rules and ledger rows, and the prescribed engine and assessment guidance. The teaching sequence covers the intended health skills, and the independent checks generally use fresh situations with appropriate safety controls. Two required repair tasks lack corresponding assessment rows. The section needs those records completed before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u13-1.md:116`, `key68.md:54,62-63`, `items.csv:736-737` | FIRM | lost | Day 68 explicitly requires two separate responses, the safe placement at 23 and the independent health reason at 23b. The key and `record67.md:26` distinguish them. The ledger jumps directly from `sC-P68-23` to `sC-P68-24`. The existing placement stem does not ask for a reason. This breaks `LESSON-DAY.md:291` and kit lesson 20, which require a row for every question. It also leaves the promised J repair without its own evidence record. | Add `sC-P68-23b` with the existing spoken question and independent reason criterion. Give it a matching wrong answer. Keep 23 as placement only and retain the separate 20 seconds for each response. |
| `u13-1.md:190`, `handbacks.csv:292`, `ledger.csv:1310` | FIRM | lost | The Reed Zoo retry on day 64 requires a child to supply an immediate emergency action or a usable location independently. The case and handback exist, but `items.csv:678-682` contains only the five day 64 practice questions about the trip. Neither the action retry nor the location retry has a question row. This breaks `LESSON-DAY.md:291` and kit lesson 20. | Add separate spoken D and E retry rows for the Reed Zoo scene. Ask only the assigned question in the existing final solo minute. Preserve the ten-second cue, 45-second response and five-second close. |
| `u13-1.md:133,135,204` | SOFT | timing | The park rehearsal allows one minute per offer for reading, feedback and resetting. Four rounds at 90 seconds each consume 360 seconds. The eight-minute block leaves 120 seconds, enough for two one-minute allowances. Reading the allowance as applying to each presentation would require 360 + 240 = 600 seconds. The short schedule moves the same block into the classroom routine. | Specify two minutes of overhead across the four rounds, one minute for each distinct offer. State that repeated presentations use that same allowance. When a recheck replaces an optional round, reserve its 90 seconds explicitly. |
| `u13-1.md:171,235` | SOFT | handoff | The map feedback promises a return to missing person, place and job links. The receiving opening explicitly checks the moved teacher and another trusted adult. It leaves the job link implicit. The child still has the A repair during independent work, so this does not remove the repair slot. | During the existing 45-second model, show the teacher at the playhouse beside a picture of the help the teacher can give. Have children indicate the job while locating the teacher. |
| `u13-1.md:129,133,173,188,203`, `materials.csv:299,302,306` | SOFT | other | The plan permits pointing on a shared sheet, but the individual Together directions call for everyone to raise a picture. The play-area, trip and refusal sets are supplied per pair. Fifteen sets cannot supply 30 simultaneous lifts of the same picture. The shared-sheet alternative makes the check possible. | State in each affected Together block that both children independently point on their shared sheet, or supply an individual response strip for each child. Preserve the scan of all 30 responses. |
| `key68.md:72,87`, `items.csv:740` | SOFT | key | The solo snack prompt asks for a snack plan for the job. Its key expects both a choice and a benefit. A second grader could reasonably understand the prompt as asking only which food to take. | Ask for the choice first and then ask how it will help with stacking oars. Apply the same two-part wording to the farm alternatives and corresponding practice row. Keep the existing benefit criterion. |

**Counts: 2 FIRM, 4 SOFT.**

### Data fixes for the lead

Add the following teacher-judged practice rows. Use `path=spoken`, `version=1`, and the existing course conventions for unused cells.

| New item_id | day / stretch / unit / n | code / part / skill | stem | answer and required evidence |
|---|---|---|---|---|
| `sC-P68-23b` | `68 / C / blank / 23b` | `NHES.S1.2.3 / a / g2-s-outdoor-and-home-safety` | How could that spot keep the child safe? | Connect the selected distance from the pan to avoiding heat, contact or a burn. Accept a sign, point or drawing that establishes the link. |
| `s13-P64-6` | `64 / 13 / 13.1 / 6` | `~NHES.S3.2.2 / a / g2-s-hurt-or-sick-get-help` | How can you get help for the visitor right now? | Call 911 immediately from the safe spot when no adult can help. Accept an ordered paper-keypad response. |
| `s13-P64-7` | `64 / 13 / 13.1 / 7` | `~NHES.S3.2.2 / b / g2-s-hurt-or-sick-get-help` | Where should help go? | Give Reed Zoo and the seal tank, or an equivalent usable indication of both the larger place and the specific location. |

For each row, put the required evidence in `steps` beginning with `Needed for has it:`. Supply corresponding `samples` and `wrongs.csv` entries.

| item_id | Shown sample | Not yet seen sample | Error |
|---|---|---|---|
| `sC-P68-23b` | The pan cannot burn the child over there. | It looks nicer there. | J, unit 13 |
| `s13-P64-6` | Taps nine, one, one on paper immediately. | Wait for someone to come. | D |
| `s13-P64-7` | Reed Zoo, by the seal tank. | At the zoo. | E |

Keep the two Reed Zoo questions as alternatives within the same minute. Reference the new IDs wherever the corresponding tasks are delivered. For the optional snack clarification, revise `sC-P68-27` in place, preserving its ID and increasing its version.

### For the layer above

None. The unit's assessment expectations and response allocation can be retained. The missing question records can be supplied without reducing the assessed skills or changing the unit schedule.

### For the layers below

Carry the new Reed Zoo question IDs into day 64 and the separate placement and reason IDs into day 68. Preserve the independent attempts before feedback. The day files were outside this section read, so these are implementation handoffs, not separate day verdicts.

### Checked / not checked

- **Mechanical checks.** Both requested `dayshape.py report` runs completed with zero teaching days or plans off their engine. The course shape specifies a 30-minute people-skill lesson, five minutes minimum independent work, and Together as the required `Show:` point. `frame.py check health-grades-k-to-2` returned zero failures.
- **Lesson check limitation.** The repository-wide filtered `lesson.py check` did not finish during this read. I ran its read-only day, piece and additional gate functions directly on all 35 files in the section folder. They returned zero failures and two informational notes about the numbers 60 on day 62 and 40 on day 65. Printed page counts and ticket dimensions were not verified.
- **Engines and minutes.** Days 62 through 65 have retrieval, a Together card response with a teacher action, independent work, and individual exits. Their scheduled totals are respectively 5 + 5 + 2 + 8 + 6 + 4, 5 + 6 + 2 + 8 + 5 + 4, 5 + 8 + 2 + 8 + 5 + 2, and 5 + 3 + 2 + 8 + 8 + 4. Each totals 30. The shorter schedules retain the displaced practice and opening minutes in the classroom routine. Day 66 totals 4 + 18 + 3 + 3 + 2 = 30. Its assessment arithmetic is four one-minute items plus seven two-minute items. The four-paper collection sample costs 4 × 5 × 7 = 140 seconds, leaving 20 seconds each for collection and selection. The 20-minute version accounts separately for the remaining tally and hearings.
- **Response time.** The day 68 handoff allocates 4 + 6 + 14 + 4 + 2 = 30 minutes. The four-minute contrast sequence fits six 30-second turns and three 20-second turns. The missing 23b data row can be restored without adding time.
- **Scope and safety.** Checked all section `days.csv` columns, relevant items, wrong answers, parts, error definitions, handbacks, materials, source records, cases and carried routines. Checked the English and Spanish invitation, private response options, paper-only calls, stationary offer rehearsals, separate fire and emergency closings, and withdrawal of worked examples. Inspected picture content in source. Visual quality and physical classroom performance were not assessed.

#### Question-by-question evidence and answer exposure

Line references in the teaching column are to `u13-1.md` unless otherwise specified.

| Question | Where taught | Where checked for an exposed answer |
|---|---|---|
| X62 | 157-160, helper roles and locations | `walk.md`, `map.md`, `concert.md`, `key-scenes.md:19`. The child must select an available listener. |
| X63 | 172-175, immediate emergency call, event and location | `play.md`, `phone.md`, `field.md`, `key-scenes.md:29`. The practice exchange is withdrawn. |
| X64a | 187, distance from heat | `trip.md`, `risks.md`, `match.md`, `party.md`, `key-scenes.md:37`. The moving pot is a new case. |
| X64b | 187-189, distance linked to burns | `party.md`, `key-scenes.md:39`. The first mark is secured before the reason. |
| X65a | 202-204, refusal, departure and report | `offers.md`, `lines.md`, `bus.md`, `key-scenes.md:63`. The response strip is unmarked. |
| X65b | 202, avoiding inhaled smoke or mist | `bus.md`, `key-scenes.md:65`. The sequence is covered before the reason. |
| E1 | 157-160, finding school help | `help.md:21-25`, `directory.md:13`, `key-check.md:23`. Several roles are supplied. |
| E2 | 157-160 and 171, suitable and available help | `help.md:27-31`, `directory.md:15`, `key-check.md:25`. The child must distinguish available care from an empty location. |
| E3 | 172-174, acting when an adult is present | `help.md:33-37`, `key-check.md:27-29`. The first response is secured before the librarian message. |
| E4 | 156-159 and 172, event and urgent request | `help.md:39-43`, `key-check.md:29`. The event is supplied, but the request must be produced. |
| E5 | 172-175, emergency with no available adult | `help.md:45-49`, `key-check.md:31-35`. No keypad or call instruction precedes the decision. |
| E6 | 172-175, event and precise location | `help.md:51-55`, `key-check.md:33-37`. Both gates are labeled. The child selects the usable location and gives the event. |
| E7 | 187-189, supervision near water | `protect.md:21-25`, `key-check.md:43`. The watcher’s protective function must be explained. |
| E8 | 187-189, helmet and head protection | `protect.md:27-31`, `key-check.md:45`. The quiet-path case supplies no protective reason. |
| E9 | 202-204, response to pressure | `protect.md:33-39`, `key-check.md:47`. Both routes are presented without a completed response. |
| E10 | 202, US adult norm | `protect.md:41-45`, `key-check.md:49`. The pressure claim is repeated without its correction. |
| E11a | 187-189, avoiding heat | `protect.md:47-51`, `key-check.md:51`. The choice remains open. |
| E11b | 187-189, risk linked to a protective choice | `protect.md:53-57`, `key-check.md:53`. The placement is covered and the combined health link is judged once. |
| E12 | 187, safe exit and staying outside | `reasons.md:21-25`, `key-scenes.md:47`. No danger is supplied as the answer. |
| E13 | 187, rolling until flames are out | `reasons.md:27-31`, `key-scenes.md:49`. The prompt supplies the action and asks for its effect. |
| E14 | 187, stove distance and burns | `reasons.md:33-37`, `key-scenes.md:51`. The protective reason remains open. |
| E15 | 187, medicine and possible illness | `reasons.md:39-43`, `key-scenes.md:53`. No harm is named in the question. |
| E16 | 187, cleaner exposure and illness | `reasons.md:45-49`, `key-scenes.md:55`. The cups establish the situation without supplying the consequence. |
| E17 | 187-189, passenger restraint and crash protection | `reasons.md:51-55`, `key-scenes.md:57`. The short ride is new. |
| X66 and alternative market retries | 157, 172, 187, 202 and the selected model at `key-check.md:63-81` | `market.md:24-62`, `key-check.md:57-85`. Checked the changed cases and separation of the selected model from the retry. |
| Mid-year helper items 6 and 7 | 157-160 and 171 | `key67.md:27-29,40-41`. The school and nearby helper cases are distinct from the unit check. |
| X68 | 157, 171 and the changed-location rehearsal at `key68.md:37` | `key68.md:75,102`. The model train setting is new. |

No same-question answer giveaway was established in the section pieces. The day 67 and 68 keys were read as pieces and checked against the relevant earlier ledger goals. A complete independent read of those days and their student pages was outside scope.

#### Outside sources

- **Standards and helper roles.** Checked [National Health Education Standards](https://shapeamerica.org/standards/health/new-he-standards/), [CDC school health services](https://www.cdc.gov/healthy-youth/what-works-in-schools/health-services.html), [FHWA school crossing guidance](https://highways.dot.gov/media/111826#page=17), [HECAT Safety](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_s.pdf#page=3) and [HECAT Tobacco](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_t.pdf#page=3).
- **Emergency calls.** The immediate-help rule, call details and restriction on disconnected phones agree with the [National 911 Program](https://www.911.gov/calling-911/frequently-asked-questions/), [MedlinePlus on unresponsiveness](https://medlineplus.gov/ency/article/000022.htm) and [MedlinePlus on breathing difficulty](https://medlineplus.gov/ency/article/000007.htm).
- **Physical safety.** Checked [CDC drowning prevention](https://www.cdc.gov/drowning/prevention/index.html), [CDC helmet guidance](https://www.cdc.gov/heads-up/prevention/index.html), [CDC passenger protection](https://www.cdc.gov/child-passenger-safety/prevention/index.html), [NHTSA harness guidance](https://www.nhtsa.gov/car-seats-and-booster-seats/how-install-forward-facing-car-seats) and [FMCSA restraint guidance](https://www.fmcsa.dot.gov/safety/driver-safety/cmv-driving-tips-failure-buckle).
- **Fire and household hazards.** Checked the [USFA fire curriculum](https://www.usfa.fema.gov/downloads/pdf/publications/fire_safety_trailer_curriculum.pdf#page=82), [USFA child fire safety](https://www.usfa.fema.gov/prevention/home-fires/at-risk-audiences/children/index.html), [NIOSH structural collapse guidance](https://archive.cdc.gov/www_cdc_gov/niosh/updates/strucoll.html), [Missouri fire escape guidance](https://dfs.dps.mo.gov/safetytips/fire-escaping.php), [Poison Help prevention tips](https://poisonhelp.hrsa.gov/what-you-can-do/prevention-tips), [CDC medicine storage](https://www.cdc.gov/medication-safety/php/toolkit/index.html), [CDC overdose prevention](https://www.cdc.gov/medication-safety/protect/index.html) and [Poison Control on cleaning sprays](https://www.poison.org/articles/multi-surface-cleaning-spray).
- **Tobacco.** The [2022 CDC tobacco data](https://www.cdc.gov/tobacco/php/data-statistics/adult-data-cigarettes/index.html) and [2025 CDC survey](https://www.cdc.gov/nchs/fastats/smoking.htm) support the adult norm. The 2025 percentages sum to 15.8% before accounting for overlap. The explanation of inhaled particles agrees with [CDC aerosol guidance](https://www.cdc.gov/tobacco/e-cigarettes/about.html).
- **Returning health facts.** Checked [HECAT nutrition](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_fn.pdf), [CDC sleep guidance](https://www.cdc.gov/sleep/about/index.html), [routine care](https://medlineplus.gov/ency/article/001928.htm), [school infection prevention](https://www.cdc.gov/children-and-school-preparedness/php/interventions/everyday-actions-for-schools.html), [staying home when sick](https://www.cdc.gov/children-and-school-preparedness/infection-prevention/docs/K12-Infection-Prevention-Parent-Fact-Sheet_508.pdf) and [vaccine protection](https://www.cdc.gov/vaccines-children/reasons/index.html).
- **Memory and limits.** The anticipated errors remain the plan author's stated memory-based predictions. Classroom feasibility is an arithmetic and instructional judgment, untested with students. No independent classroom trial, local staffing confirmation, family interviews, specialist sign-off or visual-quality review was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:health-grades-k-to-2:13.1": {"courses/health-grades-k-to-2/u13-1/bus.md": "f1cc031f80622ee4", "courses/health-grades-k-to-2/u13-1/concert.md": "0fc072ee79a7377a", "courses/health-grades-k-to-2/u13-1/directory.md": "1aec72db5ee083a9", "courses/health-grades-k-to-2/u13-1/faces.md": "3834a038c5ccb3b8", "courses/health-grades-k-to-2/u13-1/family.md": "437007f8f0f6f0a8", "courses/health-grades-k-to-2/u13-1/field.md": "ba2eac4436aa5d3b", "courses/health-grades-k-to-2/u13-1/help.md": "9c4689e3cf063128", "courses/health-grades-k-to-2/u13-1/key-check.md": "67872ca067ba5243", "courses/health-grades-k-to-2/u13-1/key-scenes.md": "5447fc1fdf7aec44", "courses/health-grades-k-to-2/u13-1/key67.md": "e048c68f595df33b", "courses/health-grades-k-to-2/u13-1/key68.md": "52622931d543ef22", "courses/health-grades-k-to-2/u13-1/lines.md": "8ac53d93def14f29", "courses/health-grades-k-to-2/u13-1/map.md": "834a5e71cb2b6007", "courses/health-grades-k-to-2/u13-1/market.md": "30fbf33a010c5c5f", "courses/health-grades-k-to-2/u13-1/match.md": "24422f3a3fdb7160", "courses/health-grades-k-to-2/u13-1/offers.md": "f7e21a7c5b387846", "courses/health-grades-k-to-2/u13-1/opener.md": "5fbf4949bb72dfe8", "courses/health-grades-k-to-2/u13-1/party.md": "fc455907089b7282", "courses/health-grades-k-to-2/u13-1/phone.md": "012fd284e9c6827b", "courses/health-grades-k-to-2/u13-1/play.md": "2bdfa462d453ca9b", "courses/health-grades-k-to-2/u13-1/protect.md": "e0c1722606a59288", "courses/health-grades-k-to-2/u13-1/reasons.md": "f0f4b1bf82a40ced", "courses/health-grades-k-to-2/u13-1/record.md": "b236258f0c4763d4", "courses/health-grades-k-to-2/u13-1/record67.md": "c7d3fc23ba946843", "courses/health-grades-k-to-2/u13-1/risks.md": "91d934b4acd1a878", "courses/health-grades-k-to-2/u13-1/steps.md": "cbfdd3fa3cefa114", "courses/health-grades-k-to-2/u13-1/trip.md": "d66fdff989ae7a18", "courses/health-grades-k-to-2/u13-1/walk.md": "5a2ba53591543526", "docs/courses/health-grades-k-to-2/u13-1.md": "11b3a2e728e637d2"}} -->
