STATUS: FAIL
Line: days world-history-ii 83-88

## Reader: clock (its own verdict: fail)

I read days 83 through 88 in order, including the student directions, teaching alternatives, home routes, preparation, marking, supervised retries and the work assigned while the teacher is occupied. I found three additional hard timing faults. The shared day 85 feedback and day 87 marking faults are counted only in the section report. The remaining observations concern tight transitions, independent work and materials.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d083.md:33-35`, `d084.md:33-35` | FIRM | timing | Both seven-minute openings allocate 60 seconds for distribution, 120 for contrasting, 120 for revision, 15 for reading the retrieval question, 45 for answering and 60 for checking. That totals all 420 seconds. Day 83 separately requires reading the final Context paragraph and day 84 separately requires reading yesterday's evidence. Neither reading has seconds left. Even ten seconds produces 430 seconds. Both shortened routes retain the opening. | Explicitly include the evidence reading inside the two-minute contrast, as day 85 does. Allocate 20 seconds to read and 100 to explain the contrast. Keep both revision minutes and both retrieval minutes. |
| `d088.md:26` | FIRM | timing | The four preparation minutes after copying must cover stacking, separating incomplete work, posting topics, comparing Follow-up with assessment gaps and marking individual passages. Even one front and one reverse assignment per student means checking two records and locating two selections. Four single-mark glances × 3 seconds × 30 = 360 seconds against 240, before stacking, turning sheets or posting. The five-selection route takes longer still. This affects both schedules. | Raise `prep_min` to 24 and add `prep_why`. Keep six minutes for copying and four for stacking and setup. Allow 14 minutes for checking records and marking the selected passages. At five selections plus two record checks per student, 30 × 7 × 3 = 630 seconds, leaving 210 seconds for turning, marking and separating papers. Update the section plan's day 88 preparation allowance too. |
| `d088.md:32-38`, `docs/courses/world-history-ii/u06-4.md:273` | FIRM | one-adult | The opening uses 180 seconds before the scan and reserves 30 seconds for redirection, leaving 90 seconds. The section requires checking each choice against its written cue. Three seconds covers one mark. Even allowing just two glances per student gives 30 × 6 = 180 seconds. The opening needs 180 + 180 + 30 = 390 seconds against 300, before movement. Both schedules retain this step. | Place the anonymous categories on the board before class and distribute the private folders from prepared row stacks. Use 45 seconds for return, warning and prompt, 45 for the written source test, 15 for marking the priority beside its cue, 180 for the two-mark comparison and 15 for a common correction or private signals. Keep the evidence-location task running during the scan. |
| `d083.md:16,71`, `d084.md:16,71`, `d085.md:16,73`, `d087.md:15,46`, `d088.md:15,26` | SOFT | other | These days name a board, including the day 87 date display and day 88 topic display. The existing board entries in `materials.csv:171,213` cover earlier days only. The board is named on the day pages and a usable classroom substitute exists, so this is a materials-record discrepancy rather than a demonstrated inability to run. | Extend the existing coverable-board row to days 83, 84, 85, 87 and 88. Include the date display, anonymous topics and the requirement to cover practice before the checks. |
| `d086.md:41-45` | SOFT | timing | The first Together part uses exactly 10 + 15 + 30 × 3 + 5 = 120 seconds. Five seconds allows a collective redirect. On the smaller-miss branch, ten individual redirects would have only half a second each if delayed until the end. | State that the teacher points to the operative clause at each missed paper during the scan. Reserve the final five seconds for the common redirect. |
| `d086.md:57` | SOFT | timing | The 30 link checks take all 300 seconds of the stated final five writing minutes. The same paragraph gives the final 30 seconds to filing and covering displays. The circuit fits if the five writing minutes end before filing, but the start signal is unclear. | Specify 150 seconds to begin drafting, 300 seconds for continuing writing and the teacher's circuit, then 30 seconds to file and cover. Preserve the eight-minute block. |
| `d087.md:54` | SOFT | one-adult | Matching 30 sets at eight seconds each legitimately occupies the teacher for four minutes. Students have already surrendered the evidence and writing. Silent reflection on a difficult source has no second prompt for someone who recalls the difficulty immediately. | Give four successive mental tasks from memory, one minute each. Recall the source, identify a claim it supported, identify a limit and formulate a question for later feedback. Keep all assessment papers collected. |
| `d088.md:42,68,129-130` | SOFT | one-adult | The incomplete-work route assigns five minutes each to separating the wage claim from evidence, testing another explanation and writing a limit. The final task can be a single short sentence. Faster writers have little direction for the remainder of that round while the teacher is coaching another group. | Add a second step to each five-minute notebook task. Have writers identify a missing record, explain what it could establish and revise the original inference accordingly. Keep the independent cases and assessment feedback closed. |
| `d088.md:42-60,68` | SOFT | timing | The no-copy route says to dictate assigned passages. The teacher is also assigned to three consecutive five-minute groups. The page gives no sequence for supplying different front records to the other groups while coaching the first one. The printed route avoids this problem. | For the no-copy route, prepare covered board panels for the four front records and the separate rechecks. Allow advance preparation time for those panels. Reveal the fronts before coaching and the assigned recheck records only after the old work closes. |

Counts: 3 FIRM, 6 SOFT. Repeated findings are counted once.

| Day | FIRM | SOFT |
|---|---:|---:|
| 83 | 1 | 1 |
| 84 | 0 | 0 |
| 85 | 0 | 0 |
| 86 | 0 | 2 |
| 87 | 0 | 1 |
| 88 | 2 | 2 |

The opening finding on day 83 also applies to day 84. The materials finding on day 83 also applies to days 84, 85, 87 and 88. The section report separately counts the day 85 and day 87 shared faults.

Data fixes for the lead: In `data/plans/world-history-ii/materials.csv:213`, change `used_days` for `Coverable board and writing implement` from `61 62 63` to `61 62 63 83 84 85 87 88`. Append to `note` the sentence “Use for practice, the day 87 event date and day 88 anonymous topics. Cover practice before independent checks.” No change to the assessment or response minutes in `days.csv`.

For the layer above: The section plan's day 85 parts and day 87 marking budget require the changes in the section report. Change `u06-4.md:265` to `prep_min: 24` and add `prep_why: Check individual follow-up and assessment gaps, mark assigned passages and separate incomplete returns.`

Checked / not checked:

- Walked each classroom block on the full and shortened schedules, including distribution, returns, individual scans, movement, filing, collection and the rest of the class during teacher work.
- Checked both small-group and whole-class repair branches, secondary written cues, incomplete assessments, the unmatched portfolio writer, and supervised work before days 87 and 89.
- Confirmed the nominal classroom totals. Days 83 to 85 run 50 minutes or 45 without Partners. Day 86 uses 7 + 5 supervised + 38 minutes. Day 87 retains 50 minutes. Day 88 uses 20 + 5 supervised + 25 minutes.
- Checked the home totals of 39, 39, 39, 40, 50 and 40 minutes respectively. No separate home timing failure found.
- Checked the named source and assessment files, earlier saved readings, individual record, relevant ledger rows and materials. All referenced file paths tested existed. No physical safety fault found in the assigned scope.
- Read the course shape. Left the mechanical checks and the other readers' question and hand-off assignments outside this report. No classroom trial or physical printing was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 83 through 88 in order, including their home versions, assigned retries, alternative cases, independent work and assessment materials. I solved the questions against the available student evidence, compared the results with the keys and traced the teaching in this unit and earlier lessons. Seven additional FIRM findings stand. The five daily exits themselves provide defensible transfer questions. The principal problems are extra requirements in practice keys and answers exposed during independent rechecks.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d083.md:43,111, items.csv:709 | FIRM | key | P83a asks who might appear under more than one heading. Its `steps` require the British Indian soldier example and the instruction to count the person once. A student identifying a civilian political opponent under two descriptions answers the question correctly using `sources-83.md:20`. The question does not require that particular soldier or a counting instruction. This breaks lessons.txt rule 41. | Ask “Give one person who could fit two headings. Name both headings. How should that person enter a combined death count?” Require any supported overlap and counting the person once. Keep the soldier as an example. |
| d083.md:55, items.csv:707 | FIRM | key | P83y asks students to test whether the bombings started tension at Potsdam. The conference ended August 2 and the first bombing occurred August 6. That chronology refutes the claim completely. The key additionally requires the dispute over Poland. The stem does not ask for an example of prior disagreement. The [Potsdam conference history](https://history.state.gov/milestones/1937-1945/potsdam-conf) supports the dates and the dispute. | Add “Name one dispute already under discussion there.” Accept Poland or another evidenced pre-bombing disagreement. Retain the chronology requirement. |
| d083.md:33,55-57, items.csv:713 | FIRM | key | The Poland branch of P83s repeats the answer just supplied. Warm-up reads Context’s final paragraph and contrasts nuclear pressure with the earlier Poland dispute. Line 55 again contrasts earlier tension with new pressure. Line 57 then asks for that distinction and requires precisely those two points. Closing notebooks does not remove the spoken answer. This breaks lessons.txt rules 1, 29 and 46. | Give a new inference to test. For example, “An editor removes the nuclear issue because the Poland dispute came first. Does the earlier date justify the omission? Explain what the dates establish and what they leave open.” Require the distinction between disproving an original cause and ruling out later influence. Keep the Hiroshima alternative. |
| d084.md:55, items.csv:715 | FIRM | key | P84r reports a power loss and transfer to another clinic. The key requires an actual interruption of care. The record establishes disruption at the first clinic and movement of patients. It leaves open whether treatment continued during or immediately after transfer. A student making that careful distinction can miss the required answer. | Require “The first clinic lost power and patients moved. The note supplies no death count and does not establish whether care continued without a break.” Accept a possible interruption as an inference. |
| d084.md:57,119, items.csv:718 | FIRM | key | P84b asks for one change in Europe and a qualification about support. Its `steps` require the particular inference that free provision could ease postwar financial strain. A student explaining that legislation provided for a free health service in England and Wales while leaving individual voters’ views unknown has answered both demands. The [parliamentary account](https://www.parliament.uk/about/living-heritage/transformingsociety/livinglearning/coll-9-health1/health-01/) supports that answer. | Require identification and explanation of the legislative change and a supported limit on what it proves about public opinion. Put reduced financial strain under `Extra, never required` or explicitly ask for a possible household effect. |
| d088.md:44,48,56,116,127, sources-88.md:15,40-44 | FIRM | key | Two independent rechecks have their answers on the reverse of the same sheet. The front expressly pairs Yalta in February with Truman’s April succession. The reverse asks which later conference preceded that change. The front also prints “Nuremberg Principles, 1950” before the reverse date match. Line 48 acknowledges the latter problem and directs the teacher to keep the passage folded away. Lessons.txt rule 38 expressly rejects a printed answer kept covered. These are the same chronology and date associations being rechecked. | Remove the dated Principles passage from the student front and give it separately after rechecking. For succession, retain the front correction but replace the reverse identification question with a fresh inference, such as testing an attribution of the April San Francisco preparations to Truman against the earlier invitation and succession chronology. Require an explanation of planning versus later participation. Keep the matching banks independent. |
| d088.md:56,68,130, sources-88.md:13, items.csv:738,757 | FIRM | key | The invented island record asks whether the allies’ aims and results were identical. It gives two different aims and one joint territorial result. It supplies no separate result for each ally. The key instead requires the student to explain how an opposing fleet limits the gain. A student can correctly disprove identical aims and identify the lack of evidence about separate outcomes without answering the unasked military-limit question. This affects the war recheck and the incomplete-work route. | Replace the last sentence of the island record with “How did the allies’ aims differ despite the joint order? What did taking the island achieve, and what could the opposing fleet still prevent?” Require the assigned component only. Repeat that distinction in the incomplete-work direction. |
| d088.md:32,130, items.csv:735,757 | SOFT | content | The incomplete-work sequence asks for another explanation of output. The wage report gives no production trend and makes no causal claim about output. A student can propose a possibility, but has little basis for testing it. | Add an invented increase in output and a director’s claim that the raise caused it. Ask what other evidence could distinguish that claim from an equipment change. Keep employee approval as a separate inference. |

Counts: 7 FIRM, 1 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 83 | 3 | 0 |
| 84 | 2 | 0 |
| 85 | 0 | 0 |
| 86 | 0 | 0 |
| 87 | 0 | 0 |
| 88 | 2 | 1 |
| **Total** | **7** | **1** |

The section-level findings affecting days 85 and 87 are counted in the section report only.

Data fixes for the lead:

- `items.csv`, `s06-P83a`: change `stem`, `answer`, `steps` and passing `samples` to accept any evidenced overlap and require counting once under the revised question.
- `s06-P83y`: append the prior-dispute demand to `stem`. Broaden `steps` to accept an evidenced dispute alongside the date comparison.
- `s06-P83s`: replace the Poland branch of `stem`, `answer`, `steps` and passing `samples` with the editorial-omission test above. Preserve the Hiroshima branch.
- `s06-P84r`: change `answer`, `steps` and passing `samples` to distinguish the documented transfer from uncertain continuity of care.
- `s06-P84b`: replace the required financial inference in `steps` with the legislative change and the limit on public-support evidence. Retain financial relief as an optional example.
- `s06-P88c`: revise the conference answer and criterion to test preparation versus later participation. Make the island criterion explicitly distinguish different aims from limits on territorial control.
- `s06-P88n`: state the distinct aims and military-limit requirements explicitly. If adopting the SOFT fix, update `s06-P88w`, `s06-P88n` and the fictional wage-report entry in `ledger.csv` together.
- Raise affected item and day versions. No new historical source or error letter is needed for these fixes.

For the layer above: none beyond the section report.

Checked / not checked:

- Checked every section item row and its applicable wrong-answer rows, including home questions, written cues, the unmatched writer’s task, incomplete-work alternatives and supervised retries. Checked the assessment record against the portfolio and sitting keys.
- Traced battle and diplomacy teaching to days 73, 74 and 76, persecution and resistance to days 77 through 80, atomic decision and interpretation to days 81 and 82, and consequences and civic judgments to days 83 through 86.
- Checked casualty evidence against [Hiroshima city](https://www.city.hiroshima.lg.jp/english/peace/1029920/1009857.html), [Nagasaki’s museum record](https://nagasaki-bunkanet.jp/institution/%E9%95%B7%E5%B4%8E%E5%8E%9F%E7%88%86%E8%B3%87%E6%96%99%E9%A4%A8/), [the Pacific war museum](https://www.pacificwarmuseum.org/learn/articles/the-enduring-impact-of-world-war-ii), [the Australian War Memorial](https://www.awm.gov.au/visit/exhibitions/stolenyears/ww2/japan/burmathai) and [displaced persons history](https://encyclopedia.ushmm.org/content/en/article/displaced-persons).
- Checked reform, power and justice evidence against [the 1945 election declaration](https://sourcebooks.fordham.edu/Mod/1945labour-letsusface.asp), [decolonization history](https://history.state.gov/milestones/1945-1952/asia-and-africa), [Lend-Lease](https://history.state.gov/milestones/1937-1945/lend-lease), [the United Nations Charter](https://www.archives.gov/milestone-documents/united-nations-charter), [postwar trials](https://encyclopedia.ushmm.org/content/en/question/how-did-postwar-trials-shape-approaches-to-international-justice) and [the Nuremberg Principles](https://legal.un.org/ilc/texts/instruments/english/draft_articles/7_1_1950.pdf).
- Checked sensitive historical distinctions against [the Holocaust overview](https://encyclopedia.ushmm.org/content/en/article/introduction-to-the-holocaust), [antisemitism history](https://encyclopedia.ushmm.org/content/en/article/antisemitism), [Paragraph 175](https://encyclopedia.ushmm.org/content/en/article/paragraph-175-and-the-nazi-campaign-against-homosexuality), [Marhoefer’s lecture abstract](https://history.washington.edu/news/2019/05/07/lecture-transgender-identities-and-police-nazi-germany-dr-laurie-marhoefer) and [Meed’s archive record](https://encyclopedia.ushmm.org/content/en/oral-history/vladka-fagele-peltel-meed-describes-reactions-after-the-warsaw-ghetto-uprising).
- Checked the parallel records against [Fontheim’s interview](https://germanhistorydocs.org/en/weimar-germany-1918-1933/jewish-life-in-weimar-germany-oral-history-interview-with-ernest-fontheim-excerpt-1997), [Otto Frank’s biography](https://www.annefrank.org/en/anne-frank/main-characters/otto-frank/), [the Tehran declarations](https://avalon.law.yale.edu/wwii/tehran.asp), [the Soviet declaration](https://avalon.law.yale.edu/wwii/s4.asp), [Taniguchi’s account](https://www.icanw.org/a_survivor_and_advocate), [Nihon Hidankyo’s statement](https://docs-library.unoda.org/Treaty_on_the_Prohibition_of_Nuclear_Weapons_-ThirdMeeting_of_States_Parties_%282025%29/NH_-_Hamasumi-MSP3-HighLevel-EN.pdf) and [Truman’s September 1949 statement](https://www.trumanlibrary.gov/library/public-papers/216/statement-president-announcing-first-atomic-explosion-ussr).
- Used repository source rows and earlier teaching records for remaining background details. Did not independently reopen every external background reference or render the print pages. No finding rests on memory.
- Mechanical checks, timing and hand-offs were left to the assigned readers. No unsafe student question found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 83 through 88 in order, followed the previous section’s exit and saved readings into day 83, and traced the section’s tickets, written feedback, portfolio, sitting, repairs and supervised returns. The ordinary classroom sequence carries most of the promised work. Three additional hard faults remain in the planned questioning, paper returns and home repair route. The two day-level consequences of section findings are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d085.md:43,47-53` | FIRM | lost | `u06-4.md:283` explicitly promises the day 85 teaching question “Whose conduct could a tribunal reach?” The planned question at line 43, `s06-P85e`, asks students to narrow an enforcement question. The guided question `s06-P85a` tests an orders defense. Neither asks the promised jurisdiction question. E85 is the reserved independent judgment and cannot substitute for the missing teaching turn. | Include the jurisdiction question in the existing civic discussion using a general tribunal mandate and an official subject to it. Put the question and its expected distinction in the practice ledger and on the student page. Keep the E85 roster, excluded conduct comparison and acquittals unseen. |
| `d086.md:57,59,97`; `d087.md:32-34`; `d088.md:32` | FIRM | handoff | Day 86 files the notebooks, collects and checks numbered retry papers, and promises after-class review of the argument. The later pages and `handbacks.csv:116,119-120` account for E86, the revised portfolio and the sitting. They never identify when the reviewed notebook argument and collected retry papers reach their writers again. The requirement that each collected or marked paper have a receiving day and minute is unmet. | File the reviewed notebook and checked retry paper in each numbered folder after day 86. Explicitly return both, closed, with the other papers in the first minute of day 88 feedback. Keep them closed until the independent recheck is over. Record the return in both day pages and the handback ledger. |
| `d088.md:56-58,72-81`; `sources-88.md:29-46` | FIRM | handoff | The classroom route supplies four additional fictional variations orally through `s06-P88j`. These cover gaps such as displacement, damaged-state military reach and the canceled constitutional appeal. The home route directs the adult to release a matching passage from New evidence. Those variations are absent from that sheet and the home instructions. A writer assigned W, for example, has no corresponding military-reach case to release. This breaks the assigned parallel recheck promised at `u06-4.md:90,137,295`. | Put the four additional variations in an individually releasable portion of New evidence, or give the adult the variations through a home-accessible item and identify which cue uses each. Keep the criterion cue answer-free. Preserve the ten-minute independent retry and withhold unassigned passages. |
| `d086.md:77-81` | SOFT | handoff | The home argument calls for “three saved records” without naming them. The classroom directions at line 57 identify Two theaters, Actions in Warsaw and beyond and A court’s authority. The home reader must reconstruct the set from earlier days even though Records supplies abbreviated versions. | Name the three saved readings in the home Swap line. Identify Conference comparison separately as preparation only and keep it closed during drafting. |
| `d088.md:58`; `items.csv:750` | SOFT | handoff | The fictional damaged power stationing troops overseas closely repeats the W exercise from day 85. Day 88 additionally requires historical evidence from memory, so the response demand differs. The repeated situation weakens the promised transfer to a fresh record. | Use a different illustration of external influence despite domestic losses, such as a government rebuilding destroyed towns while maintaining authority over an occupied region. Retain the historical evidence requirement. |

Counts: 3 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 83 | 0 | 0 |
| 84 | 0 | 0 |
| 85 | 1 | 0 |
| 86 | 1 | 1 |
| 87 | 0 | 0 |
| 88 | 1 | 1 |

Data fixes for the lead:

- `items.csv:727`, `s06-P85e`, extend the existing practice question and corresponding answer, look-fors and samples to include the planned jurisdiction distinction. Retain its enforcement question. Update the item and day versions.
- Add a `handbacks.csv` row with `from_day=86`, `to_day=88`, `what=Unscored notebook argument and numbered retry papers`, `where=Warm-up and feedback`, `minutes=0`, and blank `error`. The note should specify private return inside the existing first folder minute, with both papers closed through the recheck.
- `items.csv:744`, `s06-P88j`, retain the current historical evidence requirement and provide the matching variations on the home-accessible route. If the overseas-deployment case changes, update its corresponding `ledger.csv:2463` case description.

For the layer above: none beyond the section findings already reported.

Checked / not checked:

- Day 82’s E82, Two cities, What authors emphasize, Y/F contrast, timed retry and separate common-writing checks are received on day 83.
- Traced the V/R/Q, S/L/W and H/X/Z/M pathways, including secondary cues, against `errors.csv`, `wrongs.csv` and the relevant assessment components. The E85 M exception is counted in the section report.
- Confirmed the day 86 portfolio’s five tasks, separate written feedback, revision and leader identification, followed by day 87 scoring and day 88 return. Checked the 195-minute marking commitment across the unit plan, section plan, record and day page.
- Checked all five exit evidence sheets, their item references, the named short-period cuts, alternate-room instructions and home exits.
- Day 88 provides the supervised clinic retry and further bus-service correction before day 89. `handbacks.csv:117` records both. Day 89 has no written page yet, so its receiving instructions remain unverified.
- Both day-shape reports were clear for these days. The filtered full lesson check encountered the sandbox temporary-directory restriction. The section-only check without rendering reported zero failures, and the structural frame check passed.
- Independent timing feasibility, blind question solving, external historical verification and rendered print fit were outside this assigned review. No findings rest on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-ii:83": {"courses/world-history-ii/u06-4/d083.md": "32254b87d1f17d0c"}, "day:world-history-ii:84": {"courses/world-history-ii/u06-4/d084.md": "94eca03604682e83"}, "day:world-history-ii:85": {"courses/world-history-ii/u06-4/d085.md": "9a344e9ec77ef301"}, "day:world-history-ii:86": {"courses/world-history-ii/u06-4/d086.md": "ff630aa315c875bd"}, "day:world-history-ii:87": {"courses/world-history-ii/u06-4/d087.md": "a600e5e50a970522"}, "day:world-history-ii:88": {"courses/world-history-ii/u06-4/d088.md": "d8990f3f6363032d"}} -->
