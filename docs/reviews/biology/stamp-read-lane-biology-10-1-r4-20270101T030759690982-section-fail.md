STATUS: FAIL
Line: section biology 10.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 12 supporting pieces, the unit plan, the applicable course rules and ledger rows, and days 141 through 145. I walked both classroom schedules for one teacher and 30 students, including repairs, device rotations, paper alternatives and marking. Three FIRM findings stand. The section needs a longer independent assignment during the day 142 repair, an honest marking allowance on day 143 and a feasible short opening on day 145.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u10-1.md:203`, `d145.md:86` | FIRM | timing | Day 145's short schedule gives 30 seconds to check 30 census choices. At three seconds per mark, the teacher needs 90 seconds. Simultaneous display removes presentation time but leaves 30 separate observations. The opening consequently takes 540 seconds instead of 480. With 30 minutes of rotations, five for the exit and two for clearing, the short day takes 46 minutes. | Keep the 60-second return, 15-second census response, 90-second scan and 15-second review. Use minute four for rules and predictions. Begin the assigned B or C comparison during the 90-second dot scan, then retain 30 seconds for axes, 90 for assigned marks and 30 for feedback and reset. Introduce the closure comparison with the rules in minute four so it still occupies five minutes. Change both short-path descriptions together. |
| `docs/courses/biology/u10-1.md:23,134`, `d143.md:96` | FIRM | timing | The ten-minute marking allowance includes checking each formula file against its two handwritten calculations, sorting, writing a reference cue and filing. Even allowing only five seconds for each of two formula rows and five for each of two paper calculations gives 30 × 20 = 600 seconds. That leaves zero seconds to locate and match the files, write the cues or file the checks. The paired submission is required by `s10.md:94` and `items.csv:998`. | Set day 143 `mark_min` to 20 in both files. Add `mark_why` allowing 40 seconds per student, comprising ten seconds to locate and match the submission, twenty to check the four written entries, five for the cue and five to sort and file. State that the teacher marks the exit pairs closely that evening and spot-checks the practice audit in class. |
| `docs/courses/biology/u10-1.md:120,125`, `d142.md:50,87` | FIRM | one-adult | When ten or fewer students need the usable-supply repair, the other 20 or more need five minutes of independent work. On the short path they trace the shipment and label two docks. Even allowing 60 seconds to study the map, 30 for each of three annotations and another 30 to check gives 180 seconds of work in 300, leaving 120 seconds. On the full path, the additional shifted-entrance question helps, but the plan itself assigns only inspection of two labels. This breaks lessons.txt 25 and 59. | Give the independent group a five-minute map investigation on both paths. Use 60 seconds to mark the original entrance, 90 to redraw the boundary around West alone, 90 to classify incoming trade and an East-to-West shipment with reasons, and 60 to compare the two maps against a displayed check. Keep the existing East-only question for the later hand-check turn. Add the new practice item and its check to the day and ledger. |
| `docs/courses/biology/u10-1.md:147,152`, `d143.md:63` | SOFT | timing | The exit fits exactly at 30 + 3 × 50 = 180 seconds. A learner who uses ten seconds to uncover, save, hide and switch has 40 seconds to enter the start, first formula, next-start reference and copied formula. The two off-screen turns provide 100 seconds for hand checks. This is possible with the specified prepared tabs, but a slow switch consumes the entire margin. | Rehearse opening, filling, saving and hiding the numbered practice tab during the earlier formula demonstration. Specify that the teacher checks the three exit tabs and autosave at every station before class. Preserve the three-minute exit. |
| `docs/courses/biology/u10-1.md:73,123,148,177,201` | SOFT | timing | The recurring two-minute clean-up on days 142 through 145 is tight. One visible save confirmation per student costs 30 × 3 = 90 seconds, leaving 30 seconds to collect slips and move between ten stations. Opening individual files again would exceed the allowance. | Have each trio leave its three numbered save confirmations visible together and stack its three numbered slips at the station edge. Check the confirmations during the last switch where possible and collect the ten stacks during clean-up. |

Counts: 3 FIRM, 2 SOFT.

Data fixes for the lead:

- Add `s10-P142-7` to `data/plans/biology/items.csv`, stretch `10`, unit `10.1`, day `142`, check `practice`, n `7`, code `HS-ESS3-3`, judged `teacher`, skill `bio-biodiversity-simulation`. Stem: “Draw a boundary around West dock alone. Classify a shipment from outside trade to West and a shipment from East to West. Explain how each classification compares with the original inlet boundary.” Answer: “Both shipments cross the West-only boundary. Outside trade crossed the original boundary too. East-to-West movement was internal to the original inlet.” Steps: “Needed for has it: Classify both shipments and explain which classification changes when East is excluded.”
- Add the corresponding `wrongs.csv` row with `item_id` `s10-P142-7`, `shown` “East-to-West movement remains internal because both docks are in the inlet.”, error `E`, and note “Trace the new boundary around West alone and identify where each shipment starts.”
- No change to the five `days.csv` goals, exit rows or handback minutes.

For the layer above: none. The full unit allocations in `s10.md:108-116` accommodate the fixes. The day 143 marking change is outside classroom time.

For the layers below: Apply the three FIRM corrections to the corresponding day pages. The additional day-level finding appears in the days report.

Checked / not checked:

- Checked both schedules, all repair branches, one-adult workload, physical supplies, the ten-station arrangement, supervised replacement turns, preparation and marking.
- Checked the safety provisions against [Safety and School Science Instruction](https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction) and the [classroom health and safety checklist](https://www.hse.gov.uk/risk/assets/docs/classroom-checklist.pdf). The paper activities and secured-cord instructions produced no safety finding.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course biology`. The course uses 50-minute blocks. No once-a-week variant is specified.
- Mechanical reports, question correctness, source verification for the biological records and cross-page promise review were outside this reader's narrowed assignment.
- Timing estimates for student actions are professional judgment, untested in a classroom. The three-second glance and five-second written-answer allowances come from the brief. No finding relies on remembered outside facts.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all 12 supporting pieces, the unit plan, the relevant course rules and data rows, and the questions those pieces supply. The observed cod and whale figures agree with the cited records. Two FIRM findings remain in the supporting pieces. The substitute fishery record lacks information needed to answer the measurement question, and the follow-up census requires a distinction its data do not establish.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u10-1/key-resource.md:15` | FIRM | content | The substitute for the Cod record gives catches of 31 and 34 and survey indices of 210 and 216 without identifying either measure's units or the kind of survey index. Day 144, line 93, directs students to this substitute. `s10-P144-6` requires them to identify relative fish mass and distinguish it from a count. An abundance index is also possible. The [2017 stock update, Figures 2 and 3](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/40626271.pdf) explicitly distinguishes the two kinds. This breaks `lessons.txt:70`, which requires every packet to support every point. | Replace the substitute sentence with a two-row table headed “Year”, “Reported catch including bycatch (metric tons)” and “Autumn survey biomass index (metric tons)”. Retain I, 31, 210 and II, 34, 216. Provide a separate explanation of sampling uncertainty for release after the measurement questions. Accept the invented years and values in the inquiry key when this substitute is used. |
| `courses/biology/u10-1/key-resource.md:28-30` and `data/plans/biology/items.csv:1058` | FIRM | key | The day 146 follow-up `s10-P145-7` asks for **native** species richness. Its only supplied information is the letters R R S S and T U V W. Those establish two and four distinct species, but their native status is unspecified. The teacher is expressly instructed to display only the prompt. The key requires counts that cannot be established for native species from that prompt alone. This breaks `lessons.txt:70,73`. | Begin the stem with “Each letter represents a different species native to this bay. Each occurrence represents one individual.” Retain the original samples, comparison and request for explanation. The existing numerical key then holds. |

**Counts:** 2 FIRM, 0 SOFT.

**Data fixes for the lead:** In `data/plans/biology/items.csv`, amend the `stem` of `s10-P145-7` as specified above. Add an alternative accepted example to `s10-P144-4` for the substitute record, using Years I and II, catch 31 to 34 and survey biomass index 210 to 216 metric tons. Keep the same causal limitation.

**For the layer above:** none.

**For the layers below:** Day 141 needs the source category preserved in its spoken comparison. Day 144 needs a neutral measurement prompt, a supported description of the observation interval and an exit key limited to what was asked. See the days report. The substitute-record fault is counted here only.

**Checked / not checked:**
- Read `u10-1.md`, all supporting Markdown pieces, `s10.md`, the applicable course rules and the relevant data rows. Checked the readiness item and the retained portfolio requirements.
- Verified B10-1 against the [2025 northern cod assessment, Stock Status and Trends and Table 2](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/41302710.pdf), B10-2 against the [2017 northern cod update, Figure 3 and page 4](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/40626271.pdf), and B10-3 against the [NOAA Fisheries mortality and serious injury record](https://www.fisheries.noaa.gov/national/marine-life-distress/2017-2026-north-atlantic-right-whale-unusual-mortality-event).
- Checked the original simulation rules, tables, strip labels, map, blanks and substitute records. No separate drawing assets or item figures were supplied.
- The error hypotheses are marked from memory in the unit plan. I used them as instructional hypotheses. The numerical findings above come from the supplied records and independent calculations.
- Mechanical checks, timing, general engine compliance and handoffs were left to the other readers under the narrowed brief.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 12 non-day pieces, the unit plan, the specified course rules and relevant ledger rows. The investigation, five exit cases, readiness response and portfolio sequence are substantially aligned. The section needs correction to the repeated-start repair, the source instructions and the printing allowance before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u10-1.md:62,172–174 | FIRM | handoff | The day 143 repeated-start error A gets its first repair on day 144, but a student who still misses has no second independent linked-row task. `lessons.txt` rule 44 requires a second try with its own minutes. Next comparison in `quota.md:23` uses two separate starts. Checking yesterday's references cannot establish that the student can carry a new close forward. | Reserve the first two minutes of each day 144 paper predictor turn for continuing A misses, replacing part of the extended comparison. Give a fresh linked-row case, check the next-start reference, then retain five minutes for the survey comparison. Carry the substitution into both schedules and the day page. |
| u10-1.md:223, cod.md:22–24 | FIRM | content | The section promises the unit field 10 credits. `s10.md:179` names Research Document 2025/048, Table 1 and Figure 19. The supplied record and `sources.csv:96–97` instead name Science Advisory Report 2025/043 and Science Response 2017/034. A teacher following the unit's preparation instructions will consult different records. The supplied figures themselves match the latter two sources. | Retain the verified numerical sources and their separate credits. Identify the unit's research document separately for the historical assessment and uncertainty discussion, with its complete citation and license. Give the teacher an explicit source-to-column instruction. |
| u10-1.md:152,223 | FIRM | content | The first printing requires ten Quota grids in addition to the 60 sides for day 154. `s10.md:170` provides 60 sides for the unit, and `u10-4.md:150` uses all 60. The actual initial requirement is 70 sides at $0.03, or $2.10. The section acknowledges the extra cost but the unit supply instructions do not provide it. | Reconcile the first-use allowance with the lead before adoption. Preserve the ten reusable grids and the 60 assessment sides. Distinguish first-use printing from the recurring assessment allowance in the unit supply instructions. |
| u10-1.md:62, errors.csv:96 | SOFT | handoff | The error register places the 93-to-85 contrast on day 144. The section uses 47, 54 and 55 there. The registered contrast actually appears in `u10-4.md:72` and `repair.md:15` for day 155. Both address A, so the initial repair remains available. | Make the register's example describe the day 144 contrast and explicitly identify the later 93-to-85 response example separately. |

Counts: 3 FIRM, 1 SOFT

**Data fixes for the lead:**

- `errors.csv`, stretch 10, letter A, retain `day=144`. Set `example` to `Start at 47 again after gaining seven, or carry 54 forward. Increase the gain by one and trace the next start to 55.` Retain the day 155 example on the response materials.
- Add `items.csv` practice row `s10-P144-7`, stretch 10, unit 10.1, day 144, code HS-ESS3-3, skill `bio-biodiversity-simulation`. Stem `A season starts with 38 metric tons and gains three with no catch. Its close is in F2. Write the formula and value for the next start in A3.` Answer `=F2, giving 41 metric tons.` Require the preceding close reference and resulting value. Add the corresponding `wrongs.csv` row with `Restart at 38.`, error A, and a cue to follow the preceding close.
- Add a background source row for Research Document 2025/048 if used for the promised historical discussion. Retain B10-1 and B10-2 for the numerical columns.

**For the layer above:**

- `s10.md:170` needs an explicit first-use allowance of 70 sides, $2.10, including ten reusable station copies, with 60 sides, $1.80, for subsequent uses when the grids remain available. The scope's cost figures are provisional (`scope-and-sequence.md:230–232,247`). This is a cost decision for Lemay.
- `s10.md:179` should distinguish the assessment's historical background from the two exact numerical sources if the lead retains the current evidence display. The [2025 stock assessment, Table 2](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/41302710.pdf) supplies 4,436 and 10,105 metric tons. The [2017 stock update, page 4](https://waves-vagues.dfo-mpo.gc.ca/library-bibliotheque/40626271.pdf) supplies the survey indices 447,581 and 481,298. The unit's [Research Document 2025/048](https://publications.gc.ca/collections/collection_2025/mpo-dfo/fs70-5/Fs70-5-2025-048-eng.pdf) needs a browser check at its listed URL.

**For the layers below:** Carry the A retry into day 144. Complete the day 145 to 146 richness handoff and register the extra day 143 prediction described in the days report.

**Checked / not checked:**

- Checked all section promises against days 141–145, readiness, retained models, supplies, individual edits, exit cases, repairs, short paths and later assessment plans.
- Checked the displayed cod values against the linked sources and the whale rows against the [NOAA Fisheries annual cause table](https://www.fisheries.noaa.gov/national/marine-life-distress/2017-2026-north-atlantic-right-whale-unusual-mortality-event).
- Both requested day-shape reports returned no findings for this section. The biology frame check returned zero failures.
- The filtered lesson check exited 1 overall with no output naming `courses/biology/u10-1/`.
- Later portfolio returns were checked against the plans and ledgers. Days 152–155 were unavailable as written day pages.
- Error hypotheses are identified as from memory in the supplied register. No finding depends on recalled outside facts. Independent timing and blind question solving belong to the other readers.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:10.1": {"courses/biology/u10-1/causes.md": "cf285ae7ba1b2b5c", "courses/biology/u10-1/cod.md": "659e91cd0a7ba17d", "courses/biology/u10-1/family.md": "9c86087279d0b3bc", "courses/biology/u10-1/fleet.md": "4fd6e2a1df103997", "courses/biology/u10-1/index.md": "8fc5f8b1a278e115", "courses/biology/u10-1/key-resource.md": "1a81555d67574527", "courses/biology/u10-1/map.md": "444d7faccb074dfb", "courses/biology/u10-1/opener.md": "42e59e5a4e46a8d2", "courses/biology/u10-1/quota.md": "df723e222f90714d", "courses/biology/u10-1/readiness.md": "38a128a80eb56099", "courses/biology/u10-1/record.md": "96410d4200371a3e", "courses/biology/u10-1/strips.md": "6c840e24cf5d3a7e", "docs/courses/biology/u10-1.md": "57e3c1d9ed93e210"}} -->
