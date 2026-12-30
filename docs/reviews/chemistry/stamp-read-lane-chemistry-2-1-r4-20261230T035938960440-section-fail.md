STATUS: FAIL
Line: section chemistry 2.1

## Reader: clock (its own verdict: fail)

I read the section plan, all 12 non-day pieces, the unit plan and the relevant course rules and ledger rows. I walked both schedules for one adult and 30 students, including the small-group and whole-class repair branches. The section needs revision before final read. The first readiness repair overruns its allocation, and the second leaves students working away from the teacher without enough work.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/chemistry/u02-1.md:89, courses/chemistry/u02-1/d018.md:40-42 | FIRM | timing | The five-minute continuation of the state repair allows two seconds per outline. At the brief's minimum of three seconds for one mark, the scan takes 30 × 3 = 90 seconds. Add 30 seconds for correction and 210 seconds for tracing and revision. That is 330 seconds in 300. Teach consequently takes 930 seconds in 900 on both schedules. The small-group branch also assigns the other students the full 210 seconds. | Give the scan 90 seconds and correction 30. Use the remaining 180 seconds for tracing and revision. Give the other students 75 seconds to trace connected groups, 75 to count and explain, and 30 to check. Change both pages and retain the full ten minutes for the second repair. |
| docs/courses/chemistry/u02-1.md:89, courses/chemistry/u02-1/states.md:44-54, courses/chemistry/u02-1/d018.md:46 | FIRM | one-adult | When ten or fewer students need the production repair, the other 20 or more get eight minutes on Two cuts before the answer appears. In the four-minute tally interval alone, there are 14 possible crossings, ten actual links and four totals. Even allowing three seconds to inspect each possible crossing, five to mark each broken link and five to write each total gives 42 + 50 + 20 = 112 seconds. That leaves 128 seconds before the next assigned action. The preceding two minutes already paid for drawing the cuts. This breaks the two-minute limit on an empty interval and lessons.txt 59. | Add a second, different pair of solid diagrams to Two cuts. Give four minutes per pair to draw, tally and justify. Keep the final two minutes for checking both comparisons. Supply the new counts in key-readiness.md and the corresponding practice and wrong-answer rows. |
| courses/chemistry/u02-1/record.md:17, courses/chemistry/u02-1/d017.md:13-17, courses/chemistry/u02-1/d018.md:12-16 | SOFT | other | The record directs the teacher to keep daily error letters on a separate folder slip. Neither day's supply list identifies that slip, and materials.csv has no such entry for these days. The record itself exists, so the teacher could improvise a paper record. | Add a named private error slip to the record master, list its quantity on both days and register its storage and use in materials.csv. Alternatively, provide separate error fields on the existing teacher record and remove the separate-slip direction. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead: Add `s02-P18-12` to items.csv and wrongs.csv for the second solid comparison, with the actual four counts and explanations from its new diagrams. If retaining the separate slip, add `daily error slip,17,17 18,private file,room,Teacher records individual daily errors separately.,no` to materials.csv.

For the layer above: none. The two ten-minute readiness repairs required by s02.md:39 can remain intact.

For the layers below: Day 17 needs more realistic inspection arrangements in Groups and On your own. Day 18 needs a revised short Together schedule. Both Day 18 Teach faults above also occur on the day page and are counted here only.

Checked / not checked:

- Checked the full and shorter classroom schedules, paper alternatives, home schedules, preparation, returns, marking and repair branches.
- Checked the available paper masters and relevant materials, handback, item and error rows. The paper-only directions introduce no chemical handling.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course chemistry`. The course specifies 50-minute blocks. No once-a-week route applies.
- Mechanical gates, question quality, general content verification and handoff completeness were left to the other readers as instructed. No outside factual claim or memory-derived evidence was needed for these findings. Timing estimates are walkthroughs, not classroom measurements.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 12 non-day pieces, the unit plan, the applicable course rules and the supporting data. I solved the questions against the supplied drawings and records, including the alternatives for students outside the repair groups. Three FIRM findings stand. One practice question supplies a separately judged answer, one tracing task lacks its required drawing, and one resource comparison asks less than its key requires. The section's three exit cases are distinct from the worked examples.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u02-1/states.md:17-29`, `data/plans/chemistry/items.csv:176` | FIRM | key | `s02-P18-1` asks students to trace a joined p–q–p group from liquid to vapor. Its key requires all three atoms and both links inside one boundary. Every molecule on the supplied cards is `o=o`, with two atoms and one link. The consensus sheet supplies no p–q–p drawing either. The required case exists in `ledger.csv:1753` but is absent from the materials. This breaks lessons.txt rule 41. | Add a separate, unmarked liquid and vapor pair of drawings containing p–q–p molecules. Show the same number of intact groups in both, close together and farther apart respectively. Leave the outlines for students. Include this pair in the opener's board masters and identify it in the day 18 warm-up. Keep A through C for the next question. |
| `courses/chemistry/u02-1/inset.md:43`, `data/plans/chemistry/items.csv:173` | FIRM | key | `s02-P17-5` asks students to label what varied, then says “why the times varied.” The second sentence supplies the answer to the separately judged criterion “Identify duration as varying.” A student can copy that answer without interpreting the plot. This breaks lessons.txt rules 1 and 55. The plotting and causal reasoning still require work. | Keep the data and plotting directions. Replace the final questions on both copies with “What varied from trial to trial? Label it on your graph. Can you tell what caused the difference from this graph alone? Explain.” |
| `courses/chemistry/u02-1/process.md:17-27`, `data/plans/chemistry/items.csv:179` | FIRM | key | `s02-P18-4` asks what changes in the displayed connections and what the grain picture establishes. “The double bond becomes a single bond. The grain becomes smaller pieces” correctly answers those questions. The key additionally requires connections **between** ethylene units and a distinction between smaller pieces and evidence of a new substance. The printed chain shows just one two-carbon repeat between ellipses. The student cannot point to a displayed bond between two complete repeats. Lessons.txt rules 41 and 57 require the evidence and the prompt to support every required criterion. | Show two separate ethylene molecules and a chain fragment containing at least four consecutive carbon atoms, with continuations at both ends. Ask “(a) Compare the connections within and between the starting molecules with those in the finished chain. What changed? (b) What does the grain picture show? Does that picture alone establish that a new substance formed? Explain.” Preserve the existing chemical-production distinction in the key. |

**Counts: 3 FIRM, 0 SOFT.**

**Data fixes for the lead:**

- `items.csv`, `s02-P17-5`, `stem` — retain the first two sentences and replace the remainder with the graph questions above. Keep the existing answer and steps.
- `items.csv`, `s02-P18-4`, `stem` — use the two-part comparison above. Keep the existing answer and steps, accepting equivalent descriptions of the connections and the limits of the grain evidence.
- `s02-P18-1` already has the intended case and key. Supply the missing drawing. No change to its assessed content or ledger entry is needed.

**For the layer above:** none.

**For the layers below:** Correct the day 17 exit key and complete the day 18 independent-work key as described in the days report. Refer explicitly to the new three-atom drawing on day 18.

**Checked / not checked:**

- Checked the section against `s02.md:36-49,75-76,192-197,228-229`, the section-specific data, the readiness originals and the inherited teaching examples. Checked the drawing text for both solid comparisons, the vessel, tile, cooling panel, coin frames, water inset, graph and resource cards.
- Verified the scientific basis of C2S4 through C2S7 against [Intermolecular Forces](https://openstax.org/books/chemistry-2e/pages/10-1-intermolecular-forces), [Properties of Liquids](https://openstax.org/books/chemistry-2e/pages/10-2-properties-of-liquids), [Phase Transitions](https://openstax.org/books/chemistry-2e/pages/10-3-phase-transitions) and [The Solid State of Matter](https://openstax.org/books/chemistry-2e/pages/10-5-the-solid-state-of-matter).
- Verified the resource examples against C2S9, C2S31, C2S32 and the inherited grade 7 source U44E. [Physical and Chemical Properties](https://openstax.org/books/chemistry-2e/pages/1-3-physical-and-chemical-properties), [Polyethylene production](https://faculty.washington.edu/finlayso/Polyeth/Group_A/page7.html), [Filtration Overview](https://chem.libretexts.org/Courses/Meredith_College/Organic_I_Techniques/02%3A_Filtration/2.01%3A_Filtration_Overview) and [Hydrocarbons, figure 20.8](https://openstax.org/books/chemistry-2e/pages/20-1-hydrocarbons) support the intended distinctions.
- The invented observations and numerical comparisons are original practice cases. The predicted student errors are marked from memory in the plans. No finding relies on an assumed frequency of those errors.
- Read the drawing code. No rendered-image review, mechanical checks, timing audit or handoff audit, as assigned to the other readers. No unsafe student action found.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 12 non-day pieces, the unit plan, the applicable course rules and ledger rows, and the adjoining hand-offs. The two-day sequence preserves the investigation, the readiness work and the three planned exit questions. Two discrepancies remain in the records teachers use to identify and follow up missed learning. The section is not ready for final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/chemistry/u02-1/record.md:9-17` | FIRM | lost | The record says to keep day 18 marks separate. `u02-1.md:93` requires recording each need separately. However, `items.csv:140-141` classifies X18a as an exit and X18b as practice. The record has `exitlooks: 18` but no `written` field. The generator at `scripts/lesson.py:3767-3785,3809-3815` therefore supplies the cooling look-fors only. The coating decision has no corresponding record columns or printed look-fors. | Add `written: s02-X18b` to the record header. Identify E18 as the cooling drawing and W18 as the coating explanation in the record directions. Retain both look-fors for each and the separate error notes. |
| `docs/courses/chemistry/u02-1.md:22,31,38` | FIRM | handoff | The bead claim is registered as unit 2 error K in `errors.csv:24`, with a day 18 repair. The plan explicitly orders teachers to record it in words only, and `wrongs.csv:157` assigns `x`. The generated key defines `x` as an answer with no group (`scripts/lesson.py:3243`). The two routes disagree about whether this exact response identifies a repair group. | Resolve the register discrepancy with the lead. While the unit register remains A through J, retain the descriptive classification, explicitly route this response to the day 18 neighbor-versus-support repair in the key note, and remove K from the active unit 2 error register through the lead's ledger process. If K is intended to be active, align the unit register, section plan, wrong-answer row and routing directions together. |
| `docs/courses/chemistry/u02-1.md:31` | SOFT | other | “More than ten of thirty” implements the correct threshold for thirty students but leaves the smaller-class version implicit. `UNIT-PLAN.md:114` and `opener.md:43` use the fraction. | Write “more than a third of the class” here too. |
| `docs/courses/chemistry/u02-1.md:106,118` | SOFT | other | The plan calls earlier Chemistry planned only and lists the fallback sequence and cards as still to make. The preceding day, consensus sheet, fallback and cards are now present. The references to outstanding work obscure which materials are actually ready. | Update the inventory to distinguish existing paper pieces from the outstanding original recordings and source verification. Retain the instruction to review earlier learning. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead:

- Reconcile `errors.csv:24` (`stretch=2`, `letter=K`) with `wrongs.csv:157` (`s02-X17`) and the unit register. The existing unit plan supports descriptive recording. Preserve the repair when resolving the classification.
- `days.csv:19` says the natural-to-synthetic goal has no showing item, although its `exit` cell expressly names `s02-X18b`. `items.csv:141` currently makes that item ineligible for `shows`. Resolve the representation of this written exit component before changing the trace. Simply changing `check` to `exit` would cause the student-page prohibition in `scripts/lesson.py:713-715` to fail and change the generated slip. The record-header fix above works with the existing paper arrangement.

For the layer above:

- `s02.md:228` allocates eight opening minutes to recordings and the compelling question. `d016.md:103` and `handbacks.csv:42-45` require four one-minute returns in that same opening. The section gives four minutes to returns and four to the hook, including charge retrieval. The unit allocation already totals 50 minutes (8 + 7 + 25 + 8 + 2). Clarify the unit's opening as four minutes of private returns followed by four minutes of retrieval and the recorded hook, with replay in Groups, or explicitly reallocate four minutes elsewhere. Preserve all four returns.
- `s02.md:27` still says no day 16 lesson or Tomorrow line exists. Replace that statement with the actual return and readiness hand-off at `d016.md:97-103`.

For the layers below:

- Day 18 loses a planned discussion question. Its receiving day also needs separate repair provision for dual misses, a second attempt following unsuccessful repair, and explicit use of the revised drop model. See the days report.

Checked / not checked:

- Read the full section and unit plans, all section pieces, relevant frame and scope lines, defaults, engine and lesson rules, and targeted CSV records.
- Checked the readiness insert, family note, card sets, comparison examples, record generator, private returns, retained materials and later uses. The three exit stems match `items.csv` word for word.
- Both requested day-shape reports ran. Neither named section 2.1 or days 17-18. Other chemistry sections have findings.
- The full lesson check stopped because the sandbox provides no writable temporary directory. The scoped read-only rerun with printing disabled reported zero failures for both days and all 12 pieces. `frame.py check chemistry` reported zero failures.
- No external factual verification was required for this assigned hand-off read. No findings rest on memory. The plan's predicted misconceptions are expressly marked as memory-derived.
- Print fit, independent blind solving and full classroom timing were outside this read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:2.1": {"courses/chemistry/u02-1/coins.md": "e127445f5de59f31", "courses/chemistry/u02-1/family.md": "52c22f07a2129381", "courses/chemistry/u02-1/inset.md": "f92dd4fb90550328", "courses/chemistry/u02-1/key-readiness.md": "4241109a73eafe0e", "courses/chemistry/u02-1/liquids.md": "955325953c492732", "courses/chemistry/u02-1/opener.md": "100cfb645a93c5b2", "courses/chemistry/u02-1/overlay.md": "ed2ce4055feca2d8", "courses/chemistry/u02-1/panel-18.md": "aed0a5d36923d4d6", "courses/chemistry/u02-1/process.md": "180d097c01d403a6", "courses/chemistry/u02-1/readiness.md": "4047052fe6d39b12", "courses/chemistry/u02-1/record.md": "0061f0e0e5be77eb", "courses/chemistry/u02-1/states.md": "d5ae337dc8450079", "docs/courses/chemistry/u02-1.md": "e1bb4e12a4d3b3dd"}} -->
