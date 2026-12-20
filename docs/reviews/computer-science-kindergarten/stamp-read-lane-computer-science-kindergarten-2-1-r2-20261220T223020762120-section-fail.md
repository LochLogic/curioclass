STATUS: FAIL  
Line: section computer-science-kindergarten 2.1

I read the full section plan, all 30 non-day pieces, the unit plan, the relevant course rules and the associated data rows. The progression from following steps to changing and making them is sound. The section needs two handoff repairs before final read. One changes the situation used to recover earlier evidence. The other leaves a required maker retry to the teacher.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-1.md:102 | FIRM | handoff | The private day 6 retry introduces a teacher counting returns. The original `s01-P2` scene concerns a child finding a returned tablet before permission to start. The section's question also differs from `s02-P7-4` in items.csv:98. | Restore the original cart scene and use the exact question from `s02-P7-4`, “How could your rule help when the child finds the tablet on the cart?” Keep the two private turns and the drawing alternative. |
| u02-1.md:77,127 | FIRM | handoff | Handbacks.csv:44 requires everyone to retry `s02-X8e`. The teacher names the chooser during the changed run, but children independently retry only the prediction and movement. A child who attributed the change to the computer need never reconsider that answer. | Within the two-minute independent changed run, have each child indicate who chose the replacement before the teacher confirms it. Accept a human chooser. Keep unheard explanations blank. |
| u02-1.md:3 | SOFT | other | The header omits the day range and counts by kind required by UNIT-PLAN.md:237-238. | Add “Days 7 to 11. Four Understanding days and one Application day.” |
| u02-1.md:100,178 | SOFT | other | The plan still calls for a source row, pictures and a finished read-aloud that now exist. | Identify source `7A` as recorded and replace the completed production tasks with a reference to the supplied pieces. Retain the untested timing qualification. |
| key-midyear.md:21,32-35,43-56 | SOFT | other | Literal question marks replace quotation marks and apostrophes throughout the teacher script. This is present in the source text itself. | Restore opening and closing quotation marks and possessive or contraction apostrophes. Preserve genuine question marks. |
| edit.md:7 | SOFT | other | The piece directs the teacher to save the solo goal on the back. Day 11 uses the student page's plan box. This leaves two competing locations for the evidence. | Say “Keep the student page's goal drawing with this sheet. Save the original strip below the change boxes.” Mirror the wording in materials.csv:32. |

Counts: 2 FIRM, 4 SOFT

Data fixes for the lead:

- `items.csv:75`, `s02-X11a`, replace the nonmeeting sample with “Covers the first tap with a move and leaves the last space empty.”
- `wrongs.csv:81`, `s02-X11a`, make the same replacement in `shown`, retaining error A. The present example requires moving an inseparable printed card.
- `materials.csv:32`, `change pictures`, align the note with the revised `edit.md` teacher note above.

For the layer above:

- Correct the `s02-X11a` sample and wrong-answer row as specified above. `harbor.md:7,11` fixes the first two actions in an intact strip. Removing the first tap and leaving its space empty is impossible with that material. Preserve the valid key accepting either supplied ending and the separate solo planning evidence.
- No change to the unit goals, boundaries, pacing or assessment design is needed.

For the layers below:

- Day 7 inherits an additional cart exit instruction through its piece notes.
- Day 9 needs the independent maker retry.
- Day 10 should expose the conditional vase question directly on the teacher page.
- Day 11 should reconcile the goal-record location and make delivery of the tester's feedback explicit.

Checked / not checked:

- Read all required section fields and pieces, including the midyear key, family note, record sheet and SVG source. Checked depicted states and actions against their intended use. Visual polish was outside this read.
- Both day-shape reports returned zero exceptions across 22 teaching days. The frame check returned zero failures.
- The ordinary lesson check stopped because the sandbox had no usable temporary directory. The no-browser rerun reported zero failures for the seven section day files. Direct non-print checks of all 30 pieces also returned zero failures. The repository-wide rerun had not finished at reporting time. Printed pagination remains unchecked.
- Verified the four standard IDs and their intended scope against the [2026 CSTA standards](https://csteachers.org/wp-content/uploads/2026/07/2026-CSTA-PK%E2%80%9312-Computer-Science-Standards.pdf).
- Verified the handwashing sequence and minimum scrub duration against [About Handwashing](https://www.cdc.gov/clean-hands/about/index.html) and checked the [agency materials guidance](https://www.cdc.gov/other/agencymaterials.html).
- Verified the grouping sequence against [Label and match](https://www.raspberrypi.org/curriculum/archived/key-stage-1/data-and-information-grouping-data/label-and-match), [Describe an object](https://www.raspberrypi.org/curriculum/archived/key-stage-1/data-and-information-grouping-data/describe-an-object) and [Making different groups](https://www.raspberrypi.org/curriculum/archived/key-stage-1/data-and-information-grouping-data/making-different-groups). Checked the [published terms](https://teachcomputing.org/terms-conditions). Downloaded resources and third-party rights remain unchecked.
- Error hypotheses are marked from memory in the supplied register. Timing feasibility is a paper calculation, untested with children. No verdict finding depends on an outside fact recalled from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:computer-science-kindergarten:2.1": {"courses/computer-science-kindergarten/u02-1/badges.md": "4d82ed1bcbf2eb17", "courses/computer-science-kindergarten/u02-1/bin.md": "40a7113d5e5361c9", "courses/computer-science-kindergarten/u02-1/blankmats.md": "daa610cb774ea92b", "courses/computer-science-kindergarten/u02-1/dance.md": "723f7882230779fb", "courses/computer-science-kindergarten/u02-1/draw.md": "18c431d44decd8af", "courses/computer-science-kindergarten/u02-1/drum.md": "ef61743146bbfe0e", "courses/computer-science-kindergarten/u02-1/edit.md": "25c5b8bcbcf31a95", "courses/computer-science-kindergarten/u02-1/family.md": "17d9f982f26cb56e", "courses/computer-science-kindergarten/u02-1/game.md": "9302075af7ea0d09", "courses/computer-science-kindergarten/u02-1/harbor.md": "f5278663374dd29f", "courses/computer-science-kindergarten/u02-1/hats.md": "e172162dfd837482", "courses/computer-science-kindergarten/u02-1/key-midyear.md": "8723ff7a70980184", "courses/computer-science-kindergarten/u02-1/match.md": "43bd874192274366", "courses/computer-science-kindergarten/u02-1/moon.md": "a4c37a839695d727", "courses/computer-science-kindergarten/u02-1/opener.md": "1cf8378091f9d75e", "courses/computer-science-kindergarten/u02-1/paint.md": "037de7873d990cd8", "courses/computer-science-kindergarten/u02-1/phone.md": "ee57ce503e279cb9", "courses/computer-science-kindergarten/u02-1/pond.md": "8aed08461567eddc", "courses/computer-science-kindergarten/u02-1/poster.md": "5d328a1ce3d1068b", "courses/computer-science-kindergarten/u02-1/record.md": "c9c91ab630708228", "courses/computer-science-kindergarten/u02-1/sandwich.md": "33de77bef8e020d4", "courses/computer-science-kindergarten/u02-1/school.md": "382bc4b9995874eb", "courses/computer-science-kindergarten/u02-1/shapes.md": "825577a747aa9006", "courses/computer-science-kindergarten/u02-1/story.md": "3fa3e8d48da7c27e", "courses/computer-science-kindergarten/u02-1/supply.md": "a90a03a731f9ea91", "courses/computer-science-kindergarten/u02-1/trays.md": "c43d02e7e65ccd8f", "courses/computer-science-kindergarten/u02-1/turns.md": "d535b6a972cdc3dc", "courses/computer-science-kindergarten/u02-1/turtle.md": "ece9887bfe06f0c1", "courses/computer-science-kindergarten/u02-1/vases.md": "eded443d6ceffd5e", "courses/computer-science-kindergarten/u02-1/wash.md": "d54817a1bd69605a", "docs/courses/computer-science-kindergarten/u02-1.md": "964f5b62fd16f09e"}} -->
