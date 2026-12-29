STATUS: FAIL
Line: section biology 8.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all nine section pieces, the unit plan, the applicable course rules and the relevant ledger rows. I traced the classroom work for one adult and 30 students, including the repair branches and shorter periods. Three timing conflicts need correction before the final read. The most consequential is the missing five-minute retry carried from day 112.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u08-1.md:76,85 | FIRM | timing | Day 113 reserves all five Share minutes for headings and drops them on the short route. `handbacks.csv:191`, `u07-5.md:144` and `d112.md:114` reserve five protected minutes on **both** routes for the unresolved-letter retry. The full route assigns 60 + 60 + 180 = 300 seconds to headings. The retry needs another 60 + 120 + 120 = 300 seconds. The short route leaves zero. | Replace Share for affected students with the specified one-minute guidance, two-minute individual retry and two-minute decision check. Secure students compare headings. Keep Share on both routes. On the short route move the worked claim frame into the map demonstration and the evidence distinction into the mineral introduction. Reduce Together to one minute for the grain question, completing its sorting during individual work. The resulting parts are 7 + 10 + 1 + 15 + 5 + 7 = 45 minutes. Carry the repair chart and assigned slips into the materials instructions. |
| docs/courses/biology/u08-1.md:54,84 | FIRM | timing | Day 113 assigns five minutes to the shell repair and ten minutes to everyone's initial model. A student needing both the shell repair and the map repair has 900 − 300 − 600 = 0 seconds to repair the maps after the worked pair. `s08.md:42` explicitly requires students to repair their own map afterward. The overlap also occurs when the shell repair goes to everyone. Dropping Share changes nothing here. | Split individual work into five minutes of shell repair or independent map annotation, two minutes for everyone to complete or verify both map corrections, and eight minutes for the initial model. Keep the final ten minutes genuinely independent. Mirror the split on day 113. |
| docs/courses/biology/u08-1.md:120,128–129 | FIRM | one-adult | Day 115 drops only the optional exchange. With error G present, Partners contains 300 seconds of required repair and zero seconds of optional exchange. The section's short route therefore still takes 50 minutes. The day page's attempted solution at `d115.md:62,86` moves G onto the balance check. Five minutes of G guidance plus even ten three-second checks of F require 330 seconds in 300. Students receiving that guidance also have just ten independent minutes left against the explicit engine's 13-minute floor. | Retain the five-minute G slot on both routes. When needed on the short route, use 7 Warm-up, 5 Teach, 8 Together, 5 Partners, 13 On your own and 7 Exit ticket. Give individual work four minutes for the land comparison and balance checks and nine for revisions. Shorten the oral explanations and use the displayed accounts. When G is absent, omit the exchange as planned. |
| docs/courses/biology/u08-1.md:154; courses/biology/u08-1/opener.md:17–19 | SOFT | timing | The missing-writer provision requires five supervised minutes before returning a prompt whose answers will be discussed immediately. The ordinary 50-minute and 45-minute schedules have no spare five minutes. A separate supervised sitting could work, but its location and the teacher's other duties are unspecified. | Name the separate supervised sitting before each return, with the original prompt covered for classmates. State how a student arriving at the opening receives the full interval without seeing the discussion. Keep this separate from misconception repairs. |
| docs/courses/biology/u08-1.md:154,166; courses/biology/u08-1/opener.md:25–31 | SOFT | other | The five-minute staging allowance is plausible for prepared reusable sets. The section reserves all 60 printed sides for day 122 and gives no first-use preparation time for creating ten sets of each shared record, the family copies or accessible substitutes. At five minutes, ten sets allow only 30 seconds per set before covering and checking. The shared-board alternative makes the lessons possible. | Add a one-time preparation instruction with honest copying and checking time, or make the shared display the default and have students use their stocked notebook paper. Specify how the family note and enlarged or raised records are supplied without spending the reserved sides. |

Counts: 3 FIRM, 2 SOFT

**Data fixes for the lead:**

- Keep `handbacks.csv:191` as written. The receiving plan and day need to honor its protected Share slot.
- In `materials.csv:131`, extend `Evolution notebook.used_days` through 113 and add the two returned boxes, loose practice and assigned day 112 slip to its note.
- Add `Day 112 retry chart,112,113,covered board,room,"Eight covered prompts s07-P112-5 through s07-P112-12. Reveal only the assigned retry.",no`.
- Add `Life and Earth family note,113,113,unit folder,student,"Send both languages home on day 113.",no`.
- Extend `materials.csv:153`'s note to include the numbered half sheets and day 115 paper response boards. Extend `materials.csv:168`'s note to include the board marker and covers. Record the private class record for days 113–116 in a room-level materials row.
- Retain the existing five-minute F and G handback rows for day 115 with the revised schedule.

**For the layer above:** none. The unit's readiness response, collection requirements and 50-minute period can be preserved.

**For the layers below:** Apply the three section corrections to days 113 and 115. The days report identifies additional faults in preparation, classroom scanning, independent work and teacher availability.

**Checked / not checked:**

- Checked the full section plan and pieces, relevant unit and course requirements, materials, handbacks, errors, practice and exit rows, and the actual day 112 repair instructions and map records.
- Checked the classroom, paper, one-display, shorter and one-child routes. The course has no once-a-week route or calendar fold-in for these four days.
- Confirmed the activities use supplied paper records. No physical oxidation, culture, chemical handling or field procedure is assigned. Consulted [Safety and School Science Instruction](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction).
- Ran `python -B -X utf8 scripts/dayshape.py shape --course biology` for the applicable timing floors. Mechanical reports, question quality and general alignment belong to the other readers.
- Timing estimates use the brief's inspection allowances and stated classroom assumptions. No classroom trial or memory-derived timing evidence was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all nine accompanying pieces, the unit plan, the relevant course rules and data rows, and the questions on days 113 through 116. Four findings require correction before the final read. The worked map and oxygen strip disclose answers, the ash exit supplies its own revision, and the forest example supplies one of the rates required independently.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u08-1/bands.md:14-20` | FIRM | key | The worked map prints both outward arrows required by `s08-P113-2`. Its caption also gives the answer to the home question about the youngest rock. `d113.md:45,77-83` relies on covering the arrows. Kit lesson 38 explicitly rules out printing the answer on a student sheet and keeping it covered. | Give students the age sequence and ridge label without arrows, the completed reconstruction or the explanatory caption. Keep the completed version in teacher material for correction after the prediction and home question. |
| `courses/biology/u08-1/oxygen.md:19-23` | FIRM | key | `s08-P114-3` asks students to order three events. The strip places all three in their keyed positions under explicit time headings. `d114.md:52,81` gives students this strip before they answer. The item itself also lists the events in the correct order. This breaks kit lessons 29 and 38. | Supply a blank strip and three unordered evidence statements with enough historical information to infer the sequence. Give the completed chronology only after students commit. Scramble the event list in the item as well. Retain the completed strip for the subsequent repair. |
| `docs/courses/biology/u08-1.md:36-40` | FIRM | key | E115 supplies every relationship required by `items.csv:716`. The stem already states that loose ash impedes rooting, fungal threads bind ash into clumps, and more shoots root in clumps. A student can reproduce those sentences and satisfy the entire key without revising an explanation. This breaks kit lessons 1 and 55. | Keep the incomplete loose-ash model. Give separate observations of where fungal threads occur, how much ash remains together after equal wind, and how many shoots establish in each plot. Ask students to retain the supported branch and add an explanation linking the observations. Require the inferred binding mechanism and its connection to rooting. |
| `docs/courses/biology/u08-1.md:147-149` | FIRM | key | The teacher models the forest decline of 21 over seven seasons, explicitly giving minus three per season. Independent work then requires both rates for that identical forest row in `s08-P116-4`. `disturbances.md:15,23` and `items.csv:744` confirm the repeated numbers and answer. Kit lesson 46 requires a fresh independent case. | Model signed rate using a separate invented population, for example a decline from 39 to 29 over five seasons. Leave both forest rates uncalculated until independent work. Preserve all five required disturbance comparisons and their existing counts. |
| `courses/biology/u08-1/accounts.md:13` and `oxygen.md:25` | SOFT | content | The classroom records contain the root-retention prediction and the harmful effect of oxygen on some organisms. The assigned background rows establish soil formation and oxygenation, but do not directly document both of these additional details. Independent references support the claims. | Add background references for root retention and oxygen intolerance to the source ledger. Keep the qualified wording and the invented soil comparison. |

**Counts: 4 FIRM, 1 SOFT.**

**Data fixes for the lead:**

- `items.csv:735`, `s08-P114-3`, replace the stem with “Use the evidence to place animal fossil evidence, oxygen production and sustained oxygen buildup on the time strip.” Keep the existing chronological key.
- `items.csv:716`, `s08-X115`, replace the stem with “Invented for practice. A model shows loose ash keeping shoots from rooting. Two plots start with equally loose ash and receive equal wind. In one, fungal threads spread through the ash. Afterward, much of that ash stays together and 14 of 20 shoots root. In the other, threads are absent, ash remains loose and 4 of 20 shoots root. How would you revise the model while keeping what it already explains?” Retain the reciprocal mechanism in `answer`, `steps` and `samples`. Accept equivalent explanations consistent with the observed difference.
- `wrongs.csv:771`, retain error E and make the note match the revised required explanation. Keep `ledger.csv:1178` aligned with the revised invented record.
- Add an invented worked-rate case to `ledger.csv` for day 116. Retain the five original comparison rows and the existing `s08-P116-4` rates.
- Add background rows to `sources.csv` for [University of Nebraska, soil retention by roots](https://water.unl.edu/article/lawns-gardens-landscapes/manage-soils-improve-drainage-and-prevent-compaction/) and [Smithsonian, atmospheric oxygen and early organisms](https://naturalhistory.si.edu/education/teaching-resources/life-science/early-life-earth-animal-origins). Use `background`, with paraphrase-only rights and no copied material.

**For the layer above:** none. The unit plan permits fresh evidence and a separate rate example while retaining its required performances.

**For the layers below:** Apply the four section corrections on the corresponding classroom and home paths. The days report identifies additional faults where the day instructions introduce them.

**Checked / not checked:**

- Checked the complete plan, pieces, drawing code, displayed labels, home prompts, associated items, wrong answers, materials and source rows.
- Verified the mineral evidence and the limits of oxygen proxies against [Catling and Zahnle, The Archean atmosphere](https://faculty.washington.edu/dcatling/Catling2020_and_Zahnle_Archean_Atmosphere_Review.pdf) and [Goto and colleagues, 2025](https://eprints.whiterose.ac.uk/id/eprint/232288/9/s43247-025-02841-w.pdf).
- Verified the soil and reef mechanisms against [FAO, How is soil formed?](https://www.fao.org/agriculture/crops/thematic-sitemap/theme/spi/soil-biodiversity/the-nature-of-soil/how-is-soil-formed/en/), [NOAA, Reef protection](https://oceanservice.noaa.gov/facts/coral_protect.html), [NOAA, Coral symbiosis](https://oceanservice.noaa.gov/education/tutorial_corals/coral02_zooxanthellae.html) and the [HS-ESS2-7 clarification](https://www.nextgenscience.org/pe/hs-ess2-7-earths-systems).
- The need-driven inheritance misconception is identified as from memory in the plan. Its prevalence in this student population is unverified. The invented classroom measurements were treated as invented.
- Mechanical checks, timing and hand-off review were outside this reader's narrowed assignment. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all nine non-day pieces, the unit plan, the relevant course rules and ledger rows, and the sending and receiving pages. Section 8.1 is not ready for the final read. The most consequential omissions are the protected day 112 retry, the incorrect readiness sheet selection, and missing arrangements for students who still need help after a repair.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-1.md:76,85` | FIRM | handoff | `u07-5.md:144`, `d112.md:101-114` and `handbacks.csv:191` expressly reserve five minutes of day 113 Share for one unresolved Unit 7 letter, on both routes. The receiving plan allocates all five minutes to headings and drops Share on the short route. The promised retry receives zero minutes. | Reserve Share for the covered A through H chart, with one minute of guidance, two alone on the assigned retry and two checking. Secure students compare headings. Retain the opening return and both map repairs. Specify a different five-minute saving on the short route that protects the retry. Carry this into day 113 and its home version. |
| `readiness.md:2,7-26` | FIRM | handoff | The piece promises the two day 112 map observations. Its `check: readiness` and `stretch: 8` select `s08-R1` and `s08-R2`, the day 123 pond and runoff questions in `items.csv:727-728`. I verified this directly with `lesson.piece_rows`. The map table is outside the `Teacher` and `Student` sections that `lesson.py:3848-3871` reads for a check. The resulting check loses the map record and exposes the next unit's readiness questions. | Bind `## Items` explicitly to `[[s07-R1]]`. Put the map-observation instructions and a 30-student register under `## Teacher`, or reference the existing 30-row `u07-5/flags.md` there. Identify the student task as the existing day 112 collection. Keep both day 123 questions out of this piece. |
| `u08-1.md:50-57,125-129,154` | FIRM | handoff | The second opportunity required by `lessons.txt:26` is absent for a persistent G miss on day 115 and persistent E or F misses following the pond repair on day 117. Day 115 checks the repaired balance, not the repaired animal timeline. `d117.md:37,59` supplies the two first pond repairs only. The later G work on day 120 is assigned to day 119's exit. | Give the timeline group a separately named independent ordering check after its guided contrast on day 115. Agree with section 8.2 on separate, counted second attempts for persistent pond E and F misses, with one priority per student. Name the receiving parts and minutes in both plans and pages. Do not charge the same teacher interval to two groups. |
| `u08-1.md:50,154` | FIRM | handoff | The plan sorts every exit but never supplies the individual written correction promised to students outside the guided repair by `lessons.txt:81`. This affects all four exits. The daily Tomorrow paragraphs repeat the sorting instructions without assigning the correction. | During marking, record one priority and write a short actionable correction on each affected slip outside the guided group. Name the matching action during the next return. State the actual marking allowance and carry the instructions into all four Tomorrow paragraphs. |
| `u08-1.md:84,103-107,115,126` | FIRM | handoff | `s08.md:26` requires day 114 to revise day 113's arrows using oxygen sources and sinks. The plan moves from initial proposals to a separate explanation without retrieving or revising those arrows. It also promises that day 115 will start from a class table of additions and removals, while day 114 records only the class order and stores the timeline. | During day 114 Groups, record a labeled release/removal comparison beside the order. During the ten independent minutes, reopen the initial model, revise its arrows using the mineral evidence and retain the revision. Save the class comparison explicitly for day 115 Teach. Name both records on the receiving page. |
| `u08-1.md:154,166`; `opener.md:25-31` | FIRM | lost | `s08.md:135` requires enlarged diagrams to be prepared the preceding day. The section provides morning staging and offers enlarged labels, but no advance preparation instruction on the sending days. This loses the advance-start requirement in `lessons.txt:29`. | Add a preparation schedule to the opener and the preceding days' preparation or Tomorrow instructions. Prepare the mineral and band drawings before day 113, oxygen strip before 114, accounts and diagrams before 115, and five-record display before 116. Specify reusable enlarged or hand-drawn copies and account for preparation time. |
| `sources.csv:57`; `materials.csv:154` | SOFT | other | `B8-bands` lists days 113, 117 and 120. The material lists 113 and 117. Day 120 uses the same sentence frame reproduced in `argument.md:11` and does not list the bands sheet. The frame itself survives. | Change `B8-bands.days` to `113 117` if the frame continues to be supplied on *One objection*. Keep the existing day 120 frame and its source relationship clear. |
| `u08-1.md:42`; `s08.md:91` | SOFT | other | The pond stimulus paraphrases the unit plan's oxygen sentences. The counts, question, two required changes and oxygen reasoning agree. The section and `items.csv:717` agree word for word apart from the invention label. | Use the unit plan's stimulus wording consistently in the section and item row, retaining the invention label and the existing reasoning demand. |

**Counts:** 6 FIRM, 2 SOFT.

**Data fixes for the lead:**

- Retain `handbacks.csv:160-165,170-171,191`. The existing day 112 retry row is correct and needs implementation.
- Change `sources.csv`, `B8-bands`, `days` to `113 117`.
- Align `items.csv`, `s08-X116`, with the oxygen stimulus in `s08.md:91` if making the wording correction above.
- Record the agreed second-attempt arrangements in the existing relevant handback notes without creating duplicate returns. Update marking minutes in the affected plans and pages if the individual corrections need additional time.

**For the layer above:** `s08.md:15,144` identifies Goto and colleagues as the mineral reference, while `sources.csv:50` explicitly identifies [Catling and Zahnle, The Archean atmosphere](https://faculty.washington.edu/dcatling/Catling2020_and_Zahnle_Archean_Atmosphere_Review.pdf) as the replacement mineral reference. Reconcile the unit's attribution with the operative source row. This is a repository attribution discrepancy. I did not independently verify either publication's scientific coverage.

**For the layers below:** Carry the six section findings into the affected day pages. Additional day-level faults appear in the days report, including missing home materials, the missing-record route, planned discussion prompts, and the day 115 short-route repair conflict.

**Checked / not checked:**

- Read `lessons.txt` first, the complete section and unit plans, all nine pieces, relevant course-wide rules, the applicable CSV rows and the adjacent handoffs.
- Verified the readiness selector against the live item rows without building files.
- Both `dayshape.py report` commands returned zero with no findings naming this section or its days. `frame.py check biology` returned zero failures.
- The initial full `lesson.py check` ended in a traceback. The read-only scoped `lesson_course.py biology 113 116` check returned zero failures across all four days and nine pieces. The full no-render retry had reported zero failures for these four days when last checked. Printed sides were not checked.
- This was the promises and mechanical-check read. Independent question solving, general timing, rendered artwork and external scientific verification remain outside this assignment. No finding rests on personal memory. The plan itself labels need-driven inheritance as from memory.
- No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:8.1": {"courses/biology/u08-1/accounts.md": "ac1fa6b9dd7b052e", "courses/biology/u08-1/bands.md": "e9d428dbc372f2d6", "courses/biology/u08-1/disturbances.md": "a85ddcc0ea41d51e", "courses/biology/u08-1/family.md": "6e9a0f73df045374", "courses/biology/u08-1/minerals.md": "9201d7ec7c77a0a5", "courses/biology/u08-1/opener.md": "31830529e8f7bbad", "courses/biology/u08-1/oxygen.md": "0ac2fbfbc0f01510", "courses/biology/u08-1/readiness.md": "98da139e766741b5", "courses/biology/u08-1/record.md": "f83885b1ac5385a6", "docs/courses/biology/u08-1.md": "5411abdece07d73d"}} -->
