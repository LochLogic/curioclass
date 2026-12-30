STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-ii 62

## Reader: clock (its own verdict: fail)

I read Day 62 in full against the section plan, its eleven supporting pieces, the unit plan, course rules and relevant ledger rows. I traced the 50-minute classroom lesson, the 45-minute late path and the 40-minute home lesson, including the deferred Pattern repair and persistent-miss retry. Three timing faults stand on both classroom paths. The home lesson fits with one adult and one student.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d062.md:32-36` | FIRM | timing | The opening has 60 seconds for returns and the order, 60 for writing, 150 for reading thirty written roles and 30 for cues. Reading each written answer at five seconds consumes all 150 seconds. The page gives no simultaneous display of the written roles. Even allowing only one second between successive desks gives 60 + 60 + 150 + 29 + 30 = 329 seconds against 300. Round one must start at minute five. | Give 40 seconds for opening and hearing the order, 50 for writing and 180 for the desk scan including movement. Give up to ten three-second private cues during that walk, or use the remaining 30 seconds for a common correction. Keep round one at minute five. |
| `d062.md:16,59-61`, `sources-62.md:57-86` | FIRM | one-adult | The print line requires the assigned student prompts to be read aloud in stages. The independent master offers 29 different pairs, all potentially assigned in a class of 30. Those printed cases contain 1,001 words excluding labels and bare numbers. Even at an assumed 180 words per minute, reading them takes 334 seconds. Checking thirty revised reasons takes another 300 seconds. That is 634 seconds against the 600 before verification, without movement or time for the last writer to solve the last case. The first eight minutes alone leave just 180 seconds after the checks. The pairs must remain closed until revision ends. | Specify that the teacher reads the common directions and the assigned group evidence aloud. Have each writer read their own independent pair silently, with individual reading support as needed. The longest pair and its two model answers together contain 100 counted words. Keep the five-minute revision, both applications and the three-minute verification. |
| `d062.md:61`, `sources-62.md:41-58` | FIRM | timing | The scale route leaves a substantial gap for a fast finisher while the teacher checks revisions. Pair 1 asks for four lengths of 80 km and a check of five lengths of 95 km against 380 km. Its two cases contain 17 counted words. Even allowing 45 seconds to open and read, 45 seconds per calculation, 75 seconds per labeled explanation, 60 seconds to revisit the original error and another 60 to test an alternative gives 405 seconds against the 600 before the answer fold opens. That leaves 195 seconds without further assigned work. The three-minute verification is still reserved separately. | Add a named early-finisher task before the answer fold opens. On the existing paper strip, draw both scales, mark each successive distance, locate the mistaken endpoint and explain how the drawing tests both calculations. Give corresponding directions and a check for this work on the scale master. Keep the existing verification minutes. |
| `d062.md:15-16,26`, `materials.csv:134-144` | SOFT | timing | Preparation assumes nine minutes for masking, placing two answers and copying every batch. With 29 different priorities that is 540 ÷ 29 = 18.6 seconds per batch. The generated teacher key contains full answer-table rows with look-fors and samples, without separately prepared answer strips. The remaining four minutes allow eight seconds per writer for folding, and two minutes allow four seconds per folder for staging. The three opaque room masks also lack an explicit materials row. Copier speed and actual batch counts are unknown, so an overrun cannot be established. | Supply a reusable master with each pair's two answers already positioned under its fold. Include the room masks in materials.csv. Time a mixed-priority copying and folding run before retaining the 15-minute preparation estimate. |

Counts: 3 FIRM, 1 SOFT. Day 62: 3 FIRM, 1 SOFT.

**Data fixes for the lead:** Add the following row to `data/plans/world-geography-and-ancient-civilizations-ii/materials.csv` if masking remains part of preparation.

```csv
opaque masking pages,62,62,teacher file,room,Three opaque notebook pages to cover unassigned rows and the other column before copying.,no
```

**For the layer above:** In `u05-3.md:182`, revise the opening allocation to match the corrected five-minute desk check. At lines 185 and 206, specify independent reading of the assigned pair, retain the spoken common directions and include the scale extension before verification. The section plan currently repeats the opening allocation and the same thirteen-minute independent routine. These are the same faults counted above. No change to the unit goal or total classroom minutes is needed.

**Checked / not checked:**

- Checked all classroom blocks for one adult and 30 students. The stated totals are 10 + 5 + 5 + 18 + 2 + 10 = 50 minutes, or 45 without the second clue. The shorter path retains every reported fault.
- Checked all four repair routes, secure writers, written contrasts, whole-class and smaller-group branches, both Pattern priorities and the persistent tile retry. The retry's 180 seconds alone and 120 seconds checking fit the final round while other pairs follow the ordinary routine.
- Checked the exit allocation of 300 + 150 + 30 + 90 + 30 = 600 seconds. The scan fits when restricted to the boxed scope mark as directed. The final filing and row collection are tight but possible. After-class recording fits at 30 × 5 + 30 = 180 seconds.
- Checked home at 2 + 10 + 18 + 10 = 40 minutes. No once-a-week route is specified for this course.
- Checked the physical masters, returned assessment materials, portfolio, dossiers, bands, feedback record, generated ticket and key structure. No unsafe classroom action identified.
- Ran `dayshape.py shape` successfully. Mechanical reports and lesson checks were left to the other readers as instructed. No independent question, key or handoff verdict was made.
- Timing estimates are arithmetic walkthroughs, untested in class. No outside sources or memory-derived factual claims were needed. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read Day 62 against the unit and section plans, its student materials, returned assessment evidence, earlier teaching and item records. I solved all 68 practice items and the exit ticket, including both Pattern routes and the home alternatives. Seven FIRM findings remain. The most consequential exposes the model answers for every independent pair. Four other findings concern keys that require more than the printed questions request.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d062.md:16,26,61` | FIRM | key | Every independent pair comes with its own two model answers printed at the foot of the student's sheet. Folding them shut leaves the exact answers in the student's possession throughout both attempts. `lessons.txt:46` explicitly prohibits printed answers kept covered. This affects all 29 pairs, including home practice. | Remove the answers from the student copy. Keep the matching answers with the adult and distribute or reveal them separately after both attempts. Preserve the three-minute correction period. |
| `sources-62.md:62`, `items.csv:550` | FIRM | content | **s05-P62-19.** The key says inland composition rules out an island origin. An island can have an inland location. The subsequent ship arrival establishes arrival at the island in 401, without establishing that the original composition occurred elsewhere. The evidence cannot support the exclusion the key requires. | Change the record to “312 composed on the mainland, 355 carried by cart to the mainland port, 401 carried by ship to the island.” Keep the dates scrambled on the student sheet. Update the model and sample to cite mainland composition. |
| `d062.md:46,59,61`, `sources-62.md:77`, `items.csv:581` | FIRM | key | **s05-P62-50.** Students assigned O revisit the path's purpose on I-c, revise the returned claim and then correct another caption on that same I-c. The returned `s05-EIc` question and correction already supply the entire required connection between suffering, craving, cessation and the Eightfold Path (`items.csv:434`). The second independent task asks for that connection again. This breaks the fresh-case requirement in `LESSON-DAY.md:450–451` and `lessons.txt:43`. | Give a new application requiring a decision beyond the corrected explanation. For example, “In a made-up story, a collector thinks owning every rare bowl will end the distress of wanting another. Using I-c, explain the problem, its cause, the goal and the path. Would the collector's plan reach that goal? Why?” Require the application to the collector in the key. |
| `sources-62.md:75`, `items.csv:577` | FIRM | key | **s05-P62-46.** “What changed and what continued?” can be answered correctly with “The town prohibited unequal fees, but one group was still overcharged.” The key additionally requires resistance. The student has answered both printed questions and still misses a required point. Unit field 6, error M, calls for the organizing evidence. | Ask “What changed in the law? What unequal treatment continued? How did families challenge it?” Retain all three existing requirements. |
| `sources-62.md:78`, `items.csv:583` | FIRM | key | **s05-P62-52.** The question asks whether a through road is required. “No, the sailors take the wool overseas, so the final leg can use water” answers it with evidence and reasoning. The key also requires tracing both handoffs, which the question never requests. | Ask “Where does the wool change hands twice? Trace both transfers. Is one through road required? Explain.” |
| `sources-62.md:85`, `items.csv:597` | FIRM | key | **s05-P62-66.** A student can correctly answer that only one town names a council and the other town's unread tablets cannot identify its officials. The key separately requires using the common weights. The general instruction to mark a clue and explain the solution does not require addressing every clue. | Ask “What do the shared weights suggest? What can each town's writing establish about its officials? Can we assign councils to both? Explain.” |
| `sources-62.md:69`, `items.csv:564` | FIRM | key | **s05-P62-33.** “Climate or contact? Give a limit” permits “Contact, because molds were shipped between the valleys. We cannot identify the designer.” The key requires weighing the climate evidence as well. The answer meets the printed directions but misses that requirement. The neighboring sled question explicitly requests weighing both. | Ask “Which better explains the matching stamps, climate or contact? Weigh the wet and dry settings against the shipment. Give a limit.” Retain the existing key and its allowance for supported alternatives. |
| `sources-62.md:76`, `items.csv:579` | SOFT | ladder | **s05-P62-48.** Earlier teaching distinguishes eyewitnesses from later interpreters (`d056.md:42–46`), but “retrospective” appears here without a gloss. The first question explicitly requests both dates and the second leaves that expectation implicit. | Ask “Which writer looks back at an earlier record? Use both dates to explain.” |
| `sources-62.md:82`, `items.csv:590` | SOFT | key | **s05-P62-59.** Calling the courts “first” and “second” suggests the intended chronological order before students interpret the BCE dates. A correct explanation still requires BCE reasoning. | Name them Court A and Court B. Ask whether a caption placing Court B earlier is correct and require the BCE reason. |
| `sources.csv:161`, `sources-62.md:23` | SOFT | content | **s05-P62-9.** The recorded [BAPS URL](https://www.baps.org/knoxville/learn/mandirs-and-satsang/global-learn/what-is-hinduism) redirected to a general introduction during this read. The specific statement about one divine reality and many forms is supported by the [current BAPS article](https://www.baps.org/knoxville/learn/what-is-hinduism). The attribution itself is sound. | Update the URL for `5ZR12A` to the current article and record the renewed check. |

**Counts:** 7 FIRM, 3 SOFT. Day 62 has 7 FIRM, 3 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s05-P62-19`, change `answer` and the meeting example in `samples` to “The song was composed on the mainland in 312, carried by cart to the port in 355 and carried by ship to the island in 401. Mainland composition rules out island origin.”
- `items.csv`, `s05-P62-50`, change `stem` to “Test the collector's plan against I-c.” Change `answer` and the meeting example in `samples` to “The collector's distress is tied to craving another bowl. Acquiring more bowls can feed that craving. The Eightfold Path aims at ending suffering through release from craving.” Change `steps` to “Unscored. Needed for has it: Connect suffering, craving, cessation and the Eightfold Path and explain why the collector's proposed solution conflicts with that aim. Accept equivalent supported reasoning.”
- `items.csv`, update the adult index stems for `s05-P62-33`, `s05-P62-46`, `s05-P62-52` and `s05-P62-66` to match the corrected questions above. Keep the existing answer requirements.
- `sources.csv`, `5ZR12A`, change `url` to `https://www.baps.org/knoxville/learn/what-is-hinduism` and refresh `status` with the check date.

**For the layer above:** `u05-3.md:173,185` explicitly requires copying the two answers onto the independent sheet and folding them shut. Change the preparation instruction to stage the matching answers separately with the adult. In the independent-work description, release those answers only after students complete both attempts. Preserve the fresh pair, both explanations and verification time. This resolves the conflict with `lessons.txt:46` without reducing the task.

**Checked / not checked:**

- Checked every Day 62 question, both assigned Pattern alternatives, the persistent retry, all 29 independent pairs, Partners, Inventory, lamp practice and home directions. Compared answers with `items.csv`, `wrongs.csv`, the actual student master and the returned evidence.
- Checked the retrieval and teaching sequence against earlier days, including audience on Day 18, sound clues on Day 40, profit and transfers on Day 43, and the comparison and source routines on Days 52 through 60.
- Checked the printed route, sign components, maps, timeline scales and textual diagrams. No separate Day 62 item figure is registered.
- Checked the Hindu attributions against [BAPS](https://www.baps.org/knoxville/learn/what-is-hinduism) and [Hinduism Today](https://www.hinduismtoday.com/educational-insights/educational-insight-hinduism-in-a-nutshell/), and the Buddhist teaching against [Discourse 56.11](https://accesstoinsight.org/tipitaka/sn/sn56/sn56.011.than.html). The factual content of those questions is supported.
- Checked the source register for returned materials and spot-checked [loess](https://pages.ucsd.edu/~dkjordan/cgi-bin/moreabout.pl?tyimuh=loess), [zero and place value](https://mathshistory.st-andrews.ac.uk/HistTopics/Zero/), [gunpowder](https://chiculture.org.hk/en/china-five-thousand-years/2747) and [Kasuga](https://www.metmuseum.org/exhibitions/listings/2019/kyoto-capital-artistic-imagination/exhibition-guide). I did not independently reopen every historical reference underlying the previously read assessment.
- The other cases identify themselves as invented. No finding rests on an unsupported historical recollection. The inland-location finding follows from the wording of the invented record.
- Mechanical checks, timing and handoffs were left to the other readers as assigned. No unsafe question or required personal disclosure was found.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read Day 62 in full against the section plan, all eleven section pieces, the unit plan, the relevant course rules and ledger rows, and the incoming and outgoing hand-offs. The ordinary marking path carries the assessment, repairs, independent practice and exit through to Day 63. The two-evening marking option leaves the first assessment sheet without a workable collection and return. Day 62 needs that hand-off resolved before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d062.md:15,32,73,101` | FIRM | handoff | `d061.md:68` promises to mark Side 1 the evening after Day 62 when the first evening holds only 150 minutes. It also promises both sheets back on Day 62. `handbacks.csv:111` assigns all seventeen assessment items to the five-minute return that morning. Day 62 returns both sheets, collects only feedback records and gives no instruction to recover Side 1 or return its eventual feedback. Side 1 contains 1a through 1e and 2a through 2b (`d061.md:89-111`). A student whose only miss is there can consequently receive the secure route without the promised assessment repair. Day 63 opens with corrected work closed (`d063.md:30`). | Resolve the two-evening scheduling conflict identified below. Have both marking blocks completed before Day 62, select the priority from the complete record, and explicitly return both marked sheets with the portfolio during the existing five-minute opening. Preserve the full repair and exit sequence. |
| `d062.md:59,61` | SOFT | handoff | `u05-3.md:89` and `hard-to-see.csv:63` specify underlining the changed claim and identifying the supporting detail. The revision question (`items.csv:532`) preserves the reasoning, but the underlining instruction disappears. The only explicit underlining on Day 62 concerns the opening cart order. | In the five-minute revision, add “Underline the words you changed and point to the supporting detail.” Keep the existing revision question and evidence space. |

Counts: 1 FIRM, 1 SOFT.  
Day 62: 1 FIRM, 1 SOFT.

Data fixes for the lead: none. The recommended scheduling correction preserves the existing five-minute return in `handbacks.csv:111`.

For the layer above: `u05-3.md:165` permits marking Side 1 after teaching Day 62, although `s05.md:175` requires the marking blocks to be reserved before return and directs the teacher to flag an insufficient interval before scheduling the check. Replace the fallback with two 150-minute marking blocks between the assessment and its return. If that interval is unavailable, follow the unit plan's scheduling instruction. Align `d061.md:24,68` and `opener.md:12` with that arrangement. This is the same fault counted above.

Checked / not checked:

- Traced the assessment components and error letters A through Z against the repair routes, adult guide, practice master and answer rows. All 29 independent pairs have matching item IDs and answers. All 69 Day 62 item IDs occur in the home instructions.
- Confirmed the deferred Pattern repair in round one, the matching persistent retry in round three, and preservation of both when the second clue is dropped.
- Confirmed the Inventory handback, separate lamp retry, private record collection and explicit end of repairs before Day 63.
- Checked the home, other-room and shorter routes, material counts, retained sheets, earlier audience retrieval and assessment makeup arrangements.
- Both requested day-shape reports returned zero exceptions. The course frame check returned zero failures.
- The original lesson check stopped because the sandbox had no writable temporary directory. With printing disabled, the repository-wide check exited 1, but its filtered output contained zero FAIL lines for this section. The course-scoped check independently reported zero failures. Day 62's prompt-order NOTE is informational.
- Printed page fit was unverified. Independent timing and question-quality judgments were outside this reader's assignment. No outside factual claims or memory-derived findings were needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-ii:62": {"courses/world-geography-and-ancient-civilizations-ii/u05-3/d062.md": "ad33bd9f6d39d984"}} -->
