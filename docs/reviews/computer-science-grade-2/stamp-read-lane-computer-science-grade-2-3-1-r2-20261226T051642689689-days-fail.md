STATUS: FAIL  
Line: days computer-science-grade-2 13-20

I read days 13 through 20 in full and in order, including the teacher, student, home, shorter-year and other-room paths. The daily engine structures match the section plan, and the examples generally prepare students for the reserved questions. Days 17 and 19 cannot complete their individual checks within the authorized timetable. Day 18 loses a required explanation task, and day 20 omits a specific required repair. The remaining issues are local improvements to instructions, evidence collection and material preparation.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d017.md:32,52-56,66-72 | FIRM | one-adult | `days.csv` requires each child to point to the event, repeated steps and repeat count and say what each does. `s03.md:102` places all hearings during testing. The eight available minutes hold four pairs at 2 × 45 + 30 = 120 seconds per pair. Eleven further pairs require 1,320 seconds, or 22 extra minutes. The result leaves 22 children unheard when the scheduled lesson ends. | Implement the lead's revised hearing allocation. Preserve the three individual location and function checks, unchanged builds, private turns and independent waiting work. Name the actual authorized time for every remaining child before day 18 and remove the unsupported reservation from Before class. |
| d019.md:31,51-55,63,80 | FIRM | one-adult | The day requires two 45-second responses plus ten seconds to mark and change speakers. Thirty × 100 seconds = 50 minutes. The 15-minute part accommodates nine children and leaves 21 unheard. The full class therefore needs 3 + 10 + 50 + 2 = 65 minutes, before any incomplete paper work. The extra sitting has no place in the course calendar. | Use a lead-approved assessment schedule that reaches all 30 individually before feedback. State the scheduled time, pupils heard and waiting work for each sitting. Preserve both spoken prompts, the separate marks and the child's own greeting sheet. |
| d018.md:55-69 | FIRM | lost | The frame's unit 3 description requires each child to explain what the blocks do on day 18. The replay asks partners to follow their saved blocks and compare the outcome with their decision. The exit asks for the history and credit. Neither requires an explanation of the start, recurring moves and count. | During each 90-second driver turn, give 45 seconds to run the cards and 45 to point out and explain the three controls. If Partners is cut, retain a brief individual explanation during the saved-build handoff. Preserve the separate recount and credit prompts. |
| d020.md:43-53 | FIRM | lost | `s03.md:106` explicitly requires F and I to be repaired by tallying full passes. The shared replay restores three passes and runs the dance, but children never tally complete passes or establish why the numeral counts pairs. A child who still counts individual moves can do the entire prescribed replay without confronting that error. | During the existing bell dance replay, have every child mark once after each stomp. Contrast three marks with six individual moves. Have children point to the repeat number and match each mark to a whole pair before retesting. Retain the 90-second speaking exchange. |
| d020.md:75-84 | SOFT | handoff | The At home block references only the two studio items, both placed at the end even though the text assigns them to the earlier studio turn. I checked the generated home content in memory. Its question-and-answer table omits `s03-P20-X3` through `s03-P20-X7`. The child still has those prompts on the student sheet, but the parent lacks their individual look-fors and examples in the home view. | Name `[[s03-X20a]]` and `[[s03-X20b]]` beside the studio instruction, `[[s03-P20-X3]]` and `[[s03-P20-X4]]` beside the build and repair, and `[[s03-P20-X5]]` through `[[s03-P20-X7]]` beside the explanation exit. Preserve the assigned-only rule and the universal lantern task. Ensure the home checker recognizes this split. |
| d019.md:20,31; startabs.md:7-11 | SOFT | timing | Three preparation minutes allow 180 ÷ 30 = six seconds per packet to stage the loose tabs. Each new greeting master has 20 cells, and the moon and credit pieces also require separation. The listed staging time assumes that the pieces have already been separated. | State how the loose sets are prepared in bulk or supplied precut, and distinguish packet distribution from separation and mixing. Include any necessary earlier preparation in the plan. |
| d018.md:55-59,67-69,100 | SOFT | handoff | The replay names C, D, E and I, while the previous salute can also produce F and H. The replay includes counting and retesting, so the actions are available. The instructions do not explicitly select the children whose only miss was a wrong count or an absent retest. The later sorting instruction also refers to displays without explicitly collecting the speakers' strips. | Add wrong pass count and omitted retest to the group-selection sentence. Collect each speaker's secured picture and role strips separately from the listener ticks for the after-class sort. Keep unheard speech blank. |
| d016.md:40,58-62,93 | SOFT | engine | The shorter-year route names a five-minute square replay with boards after returning day 14 cues, but the day page loses the section plan's explicit wait and full-pocket correction for that handback. | In the shortened route, state that children first wait for Bell and sweep both moves of the dance before transferring the full-pass count to the square. Keep the existing five-minute replay and the individual movement swap. |
| d017.md:54-56; jobs.md:7-11 | SOFT | other | The private question is broader than the unit's precise direction to locate and explain all three parts. The neutral cues are appropriate, but a child could reasonably demonstrate a run without understanding that the teacher is also asking for an explanation of each control. | Before the visits, give the same neutral direction to everyone to point to each of the three parts and tell its job. Retain the open question, avoid pointing into the child's build and give no answer hints. |

Counts: 4 FIRM, 5 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 13 | 0 | 0 |
| 14 | 0 | 0 |
| 15 | 0 | 0 |
| 16 | 0 | 1 |
| 17 | 1 | 1 |
| 18 | 1 | 1 |
| 19 | 1 | 1 |
| 20 | 1 | 1 |

Data fixes for the lead:

- `days.csv:21`, day 20 `shows`, add `s03-P20-X3 s03-P20-X4 s03-P20-X5 s03-P20-X6 s03-P20-X7` to the existing second goal clause alongside `s03-X20a s03-X20b`.
- `handbacks.csv:47,50` and `days.csv:18,20` need the authorized timing allocation described in the section report. Do not reduce the assessed requirements to fit the existing cells.
- `days.csv:19`, add the block-function explanation to the day 18 goal when reconciling it with `frame.md:247`.
- No correction proposed to the numerical results, program traces or existing independent scoring criteria.

For the layer above:

- Reconcile the 20-second individual assessment assumptions in `s03.md:102,104` with the 45-second turn rule in `voice.txt:9`. The two current day pages require 57 additional minutes. Preserve the distinction between the day 17 block explanation, the unscored pair product and day 19's individual construction history and credit.
- Carry the day 18 block-function requirement through the unit and section descriptions. Retain the day 20 full-pass tally required by `s03.md:106`.
- The day 19 marking estimate should reflect 20 minutes for the papers plus 9 minutes 40 seconds for the remaining traces.

Checked / not checked:

- `dayshape.py report --course computer-science-grade-2 --verbose` and its `--plans --verbose` counterpart reported only section 2.1 days 8 and 9. `frame.py check computer-science-grade-2` reported zero failures.
- The requested filtered `lesson.py check` could not complete because the sandbox supplied no writable temporary directory. `lesson_course.py computer-science-grade-2 13 20`, with print rendering disabled, completed with zero failures. Its three notes concern the unwritten day 21 page.
- Checked all item references, material dependencies, section-plan parts, minutes, engine selections, `Show:` methods, `drop_first`, `look_back` and safety text. Every referenced file exists. The next section's plan at `u04-1.md:191,194` receives day 20's cues and box repair. Day 21 itself has not been written.

**Engine and time audit**

| Day | Minutes and independent work | Retrieval, teacher response and handoff |
|---|---|---|
| 13 | 3 + 4 + 4 + 8 + 4 + 7 = 30. Solo time holds one minute for returns, five for the group and two for its independent swap. Other children work independently for seven minutes. | Screen and four-picture sort. Teacher checks every label and value lift and corrects a number used as a label. Day 12's four responses return. E13 goes to day 14. |
| 14 | 3 + 3 + 5 + 8 + 4 + 7 = 30. Five-minute replay plus three minutes of independent gap work. Exit uses 20 + 8 × 20 = 180 seconds, followed by four minutes to pack. | Tap and wait retrieval. Teacher checks fingers after each whole pass and retraces early counts. E14 drives day 15's wait and boundary replay. |
| 15 | 3 + 2 + 3 + 6 + 6 + 10 = 30. Solo replay and trial use 5 + 1 minutes. Three practice speakers per half cost 3 × 45 = 135 seconds of each 180-second half. Exit uses 1 + 2 + 2 + 1 + 4 minutes. | Tone and pass-count retrieval. Teacher scans every prediction before running. The trial notes and E15 return on day 16. |
| 16 | 3 + 3 + 5 + 8 + 4 + 7 = 30. Five-minute start replay and three-minute solo movement repair. Three minutes for the individual repair, four to collect and pack. | Input and first-turn retrieval. Teacher checks every path and retraces a falsely closed square. E16 drives day 17's repair group. |
| 17 | 3 + 2 + 6 + 9 + 3 + 7 = 30. Six minutes alone meet the single-day project's 20% floor. Solo plus Groups = 15 minutes. Individual hearings exceed the available time as detailed above. | Circle and blink retrieval. Teacher checks each planned signal. Exit and trial evidence return on day 18. Individual explanations return on day 20, subject to completing the hearings. |
| 18 | 3 + 3 + 5 + 8 + 3 + 8 = 30. Five-minute replay plus three-minute individual ordering. Two practice speakers in Together, two in solo work and two in Partners cost 270 seconds across those parts. The parallel exit uses 2 prompts × 2 speakers × 45 seconds = 180 seconds, one minute for prompts and display, four minutes for packing. | Copied-sail retrieval. Teacher scans picture order and helper choices and replays misplaced decisions. Each child answers the partner exit. Only two are heard directly. Unheard responses remain pending and are routed to day 20. |
| 19 | 3 + 10 + 15 + 2 = 30 on the headings. Paper is 3 + 3 + 3 + 1 minutes. Spoken work requires 50 minutes. The Check engine appropriately omits retrieval, `Show:` and a separate exit. | Covered work, private speaking and quiet drawing are specified. The hearing shortfall prevents timely completion of all individual records. |
| 20 | 3 + 6 + 3 + 10 + 8 = 30. Sort and replay use 1 + 5 minutes. Solo retries use 3 + 4 + 3 minutes. Explanation exit and packing use 1 + 3 + 4 minutes. | Fairness retrieval and task-card display. Teacher checks assignments and works with the largest group. Individual lantern work reaches everyone. The full-pass repair needs restoration. |

- On days 13, 14 and 16, the two rotating speakers during the final two solo minutes use 90 of 120 seconds. Two speakers per half of Partners also use 90 of 120 seconds. This leaves 30 seconds per interval for movement and recording.
- The future three-device station calculation is 15 seconds to move + 45 seconds per driver + 15 seconds to reset = 120 seconds per round. Five rounds reach 15 pairs in ten minutes. The four device-room descriptions are present. Actual device behavior remains untested because the picture editor does not exist.
- Daily exit sorting at 30 × 15 seconds takes 7.5 minutes. Day 15 reaches 15 minutes with all 30 sketches. Day 17 reaches 22.5 minutes with all sketches and separate explanation scoring. Day 19 reaches 29 minutes 40 seconds. Day 20 reaches 20 minutes if all children need every retry. These are marking estimates, separate from the missing individual listening time.

**Exit and check evidence audit**

| Question | Where the required work is taught | Where I checked for the answer |
|---|---|---|
| E13a, `s03-X13a` | d013.md:50-56,62-66. A stable label names what the box tracks. | d013.md:70,110-134, `cups.md:11`, `views.md:11`, `hoops.md:11`. The bin supplies two quantities. The child must supply a collection label. |
| E13b, `s03-X13b` | d013.md:42,46,54-56. Compare the values at two moments. | `hoops.md:11` shows eight and six. Neither the change judgment nor the response mark is supplied. |
| E14, `s03-X14` | d014.md:39,45-55,63-67, with the outside-pocket rule previously taught at d007.md:37-43. | `dance.md:11`, `gaps.md:11`, `triangle.md:11` and d014.md:71. The strip supplies the program. The child must wait, execute the opening move and expand both passes. |
| E15, `s03-X15` | d015.md:44-50,54-66. Change one control, preserve the other and test both signals. | `change.md:11`, `dance.md:11`, `trial.md:11`, `drum.md:11` and d015.md:70-72. The drum is the requested target. The edit, initial results, predictions and observed results remain open. |
| E16, `s03-X16` | d015.md:56,64 and d016.md:44-54,58-66. Identify the cause, distinguish a wrong signal from a wrong command and test from rest. | `anchor.md:11`, `routes.md:11`, `patch.md:11` and d016.md:70. The heart program and diamond trial are given. The patch and resulting trace are blank. |
| 4a, `s03-E4a` | d014.md:45-55, d015.md:44-50,56-64 and d017.md:42-54. The event starts the run, the pocket specifies the returning actions and the numeral counts complete passes. | `jobs.md:11`, `mat.md:11`, `blocks.md:11`, the actual pair build and d017.md:56. The three neutral cues do not supply the particular program's functions. The individual hearing schedule fails. |
| E17, `s03-X17` | d014.md:45-55,63-67 and d017.md:42-54. Translate a plan, test and repair if needed. | `salute.md:11`, `salutetabs.md:11` and d017.md:64. The expanded flag and action pictures are the source. The student chooses the blocks, count, boundary and trace. |
| E18a, `s03-X18a` | d018.md:43-51,59-63. The teacher models the plan, first block, trial and decision. | `ribbon.md:11`, `trial.md:11`, `account.md:11`, the saved pair program and d018.md:67-69. Recounting the child's actual recorded work is the intended skill. The teacher's example is withdrawn. |
| E18b, `s03-X18b` | d018.md:39,43-45,51,57-59. Distinguish a contributor's work from one's own. | `sail.md:11`, `ribbon.md:11`, `account.md:11` and the actual pair notes. The role options do not identify the pair's particular contributions. |
| 1a, `s03-E1a` | d013.md:50-66 and d014.md:37,55-61. Name information independently of its current value. | d019.md:37-43,108-112 and `boxes.md:11`. Art, the quantities and light states are supplied. The three lasting labels are not. |
| 1b, `s03-E1b` | d013.md:42-56,62-66. Compare unchanged and changed values. | `boxes.md:11` and d019.md:43. Art stays, the pencil count changes and the light changes. The comparison spaces are empty. |
| 2a, `s03-E2` | d014.md:39,45-51, d015.md:56,64 and d017.md:42-54. Select and test the event. | `star.md:11`, `startabs.md:11`, d019.md:45,114-122. The opening star is part of the algorithm. The competing event blocks remain loose. |
| 2b, `s03-E2` | d014.md:45-55,63-67 and d017.md:50-54. Preserve the opening action and the order inside the pocket. | The star panels give the intended performance. They do not give the assembled program or its tested trace. |
| 2c, `s03-E2` | d014.md:51-55, d015.md:44-50 and d017.md:50-54. Count full passes and choose the pocket boundary. | `star.md:11` and `startabs.md:11`. Three shoulder and knee pairs support repeat 3. Counts 2, 3 and 4 and duplicate actions are available. |
| 3a, `s03-E3` | d016.md:46-54,62-66. Run the supplied program from the indicated signal. | `moon.md:11`, `runs.md:11`, d019.md:47,124-130. The original program stops after two pairs. The first trace is blank. |
| 3b, `s03-E3` | d016.md:46-52. Locate the controlling block behind a visible mismatch. | The intended moon performance and faulty stack are separate. No fault mark is supplied. |
| 3c, `s03-E3` | d016.md:46-52,62-70 and d017.md:50-54. Change the responsible block, reset and retest. | `moon.md:11` supplies three possible count tabs. `runs.md:11` leaves both the change and retest open. Four complete pairs follow the repaired count. |
| 4b, `s03-E4b` | d017.md:50-54 and d018.md:43-51,59-69. Recount the actual build and justify the decision. | d019.md:45,53-55, `star.md:11` and `credit.md:11`. The speaking child has their own work and neutral categories. The account is not supplied. |
| 4c, `s03-E4c` | d018.md:39-51,57-69. Attribute the supplied plan and a personal contribution. | d019.md:45,53 and `credit.md:11`. The teacher identifies the picture source as required. The child's own choice or test is still required for credit. |
| R1a, `s03-X20a` | d013.md:50-66 and d020.md:47. | `studio.md:11` and d020.md:59. Window position, paint-jar count and studio name must be supplied independently. |
| R1b, `s03-X20b` | d013.md:42-56 and d020.md:47. | `studio.md:11` shows closed/open, 11/9 and Print/Print. It gives no comparison judgment. |
| R2, `s03-P20-X3` | d007.md:37-43, d014.md:51-55, d017.md:50-54 and d020.md:47. An action outside the pocket runs once. | `lantern.md:11`, `lanterntabs.md:11` and d020.md:61. The child must enclose the two recurring moves and leave the final tilt outside. |
| R3, `s03-P20-X4` | d016.md:46-52, d017.md:50-54 and d020.md:47. Locate and remove an extra pass, then retest. | `kite.md:11`, `runs.md:11` and d020.md:63. The first run has four pairs. The supplied target has three. The marked cause, replacement and traces remain the child's work. |
| R4a, `s03-P20-X5` | d014.md:45-55 and d015.md:44-50,56-64. | `links.md:11`, the actual lantern build and d020.md:67. Control headings are supplied, but the locations and effects require the child's links. The day 20 count reteach needs the correction above. |
| R4b, `s03-P20-X6` | d018.md:43-51,59-69 and d020.md:49. | `links.md:11`, `lantern.md:11` and d020.md:67. The four category headings permit a drawing of the child's actual build, test and decision. |
| R4c, `s03-P20-X7` | d018.md:39-51,57-69 and d020.md:49. | `credit.md:11` and d020.md:61,67. The role choices and blank spaces require the child to attribute the supplied pictures and personal work. |

- No direct answer giveaway or incorrect keyed program trace was found in the scoped questions. Reading a supplied algorithm, interpreting a picture and recounting the child's own work are the skills being assessed.
- Checked the pictures for factual consistency, including the hoop, pencil and jar counts, the order and number of repeated actions, and the fallback square. Visual quality and print fit were not assessed.
- Checked movement, tape, seated alternatives, paper-only personal examples, device handling and disclosure language. No unsafe required activity or personal disclosure request was found.
- Verified the external standards, public programming outlines and access background through the [2026 CSTA standards](https://csteachers.org/2026-csta-pk-12-computer-science-standards/), [Sequencing sounds](https://www.raspberrypi.org/curriculum/archived/key-stage-2/programming-a-sequence-in-music), [Events and actions in programs](https://www.raspberrypi.org/curriculum/archived/key-stage-2/programming-b-events-and-actions) and [Diverse Abilities and Barriers](https://www.w3.org/WAI/people-use-web/abilities-barriers/). The archived lesson packages and third-party rights remain unchecked. Expected errors are the plan's memory-based predictions.
- No files were changed. No classroom trial, print rendering or blind key read was conducted.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:computer-science-grade-2:13": {"courses/computer-science-grade-2/u03-1/d013.md": "f0eb7f3ac971bb9a"}, "day:computer-science-grade-2:14": {"courses/computer-science-grade-2/u03-1/d014.md": "f4bf47a37306f8a2"}, "day:computer-science-grade-2:15": {"courses/computer-science-grade-2/u03-1/d015.md": "f3a3cecf8f6dbd8d"}, "day:computer-science-grade-2:16": {"courses/computer-science-grade-2/u03-1/d016.md": "30f9074835fb4efb"}, "day:computer-science-grade-2:17": {"courses/computer-science-grade-2/u03-1/d017.md": "fc0c797f4acecc8c"}, "day:computer-science-grade-2:18": {"courses/computer-science-grade-2/u03-1/d018.md": "bc3a6d39aeae4822"}, "day:computer-science-grade-2:19": {"courses/computer-science-grade-2/u03-1/d019.md": "760ebef80abba6db"}, "day:computer-science-grade-2:20": {"courses/computer-science-grade-2/u03-1/d020.md": "70ad92de6f9d4d62"}} -->
