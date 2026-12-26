STATUS: FAIL
Line: days world-history-i 50-52

I read d050.md, d051.md and d052.md in order, including the home and short routes, student pages, all referenced practice and exit rows, source sheets, cards, wrong answers and handbacks. All three days use the sources engine in recognizable substance. The visible checks have teacher moves, and the selected historical evidence supports the main explanations. The remaining hard faults concern protected individual time and the handling of identified errors. The section-level first-cut findings are not counted again.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d050.md:56-58,85 | FIRM | timing | ENGINES.md:54,99 and DEFAULTS.md:6 require 13 minutes of individual work. s04.md:54 reserves four minutes for each independent repair and five for application. These already consume 4 + 4 + 5 = 13 minutes. The teacher must additionally interrupt the class to read the catalog detail before P50h and collect the work. Even a four-second reading leaves less than 13 minutes alone on both routes. | Print the right-panel detail directly above P50h on side 2 and the equivalent source task, where it becomes part of independent reading. Remove the interruption. Have students close and stack the research sheets as the exit slips are distributed, accounting for collection within that transition. |
| d051.md:31,51,88 | FIRM | handoff | Section plan:35,41-42 and s04.md:63 require a class repair above one third and a small-group repair otherwise. The classroom branch and subsequent group select only error D. With 11 students claiming office was inherited and none claiming equal preparation, the named group is empty and those 11 are assigned the payment comparison. The final instruction about selection supplies a fact but does not route the required AH repair. | Count D and AH separately when sorting E50. If either exceeds ten, guide the applicable contrast with everyone. Otherwise meet the identified students using separate prompts about preparation and appointment. Include unresolved AH students in the first five minutes of independent work while the others annotate. |
| d052.md:31,53-55 | FIRM | handoff | Section plan:35,43-45 and s04.md:63 require the same threshold and guided repair for O, J and T. Only O can trigger the whole-class branch. J receives an underlining direction and T a judgment-identification direction. The follow-up group excludes T altogether. With 11 decoration-only answers and no date errors, nobody is assigned the required guided purpose contrast. | Sort O, J and T separately. Use the five-minute return for the applicable whole-class contrast when any exceeds ten, with parallel prompts for mixed errors. Otherwise guide the relevant students. Include unresolved T in the five-minute group, using a brushwork feature and the reader's purpose. Preserve the final 13 minutes alone. |
| d050.md:64 | SOFT | timing | The marking instruction says to mark three decisions separately and allow twenty seconds each. Read literally, 30 × 3 × 20 seconds = 30 minutes before the ticket sort. The header clearly budgets twenty seconds per sheet, or ten minutes. | Specify twenty seconds per sheet for all three marks together, plus ten minutes for the exit sort. |
| d050.md:76-81 | SOFT | lost | The home route does not explicitly carry the opening compelling question, and its directions for the right-panel detail do not give the parent the actual observation. | Open with P50i and supply the right-panel observation on the student's source task as proposed above. Keep the home total at 40 minutes. |
| d051.md:43,84,106 | SOFT | content | The available brushwork description gives the medium and format, with no actual observation about the spacing or shapes the teacher is asked to describe. Students can still make a supported argument using the landscape. | Add one verified, neutral brushwork observation from the credited example, or remove the instruction about spacing and explicitly ground the alternative inference in the handscroll and writing medium. |
| d052.md:129-131; sources-52.md:16 | SOFT | key | P52c asks for audience and purpose after the description has already identified a monastic community receiving guidance. The supporting feature still requires some interpretation, but the independent claim is unusually easy to reproduce. This is practice, and the separate E52 task remains available. | Describe a specific rule or its subject from the verified record without naming its intended audience. Retain the question asking who could use it, for what, and on what evidence. |

Counts: 3 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 50 | 1 | 2 |
| 51 | 1 | 1 |
| 52 | 1 | 1 |

**Data fixes for the lead:**

- In items.csv:395, change `s04-X52b` from `practice` to `exit` if the two-part half-slip can be made to fit. Retain the item ID, cultural functions, look-fors and wrong-answer links. Remove the duplicate detachable question from the student sheet when the generator prints both.
- In days.csv:53, retain the two existing goal phrases and replace their respective item lists with `s04-X52a` and `s04-X52b`. Preserve the actual unit assessment items on day 62.
- Verify the resulting half-slip before adopting that print change. If both answers require the separate box, the lead needs a supported way to classify the detached response as exit evidence without duplicating it. The present classroom directions do collect both answers, and handbacks.csv:136 already returns both. I have not counted a lost assessment.

**For the layer above:** Resolve the day 52 evidence classification above. `scripts/plan.py:521-530` permits same-unit assessment IDs but rejects a practice ID as daily exit evidence. Kit 21 voice.txt:12 requires the day's own items. The current trace cannot represent the collected second response under both rules. Keep the section's complete E52 requirement and the unit's A2 requirements intact.

**Checked / not checked:**

- **Day 50 engine.** Retrieval at lines 32-38, visible payment check and correction at 46-48, individual research work at 58, independent exit and next-day return at 62,93. The two guided research repairs have their required six minutes each. The individual-time interruption is reported above.
- **Day 51 engine.** Filial-piety retrieval at lines 31-33, all-page maker/date check and correction at 45-47, five minutes of group work followed by thirteen alone at 51, exit and return at 59,88. The receiving error branch needs the change above.
- **Day 52 engine.** Conquest retrieval at lines 31-33, all-page chronology check and correction at 47-49, five minutes of group work followed by thirteen alone at 53-55, paired exit collection and return at 63,92. Day 53:31,51 receives both pieces and provides the subsequent repair.
- **Class timing.** Day 50 totals 10 + 9 + 6 + 7 + 13 + 5 = 50 and 9 + 7 + 4 + 7 + 13 + 5 = 45. Day 51 totals 6 + 9 + 7 + 18 + 5 + 5 = 50, dropping Partners gives 45. Day 52 totals 6 + 10 + 7 + 18 + 4 + 5 = 50, and its short route totals 6 + 10 + 6 + 18 + 5 = 45. The first-cut defects are reported at section level.
- **One adult.** The paired turns occur concurrently across 15 pairs. Day 51 uses 2 × 1 + 3 = 5 minutes and day 52 uses 2 × 1 + 2 = 4 minutes. The whole-class checks are simultaneous paper marks followed by scans. The short two-minute scans allow up to four seconds per student before accounting for marking and correction. This is tight but does not establish impossibility. Each afternoon ticket sort is 30 × 20 seconds = 10 minutes. Preparation budgets are eight, eight and nine minutes. Home totals are 40, 38 and 39 minutes.
- **Safety and access.** No pupil is required to disclose personal circumstances, practice a religious rite, copy sacred material or handle cutting equipment. The teacher prepares the classroom cut pieces. The pages allow written participation, enlarged text and scribes.

**Question-by-question teaching and answer exposure**

| Item | Where taught | Where checked for the answer and conclusion |
|---|---|---|
| P50a, P50i | d011.md:39,53 and d050.md:32 | Opening descriptions, sources-50.md:12 and student lines 107-111. The model supplies an observation and tentative inference. The student still chooses a source check and considers authority. |
| P50b, P50f | d050.md:34,52 | Sources-50.md:14,20 and student lines 113-115,133-137. The second household case changes the evidence. |
| P50c | d023.md:37-38 and d050.md:38 | Route inset and student lines 117-119. The route supports tracing. A carrier must still be supplied. |
| P50d | d050.md:44 | Student lines 121-123 and sources-50.md:18. Identifying the payment words is the guided marking task itself. |
| P50e, P50g, P50h | d050.md:32,54,58 | Sources-50.md:14,20 and student lines 127-151. The observer and panel supply evidence. The inference and evidentiary limit remain the student's work. |
| X50a | d050.md:44-48 | Checked the market account, seller model, buyer replay, home directions and card-50.md:10. The new journey requires applying the difference in transport burden. |
| X50b | d050.md:40 | Checked the candidate explanation, market reading and card-50.md:10. The farmer's earnings problem is new. The student must connect it to preparation and appointment. |
| P51a | u02-1/jewish-confucian.md:26,30 and d018.md:38 | Student line 102 and the return directions. Respectful advice was taught on day 18. |
| P51b, P51c, P51d | d051.md:37-47 | Sources-51.md:10-16 and student lines 104-126. Maker/date identification is guided reading. The independent interpretation and question remain open. The brushwork evidence limitation is noted above. |
| X51a | d051.md:37,43,47,51 | Checked both practice works, debate note, partner exchange, home block and card-51.md:10. The reserved painting and later inscription require separating two makers and interpreting their contributions. |
| X51b | d051.md:39,108 | Checked the debate note, teacher explanation and card-51.md. The ideas are explicitly taught, and the readings are closed before the check. The earlier explanation is ordinary instruction. No completed response remains on the card. |
| P52a | d037.md:47 and u03-3/conquests.md:20,41-45 | Student line 113 and sources-52.md:14. Earlier accounts distinguish military conquest from administration. A new district requires a further kind of evidence. |
| P52b, P52d | d052.md:39,45-49 | Student lines 121-125,141 and sources-52.md:12. The dated events are supplied for reading. The causal limitation still needs a judgment. |
| P52c | d052.md:41,55,129 | Checked both versions of the monastic description and the item key. The audience is heavily cued, as reported above. |
| P52e | d052.md:37,115 | The guided question checks the newly explained relationship between military government and warrior service. |
| X52a | d052.md:37,115-119 | Checked the government description, both invasion accounts, home route and card-52.md:10. The invented clues require relating court duties to warrior command and interpreting both withdrawals. |
| X52b | d052.md:39-41,55,129 | Checked the temple chronology, brushwork description, detachable box and card-52.md:10. The new donation and counsel clues still require explaining worship, artistic work, devotion and instruction. |

- The cited historical sources and access limits are listed in the section report. No additional historical finding rests on memory.
- Both dayshape reports were clear for these days. The frame check passed. The scoped lesson check without browser printing returned zero failures for every day and piece. The Kit 21 day 52 failure is counted once in the section report.
- I did not verify rendered page dimensions, reverse-side registration, physical cutting, or classroom completion times. I did not run a separate blind key read.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:world-history-i:50": {"courses/world-history-i/u04-1/d050.md": "47c2113fb74b32f7"}, "day:world-history-i:51": {"courses/world-history-i/u04-1/d051.md": "f03a9561823e8d10"}, "day:world-history-i:52": {"courses/world-history-i/u04-1/d052.md": "e447f1f4fd758c6b"}} -->
