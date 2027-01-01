STATUS: FAIL
Line: section world-history-i 10.1

## Reader: clock (its own verdict: fail)

I read the section plan, all eight supporting pieces, both days, the unit plan and the applicable course rules and data. The section needs two timing repairs before the final read. Day 138 leaves the students outside the retrieval group with too little work, and day 139 requires more reading time than its opening provides. Both faults survive the 45-minute route.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u10-1.md:69`, `d138.md:40` | FIRM | one-adult | When ten or fewer miss retrieval, the teacher coaches them for five minutes. The other 20 or more students label the two ends of a request and check against the 14-word grant summary. Even allowing 60 seconds to label and 60 to locate and check the grant leaves 300 − 120 = 180 seconds without assigned work. This breaks the two-minute limit on idle time. | Keep the five-minute repair. Give everyone the first minute to draw and label the request. While the teacher coaches, give the others two minutes to explain what happens if Parliament refuses, one to distinguish a request from a grant and one to check and revise both explanations against the summary. Put this sequence in the plan and day. |
| `u10-1.md:90`, `d139.md:32-36` | FIRM | timing | The seven-minute opening reserves five minutes for return and repair, leaving 120 seconds for the supporting question. Reading 30 written questions takes at least 30 × 5 = 150 seconds, before students write or the teacher reviews the routine. The day's two seconds per question cannot establish whether each question concerns participation. | Keep the five-minute return and repair. Give 45 seconds to review and write, then read 15 questions in 75 seconds. Read the other 15 in the first 75 seconds of Teach while everyone independently marks what the Restoration establishes. Use the remaining 225 seconds for the comparison and repair, preserving the ten minutes of new teaching. Update both pages. |
| `u10-1.md:53`, `opener.md:12` | SOFT | timing | The opener allows 45 seconds per pair, while the plan and days allow 45 seconds per speaker. The latter uses 6 × 45 = 270 seconds, leaving exactly 30 seconds for the spoken check. There is no separate allowance for selecting names or moving between pairs. | Say 45 seconds per speaker in the opener. Select the six names beforehand, seat the three pairs within hearing distance and make the final 30 seconds part of each pair's annotation and verification time. |
| `u10-1.md:49`, `d138.md:13-16,26`, `d139.md:13-16,26` | SOFT | other | The plan says no cutting is needed. The generated half-sheet format prints two tickets per sheet (`scripts/lesson.py:2302-2311,2727`). Fifteen printed sheets need separating to produce 30 slips. The nine-minute preparation estimate already assigns 240 seconds to copying, 120 to folding and 180 to distribution. | Specify pre-separated or perforated stock, or allow one adult stack cut within the two-minute preparation step and list the cutter. State how the 30 individual slips are prepared before folding. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead: In `materials.csv:343`, add the copier and, if using the stack-cut option, an adult stack cutter to `Classroom masters.note`. Add the family notice and sealed assessment master to the same room-supplies note for day 138. No change to `days.csv`, `handbacks.csv` or the assessment items is needed for these fixes.

For the layer above: none. The existing unit allocations permit the proposed changes.

For the layers below: Day 138's observer retry and both days' exit transitions need the additional adjustments detailed in the days report. Carry the two section-level timing fixes into the corresponding day pages.

Checked / not checked:

- Checked all six classroom parts on both days, the reduced routes, preparation, marking, return and repair branches, and the availability of the required papers.
- Checked the unit 9 organizer, revision and final-fold pieces, the unit 10 source sheets, records, family notice, bank and assessment panels.
- The course meets daily. The shorter-year route does not combine either of these days with another day. No once-a-week route applies.
- Ran the read-only course shape command. Mechanical reports, question quality, historical verification and cross-page promise reviews were assigned to the other readers.
- Timing estimates use the brief's specified rates and desk-based estimates for untimed actions. No classroom trial or external-source claim is involved.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all eight supporting pieces, the unit plan, the relevant course rules and the associated data rows. I checked the questions against the historical sources and the evidence available to students. Two question-design faults require correction before the final read. The historical summaries themselves are supported by the sources checked.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-i/u10-1.md:68` | FIRM | key | The opening supplies the answer to the second half of `s10-P138-3`. Students hear that the crown needs Parliament's grant to collect taxes (`sources-138.md:12`), then are asked why a ruler might need Parliament's agreement to raise money. The keyed explanation at `items.csv:1167` simply restates that requirement. Covering the sheet after reading it aloud does not remove the answer already heard. This breaks lessons 1 and 29. The unit plan at `s10.md:54` asks for the leverage that consent creates. | Keep the required opening. Change the retrieval to “What did Parliament do? How could its control over taxes help opponents get a complaint heard?” Require lawmaking and an explanation that withholding funds could bring a ruler to negotiate. Keep the invented dismissal for the exit. |
| `docs/courses/world-history-i/u10-1.md:24-28` | FIRM | key | E138 asks how the historical struggle explains the risk of dismissal. The key explicitly requires a historical limit **with its reversal**. A student could accurately explain that refusing funds could intensify resistance, that Charles was executed and that government continued without a king. That answers the risk question without explaining why monarchy returned. The key would withhold credit for the missing reversal even though the prompt never asks whether the change lasted. This breaks lessons 41 and 57. | Keep the invented case. Replace the question with “What risk did the ruler take? Use England's struggle over revenue to explain why opponents had influence and whether the change in royal power lasted.” Retain both existing criteria and leave exact chronology for day 154. |
| `docs/courses/world-history-i/u10-1.md:30-32` | SOFT | key | E139 asks for two rulings under the settlement. Its example also connects the transfer of power to the legal limit. A correct ruling can explain the grant and restricted electorate without mentioning the transfer. The shorter criteria in `items.csv:1097` leave room to accept that response, but the longer answer makes the expectation uncertain. | Add “Connect your rulings to the change of rulers in 1688 and 1689.” Make the first criterion explicitly cover the transfer and the grant requirement. Keep the expired duty and individual ballot unseen until the exit. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead:

- `items.csv:1167`, `s10-P138-3`. Replace the stem as above. Replace the answer and positive sample with “Parliament made laws. Members could withhold funds until a ruler heard their grievances.” Keep the two criteria of lawmaking and financial leverage.
- `items.csv:1096`, `s10-X138`. Replace the question as above, retaining the invented opening, practice status, existing criteria and error A.
- `items.csv:1097`, `s10-X139`. For the SOFT clarification, append the sentence above and change the first criterion to “transfer of power linked to the parliamentary grant requirement.” Update the corresponding criterion text in `wrongs.csv:1080-1081`.

For the layer above: none. The unit plan already requires revenue leverage, an interruption and restoration of monarchy, and an explanation of change and continuity after 1688.

For the layers below: Day 138 needs a corrected opening criterion and independent task. Day 139 needs distinct guided and independent questions about debate, a clearer participation prompt and a partner check that answers the assigned causal question. Details follow in the days report.

Checked / not checked:

- Read `u10-1.md`, `s10.md`, all eight pieces, relevant frame and scope lines, `DEFAULTS.md`, the specified kit and course rules, and the associated course data. Ran the read-only `dayshape.py shape` command.
- Verified `sources.csv:732-733` against the [National Army Museum's British Civil Wars](https://www.nam.ac.uk/explore/british-civil-wars) and the [Royal Household's Charles I account](https://www.royal.uk/charles-i). These support the trial finding, financial disputes, Commonwealth, Protectorate and Restoration.
- Verified `sources.csv:734-738` against Parliament's [Invasion and desertion](https://www.parliament.uk/about/living-heritage/evolutionofparliament/parliamentaryauthority/revolution/overview/invasiondesertion/) and [The Convention and Bill of Rights](https://www.parliament.uk/about/living-heritage/evolutionofparliament/parliamentaryauthority/revolution/overview/billofrights/), the [1689 statute](https://avalon.law.yale.edu/17th_century/england.asp), the [National Army Museum's Nine Years War](https://www.nam.ac.uk/explore/nine-years-war) and the [House of Commons franchise history](https://researchbriefings.files.parliament.uk/documents/RP13-14/RP13-14.pdf), especially pages 9 to 12.
- Checked the public-account bank against [Mount Vernon's convention account](https://www.mountvernon.org/george-washington/constitutional-convention/convention-president), the [National Archives account](https://www.archives.gov/founding-docs/constitution/how-did-it-happen) and [Farrand's Records, volume I](https://oll-resources.s3.us-east-2.amazonaws.com/oll3/store/titles/1057/Farrand_0544-01_EBk_v6.0.pdf#page=18). The registered [Library of Congress PDF](https://tile.loc.gov/storage-services/service/ll/llscd/llfr001/llfr001.pdf) was inaccessible through the web tool. The alternate edition confirms the Journal and Yates entries.
- No historical finding rests on memory. The anticipated errors marked as such in the plan remain predictions.
- Mechanical gates, timing and hand-offs were outside this reader's narrowed assignment. No safety issue found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read the complete section plan, all eight pieces, the unit plan, the relevant course rules and data rows, and the adjoining handoffs. The section preserves the two historical inquiries and the reserved assessment material. Four FIRM findings remain in the promises between layers and pieces. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u10-1.md:68; u09-3.md:222; u09-3/opener.md:29 | FIRM | handoff | The preceding section assigns four minutes after the hook to the returned revision and E137. It specifies one minute to read, two to correct independently and one to check, using the other assigned detail for a persistent miss. Section 10.1 puts the new courtroom observer inside those same four minutes. Day 138:34 confirms that two minutes go to the observer. The promised four-minute return in handbacks.csv:341 has consequently lost two minutes of its work. | Restore the four-minute sequence from 9.3. Move the observer and its scan into the existing source-authority modeling in Teach. Keep the five-minute British roots retrieval and the 11-minute opening. Update P138-2 and the day together. |
| u10-1.md:12,69,119; sources-138.md:10-14 | FIRM | lost | s10.md:223 explicitly requires pairing royal justification with parliamentary claims. The royal history summary reports Charles's actions and the chronology. Neither the summary nor the teaching instructions gives his justification for authority. The attribution to a royal history does not supply the missing position. | Add a short attributed sentence explaining Charles's belief that royal authority came from God. Set it beside Parliament's claim to authorize taxation in the teaching comparison. The [Royal Household's Charles I history](https://www.royal.uk/charles-i) supports the belief and the earlier parliamentary funding dispute. The [National Army Museum's Civil Wars history](https://www.nam.ac.uk/explore/british-civil-wars) supports Parliament's taxation role. Keep the invented dismissal question reserved. |
| u10-1.md:77,99; opener.md:10; sources-138.md:18-20; sources-139.md:20 | FIRM | lost | The promised organizer distinctions are absent from the work students must produce. On 138 the plan explicitly separates office and participants **on the strip**, but the strip and P138-5 have only office and supporting evidence. On 139 the plan and hard-to-see.csv:140 require marking where parliamentary approval enters the chain. P139-4 never requests that mark. The printed chain also places a reason in the middle position where the plan and item require flight, with reasons over both arrows. A completed chain can therefore lack the tax evidence promised to 10.2. | Give the strip separate office and participation-evidence headings, allowing an unknown where appropriate. Give the chain three event spaces and two separately labeled reason spaces. Require a mark at the settlement showing where a parliamentary grant is needed. Carry those instructions into P138-5, P139-4 and the corresponding day directions. |
| u10-1.md:69; opener.md:14 | FIRM | handoff | The plan uses “more than ten” for retrieval and the opener uses “Above ten” for exit repair. UNIT-PLAN.md:114, s10.md:59-61 and u10-1.md:38 require more than a third. The day pages use the proportional rule. For a class of 24 with nine misses, the opener directs individual support while the day requires class repair. | Replace both fixed thresholds with “more than a third of the class.” Retain the combined nearly and not yet count and the smaller-group alternative. |
| u10-1.md:20; s10.md:95-97 | SOFT | other | The section describes itself as owning A1 and the English evidence for A2. The unit ownership table and the assessment item rows place those items in 10.6. Administration and reservation are nevertheless clear. | Call these the A1 and A2 evidence taught in 10.1 and identify 10.6 as the assessment owner. |
| u10-1.md:30; items.csv:1097 | SOFT | other | The plan's quoted E139 separates the gloss instruction from the question. The item embeds the gloss. The plan also names both T6.3a and T6.3b while the item records T6.3b. The legal case and expected reasoning agree. | Reproduce the actual glossed stem in the plan. Distinguish the item's recorded code from the additional historical connection. |

Counts: 4 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s10-P138-2` — separate the returned-paper correction from the invented observer task. Retain both demands and their respective look-fors. Give the observer its own practice row if moved to Teach.
- `items.csv`, `s10-P138-5` — add “Beside each office, mark what the source shows about who could influence it. Write unknown where the source does not say.” Reflect the distinction in the answer, steps and sample.
- `items.csv`, `s10-P139-4` — add “Mark where parliamentary approval is required for taxation.” Include that mark in the answer, steps and sample.
- `handbacks.csv:341` already gives the correct four minutes. Preserve it.

**For the layer above:** none. The unit plan and preceding section supply actionable requirements.

**For the layers below:** Carry the four section corrections into the relevant day instructions. The days report identifies additional faults in the home versions, printed supports, handback inventory and partner check.

**Checked / not checked:**

- Checked the complete section and unit plans, eight pieces, relevant frame and scope lines, defaults, engine rules, lesson rules and matching data rows.
- Traced the day 137 return, both exit repairs, the day 140 receiving work, the day 151 bank and the reserved assessment arrangements.
- Both verbose dayshape reports contained no finding for 10.1. The frame check returned zero failures.
- The repository-wide lesson check did not finish in the sandbox. The scoped equivalent returned zero failures for all eight pieces and both days with browser printing disabled. Printed fit remains unchecked.
- Verified the proposed historical addition against the two linked sources. No finding rests on memory. The full historical fact and independent question reads were outside this assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:10.1": {"courses/world-history-i/u10-1/bank.md": "d06203b206ccab62", "courses/world-history-i/u10-1/family.md": "351f672e4d84721e", "courses/world-history-i/u10-1/opener.md": "895b8a3a7cb2f126", "courses/world-history-i/u10-1/points.md": "77533dac33c193cb", "courses/world-history-i/u10-1/quick.md": "276481885a495b2b", "courses/world-history-i/u10-1/record.md": "272f9792a9431d00", "courses/world-history-i/u10-1/sources-138.md": "fad46456f63d4f88", "courses/world-history-i/u10-1/sources-139.md": "9c794e1b5f4bbd34", "docs/courses/world-history-i/u10-1.md": "197d38460cedb4b3"}} -->
