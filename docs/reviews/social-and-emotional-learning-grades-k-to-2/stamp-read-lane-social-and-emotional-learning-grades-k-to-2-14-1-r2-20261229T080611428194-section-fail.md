STATUS: FAIL  
Line: section social-and-emotional-learning-grades-k-to-2 14.1

I read the complete section plan, all 15 non-day pieces, unit 14, the relevant course rules and ledger rows, and the three corresponding days. The sequence teaches hidden feelings, mixed feelings and changed thoughts through distinct invented cases. The assessment cases remain reserved. One FIRM stands. The independent application loses the unit plan's explicit requirement to show one character in two group circles.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u14-1.md:104`, `d139.md:56–64,109–115` | FIRM | lost | `s14.md:15` requires that on 139, alone, each child “shows one child in two group circles.” The section uses loops during partner rehearsal, then gives Ren an unrestricted drawing box and a separate dance response. The only remaining circles are optional personal ones. A child can complete every required independent response without showing Ren in two group circles. | Put two large blank group circles in the existing first Ren drawing space. Have each child show the same Ren, a feeling and its supporting clue in each circle. Keep the separate dance thought and action space. Retain the optional private circles separately. Update the section's independent-work direction and the day together. |
| `u14-1.md:32–34` | SOFT | key | The Dee directions ask for a different feeling with its clue. `parts.csv:90` and `items.csv:765` require different evidence as well. The second direction leaves that distinction implicit, although the corresponding Cam direction makes it explicit. | Say “Keep your first mark for Dee. Show a different feeling with a different clue.” Carry the same wording into the assessment row and adult reading sheet. |
| `u14-1.md:26,40` | SOFT | handoff | E139 illustrates unrelated facts (B) but omits the unchanged thought (H) recorded in `wrongs.csv:897`. The later repair exists, so the omission does not strand a child. | Add “All the spots are still taken. Nothing changed” (H) beside the existing B example. Name both letters in the instruction to retain E139 for 147. |
| `u14-1.md:47`, `errors.csv:170` | SOFT | content | The C repair is in the first partner half minute on the plan and day. The register describes a five-minute group rehearsal. The regular lesson has five partner minutes altogether, but the repair itself occupies 30 seconds and survives the shortened path. | Change the register's `if_many` wording to match the first 30 seconds of the required partner part. |
| `opener.md:16`, `u14-1.md:55` | SOFT | timing | The opener allows eight preparation minutes before 145. Day 137 explicitly requires 4 + 3 + 2 + 1 = 10 minutes. The day gives a workable breakdown within the kit ceiling. | State ten minutes on 137, eight on 138 and 139, and retain the separate preparation guidance for later days. |

Counts: 1 FIRM, 4 SOFT

Data fixes for the lead:

- `errors.csv`, stretch `14`, letter `C`, `if_many` = `In the first 30 seconds of Partners, move the same Kim between both places before replacing the pictures.`
- `items.csv`, `s14-E146p4`, `stem` = `Keep your first mark for Dee. Show a different feeling with a different clue.` Increase `version` from `1` to `2` if adopted. Synchronize the adult reading sheet and section wording. Keep the existing scoring requirement.

For the layer above: none. The unit plan already supplies the required independent circles task.

For the layers below:

- Carry the Ren circles correction into day 139. Counted above.
- Repair day 138's sequence for checking H before children act. Counted in the days report.

Checked / not checked:

- Read the section plan and all pieces, including the picture markup, English and Spanish family note, private record, session log, reusable materials and three exit views.
- Checked unit-plan fields, relevant frame and scope rules, course defaults, engine requirements, standards verbs, materials, sources, errors, assessed parts, item rows and handbacks.
- The four owned assessment tasks have teaching precedents. Inez uses the changed chain on `d137.md:55–59` and `d139.md:54`. Bo uses the hidden clue on `d137.md:45` and `d138.md:43–47`. Both Dee links use `d137.md:47–51` and `d138.md:51`. Paz uses `d137.md:59–67` and `d139.md:52–64`, with the independent circles omission identified above.
- Checked the reserved assessment scenes against practice stories, picture pieces and exit cases. No answer to the same assessment question was supplied during this section.
- The original stories and illustrations are recorded as Curio Class originals in `sources.csv:503–511,520–522` and `source-map.csv:130–132`. No outside source was required. Error expectations A, B, C and H are identified as from memory. Timing estimates remain untested.
- Both requested `dayshape.py report` runs returned no finding for this section or its days. The separate written-days report also returned none. `frame.py check` returned zero failures.
- The repository-wide `lesson.py check` stopped because the sandbox had no usable temporary directory. The filtered `lesson_course.py` check for 137–139 with rendering disabled returned zero failures across all three days and their pieces. Printed fit was not verified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:14.1": {"courses/social-and-emotional-learning-grades-k-to-2/u14-1/faces.md": "c5d5f6d98d8a3ed3", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/family.md": "175a59a12c09a52e", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/figure.md": "cce0b4ffb3b2f1c9", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/log.md": "94255444cd157de0", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/loops.md": "f51051590b6130f2", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/opener.md": "97e32a2620688e55", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/recall.md": "7c954c58146fce62", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/record.md": "4b233d1fc71632a9", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/shirt.md": "087eb3afc27ba8e3", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/story.md": "f1c0891a3274894f", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/strip.md": "9dd61ec533bbd0e2", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/talk.md": "5e3dcf2375fcd943", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/view137.md": "81f064c1d3ff1dd2", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/view138.md": "f85db2c8db6db8a8", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/view139.md": "aff3c726ac266dd5", "docs/courses/social-and-emotional-learning-grades-k-to-2/u14-1.md": "2d0008bc4723e8cb"}} -->
