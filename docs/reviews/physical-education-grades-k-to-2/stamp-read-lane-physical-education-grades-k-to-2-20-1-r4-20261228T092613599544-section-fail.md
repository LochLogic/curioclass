STATUS: FAIL  
Line: section physical-education-grades-k-to-2 20.1

I read the complete section plan, all eight pieces, the unit plan, the applicable course rules and ledger rows, and all six receiving day pages. The section covers both tactics roles, preserves the distinction between knowledge and movement, and provides a workable individual assessment rotation. Two FIRM findings remain in the short-period sequence and the day 215 exit. The shorter-period requirement for days 217 and 218 also needs a decision above the section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u20-1.md:180,114 and opener.md:34 | FIRM | timing | Day 215's exit reserves 180 seconds for responses. The prompts and independent scan take 10 + 6 × 15 = 100 seconds. Private confirmations and changes take 6 × 10 + 20 = 80 seconds. During those remaining 80 seconds, the other trios are assigned 3 × 45 = 135 seconds of telling watchers. That is 55 seconds too long. Starting the telling during the independent scan would break the instruction to keep responses independent until everyone has answered at line 104. The short path retains the same 180 seconds. | Keep the 100-second independent response and scan, then the 80-second confirmation window. Have all other children continue silently rehearsing their own remembered action and checking their finish during those 80 seconds. Remove the three additional telling turns. Let the designated watchers confirm the observed move during the existing private confirmations. Apply the same arrangement on day 215. |
| u20-1.md:114 and opener.md:34 | FIRM | engine | The 20-minute day 215 starts with three minutes of independent drawing and revision. Retrieval starts in minute 4, the `Show:` check comes in minute 5, and the older landing question moves into solo practice. This breaks I1 and I2 in ENGINES.md:52-53 and the Warm-up requirement in voice.txt:10. The drawing is a judged practice item, not equipment setup. | Start with one minute of moving retrieval, including the landing question, scan and the G/B contrast. Use minutes 2–4 for the drawing as guided whole-class work, with the route shown and checked in stages. Keep the full movement `Show:` in minute 5. Fold the live naming and kindness contrast into the guided tracing and first reset rehearsal. Keep minutes 6–20 and the five repair loops intact. Update both timetable copies and day 215's short-period direction. |
| u20-1.md:27,135 and items.csv:782 | SOFT | content | The exit-shape note says practice names only the teacher's heading. The planned retrieval explicitly asks children to name their own actual direction. The exit still has a fresh ring, stationary start and actual landing place, so this does not give away its answer. | Replace the shape restriction with “Practice names the direction traveled after a call. Reserve locating the actual finish relative to a starting ring for the exit.” Use the same wording in the item steps. |
| u20-1.md:256 and materials.csv:170 | SOFT | other | The daily stretch-picture direction appears to include 217 and 218. The material row ends on 216, and both later pages deliberately keep pictures away. The stretch can still be performed. | State explicitly that the stretch picture is used through 216. On 217 and 218 lead the familiar stretch without a picture. |
| u20-1.md:277 and sources.csv:195-196 | SOFT | other | The section gives December 12 as the source check date. The two corresponding source records give December 25. The cited sources support the relevant general claims. | Use the recorded December 25 check date in the section source note, or omit the repeated date and refer to the source rows. |
| layout.md:2,12-14 | SOFT | other | This teacher-only layout is designated `piece: blank`, with 121 counted words, including substantial teacher instructions. LESSON-DAY.md:36-39 places teacher directions for a blank piece in `teacher_note`. The drawing itself does not contradict the game. | Move the instructional paragraphs into `teacher_note` and retain the layout as the teacher's reference illustration. Keep it off the independent student reading path. |

**Counts: 2 FIRM, 4 SOFT.**

**Data fixes for the lead**

- `items.csv`, `s20-X213b`, `steps` only. Replace “Practice naming the teacher's heading only.” with “Practice names the direction traveled after a call. Reserve locating the actual finish relative to a starting ring for the exit.” Retain the stem, answer, look-fors and item ID.
- `handbacks.csv`, row `214,215`, retain the five-minute allocation. In its short-period note, specify that the opening moving demonstration includes the older landing retrieval and scan. Retain the two practice loops, two changed-space loops and fifth-loop coaching.
- No changes to standards, goals, assessment prompts or error letters.

**For the layer above**

- `scope-and-sequence.md:331-332` promises a 20-to-25-minute version retaining every day and the closure watch. `s20.md:68` requires 13 minutes of day 217 practice and six minutes of closure. Even with only two minutes each for warming up and cooling down, that is **23 minutes before the separate signal check or the rest of the five-minute repair**. The section's complete minimum is 5 + 1 + 13 + 2 + 6 = **27 minutes**.
- `s20.md:70` requires six three-minute visits on 218. The visits alone take 18 minutes. With the two-minute warm-up and two-minute cool-down, the minimum is already **22 minutes** before the spacing check, slip return and storage. The proposed complete minimum is 2 + 1 + 18 + 2 + 1 + 1 = **25 minutes**.
- Amend the scope's shorter-period rule to state the exceptions for 217 and 218, with a supervised continuation when the available period is shorter, or commission an upstream redesign of the observation allocations. The section correctly refuses to discard observations. I have not counted this upstream conflict again against the section.

**For the layers below**

- Day 215 inherits both FIRM findings above. Its full and short exit directions and its short-period opening need the corresponding changes.
- Day 218 has a contradictory time unit in the individual fork watch, detailed in the days report.

**Checked / not checked**

- Read `lessons.txt` first, then the section plan, `family.md`, `layout.md`, `opener.md`, `question.md`, `record.md`, `reminder.md`, `reset.md` and `slip.md`, including the SVG content. The bilingual family paragraphs match the unit plan verbatim.
- Checked all six `days.csv` rows, all 24 section item rows, wrong answers, error register, standard parts, handbacks, materials, hard-to-see entries, source map, sources and relevant ledger entries. Checked the preceding handoff and the receiving unit's plan.
- Checked the course engine shape, applicable frame and scope rules, DEFAULTS, ENGINES, LESSON-DAY, UNIT-PLAN and the repository's severity and alignment rules. Applied the current kit 21 teacher-page limits from `voice.txt:1-4`.
- Both verbose `dayshape.py report` runs returned zero with no scoped findings. `frame.py check` returned zero failures.
- The full filtered `lesson.py check` stopped because the sandbox supplied no usable temporary directory. The scoped `lesson_course.py` check with print rendering disabled reported zero failures across all six days and eight pieces.
- Verified the relevant indicator meanings against the [2024 National Physical Education Standards](https://shapeamerica.org/standards/pe/new-pe-standards/). Verified the general movement precautions against the [Prince Edward Island Physical Education Safety Guidelines, printed pages 17–18, 71–72 and 232](https://www.princeedwardisland.ca/sites/default/files/publications/eelc_physed_safety_k-12.pdf#page=78).
- The register's predicted errors A–J are marked as resting on memory. The specific games, reset traffic, adaptations and timing estimates are original designs. Their practical performance and physical clearances have not been tested.
- No rendered print measurements, classroom trial or visual-quality review. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:physical-education-grades-k-to-2:20.1": {"courses/physical-education-grades-k-to-2/u20-1/family.md": "23496ba41b6ec328", "courses/physical-education-grades-k-to-2/u20-1/layout.md": "e717ea22c2200c95", "courses/physical-education-grades-k-to-2/u20-1/opener.md": "36624a7858954be3", "courses/physical-education-grades-k-to-2/u20-1/question.md": "42d3be05573eff81", "courses/physical-education-grades-k-to-2/u20-1/record.md": "e5b72be1b7288a18", "courses/physical-education-grades-k-to-2/u20-1/reminder.md": "dcc9c2fc42ae1e73", "courses/physical-education-grades-k-to-2/u20-1/reset.md": "f3069cbf5bb3caad", "courses/physical-education-grades-k-to-2/u20-1/slip.md": "e783e7483ce6b786", "docs/courses/physical-education-grades-k-to-2/u20-1.md": "022dac44fffa3a7f"}} -->
