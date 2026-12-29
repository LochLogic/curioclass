STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 14.1

## Reader: clock (its own verdict: fail)

I read the section plan, all 15 supporting pieces, the unit plan and the relevant course rules and data. I walked the full, shortened and once-weekly schedules for one adult and 30 children. The section needs more time for individual checks and for the teacher's work between partner turns. The exits themselves fit when slips are prepared beforehand and collected in table piles.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u14-1.md:99 | FIRM | timing | Day 139 gives 60 seconds to introduce the full list, reveal the second story, ask the question and scan every point. The scan alone costs 30 × 3 = 90 seconds. With ten misses, another 10 × 3 = 30 seconds brings the checks alone to 120 seconds. Dropping the later replay leaves this block unchanged. | Give Together three minutes. Allow 25 seconds for the scene and question, 90 for the scan, 15 for rereading, 30 for the recheck and 20 for putting the pictures in order for pairs. Take the two minutes from the five-minute independent block, moving the Ren introduction and photo-group support into the revised rehearsal described below. |
| u14-1.md:83 | FIRM | timing | Day 138's shelf check fits only without the stated repair. The first scan takes 30 × 3 = 90 seconds. Checking the ten who missed takes another 30. That consumes all 120 seconds before showing the runner, revealing the shelf, asking the question or covering and uncovering the smile. The short path retains this check. | Give Together three minutes using the same 25/90/15/30/20-second allocation. Take one minute from the first partner block and revise that block as below. |
| u14-1.md:84,100 | FIRM | one-adult | Both partner blocks spend their full allowance before the teacher's intervening actions. On 138, 2 × 90 seconds for the scenes + 60 for the duet = 240 of 240 seconds. There is no time to introduce the roles, swap, offer pride and reveal the shaking sheet between scenes. On 139, 4 × 45 = 180 of 180 seconds before the Kim repair, picture change and talk reminder. The optional replays disappear on both short paths. | On 138 use three minutes. Give 10 seconds for roles, 55 per scene including 10 for the reveal and 45 for the storyteller while the finder points, then 60 for the duet. Swap roles between scenes. On 139 use 30 seconds for the reminder and Kim contrast, then two 45-second turns combining the figure move and telling. Use the remaining minute to introduce Ren and help the photo group while others start independently. Keep the two-minute replays optional. Hear a supporting detail from each sampled child and record only what was heard. |
| u14-1.md:66 | FIRM | timing | Day 137 directs the teacher to check two separate targets for each child, the grin and kite. At three seconds per target, 30 × 2 × 3 = 180 seconds before the calm cue, talk reminder, question or repair. Rechecking both targets for ten children adds 60 seconds. The last minute already belongs to the hook. | Give each child a Pat picture and make the two-clue response one scannable choice among pictured pairs of details. Allow 30 seconds for the opening routines, 20 for Pat and the question, 90 for the first scan, 10 to uncover the kite and 30 to recheck ten. Keep the last minute for the hook. On the weekly path model Pat's two clues at the shirt opening without adding another full scan. |
| u14-1.md:55,67–70 | SOFT | timing | The unit's allocation at s14.md:115 is five minutes for hidden and mixed clues, four for the strip and four for circles. The section gives four to the clues, five to the strip including replay and four to circles. The total is still 20 minutes, but the extra rehearsal minute comes from the more crowded model. | Restore the fifth Together minute and shorten the pass rehearsal by one minute. Specify the resulting shorter version separately and preserve the weekly clue and figure exchange. |
| u14-1.md:55,105 and opener.md:16 | SOFT | timing | The general preparation allowance is eight minutes. Day 137's own breakdown is 4 + 3 + 2 + 1 = 10 minutes. The weekly opening also depends on already filed feedback and assigned retry pictures. | State ten minutes for 137 and eight for 138 and 139. On the weekly path prepare the prior unit's feedback and retry packets during the preceding marking period. |
| u14-1.md:55,84–86,100–102 | SOFT | one-adult | Six complete spoken turns take 6 × 45 = 270 seconds. The full rehearsals leave little room for moving and recording, and the shortened rehearsals cannot supply six complete hearings. The instruction to record only turns actually heard prevents an impossible recording requirement. | Specify that the teacher samples one supporting detail per observation, with a brief recording interval, and explicitly permit fewer observations on the shortened days. |

Counts: 4 FIRM, 3 SOFT.

Data fixes for the lead: In `days.csv`, change day 138 `check_min` to `Warm-up 5; Together 3; Partners 3; Partners 2; On your own 3; Exit ticket 4` and `opens_min` to `3`. Change day 139 `check_min` to `Warm-up 5; Together 3; Partners 3; Partners 2; On your own 3; Exit ticket 4` and `opens_min` to `3`. In `materials.csv:633`, change `Pat, Jo and Kim` to student provision for day 137's Pat view, retaining class provision for Jo and Kim, and supply the corresponding pictured choices. Align the section and day headings with the revised rows.

For the layer above: none. The unit's 20 minutes can accommodate revised activities.

For the layers below: Carry the four timing repairs into `d137.md:37–39`, `d138.md:41–53` and `d139.md:42–62`. Additional day-specific findings follow.

Checked / not checked:
- Checked all six classroom parts per day, the replay cuts, the weekly substitution, small-group and whole-class repair branches, preparation, collection and marking.
- Checked the preceding weekly repair allocation at `u13-2.md:186`. Its 30 + 30 + 60 + 120 seconds consume the entire four-minute opening.
- Checked the course shape with `python -X utf8 scripts/dayshape.py shape --course social-and-emotional-learning-grades-k-to-2`.
- Mechanical reports, question quality and independent hand-off review were assigned to the other readers. No outside source was needed. Timing estimates are desk estimates, untested in class.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 15 pieces, the three days, the unit plan and the relevant source, item and curriculum records. Five question faults need correction before the final read. The most direct giveaway occurs in the day 139 opening. The plan supplies the clue immediately before asking children to find it.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u14-1.md:98, d139.md:38-40 | FIRM | key | The teacher contrasts the smile with the shaking sheet before asking `s14-P139-1` what besides the smile tells us something. A child can repeat the supplied answer. This breaks `lessons.txt:42`, which requires retrieval before the answering cue. The raised flute is also a valid nonface clue under `items.csv:791`, although the teacher checks for the sheet alone. | Ask the question before mentioning or demonstrating the shaking sheet. Accept the raised flute or the moving sheet. Then use the sheet to make the error A contrast and retry. Accept both at home too. |
| u14-1.md:84-86, d138.md:53-61 | FIRM | key | Partners already respond to finding the missing duet part. `s14-P138-4` asks children alone to show what happens on finding that same music. The added stand never enters the question or its key. A child can reproduce a partner's ending. This breaks `lessons.txt:43`. | Give the solo player a separate problem. The player thinks rehearsal was canceled and starts putting the flute away. A second music stand appears beside the first. Ask what the player might do now. Require a changed action connected to that discovery. Replace the solo case at home too. |
| u14-1.md:23-25, items.csv:751 | FIRM | key | `s14-X138b` asks for a different feeling with its clue. The key requires a **different detail** too, as does `parts.csv:90`. A child can reasonably be excited about the visitors arriving and nervous about those same visitors arriving. That answers both spoken directions but misses the undisclosed second-detail requirement. | Keep the first prompt. Change the second to “Show a different feeling. Use a different clue from the picture.” Keep the first link visible and judge the pair together. |
| u14-1.md:66, items.csv:781 | FIRM | key | “What tells us how Pat feels?” permits one valid clue. The key expressly rejects the grin alone and requires the face and event. The instruction to check two fingers is for the teacher. The home prompt also omits the two-clue requirement. This breaks `lessons.txt:56`. | Ask “What two clues tell us how Pat might feel?” Have children point to both before uncovering or modeling anything. Use that wording at home. |
| u14-1.md:109, items.csv:782 | FIRM | key | “What might the camera miss?” permits “Lee might feel sad.” The key also requires evidence from the canceled practice or shirt. The explanation at `d137.md:43` comes after the question. Neither the spoken question nor an earlier direction requests the support. | Ask “What feeling might the camera miss? What in the story makes you think so?” Accept a supported interpretation in words or by pointing. |
| u14-1.md:68-70, d137.md:57-65 | SOFT | key | The plan repeats Lee's team and club comparison immediately after modeling proud and shy. The day adds Lee leading a club game, which supplies some new evidence, but the student direction still allows the original two labels. | Put the changed club event in the plan and ask children to use what Lee is doing now when choosing the club feeling. A fresh pair of group events would make independence clearer. |

Counts: 5 FIRM, 1 SOFT.

Data fixes for the lead:

- `items.csv`, `s14-P137-1`, `stem` = “What two clues tell us how Pat might feel?”
- `items.csv`, `s14-P137-2`, `stem` = “What feeling might the camera miss? What in the story makes you think so?”
- `items.csv`, `s14-X138b`, `stem` = “Show a different feeling. Use a different clue from the picture.”
- `items.csv`, `s14-P138-4`, `stem` = “What might the player do after seeing the second music stand?” `answer` = “Take the flute back out and get ready to play together.” `steps` = “Needed for has it: Connect the new stand to a plausible change from packing up.” Replace `samples` with “Shown: Maybe practice is on. I’ll take out my flute. | Not yet seen: Practice is canceled. Keep packing. (H)”
- `wrongs.csv`, `s14-P138-4`, `shown` = “Practice is canceled. Keep packing.” Retain H and replace `note` with the revised look-for.
- `ledger.csv`, add a day 138 case through the ledger writer for “second stand at rehearsal,” with the note “Individual changed ending after apparent cancellation.”
- `items.csv`, `s14-P139-1`, retain the existing broad look-for. Add “The polished flute held high also fits” to the accepted examples.
- Raise the changed item versions and corresponding day versions. Preserve the IDs.

For the layer above:

- `s14.md:37` should explicitly request two clues for Pat, retaining its existing face-and-event criterion.
- `s14.md:11` should retain the camera question and add the request for supporting story evidence, consistent with `parts.csv:89`.
- `s14.md:90` should explicitly request a different clue for the second feeling, consistent with `parts.csv:90` and the intended two-detail exit. The same wording issue appears in the planned Dee prompt at `s14.md:59` and `u14-1.md:32`. Carry the clarification into that assessment's own read.

For the layers below:

- Apply the five corrections above to the corresponding classroom and home directions.
- Additional day-level question findings appear in the days report below.

Checked / not checked:

- Checked the complete section plan and all pieces, including the SVG drawing instructions, titles, teacher notes, reusable cards and exit views.
- Checked the unit's intended questions against the relevant `days.csv`, `parts.csv`, `items.csv`, `wrongs.csv`, `errors.csv`, `materials.csv`, `ledger.csv`, `source-map.csv` and `sources.csv` records.
- Verified the earlier teaching of two clues, thought chains, group membership and partner talk at `d073.md:43-45`, `d094.md:45-47`, `d105.md:44` and `d129.md:51`.
- The stories and pictures are original invented cases documented in `s14.md:142`, `source-map.csv:130-132` and the course source rows. No outside source was needed. The register's error predictions A, B, C and H are marked **from memory** in the supplied records.
- Checked question-related safety. No required personal disclosure or unsafe student performance found.
- Left mechanical checks, timing, general engine compliance and hand-offs to the assigned readers. Inspected drawing code without rendering or opening build output.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all 15 pieces, the unit plan, the relevant course rules and ledger rows, and the preceding and receiving pages. The section preserves the three daily exits and the four assessment tasks it owns. It loses part of the opening routine, changes a shared card, leaves two repair routes incomplete and does not require the full partner task on day 139. It is not ready for the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u14-1.md:82,98,105 | FIRM | lost | `frame.md:9` and `scope-and-sequence.md:11,13` require the familiar calm-down routine together with retrieval in every opening once introduced. Days 138 and 139 open directly with returned work. The weekly opening also loses the 30-second calm cue expressly reserved in `u13-2.md:186` and `d136.md:22`. | Put the familiar pause and calm cue in the opening of both days, within their first two minutes. Keep the quiet alternative when both earlier calm units were omitted. Restore the weekly opening's 30-second cue, 30-second feedback return, one-minute contrast and two-minute private attempt. Carry these instructions onto the corresponding day pages. |
| talk.md:7,11; u14-1.md:109 | FIRM | handoff | `scope-and-sequence.md:16` fixes the shared talk turn card's words as “eyes look, wait my turn.” `frame.md:12` requires the same card across subjects. The new piece replaces that card with listening, questioning and adding. The earlier shared card at `u01-1/turn.md:7` and the grade 2 discussion routine are separate supports. | Restore the shared listening face, waiting hand and exact spoken cue on the card. Keep “Ask, then add” as the grade 2 extension after that cue. Update the piece notes and matching material and source rows. |
| u14-1.md:40,44-45,82 | FIRM | handoff | `wrongs.csv:892-893` distinguishes unrelated facts (B) from retaining the original thought despite new evidence (H). The plan explicitly gives both the same strip repair. Its new try asks for an action after supplying Jo's revised thought (`items.csv:787`). A child can show that action without ever replacing an unchanged thought. The brief requires separate repairs for different misses. | Keep B in the five-minute opening, reconnecting wish, thought and ending. Assign H to the first minute of On your own on 138, already reserved for the bubble group. Reveal the second music stand, have that group supply a changed thought before acting, and check the change. Record the separate route in `handbacks.csv`. Preserve the day 147 follow-up. |
| u14-1.md:100-101 | FIRM | lost | `days.csv:140` requires pairs to link being included to both a thought and a feeling on a new case. The narrator rehearsal requires a group name, an ending and a thought fitting the wish. Neither turn requires the feeling. `d139.md:54,58,79` follows that incomplete direction. The individual Sal exit cannot supply the missing paired rehearsal. | In the first partner part require each narrator ending to show the wish, a fitting thought, the resulting feeling and the move. Have the listener check the thought and feeling against the wish. Keep this in the required part and in the home version so dropping the replay preserves it. |
| u14-1.md:105 | FIRM | handoff | The weekly path promises that unresolved steps go to weekly feedback. The first return exists at `u14-2.md:100` and `d140.md:22`. The receiving weekly feedback instructions at `u14-3.md:162` and `d146.md:21` cover the most missed observed step and later feedback on the check page. Neither takes remaining E137 misses or assigns them a second attempt. The ordinary day 147 session does not run separately on this calendar (`scope-and-sequence.md:122`). | Retain outstanding E137 B and H marks after the Tia return. Name their second attempt in the weekly feedback instructions, with a separate guided minute per outstanding step at supervised work time and an independent changed-thought response. Carry the route into the receiving weekly page and the record instructions. |
| u14-1.md:67-70 | FIRM | timing | `s14.md:115` assigns five minutes to hidden and mixed clues, four to the strip and four to circles. The section gives four minutes to the clues. Its strip receives three minutes in the first partner part and two in the replay, totaling five. Circles receive the remaining partner minute and three solo minutes, totaling four. The resulting allocation is 4 + 4 + 5 + 4 + 3 instead of 4 + 5 + 4 + 4 + 3. | Keep the existing part totals. Within the two-minute replay, spend one minute comparing the two feeling clues for Lee and one minute on a simultaneous changed-ending replay. Revise the replay instructions on day 137 and preserve its position as the first optional cut. |
| u14-1.md:21,26,30,35 | SOFT | content | The Min, Sal, Bo and Paz questions are reworded from `s14.md:89,91,58,60`. The corresponding ledger stems agree with the section, and the intended evidence survives. The repeated wording is liable to drift again. | Use the unit's exact question wording where it is copied, or identify the section wording as the child-facing version and retain only the assessment references where the unit owns the full question. Keep the current evidence requirements. |
| u14-1.md:55; opener.md:16 | SOFT | other | Both give eight minutes as the preparation allowance, while day 137 explicitly budgets ten minutes for the first set of copies, cutting and layout (`d137.md:8,22`). | State ten minutes for the initial preparation on 137 and eight for reuse on 138 and 139. |
| u14-1.md:26 | SOFT | handoff | The E139 description illustrates B only. `items.csv:752` and `wrongs.csv:896-897` also identify H. The later ticket group does recognize H, so the ordinary follow-up has a destination. | Add the unchanged-spots example labeled H beside B and name both when routing Sal's work to the ticket group. |

Counts: 6 FIRM, 3 SOFT.

Data fixes for the lead:

- `handbacks.csv:140`, retain `137,138,s14-X137,Warm-up,5`, set `error` to `B` and describe reconnecting the wish, thought and ending after the private return. Add `137,138,s14-X137,On your own,1,H` with the second-stand reveal, changed thought and follow-up on 147 in `note`. This uses two slots for that exit.
- `errors.csv:175`, retain day 138 and replace the H repair with the separate second-stand reveal and changed-thought try during the first minute of On your own.
- `materials.csv:638` and `sources.csv:510`, replace the talk card's instruction with “eyes look, wait my turn” followed by the separate grade 2 ask-and-add extension. Keep the existing use days.
- List the shared count-to-five picture for days 137 to 139 in `materials.csv` and the corresponding `days.csv` supplies and `leans_on` cells if reusing `u08-1/calm.md`. The present ledger names the picture at `ledger.csv:1615`, but the section's kit does not include it.

For the layer above: none.

For the layers below: Restore the day 137 second kite example, the planned sentence supports, the day 139 second-reading repair, and the missing home preparation directions identified in the days report. Carry down the section findings without counting them again.

Checked / not checked:

- Checked all section pieces, the three day blocks, their questions and exits, the error register, materials and source use, opening and closing promises, and both calendars.
- Verified the regular returns of Min on 138, Cam on 139, Ren and Sal on 140, and held feedback on 147. Verified the subsequent ticket-group cases and individual follow-up provision.
- Both verbose day-shape reports had no finding for this section. The plan report identified an unrelated issue on day 27. `frame.py check` returned zero failures.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. The scoped `lesson_course.py` check with printing disabled returned zero failures for the 15 pieces and three days. Printed sides were not checked.
- This was the promises and mechanical-check read. Independent timing and question-quality reviews were outside its assignment. No outside source was required. The plan labels its error ideas as drawn from memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:14.1": {"courses/social-and-emotional-learning-grades-k-to-2/u14-1/faces.md": "c5d5f6d98d8a3ed3", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/family.md": "175a59a12c09a52e", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/figure.md": "cce0b4ffb3b2f1c9", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/log.md": "94255444cd157de0", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/loops.md": "f51051590b6130f2", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/opener.md": "f38115ffe49c69d4", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/recall.md": "13e4f28c57de93e3", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/record.md": "f4c05e87b1c50b5d", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/shirt.md": "087eb3afc27ba8e3", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/story.md": "f1c0891a3274894f", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/strip.md": "9dd61ec533bbd0e2", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/talk.md": "2ceddadd3104b67e", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/view137.md": "81f064c1d3ff1dd2", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/view138.md": "f85db2c8db6db8a8", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/view139.md": "aff3c726ac266dd5", "docs/courses/social-and-emotional-learning-grades-k-to-2/u14-1.md": "136534700baa6ecd"}} -->
