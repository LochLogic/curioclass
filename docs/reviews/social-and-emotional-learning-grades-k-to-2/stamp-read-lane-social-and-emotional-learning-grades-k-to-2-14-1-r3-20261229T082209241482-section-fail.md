STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 14.1

I read the complete section plan, all 15 supporting pieces, the unit plan, the applicable course rules and ledger rows, and days 137 through 139 in order. The section teaches the three intended self-awareness skills and provides usable feedback routes. Two assessment prompts omit evidence their keys require, and the planned independent circles task repeats a response form expressly reserved for the unit check. These need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u14-1.md:30–31 | FIRM | key | The Bo question asks what Bo might feel. A child can answer “disappointed” without identifying the unread page. The key requires support beyond the face (`items.csv:763`), and `s14.md:58` specifically asks for a clue. This breaks `lessons.txt:56`, which requires the prompt to ask for everything the key requires. | Ask “What might Bo feel behind that smile? Show the story clue that makes you think so.” Keep the existing evidence requirement. Synchronize the item and adult reading sheet. |
| u14-1.md:32–34 | FIRM | key | The second Dee direction asks for a different feeling with its clue. It permits two plausible feelings about the same detail, such as excitement and nervousness about the rows of seats. The key requires a different detail (`items.csv:765`), as does `parts.csv:90`. The child is never told to change clues. | Use “Keep your first mark for Dee. Show a different feeling with a different clue.” Keep the two links together for scoring. Synchronize the item and adult reading sheet. |
| u14-1.md:35–36,104 | FIRM | content | Field 3 reserves putting one identity with contrasting feelings into two blank group circles for Paz. Field 6 then assigns precisely that response form to Ren. `d139.md:109–111` supplies two blank circles. This contradicts the section's own reservation and the shape rule in `docs/pipeline/kit/section.txt:20`. The stories differ, so this is a practice-design fault, not a copied answer. | Give Ren two pictured group circles already containing the same recognizable Ren and the chess and dance settings. Have children add a feeling and indicate its supporting clue in each, then complete the separate dance thought-and-action box. Keep Paz's circles blank and preserve the independent work required by `s14.md:15`. |
| u14-1.md:47 | SOFT | handoff | Error C's register row describes a five-minute group rehearsal (`errors.csv:170`). The plan puts the contrast in the first 30 seconds of Partners. That interval survives the shorter lesson, but the register gives the wrong expectation about the available rehearsal. | Make the register specify the first 30 seconds of Partners on day 139 and the repeated figure move during rehearsal. |
| u14-1.md:55, opener.md:16 | SOFT | timing | Both give eight minutes for preparation. Day 137 actually budgets 4 + 3 + 2 + 1 = 10 minutes (`d137.md:8,22`). The longer estimate is already within the kit's preparation limit. | Say ten minutes on 137, eight on 138 and 139. Keep the separate later-unit estimates. |
| u14-1.md:71 | SOFT | engine | The planned kite group receives one minute of help in a three-minute solo part, leaving 3 − 1 = 2 minutes of fully independent repetition for that group. The engine permits the teacher to pull a group here, but the plan could better distinguish the child's own attempt from the teacher demonstration and specify the changed situation. | Have each child begin by moving the figure independently. Coach by asking the kite group to locate the changed setting while they make their own choices. Specify the new club leadership situation printed on day 137. |
| view138.md:7 | SOFT | other | The copied teacher note refers to a blank bubble. Cam's view has no bubble and the day correctly specifies two open linking spaces. | Replace the bubble sentence with “Leave two open spaces beside the photo for feeling marks and their links.” Update its matching materials and source notes. |

Counts: 3 FIRM, 4 SOFT.

Data fixes for the lead:

- `items.csv`, `s14-E146p2`, change `stem` to “What might Bo feel behind that smile? Show the story clue that makes you think so.” Raise `version` from 1 to 2.
- `items.csv`, `s14-E146p4`, change `stem` to “Keep your first mark for Dee. Show a different feeling with a different clue.” Raise `version` from 1 to 2.
- `errors.csv`, stretch 14, letter C, change `if_many` to “In the first 30 seconds of Partners on 139, move one Kim between both places. Repeat with the narrator during rehearsal.”
- `materials.csv`, `View X138`, and `sources.csv`, `s14-1-view138`, replace the bubble instruction with the two-space instruction above. Keep the existing exit-only restriction.
- Keep the existing assessment keys, standards and item IDs. The Ren change concerns the practice layout and can retain both existing practice stems.

For the layer above: In `s14.md:59`, make the second Dee direction explicitly require a different clue. The existing mixed-feeling requirement in `parts.csv:90` supports this clarification. The Bo item already requires the clue in `s14.md:58`. No reduction in either assessment requirement is warranted.

For the layers below:

- Update `u14-3/d146-read-aloud.md:21,29` with the corrected Bo and Dee directions and refresh the affected day and piece versions.
- Update `d139.md:56,64,76,82,109–111` and the corresponding practice pictures to distinguish Ren's supported practice from Paz's blank-circle check.
- Address the day-specific response and material issues in the days report.

Checked / not checked:

- Read the complete unit and section plans, all section pieces, applicable frame and scope lines, DEFAULTS, engine and lesson rules, and the section-plan requirements.
- Checked the self-awareness verbs against `data/standards/casel-5.txt` and the four owned parts against `parts.csv:88–91`. The scenes and drawings are original according to the source rows. No outside factual source was required by this brief. Error examples A, B, C and H are explicitly from memory. Timing estimates are untested.
- Checked the four owned assessment tasks independently. Inez is taught through the revised strip on `d137.md:55–59` and the linked narration on `d139.md:54`. Bo is taught through the hidden feeling on `d137.md:45` and the shelf on `d138.md:43–47`. Both Dee links are taught on `d137.md:47–51` and `d138.md:51`. Paz is taught through Kim and Lee on `d137.md:59,67` and Ren on `d139.md:56,64`. The corresponding assessment scenes, adult reading directions and item rows contain no worked answer to those same cases.
- Verified the regular and weekly handoffs against the relevant portions of days 136, 140, 146 and 147. The previous unit's weekly opening consumes 30 + 30 + 60 + 120 = 240 seconds. The remaining 16 minutes fit the stated combined session. The weekly outstanding-thought retry is described in `record.md:18`.
- Both verbose day-shape reports completed with no finding for this section. The only plan finding concerned day 27.
- `lesson.py check` stopped because the read-only sandbox supplied no usable temporary directory. `frame.py check` passed with zero failures. The nonprinting lesson checks independently returned zero failures for all 15 pieces and three days.
- Inspected SVG content against the stories and keys. Printed layout, rendering and classroom performance were not tested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:14.1": {"courses/social-and-emotional-learning-grades-k-to-2/u14-1/faces.md": "c5d5f6d98d8a3ed3", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/family.md": "175a59a12c09a52e", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/figure.md": "cce0b4ffb3b2f1c9", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/log.md": "94255444cd157de0", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/loops.md": "f51051590b6130f2", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/opener.md": "97e32a2620688e55", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/recall.md": "7c954c58146fce62", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/record.md": "4b233d1fc71632a9", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/shirt.md": "087eb3afc27ba8e3", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/story.md": "f1c0891a3274894f", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/strip.md": "9dd61ec533bbd0e2", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/talk.md": "5e3dcf2375fcd943", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/view137.md": "81f064c1d3ff1dd2", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/view138.md": "f85db2c8db6db8a8", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/view139.md": "aff3c726ac266dd5", "docs/courses/social-and-emotional-learning-grades-k-to-2/u14-1.md": "ec4d70ff54f1511a"}} -->
