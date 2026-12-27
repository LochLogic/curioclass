STATUS: FAIL
Line: days computer-science-grade-2 21-25

I read days 21 through 25 in order, including their headers, teacher pages, short schedules, home versions, student pages, questions, keys and referenced pieces. All five use the explicit engine and provide retrieval, visible checks, independent work and exits. Day 25 has one independent FIRM because its displayed title tells children which bird pose the sorter misses before they make their own predictions. The day 24 fresh-card fault is counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d025.md:20,25,55,110-114 | FIRM | content | The displayed student page is titled “Why did the sorter miss the sitting birds?” The build prints that title above the student work (`scripts/lesson.py:2515-2519`). This supplies the missed pose before `s04-P25-5` asks children to predict for the five pictures and `s04-P25-6` asks them to show the misses for each pose. Both pictured sitters are identifiable. Unit plan `s04.md:17` requires individual guesses before the labels are uncovered and the mistakes diagnosed. The title gives away the sitting-bird result of that same task. | Change the title to “What will the sorter guess?” Retain the question about the sitting birds for discussion after all five guesses have been committed and checked. Keep the wide-leaf exit unchanged. |
| d021.md:31,61 | SOFT | other | The late-math path calls for a supplied graph, but the printed `mat.md:11` is blank and Before class only names the trays and supplies. The teacher can prepare the graph from the second tray, but the preparation is implicit. | Add “If math is running late, draw the second tray’s four red and one yellow pictures on a spare mat before class. Leave its counts blank.” Keep it covered until independent work. |
| d022.md:55,65-73 | SOFT | ladder | Children practice refining a spoken question and tallying answers. Their first explicit attempt to represent a question in a drawing is the exit. Dictation and pointing preserve access, but a child who understands the question may draw the answer instead. | During Together, show how two empty tally spaces beside game pictures can stand for a question about picks. Leave the shelf picture unseen and remove the game model before the exit. |
| d023.md:49-55,67 | SOFT | content | The teacher explicitly explains the unfair consequence, while the children's required signals identify winners and visibility. The partner direction asks for the result without explicitly requesting the causal link in `days.csv:24`. A child could name both winners without explaining why the choice changed. | In the existing 45-second partner turns, have the first navigator explain whose votes were omitted and the second explain how including those votes changed the winner. Accept equivalent linked pointing. |
| d024.md:55 | SOFT | other | `s04-P24-7` asks which seats got no token. Its ledger skill is `g2-ai-training-data`, although this is the day 23 invitation repair, error D. The question and answer themselves are sound. | Correct the item's skill to `g2-data-questions`. Keep the five-minute repair and its existing wording. |
| d025.md:65 | SOFT | one-adult | The teacher has 45 ÷ 30 = 1.5 seconds per child to inspect a moving sideways trace and its link to three separate examples. The page says that pointing to birds alone is insufficient. A single simultaneous sweep could finish before the teacher reaches the later desks. | Have children hold the sideways span on the leaf with one hand and repeatedly sweep the matching examples with the other until scanned. Accept a stable equivalent gesture. Preserve the 45-second scan and partner explanations. |

Counts: 1 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 21 | 0 | 1 |
| 22 | 0 | 1 |
| 23 | 0 | 1 |
| 24 | 0 | 1 |
| 25 | 1 | 1 |

Data fixes for the lead:

- `items.csv:193`, row `s04-P24-7`, change `skill` from `g2-ai-training-data` to `g2-data-questions`. The invitation comparison belongs to `data/progressions/computer-science.csv:39`, and the sorting skill is on line 33.
- `days.csv:22`, day 21 `supplies`, append `retry packet, family note` to match `d021.md:18` and `materials.csv:61,88`. Both are already provided for in the day and materials ledger.
- The day 24 trial-direction change is listed once in the section report.

For the layer above: none.

Checked / not checked:

- Checked the engine shape, role order, student goals, `drop_first`, `look_back`, `Show:` lines, teacher responses, independent tasks and exit handoffs against the section plan and all columns of the five day rows.

| Day | Full minutes | Short minutes | Independent work and visible check |
|---|---|---|---|
| 21 | 3 + 5 + 3 + 8 + 4 + 7 = 30 | 3 + 4 + 3 + 8 + 7 = 25 | Eight minutes. Fingers for each row, then correction of the table. Day 20 box group prompted individually. |
| 22 | 3 + 3 + 5 + 8 + 3 + 8 = 30 | 3 + 2 + 4 + 8 + 8 = 25 | Eight minutes. Boards for the tie, changed tally and relevant row. Ribbon errors A and B repaired. |
| 23 | 3 + 4 + 4 + 10 + 3 + 6 = 30 | 3 + 2 + 4 + 10 + 6 = 25 | Five minutes of solo repair plus three minutes of private drawing for the observed group. Cards for both winners and visibility. Error C repaired. |
| 24 | 3 + 3 + 5 + 10 + 3 + 6 = 30 | 3 + 2 + 4 + 10 + 6 = 25 | Ten minutes. Cards for width, beak and selected question. Errors D and J repaired. |
| 25 | 3 + 3 + 5 + 12 + 7 = 30 | 3 + 3.5 + 12 + 6.5 = 25 | Five minutes of individual trials plus five minutes of drawing for the observed group. The other group has 3.75 additional minutes of independent checking before packing. Cards for features and labels. Previous mixed-split group prompted. |

- Checked exit timing separately. Day 21 uses 30 + 60 + 90 + 240 = 420 seconds. Day 22 uses 30 + 90 + 30 + 90 + 240 = 480 seconds. Day 23 uses 30 + 90 + 240 = 360 seconds, scanning during paired explanation. Day 24 uses 60 + 60 + 240 = 360 seconds. Day 25 uses 45 + 45 + 90 + 240 = 420 seconds, reduced to 390 seconds on the short path. Partner turns run simultaneously across 15 pairs.
- Checked after-class marking. Days 21 and 24 allow 30 × 10 seconds = 5 minutes. Day 22 allows 30 × 20 seconds = 10 minutes. Days 23 and 25 allow 30 × 10 + 15 × 20 seconds = 10 minutes each.
- Checked the independent reading requirement across student pages, questions and associated sheets using `lesson.words()`. The student pages with their referenced questions count 49, 40, 44, 48 and 45 words respectively. All five print lines require the teacher to read every word and picture aloud. The full sets contain additional labels, including covered and alternate materials. No independent reading over the course ceiling is required. Kit 21's teacher-prose allowance is 720 words for 30 minutes, and the five pages count 716, 710, 718, 712 and 714.
- Checked safety, invented cases, neutral prompts, private records, alternative responses and home versions. No live polling, personal disclosure, device requirement or unsafe movement was found.

**Exit and observation review**

| Item | Where taught | Where the answer was sought and result |
|---|---|---|
| X21 | `d021.md:39,45-49` teaches counting, asking, observing and measuring, with a number and description distinguished. | Checked `objects.md`, `leaves.md`, `mat.md`, `span.md:11`, the student page and teacher speech. The ribbon gives the records, leaving the methods for the child. No copied answer. |
| X22 | `d022.md:41,45-55,65-67` teaches why best is unsettled and how to make a checkable question. | Checked `games.md`, `shelves.md:9-11`, student frames and preceding speech. The shelf question remains open. The paper comparison is in the teacher key. |
| E1, day 23 | `d022.md:47-55,65-73` and `d023.md:37,59` teach refinement against an observable or countable record. | Checked both `marks.md` and `tabs.md`, the shelf return, tally and spoken prompt. Both versions permit a checkable question. Models are removed and neither design supplies the question. |
| X23 | `d023.md:45-55,59,67` teaches invitation coverage and missing votes. | Checked `seats.md`, `visits.md:11`, the ballot narration and student page. Children must connect departure with the opening of voting. Reading that sequence is the intended work. |
| X24 | `d024.md:43-57` teaches the two features, complete separation and rejection of a mixed split. | Checked `examples.md`, `paths.md`, `trials.md` and `perch.md`. Both routes remain available. The new tall bird requires the child to select a route. The exit remains unscored. |
| E1, day 25 | `d022.md:47-55,65-73` and `d023.md:59` establish the checkable-question skill. | Checked `covers.md`, `jackets.md`, the retained bookmark materials and `d025.md:57-61`. Both designs permit an independent comparison. The earlier drawing is reopened only for its owner's private clarification. |
| X25 | `d024.md:43-57` and `d025.md:47-55` teach how the first separating question controls predictions and how omitted poses can produce mistakes. | Checked `mixed.md`, `poses.md`, `broad.md`, the student title and preceding teacher speech. The new wide leaf and supplied guess require explanation from the examples. The day title discloses the earlier sitter result, but does not disclose this exit's explanation. |

- Confirmed the day 20 return and the day 21 through 25 handoffs against `handbacks.csv:52-59`. Day 26 receives the observation once. Day 27 receives the deferred feedback and repairs. Their unwritten pages remain unverified.
- Both dayshape reports found no fault in these five days. The frame check passed. The filtered lesson check reported zero failures in all five day files with browser printing disabled. Its three relevant notes concern the unwritten receiving days.
- The ordinary lesson check could not use a temporary directory in the read-only sandbox. Printed page counts and physical classroom timings remain untested. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:computer-science-grade-2:21": {"courses/computer-science-grade-2/u04-1/d021.md": "9ad8634ef56d4e2a"}, "day:computer-science-grade-2:22": {"courses/computer-science-grade-2/u04-1/d022.md": "dea2f23ba2d439f4"}, "day:computer-science-grade-2:23": {"courses/computer-science-grade-2/u04-1/d023.md": "8812c7592d01b324"}, "day:computer-science-grade-2:24": {"courses/computer-science-grade-2/u04-1/d024.md": "eef30d94513f0bbb"}, "day:computer-science-grade-2:25": {"courses/computer-science-grade-2/u04-1/d025.md": "156244692b9eb21d"}} -->
