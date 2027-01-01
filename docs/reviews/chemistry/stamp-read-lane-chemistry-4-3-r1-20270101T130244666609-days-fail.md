STATUS: FAIL
Line: days chemistry 49-53

## Reader: clock (its own verdict: fail)

I read days 49 through 53 in order and walked their teaching, repair, independent, assessment and return periods for one adult and thirty students. The repeated one-minute check convention is too short, and day 51 has an additional overrun on its retry branch. Day 52's independent sitting fits. The day 49 supervision and cleanup faults and the day 53 puzzle-work gap are counted in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u04-3/d049.md:30,36,40,48,91`, `d050.md:29,35`, `d051.md:28,34`, `d053.md:37` | FIRM | timing | The same two-second scan assumption recurs. A single large mark takes at least 30 × 3 = 90 seconds. A written response takes at least 30 × 5 = 150 seconds. Day 49 Warm-up therefore takes at least 60 + 120 + 90 + 60 = 330 seconds against 300. Launch takes at least 60 + 90 + 180 = 330 seconds even before safety directions. Together takes at least 60 + 90 + 60 = 210 against 180. On the 45-minute route the transferred drop comparison needs 60 + 90 = 150 against 120. Day 50 Warm-up needs 60 + 60 + 150 + 120 = 390 against 300 for its written limits. Day 51 needs 60 + 60 + 90 + 120 = 330 against 300. Day 53 explicitly assigns 60 seconds to a 90-second scan, though the larger feedback block can absorb the difference. | Replace the two-second convention throughout. On day 49 use 45 seconds opening, 105 tracing, 90 scanning one large total and 60 correcting. For the drop comparison use a 30-second large control choice and 90-second scan, including on paper. Give Together 30 seconds for prediction, 90 for the gas mark and 60 for equipment clearance after the separate protection check. On days 50 and 51 use 30 seconds opening, 45 answering, 90 scanning one visible mark, 15 reviewing and 120 repairing. On day 50 retain the written explanation and scan a designated uncertainty mark, then read the explanations during independent work. On day 53 scan during the first 90 seconds of the four-minute cue-reading interval. |
| `courses/chemistry/u04-3/d051.md:28,46-48` | FIRM | timing | The final four minutes of Together contain two separately masked responses, checked in order. The two first scans cost 2 × 30 × 3 = 180 seconds. On the widespread-miss branch, two checks of ten corrected marks cost another 2 × 10 × 3 = 60. That consumes all 240 seconds before revealing either entry, students writing, teacher modeling, retrying, comparing or closing the record. The shorter day retains the block. | Use the nine minutes as four rounds of 135 seconds. In each round allow 15 seconds to show the entry, 90 to inspect the large responses and 30 to reveal and correct. Where both later entries need retries, have students self-check against the revealed row and reserve an additional individual verification for the first visit during independent reconstruction. Keep the ten-minute E50 repair allocation across Teach and Together. |
| `courses/chemistry/u04-3/d049.md:52-58` | FIRM | timing | Groups uses 2 × 300 = 600 seconds for the two waves, 60 for removing gloves and aprons and 3 × 60 = 180 for washing. That is all 840 seconds. The teacher must then post the mass comparison **after both waves**, review fresh bags and have students point to the comparison while still gloved. These actions have no time before the removal minute starts. The teacher cannot post it while opening the last three bags. | Prepare the comparison under a cover before class. Uncover it immediately after the final opening, with a designated student using a station-only cover. Give the fresh-bag explanation during the earlier safety briefing. Budget the reveal and acknowledgment explicitly, for example by completing the final wave's recording and reveal within its last timed interval without shortening the teacher's opening and waste work. If that cannot be demonstrated in the trial, use the paper route. |
| `courses/chemistry/u04-3/d049.md:15-16,48,56` | SOFT | other | The print line supplies six station grids, one per team. Thirty students must make individual gloved predictions and complete written waiting work. The materials line does provide station paper for thirty, so the work is possible, but the six printed grids alone cannot carry the individual marks. | Specify six team recording grids plus thirty individual disposable station sheets, each with prediction, gas-location and waiting-work space. Keep the thirty clean notebook grids separate. Reflect these quantities in the `trial grid` material note. |
| `courses/chemistry/u04-3/d050.md:47,53` | SOFT | timing | Two board checks in five minutes leave 300 − 2 × 90 = 120 seconds for both drawings, corrections and discussion if each check is a glance at one mark. Reading both complete drawings at five seconds each would consume all 300 seconds. The final three-minute evidence-limit scan is also tight at 30 × 5 = 150 seconds. | Name the one conspicuous mark checked on each board, with the fuller comparison checked during the existing writing circuit. Ask students to begin the evidence-limit line before its final scan and reserve the last 150 seconds for reading it. |
| `courses/chemistry/u04-3/d050.md:14-17,49-53,82` | SOFT | other | The folded-calendar version needs the saved Nitrogen records and private link chart. Neither is listed here. Both exist and their material notes explicitly permit use on day 50, so the route is recoverable without a new sheet or another teacher circuit. | Add both materials and the Nitrogen record dependency. Replace the ordinary ammonia comparison with the retained three-view record on the shorter calendar. Specify the combined check during the existing five-minute circuit. |
| `courses/chemistry/u04-3/d053.md:14-17,43` | SOFT | other | The retained paper-counter sheet contains C, O, H and charge marks, with no N. Its issue quantity is one set per pair. The ammonia repair needs intact nitrogen-containing groups, and students may be assigned independently. The notebook and pencil make a workable substitute possible. | Name the day 44 notebook-circle method for the ammonia repair. Have each student draw and label two N and six H counters on personal paper. Reserve the retained physical pieces for the boundary work they can represent. |

**Counts:** 3 FIRM, 4 SOFT, counting the repeated scan convention once.

| Day | FIRM | SOFT |
|---|---:|---:|
| 49 | 2 | 1 |
| 50 | 0 | 2 |
| 51 | 1 | 0 |
| 52 | 0 | 0 |
| 53 | 0 | 1 |

The shared scan finding is charged to day 49 and also affects days 50, 51 and 53.

**Data fixes for the lead:** In `data/plans/chemistry/materials.csv`, amend `trial grid` to specify six team recording copies, thirty individual disposable station sheets and thirty clean notebook grids on day 49. Apply the section report's material changes once. The day 53 counter substitution uses existing notebook supplies. No change to `days.csv` goals, assessment points or the existing repair durations is required.

**For the layer above:** Apply the section report's live preparation, supervision, cleanup and independent puzzle-work fixes. No additional unit-plan change is required.

**Checked / not checked:**

- Walked all five days, including the 45-minute teaching and response routes, day 52's protected full sitting, the day 51 calendar fold, paper alternatives, equipped one-student option, home versions and missed-work arrangements. No once-a-week chemistry route is specified.
- Home allocations total 38, 38, 36, 50 and 40 minutes respectively. The assessment retains 5 + 40 + 5 = 50 minutes.
- Checked both miss-size branches, the repeat-J substitution, retained materials, teacher visits, washing rotations, handouts, returns and collection.
- Day 52 marking gives 30 × 4 × 30 seconds = 60 minutes. Day 53 gives 30 × (30 + 30 + 30 + 20 + 10) seconds = 60 minutes. Ordinary ticket sorting gives 30 × 20 seconds = 10 minutes.
- The timing findings are desk calculations. Local equipment timing, stock safety sheets and actual student completion speeds remain unverified.
- Mechanical reports, academic question quality and general handoff findings were left to the other readers under the narrowed assignment. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I solved the 26 item rows in these five days and followed the additional spoken, partner, sheet and home questions in order. I compared the solutions with the keys, earlier teaching and available answers. The daily exit tickets have distinct cases and adequate teaching. The four assessment responses have correct numerical solutions. The principal day-level problems are a repeated warm-up, an unasked scoring requirement, independent work that can reproduce the class explanation, and incomplete repair criteria. The three repeated cases originating in the section and pieces are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u04-3/d049.md:36,82` | FIRM | key | s04-P49-1 repeats the full ammonia mass calculation students solved at `d047.md:46` and retained on *Reacting masses*. The home instruction even supplies the two mass contributions. The requested repair can be answered by recalling 28 + 6 = 34 g. `lessons.txt:61` explicitly requires checking warm-up and repair numbers against earlier work. | Use 0.25 mol N₂ and 0.75 mol H₂ with the existing molar masses. Have students derive 7 g + 1.5 g = 8.5 g and 0.50 mol NH₃. Give the mole inputs at home and reserve the computed masses for the adult's check. |
| `data/plans/chemistry/items.csv:437`, `courses/chemistry/u04-3/d049.md:36` | FIRM | key | s04-P49-1 asks students to trace a mass sum. Its required steps additionally demand that two N and six H persist. The spoken instruction asks for the sum and checks totals. A correctly completed mass calculation can therefore miss the stated criterion. This breaks `lessons.txt:73,82`. The atom counts also need an explicit distinction between a representative drawing and a mole-scale sample. | Make the mass conversion and equality the required evidence. Put the representative atom inventory under `Extra, never required`, or explicitly ask students to draw and count one smallest reaction set and label it separately from the weighed sample. |
| `courses/chemistry/u04-3/d049.md:78-85` | SOFT | content | The home swap names only *Six starts* and a notebook grid. The instruction then checks the waiting task for 102 g. *Six starts* contains only bag readings. A parent using an ordinary notebook grid has no stated ammonia inputs for that task. The full *Trial grid* does contain the inputs. | Name *Trial grid* explicitly in the home swap and direct the parent to its waiting-wave question. Use its revised quantities and answer from the section report. |
| `courses/chemistry/u04-3/d050.md:41,47-53,74-77,108`, `data/plans/chemistry/items.csv:445` | FIRM | key | The teacher builds the public answer to the anchor question, describes the opposing measurement effects, reviews the conversion and supplies the evidence limit before s04-P50-4 asks students to answer that same anchor question. The spoken request for a different number of reaction sets could provide independent evidence, but the printed task and required key accept the original one-set account. The home route explicitly gives the two-and-one carbon distribution before the independent explanation. A student can meet the printed key by reproducing the taught case. This breaks `lessons.txt:58,60,69`. | Require a specific fresh scale in the student question and key, for example three reaction sets. Students must account for nine carbon marks, six in acetate and three in carbon dioxide, link the new drawing to an identified reading comparison, and explain one limit. Model only one set. Keep the worked three-set answer off the class display and home directions until the student has answered. |
| `data/plans/chemistry/items.csv:444`, `courses/chemistry/u04-3/d050.md:47` | SOFT | content | s04-P50-3 asks which drawing accounts for carbon, but the piece supplies blank drawing space and the equation, without a specified pair of candidate drawings. The spoken directions rescue the task by asking everyone to show the path and boundary. | Change the stem to “Draw the carbon paths for one reaction set. Show where the carbon can be after the bag opens.” Keep the existing answer. |
| `courses/chemistry/u04-3/d051.md:24,40,46-48` | SOFT | key | The teacher prepares covered cells, but the later instructions describe masking entries in turn on the completed retained table. That sequence can expose the later answers during the earlier reveals. The hydrogen demonstration can also expose the hydrogen entry before students recover it. The preparation line allows a safe interpretation, so I did not count this as a proved giveaway. | Cover all four target entries before the first display. Reveal only the entry already answered. Demonstrate scaling on a separate quantity and keep the remaining target cells hidden. |
| `data/plans/chemistry/items.csv:387`, `courses/chemistry/u04-3/d052.md:86,102-109` | SOFT | key | The report necessarily supplies 8.06 g of oxide, while the abbreviated third scoring criterion says “forward oxide prediction.” The section plan at `u04-3.md:42` correctly requires the calculation. A teacher using only the abbreviated criterion could award this point for copying the observation. | State the third criterion explicitly as deriving 0.200 mol MgO from the equation and multiplying by 40.3 g/mol to obtain 8.06 g, or an equivalent justified calculation. Keep the measured oxide mass in the report. |
| `data/plans/chemistry/wrongs.csv:464`, `data/plans/chemistry/items.csv:387` | SOFT | key | The T3 wrong sample says that twice as many moles means twice as many grams. That statement is correct when scaling a single substance. Error J concerns applying a coefficient ratio directly to masses of different substances. The unit plan's example at `s04.md:67` makes the distinction. | Replace both occurrences with “The equation uses twice as many moles of Mg as O₂, so the magnesium must weigh twice as much as the oxygen.” |
| `courses/chemistry/u04-3/d053.md:41-46`, `data/plans/chemistry/items.csv:450` | FIRM | key | The displayed F repair explicitly asks students to compare carbon with nitrogen. *Conversion frames* gives 12 g/mol for carbon atoms and 28 g/mol for N₂ molecules. The s04-P53-6 required answer offers only the ammonia equation for its ratio route. A student who correctly shows that equal mole amounts give 12 g and 28 g, and explains the difference, has no matching required answer. This breaks `lessons.txt:70,73`, which require every assigned version to earn credit for its own correct work. | Separate the route-specific criteria in the key. For F, accept 1 mol C at 12 g versus 1 mol N₂ at 28 g, with the difference attributed to different molar masses. For J, use the fresh proportional calculation in the section report. State explicitly that only the assigned repair and its corresponding reverse check are required. |

Counts: 4 FIRM, 5 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 49 | 2 | 1 |
| 50 | 1 | 1 |
| 51 | 0 | 1 |
| 52 | 0 | 2 |
| 53 | 1 | 0 |
| **Total** | **4** | **5** |

Data fixes for the lead:

- `items.csv:437`, s04-P49-1. Replace the mole inputs and computed answer with the quarter-scale case above. Require the mass calculation only unless an inventory is explicitly requested. Align the incorrect sample and `wrongs.csv:521` with the revised quantities.
- `items.csv:444`, s04-P50-3. Replace the drawing-selection wording with the drawing instruction above.
- `items.csv:445`, s04-P50-4. Require and key three reaction sets, nine total carbon marks, their six-and-three distribution, an identified reading comparison, the particle-count connection and a defensible evidence limit. Accept equivalent explanations.
- `items.csv:387`, s04-T3. Clarify the forward oxide calculation in `steps` and specify the two substances in the incorrect sample. Make the same incorrect-sample change in `wrongs.csv:464`.
- `items.csv:450`, s04-P53-6. Add the correct F comparison and distinguish it from the revised J calculation. Make the A through K alternatives apply only to the assigned repair.
- Apply the section report's three corresponding practice-row changes once.

For the layer above: none.

Checked / not checked:

- **Day 49.** Checked all five practice items, observation and repeat questions, conditional mass conversion, exit and home tasks. The supplied changes are −0.2, −0.1, −0.2, 0, −0.2 and −0.1 g. X49's two readings both fall 0.2 g per interval. The controls and uncertainty are taught at `d019.md:45,51`, the boundary at `d043.md:41-45`, and the check-object interpretation at `d049.md:48`. The new paired time series is withheld.
- **Day 50.** Checked all four practice items, the anchor question, partner comparisons, exit and home tasks. X50's expanded account gives 83.7 g + 0.9 g = 84.6 g. `d043.md:51` teaches combined boundaries and `d050.md:41,47` teaches measurement checks and moving gas. No earlier question supplies the complete paired audit.
- **Day 51.** Checked all three practice items, reverse links, partner work, exit and home tasks. X51 gives 0.200 mol HCl producing 0.100 mol each of H₂ and Cl₂. The equation and masses are supplied, but the linked particle argument and proportional calculation must be constructed. Teaching is at `d044.md:40`, `d047.md:42-50` and `d051.md:38-48`.
- **Day 52.** Checked both sheets together, all twenty scoring criteria, allowed materials and the home sitting. T1 balances as 2Mg + O₂ → 2MgO. T2 gives 0.200 mol and approximately 1.20 × 10²³ Mg atoms. T3 gives 3.20 g oxygen and the reverse equality 7.29 g + 4.80 g = 12.09 g. T4's difference is one display step. Balancing, conversion, reverse inference and bounded claims are taught at `d044.md:40`, `d045.md:49-51`, `d046.md:39-47`, `d047.md:46-50` and `d050.md:41-49`. The magnesium case is withheld until the assessment.
- **Day 53.** Checked all six practice rows, four repair routes, partner checks, all four parallel prompts, revisions, reflection and home tasks. The fictional batch balances as 2X₂Y → 2X₂ + Y₂. The sample contains 0.600 mol, approximately 3.61 × 10²³ molecules, and yields 12 g and 3.6 g. The earlier balancing, conversion and proportion lessons teach the required operations. The final reflection requires a personal evidence link.
- Verified measurement language against C2S10, [measurement uncertainty and precision](https://openstax.org/books/chemistry-2e/pages/1-5-measurement-uncertainty-accuracy-and-precision), and independently checked the use of a stable reference object against [NIST's check-standard guidance](https://itl.nist.gov/div898/handbook/mpc/section1/mpc12.htm). The other factual sources are linked in the section report.
- All 26 item rows have empty figure fields. I inspected the actual Markdown tables, chemical symbols, labels and drawing instructions. Rendered print layout was outside this read.
- The error predictions are from memory as marked in the source material. The question judgments rest on the supplied pages, keys, independent calculations and linked references.
- Mechanical checks, timing and handoff auditing were excluded by the assigned reader split. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read all five days in order, including their teacher, student, home, alternative-room and shorter-period directions, against the section plan, item rows, earlier retained sheets, handback records and day 48's Tomorrow. The regular part headings and durations match the plan. The assessment and revision sequence is substantially present, but several promised teaching actions and alternative routes disappear on the day pages. Findings originating in the section plan are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d049.md:72-87 | FIRM | lost | `s04.md:211` and `u04-3.md:212` provide an equipped, supervised one-student route with three measured repeats and three separately identified supplied rows. Other rooms gives only the six supplied rows. The home restriction is correct, but the equipped one-student route is missing. | Add the supervised alternative under Other rooms. Move the five-minute mass check before the meeting, retain all safety conditions and cleanup, run three five-minute repeats and compare them with three separately labeled supplied rows. Use all six paper rows if the repair or safety conditions cannot be preserved. Keep home paper-only. |
| d049.md:40 | FIRM | safety | The teacher is told to review the stop signal, emergency route and adult-only opening “from the Bag procedure strip.” `u04-1/procedure.md:15` supplies neither the local emergency route nor a defined stop signal. It describes day 42's teacher-only weighing and mixing, whereas `d049.md:54` assigns those jobs to students. | State the day 49 stop signal directly, point out the previously checked local emergency route, and explicitly distinguish today's student measuring and mixing roles from day 42's demonstration. Use the retained strip only for the reporting and adult-opening reminders that still apply. |
| d049.md:78-85; d050.md:69-77; d051.md:70-77; d053.md:68-76 | FIRM | handoff | The home packet references do not consistently identify the sheets needed to execute the promised work. Day 49 says to use only Six starts and a notebook grid, but the 102 g waiting problem appears on `grid.md:32`, absent from Six starts. Day 50 omits Trial graph and bag model, which carries the question required by `s04-P50-4`. Day 51 calls Reacting masses “the ammonia table.” Day 53 says “earlier tables” without identifying the records used by the four repair routes. `LESSON-DAY.md:250-269` makes the home view depend on the named work and pages. | Name Trial grid and its waiting problem on day 49, Trial graph and bag model and Catch record on day 50, Reacting masses on day 51, and Counted strips, Conversion frames and Reacting masses as applicable on day 53. Name Separation puzzle and preserve its shared givens with the assigned line. Include the same conditional retry directions as in class. |
| d049.md:93-95; d050.md:84-86 | FIRM | lost | `u04-3.md:208` explicitly promises “The display changed by __ steps, which could mean __.” Neither day supplies that sentence frame. The promised raised boundary outlines are also absent. Raised graph axes alone do not identify the system boundary. | Put the frame on the teacher and student working pages for the reading comparison, and supply the raised boundary outline alongside the enlarged display scale. Cover these supports for the independent ticket. |
| d049.md:12,91 | SOFT | handoff | The header says to drop Launch. The plan at `u04-3.md:99` names the extra check-mass example within Launch. The body distinguishes the optional example and the full 45-minute paper route, but the header loses that distinction. | Use `drop_first: Launch: extra check-mass example`. Retain the separate 45-minute paper-only directions and their transferred control question. |
| d050.md:47-49 | FIRM | lost | `u04-3.md:134,200` promises a student explanation of why conserved atom kinds support predictions elsewhere and why one agreement has limits. The day supplies both conclusions and asks students instead to trace a different number of reaction sets. The planned question about accounting for gas is narrowed to carbon in `items.csv:444`. | During the three-minute consensus comparison, ask students to explain the prediction and its limit before giving the summary. Ask for the gas path as well as the carbon marks. Keep the scaled-carbon task in independent work. Give the discussion questions corresponding practice rows. |
| d051.md:14,62 | FIRM | lost | `u04-3.md:158` promises E51 on a blank grid with drawing space. The print line provides only the half slip. The exit directs students to a front box and a blank back. The generated ticket supplies a drawing box and answer lines, with no grid specified in `items.csv:384`. | Provide an unfilled table grid on the ticket back or a separate blank grid named in the print and materials lines. Keep the front drawing space, all three representations and the eight independent minutes. Give the home route the same blank grid. |
| d052.md:70; d053.md:25,37,60,89 | SOFT | handoff | The references to “both sheets,” “both attempts” and “ticket” are understandable in context, but `lessons.txt:46` asks for the returned and collected papers by item id. Day 53 handles both E51 and E53, making the final “ticket and reflection” especially easy to misread. | Identify `s04-X51`, `s04-T1` through `s04-T4`, the assigned `s04-P53-1` through `s04-P53-4` response and `s04-X53` where each is returned or collected. Name both original and revised work in the final return instruction. |
| d053.md:43-45; feedback.md:15-19 | FIRM | handoff | The promised repairs are incomplete for two distinct errors. For D, `errors.csv:45` and `u04-3.md:71` require including the gas mass and comparing totals. Moving and counting marks alone can leave the belief that gas weighs nothing intact. For widespread G, `errors.csv:48` requires trying both factor orientations on the kilogram conversion before using carbon. The day only says to cancel units. | Give D a written gas-inclusive mass comparison with both totals. Give G the two orientations of the familiar 1,500 g conversion, then the carbon conversion from Conversion frames. Put both routes and their reverse checks on the displayed strips so students working without the teacher can follow them. |
| d053.md:68-76 | SOFT | handoff | The adult is told to use the matching strip and matching puzzle line, but the home directions never identify which gap corresponds to which number. The classroom mapping appears at `d053.md:43-46`, outside the home view. | Add the four-way mapping to the home directions or feedback sheet. Use line 1 for inventory and boundary, 2 for amounts and notation, 3 for ratios, and 4 for evidence limits or secure work. |

**Counts:** 7 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 49 | 4 | 1 |
| 50 | 1 | 0 |
| 51 | 1 | 0 |
| 52 | 0 | 1 |
| 53 | 1 | 1 |
| **Total** | **7** | **3** |

Recurring findings are counted on their first affected day. The missing home materials affect days 49, 50, 51 and 53. The missing sentence and boundary supports affect days 49 and 50. The paper-identification finding affects days 52 and 53.

**Data fixes for the lead**

- In `materials.csv:39`, add days `49 50 51 53` to `used_days` for opaque covers. In `materials.csv:157`, extend the personal-cover note beyond days 42 to 44 to include the individual covers required on these four days.
- In `items.csv:444`, align `s04-P50-3` with the planned gas-accounting question while preserving the carbon pathway in its required evidence. Add the two conservation-and-evidence discussion prompts as practice rows.
- Add a day 51 blank exit grid to the materials record if it is supplied separately. If printed on the reverse of E51, identify it in the ticket print instructions instead.
- Expand the note on `handbacks.csv:116` to identify the original and scored revised `s04-T1` through `s04-T4` work returned with `s04-X53`, keeping the private return before day 54 and zero check minutes.
- Apply the conditional retry and shorter-calendar data fixes listed in the section report.

**For the layer above**

The section-level findings cover the missing E48 retry, repeated E49 and E50 misses, the shorter-calendar fold, incompatible E51 and draft repairs, and the E53 follow-up. These are not counted again against individual days.

**Checked / not checked**

- Verified the five regular schedules against the section plan, including part order, durations, Show lines, exits and first-drop directions.
- Traced the incoming E48 ticket, saved models and chart, E49 and E50 returns, held E51, the four unscored drafts, revision, assigned puzzle, reflection and private folder return.
- Checked the lettered routes against `errors.csv`, `wrongs.csv`, `handbacks.csv` and the unit register. The regular assessment feedback and revision handoff is present.
- Verified the assessment report, all four assessment prompts, four puzzle lines and daily exit stems against the relevant data. All home versions retain their assessment or exit.
- Both requested shape reports found no in-scope fault. The filtered lesson check with rendering disabled reported zero failures on each of days 49 to 53. The normal rendering check could not create a temporary file in the read-only sandbox. The chemistry frame check passed.
- Day 54 has no written receiver to inspect. Its planned evidence-card check agrees with day 53's outgoing description. No independent judgment of rendered layout, full timing feasibility or blind answer-key quality was made.
- No findings rely on memory or an external source. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:chemistry:49": {"courses/chemistry/u04-3/d049.md": "f4f41abbeb2d482a"}, "day:chemistry:50": {"courses/chemistry/u04-3/d050.md": "1215a0e81f7ef296"}, "day:chemistry:51": {"courses/chemistry/u04-3/d051.md": "730788c1f08a2d55"}, "day:chemistry:52": {"courses/chemistry/u04-3/d052.md": "e529833497682d85"}, "day:chemistry:53": {"courses/chemistry/u04-3/d053.md": "40cee21934b96f40"}} -->
