STATUS: FAIL
Line: section world-history-ii 5.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all nine supporting pieces, the unit plan, applicable course rules and relevant data rows. I walked both classroom schedules for one teacher and 30 students. The section has two FIRM faults involving the physical exit materials and the allocation of guided repair time.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/world-history-ii/u05-1/e59.md:8-18`, `e60.md:8-18` | FIRM | other | Both days require two half tickets per sheet, each with its evidence on the reverse. Each evidence master contains only one panel. `scripts/lesson.py:2727` duplicates the ticket front, while lines 3722-3728 print a blank piece once as written. Fifteen duplex sheets therefore provide 30 questions but only 15 evidence panels. On day 60, fifteen students cannot mark the required date on their own evidence during the four answering minutes. Both schedules use these masters. | Lay out two identical, vertically aligned evidence panels on each master, following the existing E58 arrangement. Verify that fifteen duplex sheets yield thirty complete tickets after cutting. |
| `docs/courses/world-history-ii/u05-1.md:43,47-48,79,101` | FIRM | one-adult | Line 43 reserves the first five guided minutes for continuing the largest miss when more than ten students miss. Day 59 assigns those same five minutes to invitation versus decision, even when the largest miss is rivalry versus trigger. Day 60 assigns them to intervening authority even when the largest miss is the misplaced Depression cause. These are distinct repairs. Two five-minute teacher-led contrasts require 600 seconds in the same 300-second slot. Dropping Partners does not free that slot. | Make the first five guided minutes conditional on the largest miss. On day 59 guide either closure versus rivalry or invitation versus decision. On day 60 guide either intervening authority or the misplaced cause. Give the other group its written contrast and fresh test concurrently. Preserve the remaining seven teaching minutes. State the same branches on the day pages. |
| `docs/courses/world-history-ii/u05-1.md:57,116,124` | SOFT | other | The plan offers a tactile line, but still lists accessible lines as work to make. The materials row supplies ordinary paper, pencils and a cover strip. Neither the tactile format nor its preparation time is specified. | Supply a reusable tactile timeline and dated markers, name their storage and preparation time, and list them in the materials row and both day headers. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead: In `materials.csv`, rows 181 and 182, specify two aligned evidence panels per duplex sheet and fifteen sheets for thirty students. In row 210, add notebooks and the reusable tactile timeline with dated markers and its preparation allowance.

For the layer above: none.

For the layers below: Carry the conditional repair schedule into both days. Correct the opening and independent-work timing faults identified in the days report. Use the repaired evidence masters on both full and short paths.

Checked / not checked:

- Checked all section pieces, including the prior E58 evidence master used for the return, and inspected the printing logic without building files.
- Checked the 50-minute and 45-minute schedules, small-group and widespread-miss branches, simultaneous partner work, preparation, collection and marking.
- The course meets daily. Its shorter-year route does not combine either of these days. No once-a-week route applies.
- The course shape command confirmed the 13-minute independent-work floor. Mechanical checks, question validity and historical source verification belong to the other readers under the narrowed brief.
- Timing judgments are walkthrough estimates using the brief's rates. No classroom trial, outside sources or memory-derived historical claims were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all nine supporting pieces, the unit plan, the relevant course rules and data rows, and both days. Four FIRM findings stand. The section misdates Nicholas II's abdication, misstates when the succession struggle began, reserves no genuinely fresh evidence for E59, and supplies only one evidence panel for each pair of exit tickets. E60's historical clues and its acceptance of alternative answers hold up.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-1.md:29-31`, `sources-59.md:24`, `key-59.md:12` | FIRM | content | The plan places Nicholas II's abdication in February, and the reading explicitly says he gave up the throne in February 1917. The section's own [Russian Revolution chronology, U5S72](https://novaonline.nvcc.edu/eli/evans/HIS242/Remarks/1917CTE.html) dates it March 2 on the Russian calendar, March 15 on the Western calendar. The February Revolution is the event's conventional name. [The international encyclopedia's chronology](https://encyclopedia.1914-1918-online.net/article/revolutions-russian-empire/?format=pdf#page=2) independently confirms the distinction. | Write “The February Revolution forced Nicholas II to abdicate on March 2, 1917, by Russia's calendar.” Retain February and October as revolution names. Correct the plan, reading, teacher key and corresponding data. |
| `u05-1.md:27-33,79-81`, `sources-59.md:24`, `e59.md:14-18` | FIRM | content | Unit plan `s05.md:86,90` requires a fresh extract or detail. Every E59 clue is already taught in the same sequence, including losses, shortages, mutiny, continued fighting and the Bolshevik seizure. The reading supplies both outgoing authorities alongside those clues. Removing their names from a shortened version of that account supplies no fresh evidence. This also breaks `UNIT-PLAN.md:98-106` and the social studies rule in `LESSON-DAY.md:442-445`. | Keep the two-government identification task. Reserve two previously unused details for E59, such as troops refusing to fire on demonstrators and the arrest of ministers in the Winter Palace, both supported by [U5S72](https://novaonline.nvcc.edu/eli/evans/HIS242/Remarks/1917CTE.html). Ask which outgoing authority each detail helps identify and why. Keep these details out of teaching and update the key. |
| `sources-59.md:32` | FIRM | content | The preview says Lenin's death opened the leadership struggle. [Lenin's Succession, U5S0](https://seventeenmoments.web.illinois.edu/1924-2/lenins-succession/) expressly dates its beginning before his death. This changes the chronology students carry into the alternative-outcome question. | Replace the last sentence with “The struggle over leadership had begun before Lenin died in 1924 and continued afterward.” |
| `e59.md:8-18`, `e60.md:8-18` | FIRM | lost | Both day headers require two half slips per sheet, each with evidence behind it. `scripts/lesson.py:2724-2727` duplicates the fronts, while `:3722-3728` prints each evidence piece once as written. Neither piece has a second panel. One cut half therefore lacks the evidence its question requires. E60 additionally requires marking a date on that missing face. | Give each evidence sheet two aligned copies of its complete panel, following `u04-5/e58.md:21-32`. Duplicate all three E60 checkboxes and dates. Keep the teacher answers separate. |
| `sources-59.md:26-30`, `u05-1.md:82` | SOFT | content | Partners compare the authors' treatment of continuing the war, but the Lenin summary presents only point 3, withholding government support. It gives no explicit position on the war. A careful reader can identify the omission, although the directions do not make that a clear option. | Add a short original paraphrase of point 1 of the [April Theses, U5S12](https://www.marxists.org/archive/lenin/works/1917/apr/07.htm), or explicitly ask which account addresses continued fighting and what the other leaves unstated. |

Counts: 4 FIRM, 1 SOFT.

Data fixes for the lead:

- `items.csv:429`, `s05-X59`, correct the abdication chronology in `answer`, `steps` and `samples`. Revise the evidence criteria for the new clues. Require both outgoing authorities and one appropriate supporting clue for each.
- `items.csv:446`, `s05-E1a`, replace “his February 1917 abdication” in `answer`, `steps` and `samples` with “his March 2 abdication during the February Revolution.”
- `ledger.csv:717`, replace the E59 reserved-case description with the two newly reserved details.
- `sources.csv:341`, `U5S72`, add the abdication date and the newly selected E59 details to the citation and note. Record the exit use separately if retaining the teaching row.
- `sources.csv:302`, `U5S12`, expand the selection to points 1 and 3 if the additional war passage is used.
- `materials.csv:181-182`, specify two aligned evidence panels per duplex sheet.
- Retain changed item IDs and increment their versions.

For the layer above: Keep `s05.md:90`'s identification goal and its conventional revolution names. Correct the explicit February abdication date in the unit assessment data as specified above. The unit plan's demand for fresh evidence remains achievable.

For the layers below: Day 59 has additional faults in opening criteria, retrieval, guided identification and independent practice. Day 60 has additional faults in the independent timeline and the home memory question. See the days report.

Checked / not checked:

- Checked all section pieces, both faces intended for each exit, both teacher keys, the individual evidence record, the bilingual family question and the relevant assessment rows.
- Checked the opening facts against [Mussolini, U5S20](https://encyclopedia.ushmm.org/content/en/article/benito-mussolini-1), [Britain leaving gold, U5S18](https://www.federalreserve.gov/newsevents/speech/bernanke20130325a.htm) and [Hitler's appointment, U5S26](https://encyclopedia.ushmm.org/content/en/article/the-nazi-party-1?series=29).
- The [Rankin and Weise PDF, U5S31](https://dc.etsu.edu/cgi/viewcontent.cgi?article=1012&context=etsu-oer) could not be opened through the web tool. Browser check. Independently checked the [1905 repression and reform account](https://encyclopedia.1914-1918-online.net/wp-content/uploads/2023/01/ams/958467/pdf/1914-1918-Online-revolution_of_1905_russian_empire-2014-10-08.pdf#page=4) and [wartime pressures and continued fighting](https://encyclopedia.1914-1918-online.net/wp-content/uploads/2023/01/ams/959234/pdf/1914-1918-Online-revolutions-2014-10-08.pdf#page=3).
- No finding rests on historical facts recalled from memory. Predicted misconceptions remain the authors' explicitly identified memory-based judgments.
- Inspected the printing code without building pages. No rendered output, mechanical gates, timing or hand-off review, as assigned.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine supporting pieces, the unit plan, the applicable course rules and ledger rows, and the adjoining handoffs. The section preserves the two main learning goals and reserves the assessment tasks, but the printed evidence sheets cannot supply the promised number of tickets. The chronology, source labels, assessment ownership and opening routine also need reconciliation before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `e59.md:8-18`, `e60.md:8-18` | FIRM | lost | Both days' print lines promise two half slips per sheet, each backed by its evidence. Each evidence master contains only one panel. `scripts/lesson.py:2727,3722-3728` doubles the ticket fronts but prints a blank piece as supplied. Fifteen duplex sheets therefore supply thirty fronts and only fifteen evidence panels. | Put two identical, vertically aligned half-page panels on each evidence master, following the arrangement in `u04-5/e58.md:21-31`. Keep the question exclusively on the generated front. Verify both halves after duplex printing and cutting. |
| `u05-1.md:11,29-31`, `sources-59.md:22-24`, `key-59.md:12` | FIRM | content | The plan promises the Russian calendar throughout, but the reading expressly dates Nicholas II's abdication to February 1917. The course's [Russian Revolution chronology](https://novaonline.nvcc.edu/eli/evans/HIS242/Remarks/1917CTE.html) and the [Presidential Library's dated account](https://www.prlib.ru/history/619088) place it on March 2 under that calendar. The February Revolution began in February and continued into March. | Retain “February Revolution.” Write “The February Revolution led Nicholas II to abdicate on March 2, 1917, by Russia's calendar.” Use the revolution's name in the plan and key wherever the present wording implies a February abdication. Keep the February mutiny clue. |
| `u05-1.md:27,59`, `opener.md:12`, `sources-60.md:12-24`, `e60.md:12` | FIRM | lost | The promised sourcing routine requires identifying the maker, date and purpose before reading. The dossier's source labels omit available authors and dates. For example, the historical account of Lenin's body is by Lillie Carlile, December 2009, and the succession essay is by Lewis Siegelbaum. The corresponding CSV rows give titles as authors. A teacher following the printed routine cannot recover that information from the supplied papers. | Label the summaries with their actual source creators, available publication dates, purposes and adaptation status. Distinguish the date of an event from the date of the account. Identify Siegelbaum on E60 without revealing the reserved events. Use the credited [succession essay](https://seventeenmoments.web.illinois.edu/1924-2/lenins-succession/), [Carlile account](https://www.macalester.edu/russian-studies/about/resources/miscellany/leninsbody/) and [1924 chronicle](https://www.marxists.org/archive/lenin/works/lifework/worklife/1924.htm). |
| `u05-1.md:78-80`, `opener.md:10` | FIRM | lost | `s05.md:38` requires the teacher to use the saved opening responses to choose a guided example addressing sequence versus causation or appointment versus election. The section saves responses and explains the cards, but supplies neither the choice nor the two guided alternatives. | In the existing card explanation, inspect the opening responses. If students infer causation from order, compare the 1922 appointment with the later collapse. If they infer election, distinguish appointment by an authority from selection by voters. Give the matching guided comparison before independent work. Carry the branch into day 59. |
| `u05-1.md:21-25` | FIRM | handoff | The section claims ownership of assessment items 1a and 1b. `s05.md:68-69` assigns both to section 5.4, as do `items.csv:446-447`. `UNIT-PLAN.md:191-193,250-253` requires the ownership fields to agree. | State that section 5.1 prepares and reserves 1a and 1b and that section 5.4 owns and administers them. Retain both practice restrictions and the unit keys. |
| `u05-1.md:17,112` | SOFT | handoff | Day 58 is described as planned only, although `u04-5/d058.md:101-105` now supplies a concrete return and follow-up. The actual handoff is recoverable on the adjoining pages. | Replace the stale description with the existing E58 return, its A and H branches and the reference to the day 58 page. Retain the missing-paper contingency. |

**Counts: 5 FIRM, 1 SOFT.**

**Data fixes for the lead:**

- `items.csv:429`, `s05-X59`, and `items.csv:446`, `s05-E1a`: synchronize `answer`, `steps` and the meeting sample with the March 2 abdication and the February Revolution label. Preserve the two-government and causal demands.
- `sources.csv:290`, `U5S0`: set `author` to `Lewis Siegelbaum`. Identify the succession essay in `citation` and distinguish its reserved exit details from the general teaching summary in `note`.
- `sources.csv:347`, `U5S88`: set `author` to `Lillie Carlile` and `date` to `December 2009`. Update `citation` accordingly.
- `sources.csv:341`, `U5S72`: identify Professor Evans in `author` and include the March 2 Russian-calendar abdication in the chronology note.
- `materials.csv:181-182`: specify two aligned evidence panels on each of fifteen duplex sheets for thirty students, with one panel behind each generated half slip.

**For the layer above:**

- `s05.md:68` should say “abdication during the February Revolution” or give March 2 explicitly. The current wording in the associated assessment data can perpetuate the calendar error.
- `s05.md:31` should identify the existing day 58 handoff when next maintained. Its assertion that no day file or Tomorrow line exists is obsolete.

**For the layers below:**

The day pages need the opening-response branch, complete repair routes, the missing planned questions and sentence frame, the promised room adaptations, and explicit paper handoffs. The detailed findings follow.

**Checked / not checked:**

- Checked all eleven section fields, nine pieces, relevant unit requirements, assessment reservations, ledger entries, material counts and adjoining day promises.
- Both `dayshape.py report` commands returned no finding for section 5.1. Eight plan findings concern other sections.
- The full filtered `lesson.py check` did not finish within the sandbox run. The scoped non-rendering `lesson_course.py world-history-ii 59 60` reported zero failures, and `frame.py check world-history-ii` reported zero failures.
- Checked the named chronology, succession and memorial sources linked above. Other source records were checked for agreement and reservation boundaries. The anticipated misconceptions are marked from memory in the curriculum. No finding relies on personal memory.
- Did not render or physically print the pieces, conduct the independent question read or assess classroom pacing.

**Fixed and re-checked: none** (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:world-history-ii:5.1": {"courses/world-history-ii/u05-1/e59.md": "5f4afe33a18feb1d", "courses/world-history-ii/u05-1/e60.md": "7491c755d24e76f9", "courses/world-history-ii/u05-1/family.md": "593128ccb9ecea3b", "courses/world-history-ii/u05-1/key-59.md": "6ed08229b84e01b6", "courses/world-history-ii/u05-1/key-60.md": "3c794d69799264b9", "courses/world-history-ii/u05-1/opener.md": "3c6baa36432baadc", "courses/world-history-ii/u05-1/record.md": "1f2f8ffa2ca1a8ce", "courses/world-history-ii/u05-1/sources-59.md": "9d51c3a51e759204", "courses/world-history-ii/u05-1/sources-60.md": "d5b14579f23c75f5", "docs/courses/world-history-ii/u05-1.md": "fdf132a52d90f26f"}} -->
