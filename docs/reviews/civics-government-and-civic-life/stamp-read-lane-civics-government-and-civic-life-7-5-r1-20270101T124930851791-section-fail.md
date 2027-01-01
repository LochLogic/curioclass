STATUS: FAIL
Line: section civics-government-and-civic-life 7.5

## Reader: clock (its own verdict: fail)

I read the complete section plan, all nine supporting pieces, the unit plan, the relevant course rules and the associated data rows. I checked the work against one adult and 30 students. The section has one FIRM finding concerning the work available to students outside the Day 114 repair group. The full and shorter schedules preserve the repair and exit blocks, but the day-level instructions introduce additional timing faults reported below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-5.md:119`, `d114.md:51-53`, `work-114.md:21-29` | FIRM | one-adult | During the five-minute E113 repair, the plan gives everyone else only the second budget's author to identify. The day adds a four-field source log and one subtraction whose result it supplies. A fast writer can read the short entry in 30 seconds, fill four fields at 15 seconds each, subtract in 60 seconds and verify in 15. That is 165 seconds of work, leaving 135 seconds without a task while the teacher is occupied. This affects both classroom lengths whenever the teacher meets a small group. | Add a second calculation and verification to the independent route. After checking Washington's change, calculate Boston's school and public health increases from FY25 to FY26, label both as budget changes and explain why neither proves actual spending. Give the two increases from `key-budget.md` for self-checking after calculation. Put the directions on the existing sheet and carry them into the plan. Keep the following fifteen minutes intact. |
| `u07-5.md:41,96-97` | SOFT | timing | The general repair instruction puts every repair in the first five minutes of On your own. Applying it literally on Day 113 would require 5 + 3 + 10 = 18 minutes in a 13-minute part. The specific Day 113 schedule already gives the repair five minutes in Together, so the workable route exists. | Amend field 4 to place repairs in the first five minutes of On your own on Days 112 and 114 and the second five minutes of Together on Day 113. |
| `u07-5.md:117,147`, `work-114.md:12-17` | SOFT | other | The plan tells the teacher to put the approval letter and dated recommendation beside the operating table. The supplied page contains an approval summary, a rounded recommendation and the table. There is no separate printed letter or dated recommendation extract in the section. The comparison can run from the summaries, but the physical directions imply additional papers. | Specify that the teacher uses the three labeled extracts on *Permission or payment?*. Add the recommendation's source date or clearly identified snapshot date to that sheet. If separate documents are intended, provide and list them instead. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: Add the additional independent calculation as an unscored Day 114 practice row in `items.csv`, using the next unused practice id, with a corresponding `wrongs.csv` row. The answer is a $4,868,536 increase for public health and an $11,797,813 increase for schools. Both compare budgeted amounts. Record the task on the existing `work-114.md` materials row if its note is expanded.

For the layer above: none

For the layers below: The opening scans, independent-work transitions and Day 114 guided correction need the timing fixes in the days report. The Day 114 independent repair alternative is counted here only.

Checked / not checked:

- Checked the 50-minute and 45-minute schedules, the protected budget days on the shorter school-year route, the one-learner routes, the repair branches and the physical materials.
- Checked the five-minute copying allowance, three-minute distribution preparation and ten-minute marking allowance as estimates. No copier or classroom trial was performed.
- Confirmed the course shape with `dayshape.py shape`. The course has a 13-minute independent-work floor and no once-a-week route.
- Mechanical reports, question and key quality, and broader hand-off review were left to the other readers as instructed. No outside verification was needed for this timing assignment. Timing estimates use the brief's allowances and the printed tasks, with no prior review or memory relied upon.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all ten non-day pieces, the unit plan, the applicable course rules and the relevant data rows. I solved the questions against the student materials, checked the graph coordinates and compared the factual claims with the cited records. The section needs revision before Claude's final read. Several practice questions supply their own answers, the independent compost graph repeats the guided graph, and the Washington budget comparison uses superseded appropriations.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| work-113.md:44-56, record-11.md:12-24, key-11.md:10 | FIRM | key | The guided music graph has supply equal to quantity and demand equal to six minus quantity. Adding the specified two-unit benefit creates precisely the compost overlay. Day 113:53 confirms the private and efficient quantities of 3 and 4 before students independently label those same quantities on the same drawing. This breaks the fresh-diagram requirement in s07.md:89 and lessons.txt:60. | Change the guided music graph to demand equal to eight minus quantity, retaining supply equal to quantity. Extend its axes to eight horizontally and twelve vertically. With the two-unit addition the crossings are 4 and 5. With the four-unit extension they are 4 and 6. Update the guided key and day 113:53-55. Leave both independent graphs untouched. |
| work-114.md:21, key-budget.md:10 | FIRM | content | The student sheet and comparison key use the initial Washington appropriations. Those figures are correct for the [2025 enactment, section 304](https://lawfilesext.leg.wa.gov/biennium/2025-26/Htm/Bills/Session%20Laws/Senate/5167-S.SL.htm). The [April 1, 2026 amendment, section 304](https://lawfilesext.leg.wa.gov/biennium/2025-26/Htm/Bills/Session%20Laws/Senate/5998-S.SL.htm) replaced both amounts. The amendment changes the direction of the comparison. The current adopted table required by u07-5.md:119 and s07.md:197 is missing. | Identify the Washington Legislature and April 1, 2026 amendment on the student extract. Print FY26 $33,196,000 and FY27 $32,905,000. Key a $291,000 decrease. Change day 114:53 and the comparison key accordingly. Preserve the distinction between appropriations and actual spending. |
| work-112.md:14, d112.md:25,33,75 | FIRM | key | The sheet distributed before retrieval prints “a tax for military pay,” the complete answer to s07-P112-2. Covering that line is expressly insufficient under lessons.txt:63. The home instruction also names military pay before the question. | Remove the historical answer from the student sheet. Ask the question before supplying a teacher-held account of [Livy V.10](https://beta.perseus.tufts.edu/urn%3Acts%3AlatinLit%3Aphi0914.phi001.perseus-eng2%3A5.10/). Give the parent the exact question and the answer separately, in that order. |
| work-112.md:14, items.csv:1182 | FIRM | key | The supply-fund sentence says it cannot buy both materials. P112-3 asks why buying paper rules out paint and requires the same statement. A student can repeat the sentence without reasoning about a limited budget. This breaks lessons.txt:54,69. | Give a fund of $20, paper costing $13 and paint costing $11. Ask what remains after buying paper and why paint cannot be added. For the reverse retry, ask what remains after buying paint. Key $7 and $9 respectively, each insufficient for the other purchase. |
| work-113.md:64, items.csv:1193 | FIRM | key | The independent tax repair states the complete fuel-tax-to-transit link. Its item supplies the other link by naming federal income tax, then the key accepts a restatement of that label. The key additionally requires separating the parking fee, which the item never asks students to trace or distinguish. This breaks lessons.txt:69,73,82. | Give a withholding line, a state receipts list and a separate uses list linked by account letters. Include the parking fee as a distractor. Ask which government receives the withholding, which account supports transit and why the parking receipt cannot establish tax support. Key all three links. |
| work-114.md:10, items.csv:1196 | FIRM | content | P114-1 assumes Trail Circle paid for the message. The sentence establishes who is asking voters for support. It supplies no payment evidence. Day 58:37,41 explicitly taught students to identify a campaign sponsor from the payer, separately from authorization. A student answering that the payer is unknown has the stronger evidentiary answer and would miss the key. | Print a fictional payment credit identifying Trail Circle, followed by an appeal such as “Vote yes to keep the recreation center open on weekends.” Ask who funded the appeal and what action it seeks. Key the payer and the requested vote separately. |
| work-114.md:12-25 | SOFT | content | Students must log the budget makers and dates. The page identifies Boston, a mayoral approval and Washington, but gives neither a clear publication credit for each extract nor Washington's enactment date. A fiscal period and a publication date serve different purposes. | Add short source headings identifying the City of Boston, the mayor's June 9, 2025 approval and the Washington Legislature's amended schedule with its enactment date. Mark inferred audiences as inferences. |
| work-114.md:23 | SOFT | key | “What would prove a payment?” appears on the student sheet despite the express reservation of requests for missing proof in u07-5.md:37,125. Day 114 tells the teacher to leave it unused. It provides no answer to the exit, so I do not count it as a giveaway. | Delete that question from the practice sheet. Keep the authorized-column, comparison and conditional trade-off prompts. |
| u07-5.md:147 | SOFT | content | The linked operating-budget page 4 contains the rounded summary and funding note. The precise dollar amounts used in the key appear in the detailed department table on PDF pages 16 and 17. | Retain page 4 for the fund relationship. Add [page 16 for schools](https://www.boston.gov/sites/default/files/file/2025/11/Operating%20Budget.pdf#page=16) and [page 17 for public health](https://www.boston.gov/sites/default/files/file/2025/11/Operating%20Budget.pdf#page=17) to the source direction. |

Counts: 6 FIRM, 3 SOFT.

Data fixes for the lead:

- `sources.csv` U7-55. Preserve the original law for its other uses. Add a separate checked source row for day 114, Washington Legislature, 2026 supplemental operating budget, ESSB 5998, section 304, approved April 1, 2026, with the [session law](https://lawfilesext.leg.wa.gov/biennium/2025-26/Htm/Bills/Session%20Laws/Senate/5998-S.SL.htm), public-domain legal text only, use `teach`.
- `ledger.csv:1273`. Replace “Washington enacted 2025 to 2027 schedule as initially adopted” with “Washington 2025 to 2027 schedule as amended April 1, 2026, section 304.”
- `items.csv` s07-P114-5 and `wrongs.csv` s07-P114-5. Replace $32,851,000 with $33,196,000 wherever the FY26 model answer appears.
- `items.csv` s07-P112-3, s07-P113-5 and s07-P114-1. Replace the stems, answers, required steps and samples as specified above. Synchronize their `wrongs.csv` examples and notes. Update the corresponding invented-case entries in `ledger.csv`.
- `sources.csv` U7-25. Add the detailed department table locations to the citation. Add a day 114 reference for the [Boston budget glossary](https://content.boston.gov/departments/budget/glossary-budget-terms), covering appropriation, fiscal year, operating budget and debt service.

For the layer above: none. The unit already requires fresh independent diagrams and a current adopted budget. The section can meet both requirements without changing the unit.

For the layers below: Correct the affected day directions, guided answers, home instructions and Washington calculation identified above. Additional day-specific question faults appear in the days report.

Checked / not checked:

- Checked the six graph drawings directly from their source characters and coordinates. The vaccination, smoke, compost, freight and pollution-control crossings are mathematically consistent with their intended models. The guided music graph creates the independent-work duplication identified above.
- Verified the Roman attribution against [Livy V.10](https://beta.perseus.tufts.edu/urn%3Acts%3AlatinLit%3Aphi0914.phi001.perseus-eng2%3A5.10/) and the [historical account cited in the plan](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/secondary/SMIGRA%2A/Stipendium.html).
- Checked [federal withholding](https://www.irs.gov/payments/tax-withholding), [employer remittance](https://www.irs.gov/newsroom/how-to-get-tax-withholding-right), [state tax variation](https://www.usa.gov/state-taxes), [Massachusetts school funding](https://www.massschoolbuildings.org/about), [Washington retail sales tax](https://dor.wa.gov/taxes-rates/retail-sales-tax) and [Washington general-fund revenue](https://ofm.wa.gov/budget/how-it-works/understanding-state-spending/).
- Checked Boston's [recommendation](https://content.boston.gov/departments/budget/fy26-operating-budget), [approval letter](https://www.boston.gov/sites/default/files/file/2025/11/Mayor%27s%20Transmittal%20Letter.pdf) and [adopted operating table](https://www.boston.gov/sites/default/files/file/2025/11/Operating%20Budget.pdf#page=4). Both Boston differences in the private key are correct.
- Checked the economic definitions and mechanisms against [Public Goods](https://www.federalreserveeducation.org/teaching-resources/economics/role-of-government/public-goods) and [Externalities](https://www.federalreserveeducation.org/resources/lessons/lesson--externalities.pdf).
- The error examples are identified as memory-derived in the plan and register. No factual finding above rests on memory.
- Mechanical checks, timing and hand-offs were excluded by the assigned question-reader scope. No rendered build was opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all ten pieces, the unit plan and the relevant course and data rows. The section is not ready for final read. The printed materials lose the class-state application, the dated Boston comparison and the promised graph reveal. The repair instructions also give conflicting directions for day 113. These are differences that change what a teacher can deliver.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `work-112.md:16-25`, `work-114.md:12-29`, `opener.md:10-14` | FIRM | lost | `frame.md:29-32`, `scope-and-sequence.md:81`, `s07.md:197,288` and `u07-5.md:9,73,119,147` require the student's own state or locality. Both sheets supply Washington exclusively. There is no preparation route for another jurisdiction, current adopted schedule, replacement funding note or matching key. `d114.md:25` explicitly makes Washington the class-state example. | Add an opener procedure and a replaceable local panel to both sheets. Specify the official issuer, adoption date, fiscal period, units, tax receipt, fund, appropriation and service. Provide matching private key fields and a second official schedule for uncertain funding links. Retain Washington as the worked example. Carry the local version through classroom and home directions. |
| `work-114.md:12-21`, `key-budget.md:10` | FIRM | lost | `s07.md:115,288` and `u07-5.md:117,147` promise the dated recommended table alongside the approval letter and adopted table. The sheet gives a rounded proposed total and a sentence reporting approval. It supplies neither the recommended table nor a dated recommendation extract. The June 9 date belongs to approval. `d114.md:35` substitutes the fiscal-year label for the missing proposal date. | Supply separate attributed, dated recommendation and approval extracts alongside the adopted table. Identify their makers, distinguish the proposal date from the approval date and fiscal year, and key which evidence establishes each stage. Use only verified recommended figures. |
| `u07-5.md:41,46,96-97` | FIRM | handoff | Field 4 directs every repair to the first five minutes of On your own. Day 113 instead assigns E112 to the second five minutes of Together. `s07.md:89`, `handbacks.csv:166`, `d112.md:90` and `d113.md:55-59` agree with the latter. Following field 4 would displace five of the thirteen independent minutes, leaving eight against the required thirteen. | Replace the blanket instruction with the actual schedule. Use the first five minutes of On your own on days 112 and 114, and minutes six through ten of Together on days 113 and 115. Preserve all thirteen independent minutes on day 113. |
| `work-113.md:16-42`, `u07-5.md:52` | FIRM | lost | `ledger.csv:1276,1281` records a foldable overlay that reveals an added marginal curve after the private crossing. The two model graphs print both curves together. The fold in `d113.md:15,25,31` conceals Record 11. Sliding the cover down at line 41 reveals whole graphs, with no way to expose the private graph first and add only the social curve. | Supply a separate private-only drawing and aligned reveal panel for each model. Give the fold and reveal instructions in the packet and teacher directions, independently of the fold protecting Record 11. Preserve an equivalent ordered-value presentation. |
| `work-114.md:23` | FIRM | content | `u07-5.md:37,123,125` and `items.csv:1049` expressly reserve requests for missing proof from practice. The practice sheet asks “What would prove a payment?” The classroom workaround at `d114.md:25,55` leaves the prohibited question printed, and the home version gives no covering instruction. This also conflicts with `lessons.txt:25`. | Delete that question from the practice sheet and remove the directions to cover or avoid it. Retain the adopted-column comparison and conditional trade-off. Keep the missing-evidence inference for E114. |
| `u07-5.md:52,98` | SOFT | handoff | “Save only blank axes” is ambiguous beside the instruction to keep practice records in folders. The actual day retains both at `d113.md:65`. | Specify that students retain corrected Record 11 privately and carry only blank axes into later independent graph work. |
| `work-112.md:14-18`, `work-114.md:12-21` | SOFT | other | The source rows identify the records, but the printed summaries lack the individual rights lines called for by `LESSON-DAY.md:441-445`. The school facility entry also relies on the teacher to supply its check date. | Add concise attribution and rights lines to the source blocks, including the school authority's check date, and preserve the distinction between a check date and a budget year. |

Counts: 5 FIRM, 2 SOFT.

Data fixes for the lead:

- `sources.csv:313`, `U7-26`. Replace the proposed-total-only description with the verified recommendation table's locator, publication date and figures actually printed. Retain the existing source ID if the source supplies them. Otherwise add the official table as a separate source.
- `materials.csv:315,318`, `work-112.md` and `work-114.md`. Add the prepared class-state or local panel and matching funding schedule to the copying notes. Add the corresponding private local key and source records when selected.
- `materials.csv:316`, `work-113.md`. Specify the private-only model panels and aligned social-curve reveals, with Record 11 kept separately concealed.
- `items.csv:1187,1200`, `s07-P112-8` and `s07-P114-5`. Make the local comparison and corresponding look-fors accept the verified class-state version. Preserve the Washington worked answers as examples. Update the matching `wrongs.csv:1220,1233` notes.
- `ledger.csv:1285`. Reconcile the outstanding planned pooled-facility case with the written dedicated Massachusetts facility and pooled city comparison at `ledger.csv:2143`.
- No change to `handbacks.csv:165-168`.

For the layer above:

- `scope-and-sequence.md:84` says the records on days 113, 115 and 116 count with the assessment. Replace that clause with “Days 113, 115 and 116 provide unscored practice. The unseen day 118 sitting supplies the scored evidence.” This resolves the disagreement with `days.csv:114`, `s07.md:53,79,89` and the assessment record.
- `days.csv:114` and the generated `s07.md:227` place E113 “within the five feedback minutes.” Change the note to “Exit 113 uses a fresh school-funding case and pollution-control overlay in five minutes before five minutes of practice feedback.” The explicit allocation in `s07.md:89` and the day agree on that order.

For the layers below:

- Day 112 loses part of the Roman retrieval and restricts the earlier local map to students outside the repair group.
- Days 113 and 114 lose the independent policy-direction repair for error U.
- Day 114 loses the explicit connection between both spillover directions and budget alternatives.
- All three days omit their promised printed sentence frames. The days report gives the remaining findings.

Checked / not checked:

- Read `lessons.txt` first, then the complete section plan, every piece, days 112–114 in order, and the specified higher layers and rules.
- Traced the unit assessment preparation, source and material records, reserved cases, numbered prompts, repair letters, adjoining sections and shorter routes.
- Both verbose day-shape reports found no fault in section 7.5. The reported day 151 fault belongs to section 10.1. The course frame check returned zero failures.
- The full lesson check could not use a temporary print directory. The read-only course-filtered checker completed with zero failures across all ten pieces and three days. Browser print fitting was not checked.
- This was the assigned promises read. Independent external fact verification, blind question solving, minute-by-minute feasibility and rendered artwork were outside its scope. No finding rests on outside facts recalled from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:7.5": {"courses/civics-government-and-civic-life/u07-5/e112.md": "af3f4da2613293c1", "courses/civics-government-and-civic-life/u07-5/e113.md": "d6cd6863dc98a6e8", "courses/civics-government-and-civic-life/u07-5/e114.md": "a7fa24dfc2ded355", "courses/civics-government-and-civic-life/u07-5/key-11.md": "cb6ffde377ab52e5", "courses/civics-government-and-civic-life/u07-5/key-budget.md": "59da273bba502055", "courses/civics-government-and-civic-life/u07-5/opener.md": "5b332f897b7abd40", "courses/civics-government-and-civic-life/u07-5/record-11.md": "a7bf014129ded9bb", "courses/civics-government-and-civic-life/u07-5/work-112.md": "4a2120331d424795", "courses/civics-government-and-civic-life/u07-5/work-113.md": "535aaa4f903e7ee3", "courses/civics-government-and-civic-life/u07-5/work-114.md": "06151647cfb120d4", "docs/courses/civics-government-and-civic-life/u07-5.md": "e94091bd6ab7d204"}} -->
