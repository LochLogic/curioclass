STATUS: FAIL
Line: section chemistry 2.3

## Reader: clock (its own verdict: fail)

I read the section plan, all nine non-day pieces, and the three day pages for timing, staffing, materials and safety. I checked the relevant unit requirements and ledger rows against the full and shortened schedules for 30 students. The day totals balance, including the additional repair on day 25. One FIRM remains in the day 27 individual check. It can be repaired within the existing teaching minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u02-3.md:121`, `courses/chemistry/u02-3/d027.md:40` | FIRM | timing | The teacher must read both written answers to `s02-P27-3` from every student before revealing signs. The allotted 150 seconds buys one written answer each. At the brief's minimum, 30 × 2 × 5 = 300 seconds, already 150 seconds over the stated scan, before walking. Both schedules retain this scan. | Keep Teach at 600 seconds. Give 60 seconds to jot, 330 to read both answers and walk the rows, 30 to correct and 180 to model binding and explain the limits. During the walk, have students trace both edges, annotate what the outline establishes and describe what additional evidence would resolve the uncertainty. Change both files together. |
| `docs/courses/chemistry/u02-3.md:73`, `courses/chemistry/u02-3/d025.md:93` | SOFT | timing | At 45 minutes with both repairs, the three-minute Groups allocation is completely committed. Two 40-second turns + 10 checking + 30 on reconnection + 60 on the meter = 180 seconds. The preheaded charts help, but the first reveal, directions and role change have no separate allowance. | During the final 20 seconds of Teach, identify the two chart rows and assign the first reader and tracer. Stage the loop record under its cover. Include the switch signal in the first 40-second turn. |
| `courses/chemistry/u02-3/d025.md:13,25,81`, `data/plans/chemistry/items.csv:217` | SOFT | other | The classroom and home instructions assume an atom sketch is ready. The item describes it in words, but its figure field is empty and the sketch has no identified master or materials row. It is simple enough to draw during preparation. | Put the positive center and negative outer mark on the first display or an identified reusable sketch. Name that same drawing in the preparation and home directions and record it in the materials ledger. |
| `courses/chemistry/u02-3/opener.md:21`, `courses/chemistry/u02-3/d026.md:25`, `courses/chemistry/u02-3/d027.md:24` | SOFT | timing | Three minutes for 30 private folders allows six seconds per folder. That is plausible with returns already sorted and repair extracts already folded. It is tight when an adult must also match separate drafts, cues and assigned retry materials. | Specify that the marking pass leaves returns in seating order and that the section preparation produces complete folded repair packets. Reserve the three daily minutes for placing those matched packets and papers at seats. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead: Add a row to `data/plans/chemistry/materials.csv` for `atom sketch`, made day `25`, used days `25`, kept in `class file`, per `room`, note `First-view atom drawing for s02-P25-1. Positive center and negative outer mark. Provide the same drawing on the home path.`, scored `no`. Record the optional raised tape and separate caption strips for days 25 to 27 in the materials ledger as well. No change to day lengths or handback minutes is needed.

For the layer above: none.

For the layers below: Apply the day 27 scan correction to `d027.md:40` alongside the section plan. Carry the day 25 staging and sketch clarifications and the folder preparation clarification into their corresponding day pages.

Checked / not checked:

- Checked every classroom block at 50 and 45 minutes, including no repair, a common repair, a smaller repair and simultaneous different needs.
- Checked day 25's two additional repair minutes. At 45 minutes the common-repair route totals 9 + 11 + 3 + 12 + 8 + 2 = 45. The smaller-group route totals 4 + 11 + 3 + 17 + 8 + 2 = 45.
- Checked day 26's protected independent work. Seven minutes tracing, 30 seconds uncovering, eight minutes drafting and 30 seconds folding and passing total 16 minutes.
- Checked parallel pair turns, written alternatives, repair checks, retry work, work for students without misses, returns, collection, preparation and marking. The stated marking totals are 10, 25 and 10 minutes.
- Checked the one-child schedules at 35, 39 and 35 minutes. No separate once-a-week route is specified.
- Checked the paper, shared-display and no-copy arrangements against the available pieces and relevant materials rows. No unsafe handling or required personal disclosure was found.
- Ran `dayshape.py shape --course chemistry`. Mechanical reports, question quality and cross-page promise audits were left to the other readers as assigned.
- No external sources or memory-derived scientific claims were needed for this timing and materials read. Action durations beyond the brief's prescribed rates are estimates, untested in a classroom.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all nine supporting pieces, the three day scripts for question context, the unit plan, and the relevant course rules and ledger rows. I solved all 31 applicable item rows, including the three repairs carried from section 2.2, and checked the additional spoken and home questions. Two repair questions give away the reasoning their keys are supposed to check. The three exit tickets use distinct cases and have scientifically defensible answers. The section needs a repair round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u02-3/opener.md:42`, `data/plans/chemistry/items.csv:269` | FIRM | key | **s02-F26-7.** The stem says “Only in S can charge travel across the sample.” The key accepts “S alone permits charge travel.” A student can select the only named solid and copy the reason without distinguishing electron presence from mobility. This defeats the error D retry required by `u02-3.md:42` and breaks `lessons.txt:37,49`. | Supply observations for both solids. Ask “Both solids contain electrons. Under the same applied influence, electron marks in S cross successive site letters. In T they remain beside their original letters. Which solid could carry a steady current? Explain why the other cannot.” Require the link between through-movement of charge and current. Replace both copies and the keyed sample. |
| `data/plans/chemistry/items.csv:272`, `courses/chemistry/u02-3/opener.md:35` | FIRM | key | **s02-F27-8.** The question asks “How do joins limit sliding?” Its required answer is “Joins restrict sliding.” This repeats the premise and supplies no mechanism. A student can earn this part by paraphrasing the question. The section plan at `u02-3.md:44` specifically requires a check of the constraint on sliding. `lessons.txt:49,52` forbids naming the scored point and accepting repetition. | Ask “Compare the free spans in A and B. What movement is possible between joins, and what happens at a join? Does chain length guarantee recovery?” Require an explanation that joined points stay connected, preventing unrestricted relative sliding while intervening segments can turn. Retain B's longer spans and the recovery limit. Put that explanation in the opener's check too. |
| `courses/chemistry/u02-3/opener.md:33`, `courses/chemistry/u02-2/support.md:13,31`, `data/plans/chemistry/items.csv:221` | SOFT | key | **s02-F25-5.** The assigned pressure row asks for a choice. The explanation instruction sits above the table, while the opener specifies issuing only the relevant row. The CSV stem and key require a reason. A student working from the extracted row could reasonably circle pressure and stop. The full day prompt supplies the missing instruction. | Include the complete F25-5 stem when preparing the individual extract, including “Explain why it matters.” Keep the heading concealed. |
| `data/plans/chemistry/items.csv:148–150,166,217–235,269–273` | SOFT | key | The section's 28 `steps` cells reproduce their model answers, apart from separators and the introductory label. This misses `lessons.txt:63`. Several answers remain usable as criteria, but the distinction between required evidence and one possible wording is unclear. | Convert the cells to observable criteria. For example, X25 needs stationary core sites, directed electron drift under the influence, and a core-electron attraction linked to cohesion. Keep the complete example in `samples`. Explicitly accept equivalent labels and explanations. |

**Counts: 2 FIRM, 2 SOFT.**

**Data fixes for the lead**

- `items.csv`, `s02-F26-7` — Replace `stem` with the revised two-solid question above, retaining “Invented for practice.” Set `answer` and the meeting sample to “S can carry current because electrons travel across its structure. T contains electrons too, but they remain localized and cannot carry charge through the sample.” Set `steps` to “Needed for has it: Select S from the observed movement. Connect movement across sites to current. Explain why localized electrons in T are insufficient.”
- `items.csv`, `s02-F27-8` — Replace `stem` with the revised question above, retaining the practice label and same-pull condition. Set `answer` and the meeting sample to “B has longer free spans. Segments can turn between joins, but joined points stay connected and prevent unrestricted sliding. Length alone cannot establish full recovery.” Set `steps` to “Needed for has it: Identify B's longer spans. Explain the constraint at a join and possible movement between joins. Reject guaranteed recovery from length alone.”
- Preserve both item IDs and their existing error letters in `wrongs.csv`. Apply the SOFT criteria cleanup to the remaining section rows separately.

**For the layer above:** none. The unit plan supplies the intended mechanisms and reserves the independent wire, fiber and receptor cases appropriately.

**For the layers below**

- `courses/chemistry/u02-3/d026.md:82–83` — The home route asks about toughness and chain movement before teaching the connection between resisting force, distance and absorbed energy. The classroom route supplies it at line 43. Before the home question, say “A stronger pull acting over a longer distance transfers more energy. Compare energy absorbed before tearing at equal volume.” Trim repeated directions to accommodate it.
- `courses/chemistry/u02-3/d027.md:84` — The home question asks which regions face each other, while the expected answer also requires the force direction. Ask “Which regions face each other in the second encounter, and how do they interact?” Accept equivalent descriptions of repulsion.

**Checked / not checked**

- Checked all 28 section item rows and F24-11, F24-13 and F24-14 against their prompts, available evidence, preceding instruction, keys, samples and wrong-answer rows. Checked the spoken questions, home alternatives and repair extracts separately.
- **X25** was taught at `d025.md:43–51`. Checked `copper.md:13–53`, the saved copper card, vocabulary, model chart and `panel-25.md:17–26`. The faulty wire still requires a new repair.
- **X26** was taught at `d026.md:41–51`. Checked `chains.md:13–49`, the coil comparisons, vocabulary and `panel-26.md:17–26`. The axial loading case requires students to combine low slack with restricted sliding.
- **X27** was taught at `d027.md:42–50`. Checked `round.md:13–52`, the chart, home script and `panel-27.md:17–28`. The positive pair and conflicting bound pose require a new judgment. The general medicine limitation is prior teaching under the daily-check rule.
- Read the drawing source directly. Verified charge signs, electron crossings, fixed sites, link spacing, load direction, pocket orientation and observations. The independent copper, coil and encounter cases differ from their teaching examples. No rendered-image quality judgment was made.
- Checked scientific support against the source rows and external references. Atomic charge and shared-pair notation are supported by [C1S3](https://openstax.org/books/chemistry-2e/pages/2-3-atomic-structure-and-symbolism) and [C1S14](https://openstax.org/books/chemistry-2e/pages/7-3-lewis-symbols-and-structures). Pressure, metallic structure and close-range repulsion are supported by [C2S6](https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions), [C2S7](https://openstax.org/books/chemistry-2e/pages/10-5-the-solid-state-of-matter) and [C2S11](https://openstax.org/books/chemistry-2e/pages/8-1-valence-bond-theory).
- Checked charge movement, resistance and closed circuits against [C2S14](https://openstax.org/books/physics/pages/18-1-electrical-charges-conservation-of-charge-and-transfer-of-charge), [C2S15](https://openstax.org/books/physics/pages/19-1-ohms-law) and [C2S16](https://openstax.org/books/physics/pages/19-2-series-circuits). [C2S27](https://repository.lib.ncsu.edu/server/api/core/bitstreams/f41d1a6b-cc99-4a67-a1f7-f07c2696bb38/content) returned a bot check. The metal-contact claim has independent support from [Jensen and colleagues, page 2](https://www.et.byu.edu/~bdjensen/publications/jensen2005c.pdf#page=2).
- Checked polymer structure and production against [C2S17](https://openstax.org/books/organic-chemistry/pages/31-7-polymer-structure-and-physical-properties) and [C2S31](https://faculty.washington.edu/finlayso/Polyeth/Group_A/page7.html), deflection against [C2S25](https://k102.khai.edu/files/mechanics-of-materials/Lecture%2015.%20Deflections%20of%20Beams.pdf), and work against [Physics, section 9.1](https://openstax.org/books/physics/pages/9-1-work-power-and-the-work-energy-theorem). [C2S24, page 61](https://jackson.engr.tamu.edu/wp-content/uploads/sites/229/2023/03/Shigleys-Mechanical-Engineering-Design_TextBook.pdf#page=61) confirmed the toughness definition through indexed text. The full PDF and [C2S26](https://galileo.phys.virginia.edu/classes/606.ral5q.spring05/Chapter16pdf/plastics.pdf) need a browser check. Thermal recoil has independent support in [Müller, page 119](https://www.perplex.ethz.ch/thermo_course/various_thermodynamics_texts/Muller%202007%20A%20history%20of%20thermodynamics.pdf#page=119).
- Checked receptor binding, alternative medicine mechanisms and limits on conclusions against [C2S22](https://www.nigms.nih.gov/biobeat/2023/10/how-do-medicines-work). No question requires personal health information or handling medicine.
- The predicted student errors are marked from memory in the plan. The constructed observations are original practice cases. No verdict depends on an unverified memory claim.
- Read the chemistry engine shape. Mechanical gates, timing and handoff audits were left to the other readers as assigned. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read the section plan, all nine pieces, the unit plan, the relevant course rules and data rows, and the adjoining promises from day 24 through section 2.4. I traced the promises against the three written day pages, including their shorter and home versions. The investigation account and conductor draft have identifiable returns, revision periods and scoring destinations. Four discrepancies remain in the repair instructions, materials records and promised evidence. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u02-3.md:45,125` | FIRM | handoff | The unconditional day 28 opening repair for G contradicts `s02.md:216`, which requires a conference during independent work when no more than a third missed the relationship. `opener.md:36`, `handbacks.csv:56` and `u02-4.md:111` all implement the exception. The unit never authorizes it. Its day 28 rotation already commits the teacher to 30 students × 1 minute = 30 minutes in the 30-minute rotation (`s02.md:239`). | Resolve the exception at unit level as specified below. Retain the two-minute inset repair and day 31 follow-up if authorized. Otherwise provide a separate small-group route with an available teacher and reconcile all four receiving records. |
| `data/plans/chemistry/errors.csv:24` | FIRM | handoff | The register creates error O for flowing metal cores and attributes it to section field 4. That field explicitly records moving cores in words (`u02-3.md:27,43`). The unit permits only its listed letters and requires descriptive recording otherwise (`s02.md:104,192,204`). `wrongs.csv:169,196` use descriptive code `x`, but the subsequent oral record uses O at line 197. A teacher following the register carries a different error code into the assessment. | Retire O from the active unit register and use `x` for the oral response too. Preserve the distinct moving-core contrast and retry, F26-8 and F26-9. Keep D for the presence-only claim. |
| `courses/chemistry/u02-3/opener.md:34` | FIRM | handoff | The opener expressly leaves the old day 26 Comparison strips in storage. `materials.csv:93` still assigns that sheet to day 26, `days.csv:27` still requires it, and `d026.md:13,17` lists it alongside its replacement. The old drawing (`u02-2/support.md:32,37`) lacks the starred site and metal panels required by `u02-3.md:42–43`. These are different repair materials. | Remove day 26 from the old strip's use records and remove the obsolete strip and key dependencies from day 26. Keep Model strips for day 26 and both sheets for day 27, which still uses the bend drawing. |
| `courses/chemistry/u02-3/chains.md:11–23` | FIRM | lost | `s02.md:237` promises original polyethylene diagrams with **sourced qualitative bulk observations**. The sheet labels its entire comparison invented. Its only linear-versus-branched bending observation is the constructed equal-load result. The cited [polymer reference](https://openstax.org/books/organic-chemistry/pages/31-7-polymer-structure-and-physical-properties) supports packing and crosslinks, but does not supply this particular bending comparison. The promised sourced observation never reaches the learner. | Add a separately identified qualitative reference observation before the constructed bend record. For example, the more highly branched low-density polyethylene is generally more flexible than high-density polyethylene with little branching. [Northwestern, *Soft Materials*, p. 45](https://msecore.northwestern.edu/331/331text.pdf#page=45) supplies that comparison. Keep the invented diagrams, equal-load case and tear records identified as invented. |
| `courses/chemistry/u02-3/opener.md:33` | SOFT | content | The opener assigns F25-5 through Comparison strips. The earlier sheet at `u02-2/support.md:31` abbreviates the question in `items.csv:221` and omits its explicit request for an explanation. The general instruction at `support.md:13` still requires the explanation, so the repair survives. | Use the complete F25-5 stem on the assigned extract, including “Explain why it matters.” |
| `data/plans/chemistry/materials.csv:100` | SOFT | handoff | The structure and function chart is retained through days 28 and 29, but neither receiving `days.csv` supplies cell names it. Section 2.4 refers to a class table without identifying this chart separately. The receiving day pages are unwritten. | Add the structure and function chart to the supplies for days 28 and 29. Identify its continued use explicitly when those pages are written, keeping the day 28 assessment evidence free of worked answers. |

Counts: 4 FIRM, 2 SOFT

**Data fixes for the lead**

- `errors.csv:24` — retire the active `stretch=2, letter=O` entry. Preserve its descriptive repair in the section.
- `wrongs.csv:197` — for `s02-P28o`, change `error` from `O` to `x` and set `note` to `Record moving cores descriptively. Track the fixed core and shifting electrons against site letters.`
- `materials.csv:93` — change `comparison strips.used_days` to `19 20 21 22 23 24 25 27`.
- `days.csv:27` — remove `comparison strips` from day 26 `supplies`. Retain `model strips`.
- `days.csv:29–30` — add `structure and function chart` to days 28 and 29 `supplies`.
- `sources.csv` — add `C2S34`, teacher reference, *331: Soft Materials*, Northwestern University, section 10.1, page 45, [source](https://msecore.northwestern.edu/331/331text.pdf#page=45), rights `paraphrase only. No text or images copied.`, difficulty `Teacher background`, purpose `Branching, crystallinity and relative flexibility of low-density and high-density polyethylene`, days `26`, use `background`, status `checked: 2026-12-30`. Distinguish the sourced qualitative relationship from the invented equal-load observation.

**For the layer above**

`docs/courses/chemistry/s02.md:216,239` needs an explicit decision on the day 28 exception. The current universal small-group rule conflicts with the protected oral rotation. Recommended addition to field U4, subject to lead approval:

> For G on the day 27 exit, use a private written cue and negative-pair inset during the first two minutes of day 28 for any group size. Allow one minute to correct and one to check. Repeat unresolved G on day 31. Preserve every individual oral turn.

This would align the unit with the existing section plans and `handbacks.csv:56`.

**For the layers below**

- `d025.md:35` and `d026.md:35` should explicitly carry the conditional rebuilding of the atom sketch and shared-pair model promised at `u02-3.md:137`. Both currently describe a review without the conditional redraw.
- `d025.md:73` should explicitly file the reusable copper cards as promised at `u02-3.md:77`.
- `d026.md:13,17` should remove the obsolete Comparison strips dependencies identified above.
- The day pages should carry the planned extension at `u02-3.md:141`, asking which additional observation could separate competing explanations. Their current longer versions offer other practice.
- The day 28 writer must supply the checking overlay and tracing material for `u02-4/loop.md:19,29`, return E27 and the speaking notes, and preserve the single recorded spoken revision. The day 31 writer must receive unresolved G. These receiving lesson files do not yet exist.

**Checked / not checked**

- Checked the full section plan, all nine pieces, all 28 section item rows and their corresponding day references, the applicable error and handback records, supplies, retained work and source records.
- Checked the day 24 account return, both pressure and B routes, D and moving-core routes, E and movement-limit routes, and the planned G follow-up. The five-minute repair routes preserve their separate contrasts and named retries.
- Checked the three home exits, paper alternatives, shorter schedules and optional Share cuts. The three exit stems match their section-plan wording.
- Both requested `dayshape.py report` runs returned no finding for section 2.3. The 13 reported plan discrepancies are elsewhere in chemistry.
- The normal filtered `lesson.py check` stopped because the read-only sandbox has no writable temporary directory. The read-only, browser-disabled `lesson_course.py chemistry 25 27` check completed with zero failures across all three days and nine pieces. The full browser-disabled rerun reported zero failures for the three days but had not finished repository-wide. `frame.py check chemistry` returned zero failures.
- Checked the cited polymer reference and the proposed flexibility source by web search. Anticipated student errors remain the plan writer's memory-based predictions. No finding rests on an assumed frequency of those errors.
- Did not inspect rendered print fit, perform a blind key solve, or independently audit every teaching minute. Those checks fall outside this reader's assignment. Later handoffs were checked against available plans and pieces.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:2.3": {"courses/chemistry/u02-3/chains.md": "17b7d33401638ea1", "courses/chemistry/u02-3/copper.md": "f6ba8fd81f6a06f5", "courses/chemistry/u02-3/draft.md": "45465a09200edd68", "courses/chemistry/u02-3/opener.md": "9ffa0569e2ca4c8e", "courses/chemistry/u02-3/panel-25.md": "ba5982cf8bf48635", "courses/chemistry/u02-3/panel-26.md": "3e2a1d8c774225de", "courses/chemistry/u02-3/panel-27.md": "a3aee3c8442b6114", "courses/chemistry/u02-3/returns.md": "d5c9780721a69b46", "courses/chemistry/u02-3/round.md": "09c6cca31db750b0", "docs/courses/chemistry/u02-3.md": "108ff9d3bae6e783"}} -->
