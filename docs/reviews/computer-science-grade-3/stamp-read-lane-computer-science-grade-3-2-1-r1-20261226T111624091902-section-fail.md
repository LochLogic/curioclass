STATUS: FAIL  
Line: section computer-science-grade-3 2.1

I read the complete section plan, all nine supporting pieces, the unit plan, the applicable frame and scope lines, the course defaults, the specified kit rules and the relevant CSV rows. The progression from tracing to modifying, making and comparing algorithms is sound. Three FIRM findings remain. The section changes a prescribed assessment item, releases pairs before the required individual check on two days, and loses the shorter-year handoff. The day 10 allocation also needs a decision at the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-1.md:19-21,49,55 | FIRM | content | The plan directs the writer to use unit field 5, then substitutes a leaf sticker printer for the ticket machine prescribed by s02.md:43. The substitution also reaches items.csv:67 and errors.csv:17. The stated earlier ticket kiosk is unsupported by the preceding course items. Day 5 uses Mute and day 6 uses Undo. | Restore the ticket machine, ticket output and corresponding software explanation from s02.md:43 throughout field 3 and the affected rows. Remove the unsupported kiosk explanation. Retain the unseen input-to-output task. |
| u02-1.md:107-108,175 | FIRM | engine | ENGINES.md:53 requires the individual showing before release to pairs. Day 7 gives pairs four minutes of independent weather runs before checking boards. Day 10 gives pairs the arrival-order run and switches drivers before checking individual boards. Both checks have genuine teacher moves, but arrive too late. | On day 7 keep the literal demonstration teacher-led, then have every child show the first sort before releasing pairs. Keep the second split and its check. On day 10 have everyone mark and show Beck's arrival and first available square as part of the first strip, check and repair that mark, then release pairs. Retain the slot check afterward. Apply the same order to both day pages and the short versions. |
| u02-1.md:93-156 | FIRM | handoff | The shorter-year path in s02.md:98 and scope-and-sequence.md:171-179 expressly folds modification into day 7's last ten minutes and requires a partner check of the changed path at day 9's opening. Neither day block carries that branch. Day 9 instead assumes an available X8 submission. | Add a shorter-year branch to both blocks and their day pages. Reserve day 7's last ten minutes for a four-minute one-card modification and test followed by the six-minute X7. Keep the changed cards. On day 9 retain the three-minute retrieval, add a two-minute partner test before drafting and take those two minutes from optional explanations. Use the observed missing path to select the C group. |
| u02-1.md:78,192 | SOFT | handoff | Unit field 3 explicitly asks for a restatement of device rules. The section recalls the diagrams but omits that reminder. The four days themselves are unplugged. | Add the two-hands and cords-behind-the-table reminder to the day 8 diagram review. Keep the task entirely on paper. |
| opener.md:10-18 | SOFT | content | The opener gives usable logistics and safeguards but omits the adult explanation and plain-language error register specified in LESSON-DAY.md:32-33. Those currently sit in the plan. | Add the short explanation of complete repeat passes, one selected path, the shared ending and fixed needs, followed by the A-F contrasts and their repair locations. |
| u02-1.md:176 | SOFT | handoff | “Yesterday's group” could be read as the group that entered day 9 with an X8 error. handbacks.csv:23 instead routes the children whose returned X9 builds show gaps. | Identify the group from X9, explicitly including missing events, order, counts and either path. Require an individual trace before the pair changes its shared cards. |

Counts: 3 FIRM, 3 SOFT.

Data fixes for the lead:

- `items.csv`, `s02-E3`: replace `stem` with “A child presses a key on a pretend ticket machine. A paper ticket comes out. What does the software do between the press and the ticket?” Replace `answer` with “The ticket program reads the key press and tells the printer to print the ticket.” Update `steps` to reserve the ticket machine and require the press-to-program-to-print connection. Replace `samples` with that answer and “The key pushes paper out.” Increment the item version.
- `wrongs.csv`, `s02-E3`: set `shown` to “The key pushes paper out.” Retain error E.
- `errors.csv`, stretch 2, E: set `error` to “Says the input part itself produces the ticket.”
- Resolve the day 10 timing conflict below before changing `days.csv:11`.

For the layer above:

- **Day 10 allocation.** `s02.md:86` allocates 3 + 6 + 8 + 11 + 8 + 4 = 40 minutes. `days.csv:11` allocates 3 + 4 + 6 + 10 + 4 + 13 = 40. The latter includes the five-minute D repair required by `errors.csv:16` and `handbacks.csv:24`. Adding that repair to the unit allocation would require 45 minutes. The section follows the CSV. The lead should reconcile the two instructions explicitly. A workable allocation for the unit is three minutes of retrieval, four of modeling, six of guided timelines, ten of independent work including X9 repair, four of partner challenges, seven for the claim, five for D and one for collection. Preserve the day 11 feedback-only return.
- **Day 12 puppet sample.** `s02.md:50` requires the puppet to enter, but its Meets example starts by facing front. `items.csv:69` correctly requires entry. Change the unit sample's beginning to “When the curtain rises, enter.” Keep the four-step repeat and both greetings.
- **Teacher prose limits.** `DEFAULTS.md:5` states 600 words. `scripts/lesson.py:602-606` applies the kit 21 ceiling of 960 words for 40 minutes. Clarify the kit 21 exception in the governing guidance. I used the active kit's mechanical ceiling and did not count the discrepancy against the days.

For the layers below:

- Carry the corrected showing order and shorter-year branch into days 7, 9 and 10.
- Supply complete 30-minute alternatives for days 8 through 10, as detailed in the days report.

Checked / not checked:

- Checked all four daily exits, the four reserved mid-year items and four replacement forms against the teaching sequence, pieces and item rows. The complete algorithms, effects comparisons, software traces and identifying clues have instructional precedents. The sticker substitution is the assessment alignment fault above.
- Checked the sorting-tree destinations, square turns, eight-square timelines, route labels, seated alternatives, private codes, family note, return schedule and rotating marking load. Thirty slips at 15 seconds plus ten additional 15-second reads give 600 seconds, or ten minutes.
- Verified the sorting idea against the [archived unit overview](https://www.raspberrypi.org/curriculum/archived/key-stage-2/data-and-information-branching-databases), [lesson 3](https://www.raspberrypi.org/curriculum/archived/key-stage-2/data-and-information-branching-databases/creating-a-branching-database) and [lesson 4](https://www.raspberrypi.org/curriculum/archived/key-stage-2/data-and-information-branching-databases/structuring-a-branching-database). The public descriptions support the use of attribute questions and ordered splits. The downloadable packages and file-specific rights remain unchecked under L149.
- Errors C and D are marked from memory in the section. The unit also labels E and F from memory. I used no remembered outside evidence for a finding.
- Both requested dayshape reports returned no finding for section 2.1. The reported day 23 issue is outside this read. `frame.py check` returned zero failures and the existing pending base-text marker.
- The full filtered lesson check stopped because the sandbox had no writable temporary directory. The scoped `lesson_course.py` check with printing disabled returned zero failures across all four days and nine pieces. Printed fit and classroom performance remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:computer-science-grade-3:2.1": {"courses/computer-science-grade-3/u02-1/family.md": "076e10fe84ec4697", "courses/computer-science-grade-3/u02-1/game.md": "f5966c9997b3d378", "courses/computer-science-grade-3/u02-1/garden.md": "8f3c3f7addd3e209", "courses/computer-science-grade-3/u02-1/morning.md": "5acb9a19f5cfce76", "courses/computer-science-grade-3/u02-1/opener.md": "ba27e515990aa182", "courses/computer-science-grade-3/u02-1/record.md": "dd78fd72ba52c586", "courses/computer-science-grade-3/u02-1/sort.md": "6037115f9d7b6dac", "courses/computer-science-grade-3/u02-1/square.md": "fbd821050ba509fe", "courses/computer-science-grade-3/u02-1/station.md": "50689fe772965add", "docs/courses/computer-science-grade-3/u02-1.md": "64670f00cff55f6d"}} -->
