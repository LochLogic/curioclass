STATUS: FAIL
Line: section chemistry 4.2

## Reader: clock (its own verdict: pass)

I read the section plan, all five supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. I walked the four days for one adult and 30 students, including the repair branches, shortened lessons and home versions. The section's allocations can accommodate the required work. The day pages introduce timing problems detailed in the second report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u04-2.md:145`, `courses/chemistry/u04-2/opener.md:13` | SOFT | one-adult | The individual explanation check takes 30 × 10 = 300 seconds, exactly the five minutes available. Each visit includes moving, reading the link, distinguishing three possible gaps and recording one. The students have sufficient work during the circuit, but the teacher has no spare time. | Prepare the seating chart in walking order with three abbreviated columns for factor, conserved count and conversion. Have students underline the link in the same place on each page. Tick the first missing component and defer investigation of it to day 51. |

Counts: 0 FIRM, 1 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: Protect the eight independent exit minutes on all four days. Correct day 46's preparation, Warm-up and Together allocations. Resolve the day 45 attachment supplies and the coverage of individual opaque covers in the materials ledger.

Checked / not checked:

- Checked the section's 50-minute allocations, the two separate ten-minute readiness repairs, the guided repairs and the two-minute repeat attempts.
- Checked the individual explanation circuit, paper alternatives, retained records and the absence of competing equipment demands during these four classroom lessons.
- Checked `dayshape.py shape --course chemistry`. Mechanical reports, question quality and instructional handoffs belong to the other readers under the narrowed assignment.
- Timing judgments use the supplied inspection rates and the written schedules. No classroom trial or outside evidence was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, opener and four student pieces against the unit plan, course requirements, relevant data rows and cited chemistry references. Two practice questions need correction before the final read. One prints its complete keyed answer, and the other requires absolute masses without establishing the amount reacting. The four exit questions have correct solutions and preserve their intended transfer cases.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u04-2/groups.md:23-27`, `items.csv:453` | FIRM | key | `s04-P45-6` asks what one mark represents and its individual mass. The preceding sentences explicitly say “Each A represents 7 g” and “Each B represents 9 g.” Either sentence supplies the entire answer accepted by the key. Students can answer without examining the marks or reasoning about individual objects. This breaks lessons.txt rules 1, 4 and 38. | Replace the two captions with “Two identical A objects together weigh 14 g” and “Two identical B objects together weigh 18 g.” Keep eight marks per row, the existing question and the existing answers. Students must determine the individual masses before comparing totals. |
| `courses/chemistry/u04-2/masses.md:13-21`, `items.csv:430` | FIRM | key | `s04-P47-2` requires 16 g methane, 64 g oxygen and 80 g on each side. The panel supplies an equation and molar masses but no reacting amount. Coefficients establish proportions. A student using 0.5 mol methane obtains 8 g methane, 32 g oxygen and 40 g on each side, satisfying every printed condition while missing the required key values. The teacher introduces the intended scale after the initial calculation at `d047.md:42`. This breaks lessons.txt rule 41. | Add “Exactly 1 mol of methane reacts with just enough oxygen” before the prediction in both the panel and item stem. Keep the existing masses, prediction and key. State the same starting amount in the section plan at `u04-2.md:122`. |

Counts: 2 FIRM, 0 SOFT

**Data fixes for the lead:** In `data/plans/chemistry/items.csv`, row `s04-P47-2`, change `stem` to “Exactly 1 mol of methane reacts with just enough oxygen. Which reactant contributes more mass in the methane panel of Reacting masses? Predict first. Then show both contributions and both side totals.” No numerical key changes. The `s04-P45-6` repair changes the displayed givens only.

**For the layer above:** none

**For the layers below:** Carry the corrected Counted strips captions into day 45 and the specified methane amount into day 47, including home instruction. The separate day 48 question finding appears below.

**Checked / not checked:**

- Checked all five pieces, including the salt grid, molecular symbols, folded panels, blank tables, captions and independent-work prompts. No separate drawing files were present.
- Verified the mole definition against [C4S1, BIPM](https://www.bipm.org/en/si-base-units/mole), rounded masses against [C4S6, CIAAW](https://ciaaw.org/abridged-atomic-weights.htm), and formula units and conversions against [C4S7, Formula Mass and the Mole Concept](https://openstax.org/books/chemistry-2e/pages/3-1-formula-mass-and-the-mole-concept).
- Verified equation interpretation and proportional quantities against [C4S8, Writing and Balancing Chemical Equations](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations) and [C4S9, Reaction Stoichiometry](https://openstax.org/books/chemistry-2e/pages/4-3-reaction-stoichiometry). C4S8 explicitly supports multiple amounts satisfying the methane equation.
- The anticipated misconceptions are marked as memory-based in the unit register. I did not treat them as measured frequencies.
- Mechanical checks, timing and handoff review were excluded by the assigned reader split.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, its five pieces, the unit plan, the relevant course rules and ledger rows, and the receiving pages for its handoffs. The four exit questions agree with their item rows, and the regular calendar carries the instructional sequence forward. Three promises remain unresolved. Day 45 has no expendable five-minute part, the day 48 exit lacks a separate retry after another miss, and the shortened calendar loses the named destination for the individual evidence chart.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-2.md:74,78-83` | FIRM | handoff | `drop_first` names an equivalent-form extension in Together. The five minutes actually hold the E44 repair, the equal-count comparison, the definition of the mole and tomorrow's class table. `d045.md:11,49-51,80` names Together for removal but explicitly retains all 50 minutes. `voice.txt:9` requires an expendable part of at least one tenth of the day. The optional comparison has no assigned minutes. Removing Together also breaks `handbacks.csv:105` and `d046.md:39`. | Replan day 45 with a genuine five-minute discretionary part, keeping both notation repairs, the E44 repair, the mole introduction, the saved table and independent evidence. If those allocations remain fixed, obtain the protected-day exception described below and remove the misleading drop instruction from both files. |
| `u04-2.md:41,147` | FIRM | handoff | The retry rule stops at day 48. E48 can show J (`wrongs.csv:453`). `handbacks.csv:110`, `d048.md:89` and `d049.md:36,56` allocate five opening minutes and five waiting minutes to the **same ten-minute repair**. Neither gives a separate attempt after that repair fails. The waiting task also reconstructs the 84 g + 18 g = 102 g case already completed on day 48. `lessons.txt:44,61` requires a second place and a fresh case. | Extend the retry rule through day 49. Give a repeated J miss one fresh mass-factor question in the first two minutes of day 49 On your own. Supply the six posted readings in advance on that student's clean grid so the retry replaces copying. Check the new mark and preserve the independent comparison. Update both plans, both day pages and the rows below. |
| `u04-2.md:145,147`, `opener.md:13` | FIRM | handoff | The individual evidence chart and saved nitrogen records have only day 51 as their destination. `scope-and-sequence.md:267-274` folds day 51 into day 50 on the shorter calendar. `d050.md:14,25,49-53` neither brings back the Nitrogen record and chart nor checks the previously flagged links. The ordinary route at `d051.md:24,52-54` disappears on that calendar. | Add a shorter-calendar instruction sending the saved records and private chart to day 50. In the folded day 50 consensus task, include the particle drawing, equation and mass table, and use the existing five-minute individual scan to update previously flagged links. Name both records on the receiving page and in the materials notes. |
| `u04-2.md:58,91` | SOFT | other | The plan directs the reader to the course tool requests for the mole-and-balance specification. `TOOL-ASKS.md:3,18,33` has no corresponding heading. The instrument is listed as requested in `data/instruments.csv:81`, and the paper route is usable. | Add the missing specification heading and numbered requests for the day 44 and 46 uses, or identify the specification as still owed until it is filed. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead:

- Add `handbacks.csv` row `48,49,s04-X48,On your own,2,J,"After a repeated miss use s04-P49-6 instead of copying the first two minutes. Check the new mass mark."`
- Add `items.csv` practice row `s04-P49-6`, stretch 4, unit 4.3, day 49, number 6, code `HS-PS1-7`, skill `chem-conservation-mole`, judged `teacher`. Suggested stem: “A separate ammonia sample contains 7 mol NH₃ at 17 g/mol. What is its mass in grams?” Answer and required evidence: 119 g. Add the corresponding `wrongs.csv` row for “7 g because there are seven moles,” error J.
- In `materials.csv:145,160`, retain the canonical `used_days` and add a note to both rows that the shortened calendar uses the records on day 50 in place of day 51. Include the same alternative in the day 50 materials instructions.

For the layer above:

- `s04.md:40,172,187`, `DEFAULTS.md:6` and `voice.txt:9` need reconciliation for day 45. The protected allocations consume 5 opening + 20 notation + 5 remaining guided + 10 independent + 10 closing = 50 minutes. If all remain mandatory, authorize day 45 as a protected 50-minute lesson with no five-minute drop, and provide a corresponding exception to the kit's drop requirement. Do not remove either readiness repair or the E44 handback.

For the layers below:

- Day 45 gives incompatible directions about the visibility of the original readiness responses.
- Days 45 to 47 omit several promised wrong-and-right contrasts.
- Coordinate the E48 retry and shortened-calendar evidence return with section 4.3. These are counted above.

Checked / not checked:

- Checked all five pieces, the complete section and unit plans, relevant frame and scope rules, defaults, engine requirements, assessment ownership, material retention, previous-day promises, and receiving pages through day 53.
- Both day-shape reports completed with no finding for section 4.2 or days 45 to 48. Eight plan findings belong to later sections.
- The full lesson check stopped because the sandbox had no writable temporary directory. The scoped lesson check with print rendering disabled returned zero failures for all four days and five pieces. The chemistry frame check returned zero failures.
- This was the assigned cross-page read. Independent timing, blind solving, external chemistry verification and printed-page inspection were outside this portion. No finding rests on recalled facts. The plan marks its anticipated errors as from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:4.2": {"courses/chemistry/u04-2/conversion.md": "4eb1db5cb8601507", "courses/chemistry/u04-2/groups.md": "dc07c252fde46390", "courses/chemistry/u04-2/masses.md": "49a999d4f52b4b7e", "courses/chemistry/u04-2/nitrogen.md": "101ad130187c85f2", "courses/chemistry/u04-2/opener.md": "5a2435dc39e72dfb", "docs/courses/chemistry/u04-2.md": "08c3eebd00bf50df"}} -->
