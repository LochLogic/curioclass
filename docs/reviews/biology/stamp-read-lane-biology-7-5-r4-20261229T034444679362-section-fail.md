STATUS: FAIL
Line: section biology 7.5

## Reader: clock (its own verdict: fail)

I read the complete section plan, all ten supporting pieces, the unit plan, the relevant course rules and ledger rows, and both days. I walked the full and shorter schedules for one teacher and 30 students. The assessment and response allocations preserve the required work, but the first-use preparation budget and the independent repair interval need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u07-5.md:117,142,164 and courses/biology/u07-5/opener.md:27-31 | FIRM | timing | The no-printer route budgets 15 hours for the 30 assessment packets alone. It also requires 30 individual component grids and ten reusable repair sets. At the plan's own 20 words per minute, the 26 words on each grid take 30 × 26 ÷ 20 = 39 minutes. The eight claim and comparison rows alone take another 10 × 145 ÷ 20 = 72.5 minutes. That is at least 111.5 additional minutes before drawing boxes, bars or maps, copying the four case masters or verifying the sets. Day 111's ten preparation minutes and day 112's eight are already allocated. This breaks the preparation accounting in kit rule 4. | Add a separate first-use preparation schedule to the plan, opener and day pages. Reserve 60 minutes for 30 grids, 130 minutes for ten complete reusable repair sets and 30 minutes for the four case masters, maps and observation sheet, including verification. Keep these materials for reuse where possible. Preserve the daily staging minutes and the existing packet allowance. |
| docs/courses/biology/u07-5.md:137 and courses/biology/u07-5/slip112c.md:13-17 | FIRM | one-adult | The nine-minute scan occupies the teacher for 30 × 18 = 540 seconds. The shortest independent case has 27 words and an 18-word model response in `items.csv:639`. After the initial evidence-marking minute, even allowing two minutes to compose that response and two more to check it leaves 540 − 240 = 300 seconds without another named task for a student who has finished. The response fits on two short lines. The instruction to keep writing does not supply five more minutes of work. This breaks kit lessons 25, 59 and 63 on both classroom routes. | Retain the ten-minute case interval. Give one minute to identify evidence, three to write the inference, three to make and label a supporting diagram or calculation on the loose paper, and three to test the explanation against a possible contrary observation and revise it. Specify the corresponding work for each of the four records. Shorten the teacher's first scan to 30 × 6 = 180 seconds and use the remaining time for students needing a cue. Update the practice rows for any added student prompts. |
| docs/courses/biology/u07-5.md:115 | SOFT | timing | The 10 + 25 + 5 + 5 + 5 minutes consume the full 50. The plan explicitly allows two additional teacher minutes to collect, which is workable if students can leave their papers securely at their seats. Closing and securing the folders after the five full checking minutes still needs a clear dismissal routine, especially on a split sitting. | Have students work with the numbered folder already beneath the packet. At the final signal they turn the packet face down inside it and leave it at the seat. Name the teacher's subsequent two-minute collection as protected supervision, including at an interrupted sitting. |
| docs/courses/biology/u07-5.md:134-135 and data/plans/biology/materials.csv:132,151-152 | SOFT | other | The physical pieces exist, but the materials rows do not fully identify the four covered case masters, the separate 30-row observation sheet or the private record used during these two days. The day headers supply enough information to recover them. | Make the material notes and use dates explicit as detailed below. |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead:

- `materials.csv`, Evidence board, line 132. Add day 111 to `used_days`. Extend the note to cover the private class record and board covers used on days 111 and 112.
- `materials.csv`, Repair cards, line 151. Specify ten reusable sets, four separately covered case masters from `slip112a.md` through `slip112d.md`, and 30 numbered blank half sheets.
- `materials.csv`, Separated coasts, line 152. Add the teacher's 30-row `flags.md` sheet and state that the individual outlines use numbered loose paper.
- If the independent case work is expanded as recommended, add the corresponding practice prompts and look-fors to `items.csv` and the applicable wrong-answer rows. Preserve the four existing exit IDs.

For the layer above: none. The 50-minute sitting and the 40-minute response followed by ten minutes of readiness can be preserved.

For the layers below: Day 112 also needs a workable scribe arrangement and a realistic allowance for reading the opening responses. The repeated preparation and independent-work faults are counted here only.

Checked / not checked:

- Checked the full section plan, opener, packet, grid, repair sheet, four case masters, maps and observation sheet.
- Checked the retained work and record pages, supplies, quantities, preparation, marking, optional paper route, individual makeups and supervised continuations.
- Checked the unit plan, relevant frame and scope lines, defaults, engine rules, lesson-day rules and applicable CSV records. The course shape command ran successfully.
- The course specifies five meetings a week. Its shorter calendar combines days 109 and 110 and preserves both assessment and response days. There is no separate once-a-week route.
- Mechanical checks, question quality and general handoff review were left to the other readers as instructed. No outside source was required for this timing and materials read. The timing estimates are desk estimates, without a classroom trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan and all ten non-day pieces against the unit plan, applicable course rules, assessment records, earlier teaching and source rows. The independent assessment has defensible scientific answers, and the map and bar drawings support their intended interpretations. Two repair-card faults remain. Both let students supply an answer already available to them. The section needs another contributor read before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u07-5/repair.md:19,22` | FIRM | key | The E and H repairs reuse solved comparisons. E repeats the two survivors with zero and five offspring from `u07-4/private.md:16`, `s07-P110-8`. Day 112 returns that correction before the repair. H repeats the mean of three and individual zero from `s07-P110-3` (`items.csv:704`), retained in the notebook under `d110.md:64`. The required answers in `s07-P112-2` are precisely the unequal contributions and the zero beside a positive mean. This breaks `lessons.txt` point 61 on previously solved repair numbers. | Give E two surviving nesting birds, one with no surviving young and the other with eight. Give H six parents with 2, 5, 8, 0, 4 and 5 surviving young, averaging four. Ask students to identify the evidence against each claim. Update the corresponding teacher directions and key examples. |
| `courses/biology/u07-5/repair.md:16` | FIRM | key | B asks whether both ideas are guesses and directs students to compare a new idea with one already described as confirmed by separate tests. Immediately beforehand, `d112.md:42` contrasts an untested idea with independent tests and states why the tested explanation is stronger. The required answer at `items.csv:709` is “Separate tests strengthen one idea.” There is no new observation to interpret. This breaks `lessons.txt` points 1 and 29. | Replace the comparison with an actual pair of predictions and outcomes. For example, “One proposal predicts a buried shell layer. Nobody has looked yet. Another predicts a buried leaf layer. Two teams find it at the predicted depth in separate valleys.” Require students to identify which proposal has stronger support and cite both findings. Keep the teacher's general review. |
| `courses/biology/u07-5/packet.md:47-49` | SOFT | key | Item 4 prints the five repeats' starting share of 0.20 immediately before asking students to complete the original initial high-ridge bar, also 20%. The original distribution and the repeats are separately described records, so this is a cue rather than a complete answer to the same display question. | At the next authorized revision, consider a distinct starting share for the five repeats, such as 0.25. Preserve five increases, the final mean and the original distribution. Coordinate with the unit owner because `s07.md:86-90` fixes the present values. |
| `courses/biology/u07-5/slip112c.md:13` | SOFT | content | “Inherited deep cups” explicitly establishes inheritance for one form. The key relies on transmission of the shallow form as well. The intended contrast is understandable, but a cautious student could reasonably qualify the prediction. | Begin “Cup depth is inherited. Deep-cupped plants leave more young in still air. Shallow-cupped plants leave more in wind.” Keep the question and credit a properly qualified prediction. |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead:

- `items.csv`, `s07-P112-2`, `answer` and `samples`: replace the B example with the two independent leaf-layer findings, E with zero versus eight surviving young, and H with the zero in the group averaging four. Retain the requirement to connect the observation to its claim.
- `items.csv`, `s07-X112c`, `stem`: synchronize the proposed inheritance clarification with the slip and `u07-5.md:64` if adopted.
- `ledger.csv`, day 112 repair case at line 1108: include the prediction comparison and revised offspring records when the cards change.

For the layer above: No required change. The optional item 4 cue reduction would require changing the repeat baseline in `s07.md:86-90` and its corresponding key. The existing arithmetic is correct.

For the layers below: Day 112 has additional prompt and key mismatches in `s07-P112-1`, `s07-X112b`, `s07-P112-5` and `s07-P112-10`. See the days report. Synchronize `d112.md:48-51` with the repaired cards.

Checked / not checked:

- Checked the complete section plan, opener, feedback and observation grids, packet, repair sheet, four individual slips and both maps. Read the drawing code and checked the numerical scales, blank bars, branch positions, band alignment and ridge location.
- Checked `days.csv`, `parts.csv`, `items.csv`, `wrongs.csv`, `errors.csv`, `materials.csv`, `handbacks.csv`, `ledger.csv`, `hard-to-see.csv`, `source-map.csv` and relevant source records. The invented cases are identified as original material in `source-map.csv:27` and `ledger.csv:1103-1113`.
- Verified the relevant background against [Evolution Resources](https://www.nationalacademies.org/evolution-resources), [the stickleback inheritance study](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020109), [Mutation](https://www.genome.gov/genetics-glossary/Mutation), [Crossing Over](https://www.genome.gov/genetics-glossary/Crossing-Over) and [Age of the Seafloor](https://sos.noaa.gov/catalog/datasets/age-of-the-seafloor/). The [historical perspective reference](https://pubs.usgs.gov/gip/dynamic/historical.html) did not open. I checked the continental reconstruction principle against the [Florida Museum's fossil and rock evidence resource](https://www.floridamuseum.ufl.edu/educators/resource/pangea-puzzle/).
- The misconception claims for A, C, D, F, G and H are from memory as marked in `s07.md:149-156`. I did not treat their prevalence as independently established.
- Checked the Biology shape reference. Mechanical gates, timing and hand-off adjudication were assigned to the other readers. No rendered-image quality review performed. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all ten non-day pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining handoffs. The assessment records, seven scoring components, four response cases and separate readiness maps agree with their intended evidence. Two promises fail. The section loses the final question-board revisit, and the packet sends the home reader to the wrong assessment question for all three retained components.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u07-5.md:134-139` | FIRM | lost | `s07.md:26` requires revisiting unresolved questions after each section. Day 110 marks questions answered, partly answered or needing evidence at `d110.md:46`. Section 7.5 never returns to those open questions. `materials.csv:132` includes the Evidence board on day 112, but no step uses it for this purpose. | In the existing two minutes for marking the restored model, have students connect their revised link to an open question under relatedness, inheritance or changing shares. Update its status or identify the evidence still missing. Carry that direction into `d112.md:61` and the home revision step. |
| `courses/biology/u07-5/packet.md:44,63-67` | FIRM | handoff | The three retained-work statements follow heading `## 4` without headings of their own. `scripts/lesson.py:275-279` assigns each statement the nearest preceding heading. I checked the generated home text in memory. At `d111.md:73` the adult is directed to “question 4 (Marsh lizards)” three times for E5, E6 and E7. This contradicts the separate evidence records required by `s07.md:92-100` and `u07-5.md:56`. | Add `## 5`, `## 6` and `## 7` immediately above their respective retained-work statements. Preserve the statements, seven item IDs, scoring and zero additional sitting minutes. Verify the home view identifies questions 5, 6 and 7 separately. |
| `courses/biology/u07-5/packet.md:31-35` | SOFT | content | `u07-5.md:32` specifies distinct boxes for the population record and equal-parent trials. The packet gives two labeled lines without separate boxes. The labels still distinguish the records. | Put the two existing records in separate bordered cells or blocks, preserving the figures and question wording. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead: none. The existing Evidence board usage and seven assessment rows support the corrections.

For the layer above: none.

For the layers below: Day 112's outgoing retry has no receiving interval on day 113. The home response also lacks a named repair sheet. See the days report.

Checked / not checked:

- Traced the section's parts, questions, routines, supports, retained evidence, error contrasts, sheets, map records and calendar alternatives against the unit plan and relevant CSV rows.
- Verified the four packet prompts, three retained-work statements, four individual tickets and readiness prompt against `items.csv`. All match their printed copies after whitespace normalization.
- Both verbose day-shape reports returned no finding naming section 7.5 or days 111-112. `frame.py check biology` reported zero failures.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. Direct read-only calls to its day and piece checks found no FAIL in the twelve files. Printed pagination remains unchecked.
- This was the promises and mechanical-check read. Independent timing and question-quality judgments were outside this assignment. No outside factual claim was needed for the findings, and none rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:7.5": {"courses/biology/u07-5/flags.md": "ba1eb33a1cbe24c7", "courses/biology/u07-5/grid.md": "1dd0c6963d88d96c", "courses/biology/u07-5/maps.md": "26636fa177e1035e", "courses/biology/u07-5/opener.md": "ed99facbc307f8b7", "courses/biology/u07-5/packet.md": "2626c1a0f5c7bb79", "courses/biology/u07-5/repair.md": "0389712988d0dadd", "courses/biology/u07-5/slip112a.md": "2b4e5d423d51c9a4", "courses/biology/u07-5/slip112b.md": "c63dcf2554e37c78", "courses/biology/u07-5/slip112c.md": "48b55219cca51b7c", "courses/biology/u07-5/slip112d.md": "72f1104756955edc", "docs/courses/biology/u07-5.md": "fe1dab5418dce3ca"}} -->
