STATUS: FAIL
Line: days world-history-i 117-121

## Reader: clock (its own verdict: fail)

I read all five day files in order, including preparation, classroom steps, other rooms, home directions, shorter routes and marking. I checked the actual materials and item text against the available minutes. Four distinct FIRM findings remain at the day and piece layer. The section-level opening and independent-work findings above are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d117.md:17,27`; `d118.md:16,26`; `d119.md:16,26`; `d120.md:17,27`; `d121.md:16,26`; `insert-117.md` through `insert-121.md:8-end` | FIRM | other | Each day prepares 15 pairs of slips and directs the teacher to print the insert on the reverse. The generated half-slip front has two tickets per sheet (`scripts/lesson.py:2724-2728`), but each supplied insert contains only one copy, and the blank-piece generator prints that body once (`scripts/lesson.py:3722-3727`). Thus 15 sheets produce 30 ticket fronts and only 15 copies of the required stimulus. Cutting cannot give all 30 students the corresponding reverse. The day 117 map also occupies 305 pixels vertically before its directions, notes, writing lines and credit. | Prepare matching two-up reverse masters for all five tickets, with each complete stimulus aligned to its ticket front. For day 117, give the map a separate full sheet if the complete map and notes cannot fit a half sheet at 12 points. In that case print 30 maps, update the print count, preparation minutes and collection directions, and have students number both pieces. Verify both halves before copying the class set. |
| `d117.md:56-62,80-82` | FIRM | timing | The 45-minute route works only when no second repair is due. When R4 and E116 both need repair, dropping partner talk saves zero minutes because the teacher still needs the entire five-minute Partners slot. The printed route remains 8 + 10 + 7 + 14 + 5 + 6 = 50 minutes. This breaks lessons.txt 24 and 60 and the 45-minute route in `scope-and-sequence.md:189`. | Print a separate 45-minute schedule for two repairs. With the section opening fix, use 12 Warm-up, 3 Teach, 5 Together, 14 On your own, 5 Partners repair and 6 Exit ticket. Prepare the bands before class and put the geography outline on the board beforehand. In Teach, use one minute for routes, one for reading the two accounts and one for the demand-and-force explanation. In Together, use one minute for the count model and corrective cue, two for marking, 90 seconds for the first scan and 30 seconds to recheck ten marks. Retain the full six-minute exit. |
| `d119.md:30-36`; `d120.md:31-37`; `d121.md:30-36` | FIRM | one-adult | The opening allocates 60 seconds for folders, 120 for the response and 300 for repair. The directions give two seconds per student to inspect a written inference, uncertainty or omission. The actual prompts, `s08-P119-1`, `s08-P120-1` and `s08-P121-1`, supply no separate large mark to inspect. Reading 30 written answers at five seconds takes 150 seconds, already 30 seconds beyond the entire response window. Allowing even 30 seconds to write first gives 60 + 30 + 150 + 300 = 540 seconds against 480. This also applies when the short day moves a small repair into Warm-up. | Give these three Warm-ups nine minutes and reduce Teach to nine. Use one minute for the return and warning, 30 seconds to begin writing, 150 seconds to inspect the responses while students expand and justify them, and five minutes for the repair or continued revision. Alternatively, retain eight minutes by explicitly requiring one large, separately identifiable mark and allowing 30 seconds to make it and 90 seconds to scan it. |
| `d117.md:48,62,64-66`; `d118.md:36,51,57-59`; `d119.md:47,63-65` | FIRM | other | Without copies, students are told to transcribe brief guided notes. That produces neither the three movable date bands used through day 119 nor the 30 unused individual Atlantic outlines required for the day 117 exit and day 118 repair. Revealing a board example does not put an outline in each student's hands. The six-minute exit already includes collection, leaving at most five minutes to read, map, label actors, write the dated legend and state a limit. There is no allocated time to reproduce an outline. | Before day 117, provide 30 blank Atlantic outlines and 30 sets of three movable bands as reserve materials. If no reserves exist, specify advance preparation of the outlines and bands, with an honest preparation allowance. State that students retain the bands through 119 and that the marked outline returns on 118. Preserve the full independent exit and its collection minute. |
| `d118.md:30-36` | SOFT | timing | The gate interpretation is a single visible mark, so the opening can work. The stated two-second scan allows 60 seconds, but a glance at one mark costs 30 × 3 = 90 seconds. That leaves 30 seconds of the response window for reading and marking before the scan starts. | Have students underline the inference immediately. Give 30 seconds to mark and 90 seconds for the teacher to scan while students write their reasons. |
| `d118.md:34`; `d119.md:34`; `d120.md:35`; `d121.md:34` | SOFT | timing | On the few-misses branch, the rest of the class has five minutes to expand and check a very short opening response. Written revision counts as work, but the pages give no second direction to a student who finishes the initial revision quickly. This is particularly tight on the 45-minute route while the teacher is occupied with the repair group. | Require a second written step. On 118 separate observation from inference and offer another possible purpose, on 119 compare two possible audiences, on 120 name the additional evidence about children, and on 121 propose evidence that could answer the missing question. |
| `d117.md:16-17,27`; `d118.md:15-16,51`; `materials.csv:260-264,278-280` | SOFT | other | The daily materials and ledger do not fully describe the equipment and returned papers. The ledger omits the board, marker, copier, stack cutter and scissors. `Unit 8 insert-116` ends on 116 and `Unit 8 insert-117` ends on 117, although the returned map papers are used on 117 and 118. Both previous maps exist and the private return is named, so the omission alone does not establish that the printed route cannot run. | Extend the two insert rows through the receiving days and name the returned inserts in those days' materials. Add a room equipment row covering the five days and specify the scissors or prepared bands. |
| `d117.md:27,90` | SOFT | timing | Preparation is fully allocated at 240 + 120 + 180 = 540 seconds before separately copying the 39-word hiring prompt onto the board. The 15-minute marking estimate likewise uses all 900 seconds for 30 maps and calculations at 25 + 5 seconds each. Filing and feedback are tight unless they are included within those allowances. | State that the board prompt is written while the copier runs unattended, or add preparation time. Include the error code and short cue in the 25-second map allowance and file the returned pair together. |

**Counts:** 4 FIRM, 4 SOFT, counting each repeated pattern once.

| Day | FIRM affecting the day | SOFT affecting the day |
|---|---:|---:|
| 117 | 3 | 2 |
| 118 | 2 | 3 |
| 119 | 3 | 1 |
| 120 | 2 | 1 |
| 121 | 2 | 1 |

Per-day counts show every day affected by a repeated finding. They do not add to the distinct finding totals.

**Data fixes for the lead:**

- `materials.csv`, `Unit 8 insert-116`, change `used_days` to `116 117`. Include private return for the E116 repair.
- `materials.csv`, `Unit 8 insert-117`, change `used_days` to `117 118`. Include private return for the route and count repair.
- Add `Unit 8 room equipment,117,117 118 119 120 121,classroom,room,"Board, marker, copier and teacher-operated stack cutter. Prepare covered board views and reserve materials when copies are unavailable."`
- Update `Unit 8 sources-117` and the scissors provision as specified in the section report.
- For `Unit 8 insert-117` through `Unit 8 insert-121`, specify the matching two-up reverse masters, or the separate full-size outline on 117 if that printing arrangement is adopted.
- Retain the existing `days.csv` exit minutes and the five-minute repair allocations.

**For the layer above:** Apply the day 117 opening and independent-work changes in the section report. Mirror any revised daily part minutes in `u08-3.md`. No change to the unit's goals, assessment requirements or 50-minute course period is needed.

**Checked / not checked:**

- Walked all five full classroom routes, including the individual repair branches, simultaneous partner turns, returns, collection and marking.
- Checked all five 45-minute routes. The 153-day calendar folds none of these days into another. The course has no once-a-week route.
- Checked the home schedules. Days 117, 119, 120 and 121 total 35 minutes each. Day 118 totals 40 minutes.
- Checked the Together scans against 30 initial marks and ten repeat marks. Their inspection time is 90 + 30 seconds. The published full blocks can accommodate those scans.
- Checked the source sheets, inserts, previous map, readiness sheet, record, material rows and the generator's slip and blank-piece handling. No rendered print test or classroom trial was performed.
- No unsafe action established. Mechanical reports and the other readers' question and handoff audits were excluded as instructed. Timing allowances are review estimates using the supplied rules.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read all five days in order, including the teacher's models, student pages, alternative paths, repairs, partner work, exits and home directions. I solved the 27 identified items, including R4, before comparing their answers with the required criteria and wrong-answer rows. I also checked the unnumbered student tasks and the earlier teaching they draw on. Eight additional questions have scoring or answer-disclosure faults. The section-level faults above are excluded from these counts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d117.md:37,106, items.csv:927 | FIRM | key | P117-1 asks how mining could affect nearby fields. Its required criterion specifies a **field decision**. A student can correctly explain that removing workers for the mine could leave fields uncultivated without identifying a grower's decision. The question never requests that decision. The section plan at u08-3.md:83 expressly requires one. | Change the stem to “Sketch Mexico separately from Bolivia. What planting decision might a grower near Potosí make because of mining demand? Which ocean linked Mexican merchants to Asian markets?” Retain the decision and Pacific requirements. |
| d118.md:36,67,97, items.csv:931 | FIRM | key | P118-2 asks for one thing the boat counts omit. The key requires a limit on gains. “85 boats. The register does not explain why 17 boats disappeared from the count” answers the printed question correctly but misses the required gains criterion. Neither the home direction nor the printed prompt narrows the omission to gains. | Ask “Mark the starting number for measuring losses. What can these counts tell you about who received any earnings?” Retain the existing key and accept equivalent explanations of the missing distribution evidence. |
| d118.md:47,70,101, items.csv:933 | FIRM | key | P118-4 directs students to weigh the purpose and reach of each letter. The key requires a common-author limit but does not require either letter's purpose. A student could explain the appeal for intervention, the second letter's defense of royal regulation and the absence of enforcement results without explicitly addressing independent confirmation. That responsive judgment misses the separate mandatory criterion. The passing sample also leaves the second letter's purpose implicit. | Add “Can these letters independently confirm each other? Explain.” Require the purpose and evidentiary reach of each letter, the common-author limitation and a judgment about I. Supply a passing sample that states both purposes explicitly. |
| d119.md:32,101, items.csv:934 | FIRM | key | P119-1 says the committee asks the treasurer for paper and then asks what purpose might shape the letter. Repeating the stated request can satisfy the supplied persuasive-purpose answer. The key also insists on a recipient link without asking for the evidence or wording that shows how the audience shapes the appeal. | Give an invented letter detail, such as “Our last packet is almost empty, and three classes need sheets tomorrow.” Identify the committee and treasurer. Ask what the committee hopes to achieve and why it might emphasize those details to this reader. Require a purpose supported by the detail. |
| d119.md:41,47,74-75,107, items.csv:936 | FIRM | key | P119-3 asks which date belongs to publication immediately after the teacher identifies the publication as 1789. `sources-119.md:12` independently supplies both that date and the recalled century, and the saved bands already supply the unit dates. All required answers can be transferred directly. The home path repeats the same sequence. | Keep the supplied dates as source evidence. Ask students to place them and decide whether the publication date can date the remembered crossing, explaining why. Require the distinction between the two events in the key. Give the completed interpretation only after the response. |
| d120.md:37,74,104, items.csv:939 | FIRM | key | P120-2 asks whether the memoir establishes what every attendee thought. “No, one writer cannot speak for everyone” fully answers that question. The key also requires the interval between the event and publication, a separate chronological judgment the question never asks for. | Ask “How much later was the memoir published? Can it establish what every attendee thought? Explain both limits.” Accept 14 years or an accurate equivalent description of the interval, alongside the one-person limitation. |
| d120.md:54,77,110, items.csv:941 | FIRM | key | P120-4 asks how control of land and production drove forced labor demand. The required key asks for a link to **expansion** in both regions. A correct explanation of the forced labor required for planting, harvesting and processing on an existing estate would miss that unasked condition. The supplied estate notes do not identify an increase in the scale of either operation. | Ask “If owners expanded these sugar estates, how would their control of land and production increase demand for forced labor? Use one imposed task from each account.” Keep both regional examples and distinguish the projected expansion from documented tasks. |
| d121.md:53,76,111, items.csv:945 | FIRM | key | P121-4 asks students to explain shared knowledge and distinguish the accounts' time periods. Its key additionally requires a limit on dating a specific signal. A student can identify colonial trails and the present community account, then explain shared meanings across distances, without making any unsupported dating claim. That correct response fails the stated criterion. The separate question on `sources-121.md:20` is assigned during Partners and is skipped at home. | Add “Can today's account establish when a particular signal first came into use? Explain.” Keep the chronology limitation and explicitly require the shared-knowledge explanation in `steps`. Apply the same wording at home. |

**Counts:** 8 FIRM, 0 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 117 | 1 | 0 |
| 118 | 2 | 0 |
| 119 | 2 | 0 |
| 120 | 2 | 0 |
| 121 | 1 | 0 |
| **Total** | **8** | **0** |

**Data fixes for the lead:**

| Item ID | Exact CSV change |
|---|---|
| `s08-P117-1` | Replace `stem` with the grower's planting-decision question above. Keep existing `steps`. |
| `s08-P118-2` | Replace `stem` with the question about the starting number and earnings above. Keep existing `steps`. |
| `s08-P118-4` | Append the independent-confirmation question to `stem`. Set `steps` to “Needed for has it: purpose and reach of each letter \| judgment about Kongo's control \| shared authorship limits independent confirmation”. Update `answer`, passing `samples` and `wrongs.csv:888` to match. |
| `s08-P119-1` | Replace the already stated request with the invented shortage detail above. Set `steps` to “Needed for has it: plausible intended result \| detail linked to the treasurer's role”. Update `answer`, `samples`, `wrongs.csv:889` and `ledger.csv:1298` to match the new example. |
| `s08-P119-3` | Replace the final question with “Can the publication date establish when the remembered crossing occurred? Explain.” Add the distinction between publication and remembered event to `steps`, `answer`, passing `samples` and `wrongs.csv:891`. |
| `s08-P120-2` | Add the interval question above to `stem`. Include 14 years in `answer` and the passing `samples`. Retain the two existing requirements. |
| `s08-P120-4` | Replace `stem` with the conditional expansion question above. Frame expansion as a conditional inference in `answer` and the passing `samples`. |
| `s08-P121-4` | Add the dating question above to `stem`. Set `steps` to “Needed for has it: historical trails and present community account distinguished \| shared knowledge explains communication \| limit on dating a particular signal”. Update `wrongs.csv:900` accordingly. |

**For the layer above:** None beyond the section findings already reported.

**Checked / not checked:**

- Checked all question-bearing paths, including R4 on `u07-4/readiness.md:38`, P117's independent calculation, the five exit tickets, alternative memoir reading, source organizers, partner questions, extensions and home versions. The answer-by-answer working table is omitted as requested.
- Checked earlier teaching and retrieval against days 11, 21, 35, 38, 81, 82, 83, 109 and 116 and their relevant item and ledger rows. P117's correct calculation is 36 divided by 240, or 15 percent.
- Checked hiring against the [hiring-out glossary](https://studyingslavery.ua.edu/s/uastudyingslavery/page/glossary), the mining repair against [Cieza de León's account](https://friendsofpotosi.tulane.edu/wp-content/uploads/sites/111/2019/05/Cieza-de-Leon-on-Potosi-1553.pdf) and Pacific commerce against [Chinese Porcelain, Mexican Consumption](https://humwp.ucsc.edu/cwh/porcelainpaper.htm).
- The registered [Bolivia country study](https://sites.usc.edu/latinamerica/files/2022/04/Bolivia.-A-Country-Study-1991.pdf) and [Mexico country study](https://sites.usc.edu/latinamerica/files/2022/04/Mexico.-A-Country-Study-1997.pdf) were inaccessible through the web tool. The geographical distinction was independently confirmed through [Potosí in Bolivia](https://whc.unesco.org/en/list/420) and [San Luis Potosí in Mexico](https://www.sectur.gob.mx/programas/gestion-de-destinos/productos-turisticos/tesoros-coloniales/san-luis-potosi/).
- Checked the remaining historical evidence through the source rows and links identified in the section report. No finding rests solely on memory.
- Mechanical checks, minute calculations and handoff auditing were assigned to the other readers. No unsafe task identified. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 117 through 121 in order, including their teacher, student, home, other-room and shortened versions. I traced the incoming readiness and silver-map work, all 26 section item rows, each exit and its error letters, and the receiving work through days 122-125. All five home versions retain their assigned exit. Seven FIRM findings remain, with repeated faults counted once.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d117.md:90`, `d120.md:90` | FIRM | handoff | Both pages promise to check corrections and log remaining gaps for day 125. The first repairs exist at `d118.md:36` and `d121.md:36`. A student still missing the denominator or estimate span (M or F), or earlier coercion, previous inheritance or imposed racial status (H, N or O), has no matching second try. `d125.md:37-54` and `retry-125.md:14-30` provide neither these contrasts nor corresponding independent tests. A generic additional written cue at `d125.md:44` does not supply the promised retry. | Give unresolved M and F a named follow-up on day 119 and unresolved H, N and O a named follow-up on day 122, with separate matched cases and an explicit choice by recorded error. Reserve the first two minutes of the relevant independent block for the affected student's one retry, replacing an equivalent preliminary marking step. Supply the prompt, expected correction, delivery and teacher check. Update both sending and receiving pages and the ledger. Retain day 125 for the errors it actually addresses. |
| `d117.md:35-37,58,82` | FIRM | timing | The 45-minute path has no solution when both R4 and E116 require repair. `d116.md:83` and `u08-3.md:83,87` promise both slots. Keeping them gives 8 + 10 + 7 + 14 + 5 + 6 = 50 minutes. Dropping optional partner conversation saves zero minutes for the teacher conducting the five-minute repair. | Preserve both slots when needed. For example, prepare the unlabeled geography before class and reduce Teach to five minutes, two for locating origins and destinations and three for the two accounts, contrasting actors and plantation demand. The resulting 8 + 5 + 7 + 14 + 5 + 6 = 45. State the same exception in the section plan. |
| `d117.md:17,48,62,66` | FIRM | lost | The no-copy route promises only board material and brief copied notes. The exit requires writing on a fresh map, and the next two days depend on movable date bands. `insert-117.md:12-22`, `sources-117.md:24-30` and `d118.md:16,36` require objects the alternative route never has students make or retain. | Specify a numbered blank map scaffold prepared before the exit, with the unmarked coastline or equivalent locator outline copied from a separate covered board view. Have students make and retain three separate paper bands during the guided work. Reveal the exit notes only after practice is covered. State what is collected and what stays in the folder for days 118-119. |
| `d117.md:33,62,90` | FIRM | handoff | The section plan at `u08-3.md:88` collects the calculation with the exit map, but the day collects it during Warm-up. The plan's marking instruction at line 72 allows ten minutes, with an explicit exception only for E120 at line 147. Day 117 instead requires 30 × (25 seconds for the map + 5 seconds for the calculation) = 900 seconds, or 15 minutes. The teacher receives two different collection and marking instructions for the same pair of papers. | Retain the independent early calculation and its immediate face-down collection. Amend the section plan to say the teacher pairs it with the map after the exit, marks both in 15 minutes and returns both at the next opening. Keep the separate calculation uncued until collection. |
| `d118.md:15-18,32,51,75` | FIRM | handoff | The teacher must restore the route on the returned Crossing outline. `materials.csv:280` records this insert as used only on 117, and day 118 omits it from materials and dependencies. This is active reuse of the map, beyond returning the accompanying half slip. | Set the insert's `used_days` to `117 118`. Add Unit 8 insert-117 to day 118 materials and its path to `leans_on`. Name the returned Crossing outline in preparation and the home materials. |
| `d118.md:36`, `d117.md:35`, `d121.md:36` | FIRM | lost | Two promised repair contrasts lose a required action. `u08-3.md:57` asks students to mark who received payment and whose losses went unrecorded. `s08-P118-2` gives only boat counts and the day asks for missing recipients. There is no identified recipient to mark. Line 59 promises an explicit test of who could refuse without punishment on 117 or 121. The pages explain payment, status and obedience, but never conduct that test. | Add a separate invented receipt naming a recipient to the day 118 repair and ask which losses are absent. Keep the boat-count denominator task distinct. In the R4 repair, use a short contrasting case with an explicit consequence for refusal and have students identify who can refuse safely. Reuse that criterion in the day 121 household comparison. Give each added question its own matching item and key. |
| `d118.md:47,79,93-103` | FIRM | lost | `s08.md:185` requires rehearsal of “This supports ___ but cannot establish ___.” `u08-3.md:179` repeats that offer. Neither the opener nor any of the five teacher or student pages supplies the frame. The day 118 interpretation judgment is the planned opportunity to use it. | Put the frame in day 118 Words and supports and beneath `s08-P118-4` on the student page. Rehearse it with the invented commercial entry in Together, then leave the historical evidence choice to the student. |
| `d117.md:48-50`, `d118.md:41-47`, `d121.md:20,41` | SOFT | other | The planned talk questions at `u08-3.md:169` are not consistently delivered as written. Day 117 asks a closely related boarding-count question, day 118 addresses purpose without explicitly asking why one king would write to another, and day 121 carries its question in the title and drafting direction. The underlying work is substantially present. | Put each planned question at its intended teaching turn, using the existing related item where equivalent. Add the royal-audience question explicitly to the day 118 letter discussion and its item row. |
| `d118.md:69` | SOFT | other | The home expectation says “payment for a partner.” `sources-118.md:12` and `items.csv:932` identify the partner as the recipient of the trader's message. The wording could be read as identifying the partner as the payment recipient. | Write “Expect a trader reporting a receipt to a partner and an enslaver giving an order to an overseer.” |
| `d117.md:70-78`, `d118.md:63-67`, `d119.md:69-75` | SOFT | handoff | Home steps refer to the earlier hiring prompt and saved date bands, but the opening materials lists do not consistently name these dependencies or specify retention through day 119. The later steps do identify them. | Add Ocean and evidence and the returned Silver network to day 117's home list. Tell the household to keep all three bands through day 119, and list the saved bands on both receiving days. |

Counts: 7 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 117 | 5 | 2 |
| 118 | 3 | 3 |
| 119 | 0 | 1 |
| 120 | 1 | 0 |
| 121 | 1 | 1 |

Per-day counts include every affected day. The section-wide totals count each repeated finding once.

Data fixes for the lead:

- `materials.csv:280`, Unit 8 insert-117. Change `used_days` from `117` to `117 118`. Note its return for route correction.
- `handbacks.csv`. Add a day 118 to 119 follow-up for the unresolved M/F correction and a day 121 to 122 follow-up for unresolved H/N/O, each in On your own for two minutes, with one matched retry per affected student. Identify the relevant original items in the notes.
- `items.csv:931`, `s08-P118-2`. Keep the starting-population task. Add a distinct credited-as-invented payment-and-loss contrast with its own practice row, look-fors and wrong example for C.
- Add the refusal contrast and matched retry items to `items.csv` and `wrongs.csv` on their receiving days. Retain existing published item IDs.
- Apply the conditional handback changes listed in the section report.

For the layer above: `u08-3.md:72,88` should explicitly authorize the day 117 early calculation collection and 15-minute paired marking routine. Add the two-repair short path to the day 117 block. The day 122 comparison-table handoff identified in the section report needs a receiving instruction in section 8.4.

Checked / not checked:

- Verified the day 109 readiness prompt, day 110 retention, day 116 exit and Tomorrow, all five day pages and their pieces, day 122 receipt, day 123 interpretation reuse, day 124 reserved source and day 125 repair routes.
- Verified the five main daily goals, practice and exit item references, home exit IDs, printed sheet names, room alternatives, drop-first instructions, relevant error letters and material-use records.
- Confirmed that the day 118 interpretation is reproduced on the later claim sheet and assessment booklet. The day 119 alternative reading and day 120 supplied earlier grid are present.
- Both day-shape reports had no matching fault. The nonprinting range check reported zero failures for the five days and eleven pieces. The frame check reported zero failures. The full lesson check encountered the sandbox temporary-directory restriction, and the repository-wide nonprinting retry had not finished.
- I did not independently review question quality, historical source accuracy, complete one-adult timing or rendered print layout. Those were outside this reader's narrowed assignment. No outside sources or memory-derived findings were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-i:117": {"courses/world-history-i/u08-3/d117.md": "61b31e2fe3a2a031"}, "day:world-history-i:118": {"courses/world-history-i/u08-3/d118.md": "a99fdadc8528798d"}, "day:world-history-i:119": {"courses/world-history-i/u08-3/d119.md": "45c8ecffa4846977"}, "day:world-history-i:120": {"courses/world-history-i/u08-3/d120.md": "83401d971b3fd509"}, "day:world-history-i:121": {"courses/world-history-i/u08-3/d121.md": "d6871208fbdfa353"}} -->
