STATUS: FAIL
Line: section biology 7.2

## Reader: clock (its own verdict: fail)

I read the section plan, all four section pieces, the unit plan, the applicable course rules and the relevant ledger rows. I traced the classroom, shortened, paper fallback and home schedules for one adult and 30 students. The section needs one timing correction before the final read. Both investigations allocate less collection time than the unit requires.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u07-2.md:58,76,97; courses/biology/u07-2/d099.md:55-57; d100.md:50-52 | FIRM | timing | Unit plan `s07.md:171` requires two minutes to collect records. Both days allocate one minute to distribute, two four-minute rounds and one minute to save the comparison and collect 30 scraps. With the required collection time, 60 + 240 + 240 + 120 = 660 seconds in a 600-second part. Both shortened days retain this part unchanged. | Keep ten minutes. Give distribution 60 seconds, each round 210 seconds and collection 120 seconds. Include the role change in round one. Have each recorder gather three scraps while the teacher saves the comparison, then collect ten bundles. Change the section plan and both day pages together. |
| docs/courses/biology/u07-2.md:58; courses/biology/u07-2/opener.md:19 | SOFT | one-adult | The five-minute supervised makeup precedes feedback, but its location in the schedule is unspecified. The receiving Warm-ups already use 300 seconds for feedback and 180 for retrieval. A sequential makeup there would require 300 + 300 + 180 = 780 seconds in 480. A separate supervised period could resolve this. | Specify five minutes in supervised study before the receiving lesson, with the missed prompt and a blank numbered slip. Keep feedback covered until submission. Name the same arrangement on all three Tomorrow lines. |
| data/plans/biology/materials.csv:131-138; courses/biology/u07-2/d099.md:14; d100.md:13; d101.md:14 | SOFT | other | The private class record and board marker appear in the day headers but lack explicit coverage in the applicable materials rows. Day 101's separate substitute cross also lacks a materials entry. The record and substitute pages exist, so these omissions do not prevent instruction. | Add the private record row and supplement the Evidence board and Fish outlines rows as specified below. |

Counts: 1 FIRM, 2 SOFT.

Data fixes for the lead:

- `materials.csv` add `Private class record,95,95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112,teacher folder,room,"Use u07-1/record.md. Keep the 30-student record private.",no`.
- `materials.csv` row 132, Evidence board, append to `note` the sentence “Provide one board marker and covers for the room.”
- `materials.csv` row 133, Fish outlines, append to `note` the sentence “On day 101 keep the separate invented cross in u07-2/substitute.md available if the research record is missing.”

For the layer above: none. The required collection time fits after shortening the two rounds.

For the layers below: Correct the day 101 Together overrun and the day 99 Launch waiting interval described in the days report. Carry the corrected Groups schedule onto days 99 and 100.

Checked / not checked:

- Read `lessons.txt` first, followed by the section plan, opener, runs, fish cross, substitute cross, days, unit plan and applicable course rules.
- Checked the ten concurrent trios, 30 individual records, rotation, covered displays, paper alternatives, returns, repair slots, preparation and marking.
- Verified the referenced earlier fish outlines, class record and original model task. The absent day 98 page was not assumed to exist. Its exit prompt is available in `items.csv`.
- Ran `dayshape.py shape --course biology`. Mechanical reports and question, key and content reviews were outside this assigned portion.
- No external factual research was needed for this clock-and-hands read. Timing allowances beyond the specified rates are estimates, untested in a classroom. No finding rests on recalled outside evidence.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all four pieces, the unit plan, the relevant course rules and ledger rows, and the questions and keys for days 99 to 101. The published fish evidence holds up. The section needs revision before the final read because its independent practice repeatedly uses the case just guided, and its day 101 teaching supplies answers to the following classification task.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u07-2.md:75-80`, `courses/biology/u07-2/runs.md:15-23` | FIRM | content | Day 99 guides the nectar colony, its resource limit, inherited access and both offspring totals. Independent item `s07-P99-5` then asks students to complete that same colony's chain. They can reproduce the guided links and counts. This breaks `lessons.txt:43`, which requires a new independent case. The additional comparison does not make the repeated chain independent. | Keep nectar for Groups. Give independent work a separate invented population with different inherited alternatives, a different limiting resource and fresh offspring totals. Require evidence on each arrow, a directional forecast and a fair access comparison. Change the practice description on line 80 and provide the new record in the piece. |
| `docs/courses/biology/u07-2.md:96-101`, `courses/biology/u07-2/runs.md:25-34` | FIRM | content | The guided pod comparison already supplies the access test, the controls and the equal-output result. `s07-P100-5` asks students to specify that same test independently. Its model answer repeats the sealed/open comparison with the same controls. `s07-P100-6` also continues the guided pod case. This breaks `lessons.txt:43`. | Retain the pod interruption for Groups. Give independent work a fresh inherited access difference, such as two claw shapes reaching food through narrow openings. Supply a new equal-output condition. Ask for the forecast, a controlled comparison and a critique of a claim that repeated use created the inherited difference. Keep the exit studies reserved. |
| `docs/courses/biology/u07-2.md:119-122` | FIRM | key | Teach directs the teacher to mark what the fish cross supports. Together immediately asks students to classify that same link. The day implements this by drawing the solid inherited link before `s07-P101-3`. A student can copy the required mark without interpreting the cross. This breaks `lessons.txt:37,41-42`. | Model supported and proposed arrows using the pod findings. Present the fish observations without marking their status. Have everyone classify each fish link first. Mark and explain the fish links after collecting the decisions. |
| `docs/courses/biology/u07-2.md:119-124` | FIRM | content | The teacher explains the proposed low-armor reproductive path, the class marks the links and updates the fish model, and independent work then asks for that model again. The new pressure test requires thinking, but the keyed causal path remains available from the guided case. This breaks `lessons.txt:43`. | Preserve the required revision of the original fish model. Reserve a fresh invented comparison for the independent revision, such as a second habitat where the reproductive advantage reverses under a different food condition. Require students to reconcile that record with the cross, revise the conditional path and design a test. Keep the invented comparison distinct from the published lake evidence. |
| `courses/biology/u07-2/substitute.md:11-15`, `docs/courses/biology/u07-2.md:144` | FIRM | key | The fallback supports familial transmission under identical care. It contains no DNA-region observations. The unchanged `s07-P101-3` asks about inherited regions and plates, and its key requires the supported classification. On this path a student who correctly says the region was not investigated cannot earn the expected answer. This breaks `lessons.txt:53,56`. | Supply an explicitly keyed fallback version asking about parental plate pattern and offspring pattern under common care. Accept support for transmission, unknown genetic location and an unresolved environmental cause. Use the separate comparison for the independent revision without attributing its findings to Paxton Lake. |
| `docs/courses/biology/u07-2.md:22-24` | SOFT | content | E99 uses “run in families” as evidence for inherited head width. Familial recurrence supports that hypothesis but can also reflect shared conditions. The key treats inheritance as settled. The distinction matters because the next day explicitly teaches the value of common care. | Replace the family sentence with “Under identical care, offspring head width tends to match their parents' head width.” Accept a conditional explanation that identifies the inheritance assumption. |
| `docs/courses/biology/u07-2.md:128`, `courses/biology/u07-2/runs.md:19-23` | SOFT | key | The last arrow in the printed nectar frame points to change in the next generation. The day 99 home answer expects the two offspring counts. Those counts support the forecast, but the frame does not distinguish the count from the forecast. | Ask “Which two counts support your last arrow, and what change do they suggest?” Expect 27 versus 9 surviving young and a likely increase in the long-tongue share. |

Counts: 5 FIRM, 2 SOFT.

**Data fixes for the lead**

- `items.csv:655`, `s07-P99-5`. Replace the nectar stem, answer and samples with the fresh independent record. Keep the four-factor demand and fair comparison in `steps`. Update `wrongs.csv:709` to match the new trait.
- `items.csv:660-661`, `s07-P100-5` and `s07-P100-6`. Replace the pod references, answers and samples with the new independent access case. Preserve the missing-factor forecast and the distinction between inheritance and use. Update `wrongs.csv:714-715`.
- `items.csv:664,666`, `s07-P101-3` and `s07-P101-5`. Provide equivalent fallback prompts and look-fors, and key the fresh independent comparison. Update `wrongs.csv:718,720` accordingly.
- `items.csv:599`, `s07-X99`. If adopting the common-care clarification, change the same sentence in the section plan and item stem.
- Add the new invented cases to the biology ledger through its prescribed writing route. Update `materials.csv:138` to distinguish the guided records from the new independent records.

**For the layer above:** none. Unit plan `s07.md:115,132-134` permits fresh independent records while preserving the four-factor chain, missing-factor prediction and original fish-model revision.

**For the layers below:** Correct the day-specific question and key faults listed in the days report. Implement the five section findings on the corresponding day and home pages without counting them twice.

**Checked / not checked**

- Checked all section pieces, including the arrow frame and the separate armor cross. Read the earlier fish drawings directly in `u07-1/fish.md:11-38`.
- Verified source row B7-1 against [Colosimo and colleagues, 2004, figure 1 and results](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020109). The parental patterns, 360 second-generation fish, 160 marker sites, ten missing Gac4174 readings, linkage group 4 result and modifier effects agree. The study does not establish the particular lake pressure.
- Checked B7-3 against the indexed text of [National Academies, Evolution Resources](https://www.nationalacademies.org/evolution-resources). The direct page open failed. The indexed definitions support the selection, theory and reproductive-success claims.
- Checked the family-pattern qualification against [MedlinePlus Genetics](https://medlineplus.gov/genetics/understanding/inheritance/runsinfamily/). Checked the four-factor requirement against the [HS-LS4-2 evidence statements](https://www.nextgenscience.org/sites/default/files/HS%20LS4_Evidence%20Statements%20Jan%202015.pdf#page=3).
- The error expectations marked from memory in the plan remain from memory. The constructed classroom records are identified as invented.
- Ran the read-only biology shape query. Mechanical reports, timing and hand-off audits were excluded by the assigned reader split. No rendered build was opened.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all four section pieces, the unit plan, the applicable course rules and the relevant ledger rows. The selection investigation, fish evidence and first repairs are traceable. Three FIRM findings remain in the section plan. The principal handoff problem is that a student who misses a repair again has no assured second opportunity when both repair groups are needed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u07-2.md:76-78` | FIRM | mechanical | Both required dayshape reports flag day 99. The investigation order puts Share after On your own. The plan puts Share first, where it also holds error B. Moving the entire Share would lose the timing promised at `u07-1.md:57` and `u07-2.md:47`. | Make Groups 15 minutes, retaining the ten-minute nectar investigation and using its final five minutes for B or the optional scarcity exchange. Remove the separate Share heading. Keep the 14-minute individual task and five-minute exit. Change the corresponding day heading, drop instruction and handback row together. |
| `docs/courses/biology/u07-2.md:42-50` | FIRM | handoff | Line 42 provides a second try only when one issue arose. The two five-minute slots are already occupied when both errors occur. This affects the incoming A/B pair and the outgoing C/E, C/D and D/C pairs. `lessons.txt` rule 44 requires a named second opportunity after a failed repair. Neither the plan nor `handbacks.csv:136-143` reserves one for this case. | Specify separate retry opportunities for each letter on days 99, 100, 101 and 102. Preserve the two first repairs. Give each unsuccessful student a fresh, independently answerable contrast for the missed letter, with a named interval and a teacher check. Record the retry locations and minutes in the ledger and receiving pages. Protect them on the short paths. |
| `docs/courses/biology/u07-2.md:42,69,77-78,113,121-122` | FIRM | handoff | The plan places B and D before On your own and says to skip only the optional exchanges. `d099.md:89` and `d101.md:84` instead relocate the repairs into the first five minutes of individual work and remove the group's initial annotation. The plan still assigns everyone the full annotation interval. Kit rule 60 explicitly requires the relocation on both pages. | Write the short-day branch into both plan blocks. Name the retained repair, its replacement interval and the annotation that group omits. Coordinate day 99 with the corrected investigation order above. Keep the full individual task and exit on both paths. |
| `courses/biology/u07-2/opener.md:17` | SOFT | other | “Give ten trios ten minutes each day” can be read as including day 101, which has no trio run. The following sentence and day 101 plan make the intended distinction recoverable. | Say “On days 99 and 100, give ten trios ten minutes for the nectar and pod records respectively. On day 101, return to the fish.” |

Counts: 3 FIRM, 1 SOFT.

Data fixes for the lead:

- `data/plans/biology/handbacks.csv:137`, row `98,99,Guided contrast B`, change `where` from `Share` to `Groups`, retaining five minutes and error B under the proposed order correction.
- Add distinct retry records for the unsuccessful A/B, C/E, C/D and D/C repairs once their receiving intervals are allocated. Do not reuse the existing first-repair minutes.
- No change to the three exit goals, their error letters or the reported fish counts.

For the layer above:

- `docs/courses/biology/s07.md:117` says other teaching days use notebook evidence instead of extra exit tickets. Lines 132-134 specify daily exit shapes, and `days.csv:100-102` explicitly requires `s07-X99`, `s07-X100` and `s07-X101`. Replace the restrictive sentence with “The section-ending tickets are written below. Other teaching days use the daily exit and notebook evidence specified in the goal map and days.csv.” Retain the daily tickets.
- Coordinate the day 102 retry allocation with `docs/courses/biology/u07-3.md:59-64,89-93`. Its existing two repair slots already serve D and C.

For the layers below:

- Carry the corrected day 99 order and the short-day repair branches onto the day pages.
- Restore the promised repair instructions, language and access supports, reading arrangements, planned questions and home materials identified in the days report.

Checked / not checked:

- Read `lessons.txt` first, then the required plans, pieces, course rules and relevant CSV rows. Traced the section's incoming and outgoing commitments through day 102.
- Both dayshape reports identified the day 99 order fault. `frame.py check biology` returned zero failures.
- `lesson.py check` stopped because the read-only sandbox supplied no usable temporary directory. Direct read-only lesson and piece checks returned no failures for the seven files. Printed-page and slip fit remain unchecked.
- The day 98 file is absent from this checkout. Its plan, exit row, wrong answers and handbacks were available.
- This was the promises and mechanical read. I did not independently solve the keys, evaluate all classroom timings or verify external research claims. No finding rests on memory. The research source named in the section is [Colosimo and colleagues, 2004](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020109).

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:7.2": {"courses/biology/u07-2/cross.md": "be2cc3d0fdc65fc0", "courses/biology/u07-2/opener.md": "e77e5790826013cd", "courses/biology/u07-2/runs.md": "3079c1732fc7bce6", "courses/biology/u07-2/substitute.md": "831d2a019dca1728", "docs/courses/biology/u07-2.md": "da61f1ad95e36d3d"}} -->
