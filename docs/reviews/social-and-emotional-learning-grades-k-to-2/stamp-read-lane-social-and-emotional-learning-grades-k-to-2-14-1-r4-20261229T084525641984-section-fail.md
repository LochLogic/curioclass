STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 14.1

## Reader: clock (its own verdict: fail)

I read the section plan, all 14 supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. Two individual checks exceed their allotted minutes for one adult with 30 children. Both overruns survive the two-minute replay cuts. The weekly opening also needs the earlier section's repair materials, reported against day 137 below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u14-1.md:87, d138.md:22,63 | FIRM | timing | The teacher must interpret every child's drawing of a changed thought before releasing that child to act. The first ten drawings receive only three seconds each. These are constructed answers requiring interpretation. At five seconds each, the block needs 30 seconds to sketch + 30 × 5 to check + 20 for the final move = **200 seconds in 180**. The last child cannot finish the required sequence. The short path retains exactly the same block. | Move the first 20 seconds of sketching into Partners on both paths. Use 10 seconds for roles, 110 for the two scenes, 20 for the simultaneous duet, 20 to clear and introduce the new case, and 20 to start drawing. In On your own allow 10 more seconds to sketch, 150 to check everyone, H first, and 20 for the final move. Update both pages and the H hand-back instructions. |
| u14-1.md:100, d139.md:38–40 | FIRM | one-adult | The last three opening minutes require the teacher to check two distinct feeling choices for every child and remove the materials. Each hand identifies a separate answer. At three seconds per choice, the two checks alone cost 30 × 2 × 3 = 180 seconds. The day also gives 20 seconds to locate and choose and 10 to clear. The opening therefore needs **120 + 20 + 180 + 10 = 330 seconds in 300**. The short path cuts no opening work. | Use 20 seconds each for the calm cue, opening prefiled feedback, the uncued soloist question and the contrast. Give 20 seconds for the two choices, 180 to inspect them and 20 to clear. Total 300 seconds. Have children rehearse each clue and a different plausible reading while the teacher checks successive tables. Mirror the split on day 139. |
| u14-1.md:55, opener.md:16, d137.md:8,22 | SOFT | timing | The shared preparation estimate is eight minutes. Day 137 explicitly needs 4 + 3 + 2 + 1 = **10 minutes**. The day itself budgets the ten minutes, so the classroom session can still run. | State ten minutes for the initial copying and cutting on 137 and eight minutes for the reusable sets on 138 and 139 in the opener and section plan. |

Counts: 2 FIRM, 1 SOFT

Data fixes for the lead: In `handbacks.csv`, row 151, retain `137,138,s14-X137,On your own,3,H`. Change the note to “Start the thought sketch in the final 20 seconds of Partners. Give ten more seconds alone, then five seconds per drawing for all 30, H first. Check each before acting. Reserve the last 20 seconds for the changed move. Follow up on 147.” The proposed fixes preserve the existing `days.csv` part totals.

For the layer above: none.

For the layers below: Carry the two timing corrections into `d138.md` and `d139.md`. Day 137's weekly repair materials are a separate finding in the days report.

Checked / not checked:

- Checked the full 20-minute sessions, the 18-minute replay cuts, the weekly combination, individual turns, small-group coverage, preparation, collection and marking.
- Checked the 15 simultaneous partner sets, 30 individual sets, numbered scraps, picture masters, record and log against their material rows.
- Checked the separate weekly follow-up on `record.md:18`. Its individual guided minutes occur during supervised work time after marking.
- Ran the read-only course shape lookup. Mechanical reports, question quality and general hand-off review belong to the other readers under the narrowed assignment.
- Timing is calculated from the supplied rates and page directions. No classroom trial or outside source was used. No file was changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all 15 non-day pieces, their drawing code, the unit plan and the relevant course and assessment records. Four question-design faults remain. The independent work repeats a modeled answer, and three prompts leave out a requirement that their keys enforce.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u14-1.md:69,71 | FIRM | key | The teacher models Lee proud on the team and shy at a new club. Children then move Lee and supply feelings for those groups independently. The plan supplies no new case. A child can repeat both modeled feelings. This breaks lessons.txt rule 46. Day 137:59,67,112 retains Lee and the modeled groups, even with the added club leadership detail. | Keep Lee for modeling. Give independent work a new case, such as “Ari hangs back at a first puppet rehearsal. Later Ari shows the building club a tower that stands. Move Ari between groups and show a different feeling at each stop.” Update the day and home directions together. |
| u14-1.md:87 | FIRM | key | The second-stand prompt asks what the player might think and do. `items.csv:790` requires a **changed** thought and `wrongs.csv:949` rejects continuing to pack. A second stand could have been left out despite cancellation. A child who thinks practice is still canceled answers the printed question plausibly. The change required by error H is never requested in the spoken stem. | Ask “Draw a new thought the second music stand could give the player. Show what the player might do because of that new thought.” Keep the existing requirement for a changed thought and a connected action. |
| u14-1.md:26 | FIRM | key | E139 asks for Sal's wish, but `items.csv:752` specifically requires wanting to join. The story also supports “I wanted everyone to have chalk. Someone else can still come! I'm glad. I'll leave chalk there.” That supplies all four requested elements but misses the unstated inclusion requirement. The unit plan at s14.md:91 requires inclusion. | Introduce the bubble with “Tell what Sal hoped to do with the other children, what Sal thinks now, how Sal feels and what Sal does.” Keep the chalk and empty square, and retain the existing key. Use the same direction in both versions of day 139. |
| u14-1.md:35 | FIRM | key | The owned Paz question asks how Paz feels in each group. `items.csv:766` and s14.md:60 require **different** feelings. A child can reasonably show interest in both gardening and drums, answering the question while failing the key. The section's own Ren task makes this distinction explicit at `items.csv:793`. | Ask “Show the same Paz with a different feeling in each group circle.” Preserve the existing two-group key and synchronize the assessment's spoken copy. |
| view138.md:7,11 | SOFT | other | The teacher note directs the adult to copy a blank bubble outline. The photo view contains no bubble, and E138 needs two linking spaces. Day 138:22 already gives the correct preparation. | Replace the final sentence with “Leave two open spaces beside the photo for marks linked to different details.” |

Counts: 4 FIRM, 1 SOFT

Data fixes for the lead:

- Add `s14-P137-7` to `items.csv` for the fresh independent circles task, day 137, practice 7, `CASEL.Self-Awareness.1`, part `groups`, skill `g2-sa-who-i-am`. Require the same Ari in both groups with different plausible feelings. Accept uncertainty at the rehearsal and pride in the tower. Add the corresponding `wrongs.csv` example of substituting another child, error C, and record the new invented case in the ledger.
- `items.csv:790`, `s14-P138-4`, replace `stem` with the wording above and raise `version` from 3 to 4.
- `items.csv:766`, `s14-E146p5`, replace `stem` with the wording above and raise `version` from 1 to 2.
- `sources.csv:521` and `materials.csv:649`, replace the bubble instruction with the corrected photo-space instruction.
- E139 needs a spoken scene-direction change. Its existing answer and scoring requirements can stand.

For the layer above: none. The corrections preserve the unit's required changes of thought, inclusion and contrasting feelings.

For the layers below: carry the four section corrections into the corresponding day and home prompts. The separate days report identifies additional day-level findings.

Checked / not checked:

- Checked all section pieces, including the blank response spaces, picture choices, captions and SVG drawing code.
- Compared the section-owned checks with `s14.md:57-60,89-91`, `parts.csv:88-91` and their item and wrong-answer rows.
- Traced the invented material to `source-map.csv:130-132`, `sources.csv:504-511,520-522` and the relevant ledger entries. No outside factual source was required. The register's anticipated errors A, B, C and H are marked from memory.
- Read the course shape. Mechanical reports, timing and handoff audits were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all 15 pieces, the unit plan and the relevant course rules and ledger rows. I traced the teaching promises, materials, assessment items and repairs through the receiving pages. Two contradictions need correction before the final read. The regular exit returns and the separate weekly retry for Min have identifiable destinations.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u14-1.md:47`, `errors.csv:170` | FIRM | handoff | The register directs the teacher to repair C during a five-minute group rehearsal on 139. The plan places that repair in the first 30 seconds of Partners, and `d139.md:50-54` gives the entire required partner part three minutes. The five-minute opening already belongs to A. Following the register sends the teacher to a different repair slot. | Change the unit 14 C register's `if_many` cell to match the section plan. Keep C in the first partner half-minute and preserve the photo repair. |
| `u14-1.md:26-27`, `items.csv:752` | FIRM | key | The section makes a first-person account the required response for E139, and the key requires the links “as Sal.” The unit's successful example at `s14.md:91` is explicitly in the third person. A child giving that complete example risks losing credit under the narrower wording. The unit's look-for is the inclusion wish, revised thought, feeling and action. | Keep the speech bubble and invitation to speak as Sal. Explicitly accept an equivalent third-person account or linked drawing containing all four elements. Put that acceptance in the section's E139 entry and the item's `steps` cell. |
| `u14-1.md:51`, `d137.md:22,51,59,67` | SOFT | content | “Teacher holds” the faces, strip and circles on 137 obscures the distinction between the teacher's model and the children's working copies. Children actually raise faces and manipulate strips and figures that day. The materials rows correctly provide student copies. | Say that the teacher displays the models on 137 while children use individual working copies, pairs reuse them on 138, and the worked models come away on 139. Distinguish the blank loops and strip retained for practice. |
| `u14-1.md:55`, `opener.md:16`, `d137.md:8,22` | SOFT | other | The general preparation allowance is eight minutes. The first day's detailed preparation is ten minutes, including initial copying and cutting. A teacher reading the opener gets no warning about the extra initial setup. | State ten minutes for initial preparation on 137 and eight for reuse on 138-139 in the opener and section plan. |
| `u14-1.md:26`, `wrongs.csv:896-897` | SOFT | handoff | E139 illustrates B alone even though its ledger also identifies H. The register and later repair route do cover H, so the child still has a destination. | Add the existing H example, “All the spots are still taken. Nothing changed,” to the E139 entry and reference the changed-thought repair. |
| `view138.md:7`, `materials.csv:649`, `sources.csv:521` | SOFT | content | The inherited bubble-copying instruction is unnecessary for Cam's photograph. The picture has no bubble, and `d138.md:22` correctly calls for two linking spaces. | Replace the bubble sentence with “Leave two open spaces beside the photograph for links to different details.” Synchronize the two ledger copies. |

**Counts:** 2 FIRM, 4 SOFT.

**Data fixes for the lead:**

- `errors.csv:170`, stretch `14`, letter `C`, `if_many` = `In the first partner half minute, move Kim between places before replacing the pictures.`
- `items.csv:752`, `s14-X139`, revise the beginning of `steps` to `Needed for has it: Link wanting to join, a revised thought, feeling and action. Accept Sal's own words, an equivalent account about Sal or a drawing showing all four links.` Retain the alternative interpretation and speech-bubble task description. Increment the item version.
- `materials.csv:649` and `sources.csv:521`, replace the View X138 bubble instruction with the two-link instruction above.

**For the layer above:**

- `scope-and-sequence.md:11,13` specifies a four-minute opening every session. `frame.md:9` says about four minutes, while `days.csv:139-140` and `handbacks.csv:140-141` explicitly allocate five-minute openings for the two repairs. Reconcile the scope wording with the authorized five-minute repair allowance in `DEFAULTS.md:15`. Preserve both repairs.
- `s14.md:89-91` and `s14.md:58-60` retain earlier versions of the question wording. Synchronize these with the operative item stems in `items.csv:749-752,763-766` without reducing the unit's look-fors. The E139 scoring conflict is counted above.

**For the layers below:**

- Days 137-139 have the handoff and practice omissions listed in the days report.
- `u14-3/d146-read-aloud.md:21` asks what Bo might feel but omits the explicit request to show the story clue promised at `u14-1.md:30` and `items.csv:763`. Replace it with the complete `s14-E146p2` stem.
- `u14-3/d146-read-aloud.md:29` omits the requirement for a different clue in Dee's second link. Replace it with the complete `s14-E146p4` stem from `items.csv:765`. The teacher is expressly directed to read from this sheet at `u14-3/d146.md:42`.
- On the weekly calendar, `u14-3/d146.md:21` sends the bilingual message, but the materials and dependencies at lines 17-19 omit `u14-1/family.md`. Add the weekly copy and printing direction there and reconcile `materials.csv:631`, which currently schedules it only for 147.

**Checked / not checked:**

- Checked all section pieces, planned retrievals, sentence frames, contrasts, material counts, regular and shortened calendars, exit destinations and the four owned assessment tasks.
- Checked the original-source records and case ledger. No outside source was requested for these original scenes. No external or memory-based factual judgment was used. The section identifies its error ideas as from memory.
- Both verbose day-shape reports returned no finding for this section. The reported plan fault belongs to day 27.
- `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. `frame.py check` returned zero failures. The scoped lesson check with printing disabled returned zero failures for all 15 pieces and three days. Printed fit remains unverified.
- This read covers promises between pages. It does not independently adjudicate the other readers' full timing or blind-solve assignments.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:14.1": {"courses/social-and-emotional-learning-grades-k-to-2/u14-1/faces.md": "c5d5f6d98d8a3ed3", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/family.md": "175a59a12c09a52e", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/figure.md": "cce0b4ffb3b2f1c9", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/log.md": "94255444cd157de0", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/loops.md": "f51051590b6130f2", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/opener.md": "97e32a2620688e55", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/recall.md": "7c954c58146fce62", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/record.md": "4b233d1fc71632a9", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/shirt.md": "087eb3afc27ba8e3", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/story.md": "4ec0fbb59e6b0944", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/strip.md": "9dd61ec533bbd0e2", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/talk.md": "5e3dcf2375fcd943", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/view137.md": "81f064c1d3ff1dd2", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/view138.md": "f85db2c8db6db8a8", "courses/social-and-emotional-learning-grades-k-to-2/u14-1/view139.md": "aff3c726ac266dd5", "docs/courses/social-and-emotional-learning-grades-k-to-2/u14-1.md": "8dfb88bb3be2c2d9"}} -->
