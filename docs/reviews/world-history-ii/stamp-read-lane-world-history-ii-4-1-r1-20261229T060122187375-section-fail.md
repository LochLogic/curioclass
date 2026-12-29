STATUS: FAIL
Line: section world-history-ii 4.1

## Reader: clock (its own verdict: fail)

I read the section plan, all nine supporting pieces, both day pages, the unit plan and the relevant course rules and CSV rows. For one teacher and 30 students, the section needs two timing repairs. Day 43 cannot fit its retrieval checks into the Warm-up, and day 44 leaves students outside the retry group with too little work. Both problems survive the 45-minute schedule.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-1.md:70`, `d043.md:35-39` | FIRM | timing | The eight-minute Warm-up holds 480 seconds. The five-minute return and repair uses 300. Checking 30 relative-power arrows takes at least 30 × 3 = 90 seconds. Reading the 30 written causal links to determine the retrieval group takes at least 30 × 5 = 150 seconds. These alone total 540 seconds, before the unification prompt, writing and tally. The day allows one and two seconds per check respectively. The unit plan at `s04.md:50` requires recording the retrieval before modeling. Dropping the factory comparison leaves this overrun unchanged. | Give the Warm-up 11 minutes and Together six minutes on both paths. Keep five minutes for the return and repair, one for the opening thought, 30 seconds for the neighbor prompt and mark, 90 seconds to scan arrows while students write the shipping response, and three minutes to read links and tally while students sketch and explain their proposed chain. In Together use three minutes for the question, source review and account, two for the marks and one for feedback. Retain the ten-minute Teach, 13-minute On your own and five-minute exit. |
| `u04-1.md:94`, `d044.md:53`, `sources-44.md:14-16` | FIRM | one-adult | The teacher spends 300 seconds with the E43 retry group. Everyone else has a ten-word proposal and five previously sorted statements. Even allowing 60 seconds to reread both, 30 to underline the two actions and 45 per connection gives 60 + 30 + 90 = 180 seconds. A quick writer has at least 120 seconds with no further assignment. The 14-minute route task explicitly starts afterward. Dropping Partners changes nothing here. | During the five minutes, have the other writers spend one minute marking the proposal, two connecting its actions to the strips and two writing which pressure could remain and why. Have the retry group read the proposal in the last 30 seconds of its five minutes. Keep the subsequent 14 minutes intact. |
| `u04-1.md:71`, `d043.md:43-45` | SOFT | timing | The many-miss branch calls for ten minutes of guided tracing inside a ten-minute Teach that also opens with modeling and ends with comparison and correction. It fits if those actions are part of the guided ten minutes. The current wording leaves their placement ambiguous. | Specify two minutes modeling, three tracing, three removing and restoring a route, and two comparing and correcting. On the smaller-group branch, have the other students sketch, test and compare both networks for the same interval. |

Counts: 2 FIRM, 1 SOFT.

Data fixes for the lead: None for the section timing changes. Keep `handbacks.csv:65-67` at five minutes per listed repair or retry.

For the layer above: None. The unit's ten-minute guided retrieval requirement and the course's 13-minute independent-work floor can both be retained.

For the layers below: Apply the two FIRM repairs to the corresponding day blocks. Day 44 also needs the decision-cell scan repaired as detailed in the days report. The materials records need the corrections below.

Checked / not checked:

- Checked the 50-minute and 45-minute schedules, the two home schedules, desk and paper arrangements, repair branches, access alternatives, preparation, collection and marking.
- Checked the relevant course shape with `python -X utf8 scripts/dayshape.py shape --course world-history-ii`. The course meets daily. The shorter school-year route combines neither day.
- The timing estimates are a desk walkthrough using the brief's minimum inspection times. They are untested with a class.
- Mechanical gates, question quality, historical verification and handoff content were outside this reader's assigned scope. No outside sources or memory-derived historical claims were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all nine supporting pieces, the unit plan, the relevant course rules and the associated data rows. The historical inquiry is sound, and E43 requires a genuine inference. Four faults prevent a pass. Two practice answers appear on the sheets before students attempt them, the plan supplies the answer to a sorting question, and E44 lacks evidence of a second enduring condition.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `sources-43.md:20-22`, `items.csv:342` | FIRM | key | **s04-P43w.** Wilson's proposal immediately above the question says to reduce arms. The key accepts reducing arms competition as a complete first thought. A student can copy the proposal without considering the locator. This breaks `lessons.txt:37,52`. | Keep the two sources visible. Ask, “What would a peace have to change, and what problem on the locator might remain afterward?” Accept any defensible pairing. Keep the response ungraded. |
| `sources-43.md:24,30`, `items.csv:343` | FIRM | key | **s04-P43a.** The shipping account gives the trading connections, infected hosts and movement immediately above the retrieval question. Day 43:39 calls for an answer from memory before opening that account, but the same sheet was already needed for P43w. The account supplies the mechanism being retrieved. The stem also omits the explicit second question required by `s04.md:50` and `u04-1.md:70`. | Remove the shipping account from the initial student sheet. Put it in the teacher's Teach instructions for release after retrieval, including the home instructions. Ask, “(a) How could trade routes, hosts and movement spread the Black Death beyond one outbreak? (b) Why would one outbreak alone fail to explain its reach?” |
| `u04-1.md:93` | FIRM | key | **s04-P44a.** The plan directs the teacher to name the assassination as the trigger before students mark the event that changed the timing. This supplies the answer to the same question, contrary to `lessons.txt:41-42`. The actual day at `d044.md:49` correctly postpones confirmation. | Model the distinction on the invented pledge. Have everyone sort and mark the historical strips, scan the marks, then identify the assassination and correct misclassifications. Match the day page's sequence. |
| `e44.md:12-14`, `u04-1.md:29-33`, `items.csv:305` | FIRM | content | **s04-X44.** The ticket requires two lasting conditions. Its only explicit precrisis condition is the German and Austro-Hungarian alliance. The July assurances and Russian preparations are actions during the crisis. Neither record establishes the earlier military planning used by the sample answer. With practice closed, the ticket cannot independently support the distinction the key expects. This breaks `s04.md:109,114` and `ledger.csv:2294`. | Add an uncategorized dated fact to the timeline, such as “In 1905 German planners set out a schedule for attacking France and then shifting forces east against Russia.” Retain the later actions. Credit [Oliver Stein, Pre-war Military Planning (Germany)](https://encyclopedia.1914-1918-online.net/wp-content/uploads/2023/01/ams/959509/pdf/1914-1918-Online-pre-war_military_planning_germany-2021-03-03.pdf), section 5, which also explains subsequent revisions. Update the sample to connect the earlier schedule to the risk of hurried decisions without claiming that it dictated them. |
| `sources-43.md:12-18`, `u04-1.md:74` | SOFT | content | The locator accurately identifies groupings, but the planned comparison asks what it shows about promised help. It supplies no differences in commitments. Britain had no general treaty obligation to fight for France, as the [Canadian account](https://www.canada.ca/en/news/archive/2014/08/canada-beginning-first-world-war.html) explains. | Add a short note that membership alone does not establish what help was promised. Ask students to identify a grouping and one thing its labels cannot establish. |
| `sources-43.md:26`, `u04-1.md:73` | SOFT | key | The account explicitly says fleet building sharpened rivalry. Students can underline that sentence for the guided check. The requested justification still leaves some reasoning, but the mark alone reveals little. | State the fleet-building fact neutrally. Ask students to underline an action and explain how another government might respond to it. |

**Counts:** 4 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s04-P43w`, replace `stem` as above. Set `answer` and `steps` to accept a proposed change and a supported remaining difficulty. Replace the passing sample with “Reducing weapons could ease arms competition, but governments might still take opposing sides in a dispute.”
- `items.csv`, `s04-P43a`, replace `stem` with the two-part question above. Retain the two existing reasoning requirements.
- `items.csv`, `s04-X44`, retain the stem. Replace the passing sample with “The Sarajevo assassination started the immediate crisis. I rank alliance backing first because German assurances encouraged Vienna to risk a confrontation over its demands. Earlier deployment schedules came second because they increased pressure to act quickly once governments began preparing forces.”
- `sources.csv`, add `44A`, document, *Pre-war Military Planning (Germany)*, Oliver Stein, March 3, 2021, [International Encyclopedia of the First World War](https://encyclopedia.1914-1918-online.net/wp-content/uploads/2023/01/ams/959509/pdf/1914-1918-Online-pre-war_military_planning_germany-2021-03-03.pdf), paraphrase only, grade 10 with context, day 44, use `exit`, checked December 28, 2026. Note the 1905 planning memorandum and its later revisions. Add `44A` to the section 4.1 evidence row in `source-map.csv:124`.
- Increment the versions of changed items and their corresponding day pages under `LESSON-DAY.md:320-321`.

**For the layer above:** none. The unit plan permits all four repairs without reducing the historical reasoning it requires.

**For the layers below:** Day 43's independent-work key and day 44's mill question, pledge retry and independent-work key need the corrections in the days report. Keep the answer-release changes consistent across classroom and home instructions.

**Checked / not checked:**

- Checked the question sequence, source sheets, evidence slips, private keys, family question, record sheet, printed tables, section teaching order and relevant CSV rows.
- Checked the historical claims against [Government of Canada, Canada and the Beginning of the First World War](https://www.canada.ca/en/news/archive/2014/08/canada-beginning-first-world-war.html), [Wilson's Fourteen Points](https://www.archives.gov/milestone-documents/president-woodrow-wilsons-14-points) and [Swedish History Museum, The Black Death](https://historiska.se/en/explore-history/history-hub/the-black-death/).
- The cited [Imperial War Museums account](https://www.iwm.org.uk/history/how-the-world-went-to-war-in-1914) and [Rankin and Weise source PDF](https://dc.etsu.edu/cgi/viewcontent.cgi?article=1012&context=etsu-oer) were inaccessible through the web tool. Their exact wording remains unverified. Independent checks used [July Crisis 1914](https://encyclopedia.1914-1918-online.net/wp-content/uploads/2023/01/ams/959198/pdf/1914-1918-Online-july_crisis_1914-2017-01-06.pdf), [The Way to War](https://encyclopedia.1914-1918-online.net/wp-content/uploads/2023/01/ams/959200/pdf/1914-1918-Online-the_way_to_war-2014-10-08.pdf) and [Alliance System 1914](https://encyclopedia.1914-1918-online.net/article/alliance-system-1914/?format=pdf).
- Anticipated misconceptions are from memory, as identified in the plan. No historical finding rests solely on memory.
- Mechanical checks, minutes and handoffs were left to the other readers under the narrowed assignment. No rendered output inspected.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine non-day pieces, the unit plan, the relevant course rules and ledger rows, and the neighboring handoffs. The section preserves the two exit goals and separates their evidence, but it loses a required practice task, changes the carried timeline model, and leaves several paper and feedback promises inconsistent. It is not ready for the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-1.md:35,95` | FIRM | lost | `s04.md:137` requires students to sort causes and then rank them in pairs. The section instead directs partners to challenge one link and explicitly saves ranking for the independent slip. Day 44 follows that direction. The promised practice in defending a relative judgment disappears. | Give partners two enduring pressures from the practice strips. Have each rank them against a stated criterion and challenge the other's causal reason. Keep the ultimatum account, second timeline and judgment using both records exclusively for E44. Amend the shared shape and day 44 Partners accordingly. Preserve a brief individual ranking of practice pressures on the short path. |
| `sources-43.md:28` | FIRM | content | `u04-1.md:47` and `ledger.csv:507` specify a parallel timeline with one scale and one lane **for each place**. The sheet assigns one lane to power and another to arms. A student following the sheet organizes the evidence by topic instead of place. | Keep the common 1871 and 1914 endpoints. Label the lanes Britain and Germany, and have students place the supplied power and fleet developments in the appropriate lanes. Keep the choice fork available on the resulting chain. |
| `items.csv:343`, `sources-43.md:30`, `key-43.md:14` | FIRM | lost | `s04.md:50` and `u04-1.md:70` require students to explain both how connected causes spread the Black Death and why one outbreak cannot explain its reach, before modeling. P43a asks only how spread could occur. The key still expects the second explanation. | Append “Why does one outbreak alone fail to explain its full reach?” to `s04-P43a`. Keep the two existing answer features and have the teacher record both before modeling. |
| `materials.csv:111–112,126,128` | FIRM | handoff | Four `used_days` entries omit actual receiving days. E43 and its evidence return on day 44, and E44 and its evidence return on day 45. Both receiving pages explicitly reopen the preceding practice sheet (`d044.md:33–37`, `d045.md:33–37`). The ledger lists neither return for the evidence sheets and omits both practice-sheet revisits. | Set E43 to `43 44`, E44 to `44 45`, Pressures across Europe to `43 44 56`, and Timing and reach to `44 45`. Name the returned sheets in the receiving materials lines. |
| `handbacks.csv:67,79` | FIRM | handoff | `s04.md:20`, `u04-1.md:53` and `opener.md:10` save the opening response for day 56. `u04-5.md:259` receives it in the two-minute Warm-up. The only row naming `s04-P43w` routes it to day 44. The day 55 row mentions the opening response only in its note and assigns five minutes to On your own. The ledger gives no day 43 to 56 return matching the plan. | Add a day 43 to 56 row for `s04-P43w` in the two-minute Warm-up, identifying the saved, ungraded response in the numbered folder. Keep the day 44 revisit. Separate the day 55 repair from this return in the existing note. |
| `record.md:8–62` | FIRM | lost | `LESSON-DAY.md:244–246` requires a one-page quick class record when the full record is more than a class list. This record tracks an individual student's features, letters, cues and assessment components. No quick class record is supplied. Its header also lacks the `stretch` value the record generator uses to select exit columns (`lesson.py:3760–3780`). | Supply the one-page class list with 30 student rows and one column per unit exit, using the prescribed quick marks. Retain the detailed individual record and tell the teacher which record to use. Register the additional sheet in materials. |
| `u04-1.md:39,71` | SOFT | other | The section uses “more than ten of thirty” where `UNIT-PLAN.md:114` specifies more than a third of the class. The day pages already use the proportional rule. | Use “more than a third of the class” in both section lines. |

Counts: 6 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv:343`, `s04-P43a`, append the second question above to `stem`, retain both answer features and increment `version`.
- Add a practice item for the day 44 ranking against the practice strips, with a supported ranking and causal reason in its key.
- `materials.csv:111,112,126,128`, update `used_days` to the four values above. Add the quick record as a room copy made on day 43 and used on the unit's exit days.
- `handbacks.csv`, add `43,56,s04-P43w,Warm-up,2,,Reopen the saved ungraded opening response with E55 in the numbered folder.` Remove the opening-response reference from row 79's independent repair note.

For the layer above:

- `s04.md:39` says no last-day lesson or Tomorrow line exists. Day 42 now exists and specifies the incoming repairs and retry at `d042.md:102–108`. Replace the obsolete statement with that handoff.
- `scope-and-sequence.md:188` requires shorter source excerpts for the 45-minute route. Identify the retained excerpts for these two days when reconciling the short route. Neither section plan identifies them.
- `DEFAULTS.md:7` and `u04-1.md:110` promise at least 12-point student print. The shared grade 9 to 12 blank-sheet renderer sets 11 points at `scripts/lesson.py:3722–3727`. The lead should reconcile that shared setting with the course requirement. Actual printed output was not checked.

For the layers below:

- Restore the paired ranking and correct the timeline and retrieval task as specified above. The separate day report identifies the remaining delivery and handoff faults.

Checked / not checked:

- Checked all section pieces, both exit reservations, practice references, error A, the incoming course response, the outgoing section 4.2 repair and the planned day 56 return.
- Both verbose day-shape reports found no fault in section 4.1. Eight plan findings concern other sections.
- `lesson.py check` stopped because the sandbox has no usable temporary directory. Direct read-only `check_piece` checks returned no failures for all nine pieces. `frame.py check world-history-ii` returned zero failures.
- Day 56 has a receiving plan but no written day page in the checkout at the time of this read.
- The assignment was limited to promises between pages. Historical source verification, independent question solving, rendering and classroom timing belong to the other reads. No finding rests on outside material or memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:4.1": {"courses/world-history-ii/u04-1/e43.md": "4cc4c987633ee869", "courses/world-history-ii/u04-1/e44.md": "9bc81e88eff2301e", "courses/world-history-ii/u04-1/family.md": "183213e590222c44", "courses/world-history-ii/u04-1/key-43.md": "ca38a6f78a40d0f5", "courses/world-history-ii/u04-1/key-44.md": "9ef1f22857c13cf3", "courses/world-history-ii/u04-1/opener.md": "cc247f3c7bd5804c", "courses/world-history-ii/u04-1/record.md": "e988431ea565840e", "courses/world-history-ii/u04-1/sources-43.md": "96df03ff3d647d17", "courses/world-history-ii/u04-1/sources-44.md": "593c383b6dc7f6ec", "docs/courses/world-history-ii/u04-1.md": "0dd0af24c8f22f58"}} -->
