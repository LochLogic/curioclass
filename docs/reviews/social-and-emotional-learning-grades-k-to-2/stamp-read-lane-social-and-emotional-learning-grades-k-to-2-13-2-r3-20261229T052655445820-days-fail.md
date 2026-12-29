STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 132-136

I read all five days in order, including their headers, teacher directions, home versions, student pages, referenced pictures, item wording and handbacks. The three teaching days provide retrieval, an individual show with a teacher response, protected solo work and individual exit evidence. The check uses the completed scene page as its evidence. Day 136 needs an unconditional instruction to model the most missed step. The three faults originating in the section report also affect these pages and are counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d136.md:22,45-52` | FIRM | lost | The timed instruction says to model contrasts missed by over a third. If the most frequent miss is eight of 30 children and every other miss is less frequent, no contrast qualifies. The header says to start with the most missed step, but the timed direction supplies no eligible model in that case. `days.csv:137`, `s13.md:108` and `u13-2.md:162` require reteaching the most missed step first. The threshold determines which additional contrasts warrant whole-class attention. | Replace line 45 with “Model the most missed contrast first, even if only a few missed it. Use the rest of the two minutes for other contrasts missed by more than a third. Only adults voice mistakes.” Retain the largest-group coaching and both rehearsal lengths. |
| `d132.md:51-53` | SOFT | engine | The 90-second scan gives each child a visible answer but leaves early responders holding one choice for most of the scan. `lessons.txt:66` recommends a second task during scans longer than 60 seconds. | Have everyone hold the beneficiary choice and silently prepare a gesture showing how a second walker benefits. Keep the correction and recheck in their existing minutes. |
| `d133.md:45-49` | SOFT | engine | The scan again lasts 90 seconds for one choice. The page could use the waiting time to make the distinction between a single pick and a pattern more visible. | While holding the next-step choice, have each child silently trace two successive choices that support it. Preserve the delayed reveal of “Make room.” |
| `d134.md:10-11,67,94` | SOFT | other | The honest 29-minute marking estimate is helpful, but it does not tell the teacher which work must be marked before 135 and which can wait for 136. The two deadlines are already distinct in the handbacks. | Specify 20 minutes for the 30 card cues and 30 shadow responses before 135, then nine minutes for the 18 talk strips before 136. Keep live order marks and the full 29-minute total. |
| `d135.md:62,74-80` | SOFT | other | The home directions refer to questions 10 through 22 by number. In the generated home view those 13 spoken questions share the label “a check question to ask aloud.” Their order is correct, but the parent must count down the list to find the boundary between the two scenes. | Introduce the groups with their opening words, “First group. What keeps happening?” and “What could Sam honestly tell the teacher…?” Keep the existing prompts, order, answers and home word cap. |
| `d136.md:22,66,70` | SOFT | one-adult | The two listener forms work in pairs, but an odd number of children assigned A/J/K has no explicit partner arrangement. The print instructions allow odd rehearsal groups and private turns, so a workable route exists. | Assign an available child with no talk miss as the additional speaker, or have the adult supply the last reply during one of the two live minutes. Give the unpaired listener the same independent reconstruction and scoring rules. |

Counts: 1 FIRM, 5 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 132 | 0 | 1 |
| 133 | 0 | 1 |
| 134 | 0 | 1 |
| 135 | 0 | 1 |
| 136 | 1 | 1 |

Data fixes for the lead: none additional to the section report.

For the layer above: none additional to the section report.

Checked / not checked:

- The two shape reports and frame check found no in-scope fault. The original lesson check could not use temporary storage. The completed text-only check produced no in-scope FAIL. Its two NOTE lines concern the unwritten day 137 and the number 60 in the weekly section-plan block.
- Checked all five `days.csv` rows, item references, supplies, safety fields, school days, response groups, return slots, shared supports and home directions. Every assigned item ID occurs on its day.
- The student-page counts from `lesson.words()` and the item stems are 43, 36, 31, 28 and 21. The corresponding ordinary exit stems add 9, 11 and 11 words on days 132 to 134. Day 136 assigns one retry, with the longest stem adding 14. The pages direct the teacher to read or sign the text. No independent reading load exceeded the course limit.
- The teacher prose counts use the current kit 21 ceiling in `lesson.py:602-604`. The mechanical check accepted all five pages.
- All activities remain seated. The invented cases, adult-voiced exclusion, private alternatives, disclosure instructions and optional family activity preserve the course's safeguards.

**Timing and engine audit**

| Day | Full and shorter paths | One-adult and individual-work check |
|---|---|---|
| 132 | 3 + 5 + 3 + 2 + 4 + 3 = 20. Removing the second partner part gives 18. | Together uses 65 + 85 + 150 = 300 seconds. The scan allows 30 × 3 seconds. The first partner block uses four 45-second turns across simultaneous pairs. The repeat uses 10 + 80 + 30 = 120 seconds. Solo work preserves 240 − 20 − 40 = 180 seconds. The exit uses 30 + 120 + 30 seconds. |
| 133 | 5 + 3 + 5 + 4 + 3 = 20. Removing the row switch gives 19½. | Together uses 30 + 90 + 30 + 30 = 180 seconds. Partners use 60 + 30 + 2 × (15 + 90) = 300 seconds. Solo work preserves 240 − 30 − 30 = 180 seconds. The exit reserves 120 seconds including reading, then 60 for gathering. |
| 134 | 1 + 3 + 10 + 3 + 3 = 20. Removing the first replay gives 19½. | The protected show sequence uses 20 + 90 + 10 + 30 = 150 seconds. The trial uses 90 + 30 + 60 = 180 seconds. T1 uses 30 + 180 + 30 + 180 = 420 seconds. Three screened trios work simultaneously. Eighteen retained strips take nine minutes afterward. Active listeners have at least three minutes of card work in the other wave and three more during the solo block. |
| 135 | 2 + 2 + 5 + 8 + 3 = 20. Dropping cover rehearsal gives 18. | Four parallel trios use 60 + 180 + 60 = 300 seconds. The 22 page responses have 90 + 120 + 150 + 120 = 480 seconds, including reading. The individual page is the check evidence under the Check exception in `ENGINES.md:107`. The marking total is 60 + 10 + 6 = 76 minutes. |
| 136 | 4 + 4 + 4 + 4 + 3 + 1 = 20, including the separate return minute after marking. Short rehearsal saves one minute. | The two opening scans fit 30 + 90 + 90 + 30 = 240 seconds. Rehearsal uses 120 + 45 + 45 + 30 = 240 seconds, or 120 + 20 + 20 + 20 = 180. Eight forms allow 8 × 15 = 120 seconds before two live minutes. Four solo minutes remain intact. Marking 30 × 20 seconds takes ten minutes outside the lesson. |

**Scored-question teaching and answer audit**

| Item | Where taught | Where the answer was checked |
|---|---|---|
| `s13-X132` | `d132.md:39,43,57,65` | `d132.md:69,85-86`, `game.md:11`, `pathkick.md:17`, `viewx132.md:11`. The open drum row leaves both roles unanswered. |
| `s13-X133` | `d132.md:45`, `d133.md:55-61` | `d133.md:65,81-82`, `choices.md:11`, `bagboard.md:17`, `viewx133.md:11`. The route is visible evidence. The eligibility ruling remains for the child. |
| `s13-ETrial` | `d132.md:39,43`, `d133.md:39-53`, `d134.md:43-49` | `game.md:7,11`, `d134.md:53,80`. The new arrival is added in the trial. Assisted rehearsal is distinguished from solo evidence. |
| `s13-X134` | `d134.md:45-53` | `d134.md:65,82`, `viewx134.md:7,11`. The strip is blank and the portraits are separate. Children must explain the place under the selected change. |
| `s13-ET1a1`, `s13-ET1b1` | `d129.md:47-55`, `d130.md:43-51`, `d131.md:53-57` | `d134.md:55-57`, `d135.md:37,47`, `books.md:11`, `pads.md:11`, `strip.md:13`, `questions.md:49`. Positions are supplied. The listener's question is not. |
| `s13-ET1a2`, `s13-ET1b2` | `d129.md:51-55`, `d130.md:47-51`, `d131.md:53-57` | The two position sets, empty exchange strip, talk card, separate frame and `questions.md:53`. The assigned difference is visible, but the actual reply and linked reason must be supplied. |
| `s13-EP1` | `d132.md:47-57,65` | `d134.md:55-61`, `d135.md:37,49,106`, `cart.md:7,11`. The worker's act is pictured. The shared benefit and thanks remain to be composed. |
| `s13-E1a`, `s13-E1b`, `s13-E1c` | `d129.md:43,55,63`, `d130.md:53,65` | `d135.md:55,77,110`, `questions.md:13,17,21`, `viewsign.md:11`. The classroom, school and town settings are pictured without their category names. |
| `s13-E1d` | `d129.md:43,55`, `d130.md:53,65` | `questions.md:25`, `d135.md:55,110`. The gate starts open. Showing the state after following the sign is the requested application. |
| `s13-E1e` | `d129.md:43,55`, `d130.md:37,53` | `questions.md:29`, `viewsign.md:11`, `d135.md:55`. No consequence is supplied. |
| `s13-E2a` | `d129.md:39,45`, `d131.md:37,51` | `questions.md:33`, `d135.md:56,78`, `viewshow.md:11`. The volume cue directs attention without naming the required volume. |
| `s13-E2b` | `d129.md:45`, `d131.md:37,47,51` | `questions.md:37`, `d135.md:22,56,78`, `items.csv:695`, `wrongs.csv:827` and the generated home answer. Scoring contradiction counted in the section report. |
| `s13-E2c` | `d131.md:51,61` | `questions.md:41`, `d135.md:56`, `viewshow.md:11`. The effect of a shout is not given. |
| `s13-E2d` | `d129.md:45,55`, `d130.md:55,69`, `d131.md:39,61` | `questions.md:45`, `d135.md:56,78,118`, `viewshow.md:11`. The shortage is pictured. The fitting help is left open. |
| `s13-E3a`, `s13-E3d` | `d132.md:43,57`, `d133.md:39-53` | `d135.md:57,79,130,134`, `viewring.md:11`. Reading the successive passes is the assessed act. |
| `s13-E3b`, `s13-E3e` | `d132.md:43`, `d133.md:39-53` | Both ring sequences and the spoken instructions. Neither inferred rule is printed on the scene page. |
| `s13-E3c`, `s13-E3f`, `s13-E3g` | `d132.md:39,43,57,65`, `d133.md:41,53,61` | `d135.md:57,130-138`, `viewring.md:11`. The queue, friendship and waiting clues support identification without a keyed list. |
| `s13-E3h` | `d132.md:43,57,65`, `d133.md:41,53` | `d135.md:57,79`, `viewring.md:11`. Waiting is given. The lost opportunity must be identified. |
| `s13-E3i` | `d132.md:39`, `d134.md:45-53` | `d135.md:57,130-138`, `viewring.md:11`. No revised ring rule is supplied. |
| `s13-E4a` | `d132.md:45`, `d133.md:55-61` | `d135.md:58,80,142`, `viewbrush.md:11`. Giving a truthful account of the witnessed event is the assessed retelling. |
| `s13-E4b` | `d132.md:45,57`, `d133.md:57,61` | The brush scene and prompts. The corrective action is not shown. |
| `s13-E4c` | `d132.md:45`, `d133.md:57,65` | The first position and starting game are supplied. The possible lost turn must be inferred. |
| `s13-E4d` | `d132.md:45,57`, `d133.md:57` | The brush scene, home setup and question. No reason for telling is supplied. |
| `s13-X136a`, `s13-X136h` | `d129.md:51`, `d131.md:53`, `d136.md:47,52` | `d136.md:58-59,66,70,94-95`, `retry1.md:7,11`. The two sides differ. The question, actual reply and reasoned response remain independent evidence. |
| `s13-X136b` | `d132.md:47-57`, `d136.md:48` | `d136.md:60,96`, `retry2.md:11`, `fair.md:11`. The new fountain benefit is not supplied. |
| `s13-X136c` | `d129.md:43`, `d130.md:37,53`, `d136.md:48` | `d136.md:61,97`, `retry3.md:11`, `fair.md:11`. The rental consequence is left open. |
| `s13-X136d` | `d131.md:39,47,61`, `d136.md:48` | `d136.md:62,98`, `retry4.md:11`, `fair.md:11`. The guide and visitor appear without the helpful response. |
| `s13-X136e`, `s13-X136f` | `d132.md:43,65`, `d133.md:39-53`, `d134.md:53`, `d136.md:49` | `d136.md:56,63,99`, `retry5.md:11`, `items.csv:715-716`. The shared spoken cue gives away the lost turn when both forms are assigned. Counted in the section report. |
| `s13-X136g` | `d132.md:45`, `d133.md:57,65`, `d136.md:50` | `d136.md:64,100`, `retry6.md:11`, `fair.md:11`. The condition and event are given. Their consequence must be connected. |

- Verified the E131 return against `d131.md:94`, the intervening handbacks against `handbacks.csv:131-137`, and the weekly transfer against `u14-1.md:99`. Day 137 itself is unwritten.
- Checked the bilingual family note, the separate talk supports, retained response strips, private records and disposal instructions. No external factual source was needed for these original cases.
- No rendered print inspection, physical classroom trial, blind key-read stamp or file changes were made.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:132": {"courses/social-and-emotional-learning-grades-k-to-2/u13-2/d132.md": "4a51abd238a6481b"}, "day:social-and-emotional-learning-grades-k-to-2:133": {"courses/social-and-emotional-learning-grades-k-to-2/u13-2/d133.md": "675f9f9e7bd69f42"}, "day:social-and-emotional-learning-grades-k-to-2:134": {"courses/social-and-emotional-learning-grades-k-to-2/u13-2/d134.md": "f2fe951079eded2a"}, "day:social-and-emotional-learning-grades-k-to-2:135": {"courses/social-and-emotional-learning-grades-k-to-2/u13-2/d135.md": "c518c2d372fec237"}, "day:social-and-emotional-learning-grades-k-to-2:136": {"courses/social-and-emotional-learning-grades-k-to-2/u13-2/d136.md": "7c8db46c0c06d207"}} -->
