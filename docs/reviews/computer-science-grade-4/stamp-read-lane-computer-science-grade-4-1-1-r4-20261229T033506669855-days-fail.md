STATUS: FAIL
Line: days computer-science-grade-4 1-6

## Reader: clock (its own verdict: fail)

I read days 1 through 6 in order, including preparation, classroom activities, alternative rooms, home lessons, shorter routes, marking and supervised completion. All classroom headings total 40 minutes and all shorter classroom routes total 30 minutes. The day 5 home schedule exceeds the section's stated home allocation. The independent-practice and private-probe faults originating in the section plan are counted there only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d005.md:69-70 | FIRM | timing | The home lesson schedules 35 minutes for assessment and 10 for response, totaling 45 minutes. This exceeds the 30-to-40-minute home allocation in `DEFAULTS.md:8` and `u01-1.md:292` by five minutes. The general assessment-day allowance in `LESSON-DAY.md:257-260` accommodates 45 minutes, but the section explicitly gives this unit's home route a 40-minute ceiling. | Keep the 35-minute assessment. Reduce Respond to five minutes, allowing one minute to identify a missed step, three to model and retry it on the chime picture, and one to save both papers. Keep the fuller practice and independent retry on day 6. |
| d004.md:38,90 | SOFT | one-adult | The short opening combines opening folders, acting on feedback and private help in 60 seconds. With ten misses, even five seconds per private cue uses 50 seconds, leaving ten for opening and launching the correction. The already circled cue makes independent correction possible. | On the short route explicitly use the prewritten cue for individual correction. Spend 15 seconds opening, 35 correcting or verifying and 10 closing. Keep personal conferences for the existing five-minute repair group. |
| d004.md:78,83 | SOFT | other | The home demonstration calls for a small waste box. The day header and `materials.csv` cover paper tokens and covers but do not identify that container. The demonstration can use the existing paper supply. | Replace the small waste box with a waste-site outline drawn on the scrap cover. Have the child put the laptop picture inside the outline and show the occupied space. |
| d006.md:21,31,66 | SOFT | other | The print direction places the half-slip prompt beside the pottery lines, but the day 6 materials omit exit slips and `materials.csv:7` ends their use on day 5. The existing `fresh.md:53-57` supplies the response space. The preparation could be read as requiring an additional loose slip. | Specify that the R5 prompt is printed directly in the lower panel of the folded retry sheet, with no separate slip to distribute or collect. Add that detail to the retry-sheet material note. |

Counts: 1 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 2 |
| 5 | 1 | 0 |
| 6 | 0 | 1 |

The section-originating findings affecting days 2, 3, 4 and 6 are excluded from these counts.

Data fixes for the lead: In `materials.csv:17`, append to the `retry sheet` note, “Print the R5 prompt beside the pottery response lines on the same folded sheet. No separate slip.” No change to the day 5 classroom minutes.

For the layer above: none beyond the section findings already recorded.

Checked / not checked:

- Walked each classroom and home part, including distribution, folding, role changes, collection and the shorter routes. The home totals for days 1 through 6 are respectively 35, 35, 32, 34, 45 and 35 minutes.
- Checked the repeated whole-class scan allocation of 30 seconds to respond, 30 × 3 seconds to scan, 30 seconds to correct and 10 × 3 seconds to recheck. That totals 180 seconds.
- Checked the paired A/B and C/F repairs, D and E repairs, multiple-miss routes, independent alternatives, private make-up arrangements and day 6 retry rounds. The short day 6 arithmetic is 4 + 8 + 5 + 11 + 2 = 30 minutes.
- Checked marking allocations of 30 × 20 seconds on days 1 through 4 and 30 × 120 seconds on days 5 and 6, including the two-evening split.
- Verified that the named supporting files exist. No rendered pages, classroom trial, mechanical reports, external source verification or independent key review were included in this assigned timing read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I worked through all 64 question IDs in teaching order, including the additional numbered practice rows, and checked the spoken questions, home variants, printed prompts, preceding demonstrations and available answer spaces. The four daily exits and four end-of-unit items have identifiable teaching foundations. The day-specific failures concern practice questions whose keys demand more than the student was asked to show, and one partner question whose exact answer the teacher already supplied. Findings originating in the section pieces are counted above only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d002.md:60`, `items.csv:30` | FIRM | key | P2-7 asks for signal marks, the places with both links and a fair wall test. The teacher-judged `steps` additionally requires the conclusion that the reports cannot establish a cause. A student can mark strong, weak and none, circle desk and shelf, and mark nearby points on opposite sides of the wall without making that additional statement. The response satisfies the question. The generated key treats `steps` as look-fors (`scripts/lesson.py:2698-2700`). This breaks `lessons.txt:55,60`. | Make the three reports, desk and shelf, and two nearby points on opposite sides the required evidence. Put the causal caution after `Extra, never required:`. Keep the teacher's explanation about causation. |
| `d003.md:52`, `items.csv:38` | FIRM | key | P3-5 explicitly permits one finger for login or two for permission. The key's look-for includes an explanation that the key controls opening the cupboard. A correct two-finger vote cannot supply that explanation. This breaks the question-to-key rule in `lessons.txt:55,60`. | Require permission, shown by two fingers or an equivalent response. Put the explanation about controlling entry under `Extra, never required:`. |
| `d004.md:52`, `items.csv:47` | FIRM | key | P4-3 asks for one benefit **or** cost. The teacher assigns the benefit to one partner and the cost to the other. The current look-for gives the whole sequence, the readers' benefit and the additional material cost together. A student completing exactly the assigned turn cannot supply the whole keyed response. This breaks `lessons.txt:53,55,60`. | Key each child's assigned placements and one supported benefit or cost. State that the pair completes the whole strip. Keep the complete two-sided explanation as a sample of the pair's work. |
| `d004.md:46,66`, `items.csv:54` | FIRM | key | P4-10 asks how using the same laptop longer changes its truck trip. Teach already demonstrates that keeping this working laptop longer delays that trip. The keyed answer consists entirely of that same conclusion. A student can repeat the model without applying it to anything new. This breaks `lessons.txt:37,41,52`. | Keep the original model. Give the second partner a different decision, such as “The school keeps its old laptop as a spare but buys another one today. Which waste trip is delayed? Which material use still happens now?” Credit delayed disposal of the old laptop and current material use for the new one. |
| `d006.md:39-41`, `items.csv:55` | FIRM | key | P6-1 is another binary finger vote. The response requested is refusal. The key additionally states that the key opens the shed only. A correct refusal is all the child can convey with the assigned response. This repeats the question-to-key defect in a different item. | Require refusal, shown by two fingers or an equivalent response. Retain the shed-key explanation as optional feedback. |
| `d001.md:45,53,61`, `station.md:52`, `items.csv:23` | SOFT | key | P1-9 replays the same chime and puzzle trials whose successful outcomes were already demonstrated. The section explicitly assigns replay, so this can function as rehearsal. It supplies little separate evidence that either partner can choose a test without recalling the demonstrated result. | Keep the replay as supported practice. For fresh evidence, substitute two incomplete stories involving a different marked control and a different failed task. |
| `d002.md:56`, `studio.md:42`, `items.csv:28` | SOFT | key | The headphone repair repeats day 1's listening case after the marked station work returns in the folder. The repair sheet also supplies the loose plug. This is appropriate for rebuilding the test story, but a successful replay alone cannot establish that the student independently located the cause. | Keep the guided repair and explicitly use the separate lamp attempt to judge whether the student can transfer the retest routine. Close the earlier station work before repair. |
| `d002.md:66`, `items.csv:33` | SOFT | key | P2-10 asks for a defensible link for walking to the shelf. Its key adds a direction to check the weaker signal. A student can correctly defend staff wireless using confirmed coverage and freedom from a trailing cord. The extra check is useful advice, but the prompt does not request another test. | Make confirmed wireless, coverage and movement the required evidence. Put checking the weaker signal under `Extra, never required:`. |
| `d003.md:40,46`, `items.csv:34,36` | SOFT | key | P3-1 asks for circles and P3-3 asks which room opens. Their model answers include an explanation about the season and identification of the star lock. Neither question explicitly requests those additional details. | Specify the two correct circles and music-only choice as sufficient. Preserve the explanations as optional teacher feedback. |
| `d004.md:62`, `items.csv:52` | SOFT | key | P4-8 asks whether the kitchen key opens the office. The key combines the correct negative answer with a reason. The reason is useful, but the question is yes-or-no. | Either accept “No” alone or add “How do you know?” to both the item stem and the question on `life.md:60` before requiring the reason. |
| `d006.md:62`, `repair.md:23-32`, `items.csv:61` | SOFT | content | P6-7 asks for another gym arrangement and a test of both links. The sheet supplies wireless results at the door and hoop, but provides no wireless coverage rule for a newly invented position. The key's example stays at the already tested door. | Ask students to move the station between the two tested locations, specify a cord length and use the existing time records. Alternatively, supply an invented wireless coverage limit for a genuinely new arrangement. |

Counts: 5 FIRM, 6 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 0 | 1 |
| 2 | 1 | 2 |
| 3 | 1 | 1 |
| 4 | 2 | 1 |
| 5 | 0 | 0 |
| 6 | 1 | 1 |

Data fixes for the lead:

- `items.csv`, `s01-P2-7`, `steps`: “Needed for has it: Mark strong at the desk, weak at the shelf and none at the nook. Circle desk and shelf. Mark nearby test points on opposite sides of the wall. Accept equivalent marks. | Extra, never required: These readings alone cannot establish what caused the difference.”
- `items.csv`, `s01-P3-5`, `steps`: “Needed for has it: Permission, shown by two fingers or an equivalent response. | Extra, never required: The key controls opening the cupboard.”
- `items.csv`, `s01-P4-3`, `steps`: “Needed for has it: Place the assigned stages in a sensible order and give one supported benefit or cost. Judge each partner's assigned turn. The pair completes the strip. | Extra, never required: A second effect from the other side of the chart.”
- `items.csv`, `s01-P4-10`: use the new spare-laptop question above. Set `answer` to “The old laptop goes to waste later. Making the new laptop still uses materials now.” Require those two linked effects in `steps`, update `samples`, and change its `wrongs.csv` example to “Keeping the old laptop means the new one uses no materials.”
- `items.csv`, `s01-P6-1`, `steps`: “Needed for has it: Refusal, shown by two fingers or an equivalent response. | Extra, never required: The shed key does not open the office.”
- For the optional key clarifications, separate the required response from extra feedback in `s01-P2-10`, `s01-P3-1`, `s01-P3-3` and `s01-P4-8`. For `s01-P6-7`, specify the two tested locations if retaining the current data.
- Raise each changed item version and its corresponding day version. Preserve all IDs.

For the layer above: none. The existing goals and unit assessment demands can be preserved.

Checked / not checked:

- **Day 1.** Traced P1-1 through P1-9, X1 and the home questions. The staged control demonstration and retest routine at `d001.md:43-57` teach X1. Checked the goal, step card, station choices, pad controls and private observations. The pad-switch state remains hidden until inspection.
- **Day 2.** Traced P2-1 through P2-11, X2 and the home comparisons. `d002.md:42-66` teaches reach, local speed, movement and confirmation. Checked the relay, both studio diagrams, scaled cord marks, playback record, repair pictures and cart map. The cart's actual school-link comparison is fresh.
- **Day 3.** Traced P3-1 through P3-12, X3 and the home questions. `d003.md:44-60` teaches identity and separate access rights. Checked the actual key shapes, both worker-key rounds, trade outcomes and art-room sequence. The exit requires an identity-versus-access explanation beyond repeating the draft rule.
- **Day 4.** Traced P4-1 through P4-10, X4 and the home questions. `d004.md:44-60` teaches resource use, continuing waste, recovery and delayed disposal. Checked the map paths, strip, chart, camera conditions and unmarked monitor picture.
- **Day 5.** Solved E1 through E4 and checked the home version. The relevant teaching is `d001.md:43-57`, `d002.md:42-66`, `d003.md:44-60` and `d004.md:44-60`, respectively. Checked the booklet, controls, view-size legend, rehearsal cards, tablet cards and private lookup. The new fault observations are withheld. The rehearsal partition and tablet order agree with their keys.
- **Day 6.** Traced P6-1 through P6-9, R1 through R5, revision and home variants. Checked all four repair panels, the pictured microphone and orientation controls, lending cards, printer stages and pottery comparisons. The scanner giveaway and shared repair reveal are counted in the section report.
- Checked the grade 3 retrieval foundations against the earlier teaching pages and the course ledger. Outside factual sources are linked in the section report. No day finding relies on an unverified recollection.
- Did not run the mechanical checks, assess minutes or audit handoffs, consistent with the narrowed assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 1 through 6 in order and traced their promises against the section plan, pieces, unit plan and relevant CSV rows. All 64 item rows are referenced on their assigned days. The 13 exit, assessment and retry stems match the section's written versions. The ordinary X1 through X4 returns reach the next meeting, and the named parts, `Show:` methods and first cuts agree. Three additional omissions prevent the days from passing. The section-level findings above are counted only there.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d001.md:96`, `u01-1.md:286`, `ledger.csv:65` | FIRM | lost | The section explicitly promises to distinguish the computer mouse from the animal and an app window from glass. The day names a mouse that moves a pointer and an app window on screen, but never gives the other meanings or directs the teacher to contrast them. The window ledger row specifically promises the wall-window comparison. | Replace the existing mouse and window sentence with an explicit contrast of both meanings. For example, “A mouse can be an animal or a device that moves a pointer. An app window is an area on the screen. A wall window has glass.” |
| `d003.md:56`, `items.csv:39`, `club.md:58-63`, `u01-1.md:96` | FIRM | lost | The C repair promises students will circle the shorter time in each location **and change the claim** that cable always wins. The actual item and sheet stop at marking the faster link. The teacher page explicitly contrasts the open offer with adult confirmation but never asks the C group to replace its universal speed claim. A child can complete the assigned repair without making that promised correction. | Within the existing two-minute comparison, have students replace “Cable always wins” with a statement supported by both rows. Add that direction to `s01-P3-6`, its expected response and the Club cards repair instructions. Keep the subsequent three-minute F repair. |
| `d002.md:62`, `d003.md:62`, `d004.md:62`, `d006.md:45-54`, `u01-1.md:115` | FIRM | handoff | Days 2 through 4 flag lasting gaps for day 6. The section specifically requires practice even when the corresponding day 5 answer is correct. Day 6 explicitly retrieves unresolved day 4 waste, but its other groups are described through the assessment errors. It assigns students without misses to cord work without saying to check their earlier flags first. A student with a persistent headphone, trust or access gap and a correct assessment has no explicit route into the promised practice. | Before forming day 6 groups, combine the day 2 to 4 flags with the day 5 marks by component. Assign the corresponding panel to either kind of flag. Reserve the cord task for students with neither kind of outstanding practice. Keep fresh scored retries limited to assigned assessment components. |
| `d003.md:40`, `s01.md:43` | SOFT | ladder | The unit's badge follow-up asks what a stranger could learn from the words. The page points to the school words and has students trace place clues. The intended idea is present, but the explicit follow-up question is lost. | In the last retrieval minute ask what the badge words could tell a stranger about the school. Then proceed to the hardware and software check. |
| `d004.md:40`, `s01.md:44`, `u01-1.md:208` | SOFT | ladder | The unit and section direct the teacher to ask who faces more traffic when a student gives only the benefit. The page says to “cue traffic.” The initial item does ask for the affected person, so the underlying task survives. | Replace “cue traffic on misses” with “ask who might see more cars on the side street.” |
| `d005.md:65-70`, `d004.md:78,86` | SOFT | handoff | The home assessment begins with yesterday's private arrow. Its supply line names the new pieces and the chime picture but leaves out yesterday's Club screen with that arrow. The action itself is present. | Add “yesterday's Club screen with its private arrow” to the day 5 home Swap line. |
| `d006.md:31,74,108`, `retry-states.md:17-23`, `materials.csv:15,17` | SOFT | handoff | The Tone and page trials hold the child's recorded R1 moves on the reverse of Repair panels. The return instruction says to return work privately, but the materials ledger carries only the retry sheet forward. A teacher could file the control record with practice and return only Fresh cases. | Name Fresh cases and the recorded Tone and page trials together in collection and return directions. Keep the repair face covered during correction. Match their use days in the ledger. |

**Counts: 3 FIRM, 4 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 1 | 1 | 0 |
| 2 | 0 | 0 |
| 3 | 1 | 1 |
| 4 | 0 | 1 |
| 5 | 0 | 1 |
| 6 | 1 | 1 |
| **Total** | **3** | **4** |

**Data fixes for the lead:**

- `items.csv:39`, `s01-P3-6`, retain the item ID and both comparisons. Set the stem to “Compare the hall and loft times. Mark the faster link at each place. Replace the claim that cable always wins.” Extend `answer`, `steps` and the meeting sample to include “Cable wins in the hall, 16 against 23. Wireless wins in the loft, 24 against 31. The faster link depends on the test.” Increment the item and day versions.
- `materials.csv:15` carry the recorded reverse into day 7 as specified in the section report.
- No changes to the six `days.csv` goals, the four assessment items or their standard mappings.

**For the layer above:** none beyond the section report's findings.

**Checked / not checked:**

- Checked every day page in full, including At home, Other rooms, Shorter or longer, Tomorrow, student directions and printed dependencies. All named dependency paths exist.
- Checked X1 through X4, E1 through E4 and R1 through R5 against their corresponding item rows, practice materials, return instructions and error letters. Compared all 51 practice references with their assigned day pages.
- Checked the named repair and return windows, the four device arrangements, the shorter routes, the stored day 4 chart for day 10 and the day 6 fold-in destinations.
- Both day-shape reports and the frame check passed. The full lesson check could not complete because the sandbox lacked a usable temporary directory. `lesson_course.py computer-science-grade-4 1 6` with browser printing disabled reported zero failures. The day 7 and 8 notices were informational.
- Printed layout, actual classroom timing, independent question solving and external factual verification were outside this reader's assignment. No additional unsafe handoff was identified. No findings rest on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:computer-science-grade-4:1": {"courses/computer-science-grade-4/u01-1/d001.md": "24968af9d50c8f97"}, "day:computer-science-grade-4:2": {"courses/computer-science-grade-4/u01-1/d002.md": "81b442909194c510"}, "day:computer-science-grade-4:3": {"courses/computer-science-grade-4/u01-1/d003.md": "d126d34ed368956f"}, "day:computer-science-grade-4:4": {"courses/computer-science-grade-4/u01-1/d004.md": "d517b8b62b165790"}, "day:computer-science-grade-4:5": {"courses/computer-science-grade-4/u01-1/d005.md": "66af0302f4c61a50"}, "day:computer-science-grade-4:6": {"courses/computer-science-grade-4/u01-1/d006.md": "d733e8ad1ec36ea8"}} -->
