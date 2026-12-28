STATUS: FAIL  
Line: section computer-science-grade-3 4.1

I read the complete section plan, all 15 non-day pieces, unit plan 4, the relevant course rules and ledger rows, and the four teaching days. The progression from checking records to investigating a sorter is coherent. The weather counts, garden counts, flag inventory, car runs and sorter paths agree with their intended keys. One printing contradiction needs correction before the final read. The remaining concerns concern instructional clarity and coordination with the earlier unit.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-1.md:120,164,174` | FIRM | content | The plan promises two new printed items per child. Day 23 requires Weather, a separately issued Display and Garden spots carrying E23. Even counting the combined exit as one item, that is three new items per child, or 90 for 30 children against the allowance of 60. `materials.csv:50-52` assigns all three individually. Kit 21, `voice.txt:7`, includes the exit in the two-item limit. Display first enters the course on day 23. | Keep Weather and the combined Garden spots and E23 sheet individual. Supply a covered, reusable comparison chart at each table or station and a large board version. Have children record the comparison and limit in their notebooks. Update the opener, day 23 print directions and day 24 recount directions accordingly. Preserve the prediction before revealing the chart. |
| `u04-1.md:114,158,174-175` | SOFT | engine | The graph instrument is identified and timed, but its job is implicit. `UNIT-PLAN.md:115-120,263-265` asks for the job and minutes with the instrument. | Add `bar-graph (light), show why, 8 minutes` to the day 23 heading, identifying the selection and comparison from minutes 22 to 30. |
| `u04-1.md:75,220-222,236` | SOFT | ladder | The sorter trial keeps the test fixed, which supplies experience for item 4. It leaves the reason for rejecting a different test set implicit. That reason is indispensable to the year-end question. | During the tally review ask what would become uncertain if the second trial used different drawings. Establish that a score could change because the new drawings were easier. Keep the reserved stamp example and competing scores unseen. |
| `u04-1.md:91,108`; `record.md:36` | SOFT | timing | The persistent F retry is explicitly outside the lesson, but the directions do not explain when the affected child takes the fresh form afterward. The ordinary day 27 allocation already occupies 5 + 8 + 25 + 2 = 40 minutes. | Specify that a child needing the separate five-minute shell retry completes the affected fresh form in a separately supervised sitting afterward. Reserve its original four minutes and keep its answers hidden. |
| `u04-1.md:128,261`; `opener.md:26` | SOFT | handoff | The section accounts for all 30 builds, but its distribution differs from the earlier teacher directions. The earlier schedule assigns five turns on each unplugged day. This section accommodates four during each lesson and three separately. The totals agree, but the earlier teacher could arrive expecting all five to fit. | Add a cross-reference to the earlier hand-off explaining that each fifth unplugged-day turn has a separate supervised five-minute appointment. Identify when the appointment occurs and when its result comes back. |

Counts: 1 FIRM, 4 SOFT

Data fixes for the lead:

- `materials.csv:51`, `graph display` — change `per` from `student` to `table`. Retain made day 23 and used days 23 and 24. Set `note` to `One covered reusable comparison chart per table or station. Reveal after individual predictions. Record comparisons and limits in notebooks. Supply a large board equivalent and reuse the chart for the day 24 recount.`
- Keep the individual `weather grid` and `day 23 papers` rows. No change to the exit standards, keys or error letters.

For the layer above:

- Reconcile `s04.md:141` and the unit 3 directions at `u03-1.md:369`, `u03-1/opener.md:38` and `u03-1/d020.md:60` with the separate fifth turns. The executable distribution is 6 + 6 + 4 + 3 + 4 + 4 = 27 in class, plus three separate five-minute turns. The first four-minute board and pair sequences on the unplugged days and the protected sorter trials explain the displacement.
- `scope-and-sequence.md:114` says the training set leaves a kind out. Change this to `has few examples of one kind`. The frame's unit 4 row, `days.csv:26`, `s04.md:22` and `sorter.md:20` all specify one initial side-view spider. Preserve that example and the resulting mixed-path majority.

For the layers below:

- Correct day 23's print and comparison arrangements with the section finding above.
- Resolve the two Kit 21 mechanical failures described in the days report without discarding the required day 18 retrieval.
- Strengthen the individual checks and evidence-limit instruction described below.

Checked / not checked:

- Read all eleven section fields, all four day blocks and every piece, including the SVG drawing instructions and accessible descriptions. Checked the relevant rows of `days.csv`, `items.csv`, `wrongs.csv`, `parts.csv`, `errors.csv`, `handbacks.csv`, `materials.csv`, `ledger.csv`, `hard-to-see.csv`, `source-map.csv`, `sources.csv` and the instrument entries.
- Both verbose day-shape reports passed. The plans report checked 22 teaching days with zero exceptions. `frame.py check computer-science-grade-3` returned zero failures and the existing pending base-text marker.
- The filtered `lesson.py check` stopped because the sandbox supplied no usable temporary directory. Direct read-only `check_piece()` calls returned no failures for all 15 pieces. Printed page fit was not verified.
- **Assessment 1 and R1.** `d022.md:42-55` teaches heading, evidence, misplaced values and missing observations. `flags.md:12-22` supplies limits and observations without the decisions. Checked the pencil replacement against `s04.md:105`. Neither reserved inventory occurs in the teaching pieces.
- **Assessment 2 and R2.** `d023.md:43-63` teaches scale, matching dates and comparison. `runs.md:14-28` correctly represents four far runs on tile and two on felt. The fresh plane records give two far flights in each group. Checked the reserved materials and practice displays for answer exposure.
- **Assessment 3 and R3.** `d024.md:44-64` teaches reach, private return, alternative responses and declining. The mural and banner collection plans remain unseen during practice. The defective practice ballots require correction.
- **Assessment 4 and R4.** `d025.md:44-64` supplies the fixed-test experience, changed training labels and limits of the result. Checked both reserved retest cases against `s04.md:61,108`. The reasons for choosing comparable evidence deserve the explicit teaching noted above.
- **Assessment 5 and R5.** `u03-1/d018.md:43-57` and `d023.md:39` teach carrying forward the value. The two reserved traces yield 9, 5, 11, 8 and 7, 12, 10, 14.
- **Assessment 6 and R6.** `u03-1/d019.md:43-61` teaches locating the wrong condition and testing both paths. `d025.md:46` retrieves the distinction. The reserved mat and lamp conditions and their corrected outcomes agree with the unit plan.
- Verified the [archived Year 4 Data logging overview](https://www.raspberrypi.org/curriculum/archived/key-stage-2/data-and-information-data-logging) and [publisher's resource terms](https://teachcomputing.org/terms-conditions). The lesson titles and qualified license statement are supported. Individual downloads and third-party rights remain pending under L149.
- Opened the recorded sensitivity references, including [DREDF](https://dredf.org/), [NCDJ's disability language guide](https://cronkite.asu.edu/ncdj/disability-language-style-guide), [Colorín Colorado's family resources](https://www.colorincolorado.org/families), [Autistic Self Advocacy Network](https://autisticadvocacy.org/) and [W3C's accessible writing guidance](https://www.w3.org/WAI/tips/writing/). DREDF and ASAN identify their community leadership. This contributor read does not replace the separate sensitivity read.
- No factual conclusion rests on memory. Class timing and accessibility were assessed from the written instructions. No classroom trial, software trial or visual-quality review was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:computer-science-grade-3:4.1": {"courses/computer-science-grade-3/u04-1/display.md": "1d12889356314421", "courses/computer-science-grade-3/u04-1/evidence.md": "f5a0f1adab559c4b", "courses/computer-science-grade-3/u04-1/family.md": "760f05640233eef5", "courses/computer-science-grade-3/u04-1/flags.md": "bedef927cb2af438", "courses/computer-science-grade-3/u04-1/garden.md": "4f12707204d9e7a2", "courses/computer-science-grade-3/u04-1/guesses.md": "c6744c3e34cf457f", "courses/computer-science-grade-3/u04-1/key-labels.md": "8ece382f01f20c00", "courses/computer-science-grade-3/u04-1/log.md": "1dc1dd666f168070", "courses/computer-science-grade-3/u04-1/opener.md": "a54f9fdcf79c3fa7", "courses/computer-science-grade-3/u04-1/record.md": "321a0b83796d9ccd", "courses/computer-science-grade-3/u04-1/runs.md": "ae7c99ad285fce8f", "courses/computer-science-grade-3/u04-1/sorter.md": "b97e24e45f39159e", "courses/computer-science-grade-3/u04-1/spots.md": "cc1718fb2318f6a5", "courses/computer-science-grade-3/u04-1/stock.md": "9625bd5ebd55171e", "courses/computer-science-grade-3/u04-1/weather.md": "2d6109de581eadb8", "docs/courses/computer-science-grade-3/u04-1.md": "de208f3bbcc21d21"}} -->
