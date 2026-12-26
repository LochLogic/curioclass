STATUS: FAIL
Line: section computer-science-grade-3 2.1

I read the complete section plan, all nine supporting pieces, the unit plan, the applicable course rules and the relevant data rows. The sequence from tracing to modifying to building an algorithm is coherent. The station and garden comparisons give children concrete evidence to reason from. One assessment fault remains. The art-room exit requires a conclusion that its scene does not establish.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-1.md:43-45`, `items.csv:64` | FIRM | key | E10 says the tray is too wide for the narrow door. It never establishes that the tray fits through the other doors. The key nevertheless says it fits only on the wide route. For example, doors 30 and 36 inches wide and a 40-inch tray satisfy the stated facts. A child who says neither route is known to work for the tray has a defensible answer. This breaks the requirement that the key follow from the scene. | Replace the tray sentence with “One person carries a tray wider than the narrow door but narrower than the others.” Keep the question, both rules and the comparison requirement. Make the same change in `s02-X10`. |
| `opener.md:10-18`, `u02-1.md:10,69-78` | SOFT | content | The opener gives handling and access instructions but leaves the adult explanation of the algorithm and the error register in the plan. `LESSON-DAY.md:32-35` assigns those functions to the opener. The daily pages supply much of the missing guidance individually. | Add a short explanation of the event, complete repeat passes, one chosen path and the shared ending. Give the four primary errors and their repair days in plain words, followed by the software and location-clue reminders. |
| `opener.md:16`, `u02-1.md:89,109` | SOFT | timing | The preparation allowance covers five minutes of copying and three of distribution. “Copy movable lines onto scraps” adds an unpriced task. Five labeled pieces for each of 15 pairs means 75 labels, or 150 if every child needs a separate set. Even at three seconds each that adds 3 minutes 45 seconds or 7 minutes 30 seconds. The supplied blank cards allow a simpler arrangement. | Specify that the teacher sets out blank scraps. Have each child use five quick picture marks or initials for the morning cards during the independent task, with the printed sheet as the reference. Explain how to reuse them on day 8. |
| `u02-1.md:21` | SOFT | other | Field 3 reproduces the complete third assessment question and its key, although `UNIT-PLAN.md:249-252` places the whole assessment in the unit plan. The wording currently agrees with the item row. | Delete the duplicated question and answer. Retain the item ownership, reservation and link to unit field 5. |

**Counts:** 1 FIRM, 3 SOFT.

**Data fixes for the lead:** In `data/plans/computer-science-grade-3/items.csv`, row `s02-X10`, replace `One person carries a tray too wide for the narrow door.` in `stem` with `One person carries a tray wider than the narrow door but narrower than the others.` Advance the item version under the existing version rule. Keep the id, answer, comparison look-fors and error D.

**For the layer above:** Amend `s02.md:69` to establish that the tray is wider than the narrow door and narrower than both wide doors. Its sample currently asserts that the tray fits on the wide route without giving that fact. This is the same assessment fault counted above.

**For the layers below:** Day 7 needs the connection between the printed yes/no paths and the words “if” and “otherwise” before the exit. Carry the corrected E10 scene through the generated day 10 slip. See the days report for the remaining advisory findings.

**Checked / not checked:**

- Read `u02-1.md`, `family.md`, `game.md`, `garden.md`, `morning.md`, `opener.md`, `record.md`, `sort.md`, `square.md` and `station.md` in full.
- Checked unit ownership, standards, error letters, materials, reserved cases, source mapping, planned retrieval and the handbacks from day 6 through the mid-year check.
- Verified the sorting tree. Paper stops after the first question. The key and spoon separate at the second. Verified the square turns and the station timelines.
- Checked the reserved assessment questions individually against the teaching sequence and student-facing material.

| Check | Where taught | Answer exposure checked |
|---|---|---|
| Day 11, item 1, packing algorithm | `d007.md:38-50`, `d008.md:42-58`, `d009.md:44-57` | Morning cards, whistle game, square and original builds contain the structures. The complete packing solution and its supplies are reserved. |
| Day 11, item 2, reading spot | `d010.md:42-64` | Station and garden work teaches comparison. Neither Kit and Ren nor the prior-list decision appears in practice. |
| Day 11, item 3, ticket machine | `d001.md:43`, `d008.md:38` | Checked the drum diagram and software retrieval. The ticket-machine explanation remains in teacher material. |
| Day 11, item 4, identifying clues | `d003.md:42-54`, `d007.md:54` | Checked the team poster and earlier profile work. The puzzle, school and street combination is reserved. |
| Day 12, item 1, puppet cards | `d007.md:38-50`, `d009.md:44-57` | The curtain, four steps and audience-dependent greeting are absent from teaching examples. |
| Day 12, item 2, painters | `d010.md:42-64` | The booking, easel and supplies delay are reserved. |
| Day 12, item 3, lighted arrow | `d001.md:43`, `d008.md:38` | The sign and its button are absent from the sound trace. |
| Day 12, item 4, identifying details | `d003.md:44-54`, `d007.md:54` | The name, club meeting place and neutral hobby are reserved. |

- Verified the day 7 source against the [archived Year 3 overview](https://www.raspberrypi.org/curriculum/archived/key-stage-2/data-and-information-branching-databases), [lesson 3](https://www.raspberrypi.org/curriculum/archived/key-stage-2/data-and-information-branching-databases/creating-a-branching-database) and [lesson 4](https://www.raspberrypi.org/curriculum/archived/key-stage-2/data-and-information-branching-databases/structuring-a-branching-database). They support grouping objects with yes/no questions and ordering the questions. Individual resource files and their rights notices remain unchecked under L149.
- Errors C and D, and the unit 1 sample errors E and F, are marked from memory in the source register. The invented cases and timing estimates remain untested.
- Both requested dayshape reports showed no section 2.1 fault. The unrelated plan finding was day 23 in `u04-1.md`.
- `lesson.py check` stopped because the sandbox had no usable temporary directory. The read-only frame check returned zero failures. The individual in-memory piece checks returned zero failures.
- The separate sensitivity review, rendered print fit and classroom trial remain outstanding.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:computer-science-grade-3:2.1": {"courses/computer-science-grade-3/u02-1/family.md": "076e10fe84ec4697", "courses/computer-science-grade-3/u02-1/game.md": "f5966c9997b3d378", "courses/computer-science-grade-3/u02-1/garden.md": "8f3c3f7addd3e209", "courses/computer-science-grade-3/u02-1/morning.md": "5acb9a19f5cfce76", "courses/computer-science-grade-3/u02-1/opener.md": "512e8e4b016777f1", "courses/computer-science-grade-3/u02-1/record.md": "dd78fd72ba52c586", "courses/computer-science-grade-3/u02-1/sort.md": "6037115f9d7b6dac", "courses/computer-science-grade-3/u02-1/square.md": "fbd821050ba509fe", "courses/computer-science-grade-3/u02-1/station.md": "50689fe772965add", "docs/courses/computer-science-grade-3/u02-1.md": "b11eb543ee4f6d85"}} -->
