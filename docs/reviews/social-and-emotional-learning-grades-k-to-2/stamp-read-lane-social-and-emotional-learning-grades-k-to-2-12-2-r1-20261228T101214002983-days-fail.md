STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 121-123

## Reader: clock (its own verdict: fail)

I read all three day files in order and traced preparation, returns, simultaneous work, teacher observation, repair branches, exits and collection on the full and shortened paths. All three printed classroom totals reach 20 minutes, and each optional cut saves two minutes. The timing faults counted in the section report remain on the corresponding days. One additional repeated fault leaves fast finishers without enough independent work on days 121 and 122.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d121.md:22,65,111-113; d122.md:23,62,108-112 | FIRM | one-adult | On day 121 each pair has four strips and two pockets. A child working alone can gather two strips in ten seconds, tuck them in 15, search for strays in ten and reset and cover in ten. That leaves 180 − 45 = 135 seconds without another task. On day 122 the permitted mat choice can take ten seconds to arrange, five to pause, 20 to align and stack, ten to show the change and ten to put away. That leaves 180 − 55 = 125 seconds. Neither student page gives the early finisher another action. The teacher's small group occupies the first minute. Both gaps survive the optional cuts. | On 121 have each child test a second arrangement with a strip left loose, sketch both results on scrap, then trace how to tell them apart. On 122 have each child try both a rushed and planned arrangement, sketch the two results and mark what changed. Give the returning group the last two minutes for the comparison and sketch, with the first arrangement already set. Add the actions to both student pages and u12-2.md:65,81. |
| d121.md:18,20,37; d122.md:19,21,38; d123.md:18,20,37 | SOFT | other | The prior exit pictures exist and the return instructions locate the slips, but the receiving materials lists and `leans_on` paths omit them. `materials.csv:519-521` lists only their original teaching days. The weekly E118 and photo return and the omitted-122 route likewise depend on earlier pieces. | List each returned view on its receiving day and add its existing path. Include the weekly bridge and photo pieces in the session-two preparation and the alternate E121 return in day 123's preparation. Update the existing materials rows below. |
| d122.md:23; pockets.md:7; materials.csv:558 | SOFT | other | The print line requests a spare practice pocket per child while the saved result stays out of view. Fifteen kits supply 15 practice pockets and 15 saved pockets. That leaves 15 practice pockets short of the stated 30. The listed scrap and envelope alternatives make this recoverable before class. | Prepare 15 additional open envelopes or folded practice pockets on 121, keeping all 15 saved pockets separate. Store two practice pockets per pair for 122. Change the kit note and preparation quantities accordingly. |
| d121.md:71; d122.md:68; d123.md:67 | SOFT | timing | Each exit gives 30 seconds for collection. Individual teacher pickup allows 30 ÷ 30 = one second per child before folding or moving. Parallel collection can fit, but the pages leave the route unspecified. | Precrease the slips before class. Give five seconds to close them, ten for each pair to put both slips face down at the desk edge and 15 to pass the closed stacks along rows to the teacher. Keep the full drawing time. |

Counts: 1 additional FIRM, 3 SOFT. The three section-origin FIRMs are counted only in the section report.

| Day | Additional FIRM | SOFT affecting day | Section-origin FIRM affecting day |
|---|---:|---:|---:|
| 121 | 1 shared | 2 | 2 |
| 122 | 1 shared | 3 | 0 |
| 123 | 0 | 2 | 1 |

Data fixes for the lead:
- `materials.csv:517`, View X118, set `used_days` to `118 121` and note the weekly return.
- `materials.csv:519`, View X120, set `used_days` to `120 121`.
- `materials.csv:520`, View X121, set `used_days` to `121 122 123` and identify 123 as the omitted-122 route.
- `materials.csv:521`, View X122, set `used_days` to `122 123`.
- `materials.csv:557`, A photo and a frame, set `used_days` to `120 121` and note weekly session two.
- `materials.csv:558`, Story pocket kit, retain `per=pair` and specify four strips, two practice pockets and one saved pocket, with the extra practice pocket ready before 122.
- In `days.csv:122-124`, add the corresponding returned materials to `supplies` and their existing piece paths to `leans_on`, matching the day headers. No change to `check_min` or scored items.

For the layer above: none beyond the section findings already reported.

Checked / not checked:
- Full schedules total 20 minutes each. The short schedules total 18 each. Home schedules total 15, 16 and 15 minutes respectively.
- Checked the small-group and whole-class repair branches, including the one-minute pulls, the additional work-time arrangements, the saved-bin fallback and the route omitting day 122.
- Checked the three book exchanges on day 123. Three exchanges at 90 seconds plus 30 seconds for stacking use all 300 seconds. Six children can be heard across those exchanges.
- Checked exit drawing time separately from collection. After-class marking totals 600, 900 and 600 seconds at the stated per-slip rates.
- Verified the listed piece files exist. No unsafe handling identified in these activities. Estimates of fast-finisher time are judgments from the specified physical actions, not observed classroom measurements.
- Mechanical checks and the other readers' content assignments were excluded as directed. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 121, 122 and 123 in order, including their home alternatives, student sides, spoken practice items, independent tasks and exits. I checked all nine numbered practice questions and all three exits against their teaching and available cues, along with the additional responses requested in prose. The exit pictures and keys support the intended answers. Three further hard faults occur in the puzzle question and the day 122 home work. Findings originating in the section plan are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d121.md:45, items.csv:645, wrongs.csv:770 | FIRM | key | `s12-P121-2` asks “What could Jo do before pushing?” The key requires considering the fit first. A child can correctly propose stopping to think or asking a partner for help before pushing without saying anything about fit. The stem does not ask how to decide whether this piece belongs here. The key imposes an unstated condition, contrary to lessons.txt rules 41 and 57. | Keep the fit requirement and ask “Before pushing, how could Jo find out if this piece goes here?” Accept checking the edges, turning the piece to compare it or asking someone to help check the fit. Give the model after the response. |
| d122.md:76-80,108-112 | FIRM | content | The home adult asks “Which bin has a loose strip?” and expects a point to a strip outside a pocket. The home instructions provide paper mats and pretend clay. They neither establish two practice bins nor direct the adult to the two bin pictures. The student page has an empty panel. The prior home session supplies one bowl and asks the adult to save the real goal. The child lacks the comparison the question requires. | In Swap add “Draw two pretend bins. Draw a strip loose in one and leave the other empty. Keep the saved bowl aside.” Alternatively, explicitly direct the adult to show the first two views of *The story table*. Ask `s12-P122-2` against those views. |
| d122.md:81 | FIRM | content | At home the adult and child align the mats and split clay delivery by row. The child immediately shows the difference alone. The class version at line 62 explicitly supplies a new arrangement. The home version leaves the child reproducing the same guided solution, contrary to lessons.txt rule 46 and the opener's instruction at line 14 to offer a new solo scene. | After the shared tries, reset the pieces into an unseen arrangement. For example, make three delivery rows, with one already supplied. Ask the child to show a choice that gets clay to the remaining rows without repeating a delivery, and show what the choice changed. |
| d123.md:79 | SOFT | key | “What do we see in the bin?” invites a description. The adult is told to expect a comparison with the saved goal. A child could accurately describe the contents without making that comparison explicit. The saved goal is available, and the adult accepts evidence of an unfinished job, so this does not establish a miskey. | Ask “Does the bin match our goal? Show what tells you.” Accept either outcome with evidence. |

Counts: 3 FIRM, 1 SOFT

- Day 121: 1 FIRM, 0 SOFT
- Day 122: 2 FIRM, 0 SOFT
- Day 123: 0 FIRM, 1 SOFT

Data fixes for the lead:

- `items.csv:645`, `s12-P121-2`, change `stem` to “Before pushing, how could Jo find out if this piece goes here?” Set `steps` to “Needed for has it: Show a way to check whether the piece fits before pushing. Accept comparing edges, turning the piece to compare, or asking for help checking the fit.” Retain the existing correct example and the wrong example “Push harder right away.” Update the matching `wrongs.csv:770` note and the question in `u12-2.md:62`. Keep the item ID and advance its version.
- Reuse `s12-P122-2` for the home bin question. Its key already works.
- For the proposed new clay arrangement, add `s12-P122-4`, day 122, practice, `~CASEL.Responsible Decision-Making.5`, part `careful`, skill `g1-rds-careful-thinking`. Require a choice linked to its effect on delivery. Accept any workable division of the two remaining rows. Use “Both give clay to the row that already has it” as the corresponding `wrongs.csv` example. Make the case available on the class path as well.

For the layer above: none

Checked / not checked:

- **Day 121.** Traced the shelf and puzzle retrieval to `d060.md:35-45` and `d053.md:35-43`. Checked the bag return against `d120.md:53,67-69`. The comparison needed for `s12-X121` is taught at `d121.md:43,55,65`. The three easels in `viewx121.md:11` do not disclose an inspection method.
- **Day 122.** Checked the pause, loose-strip comparison and next-step questions against `d053.md:35`, `d121.md:43-55` and `d122.md:38-52`. Reading the saved pictorial sequence is the requested guided skill. The snack plan in `s12-X122` draws on the shared plan at `d121.md:43,55` and `d122.md:44-52`. The empty table and separate portraits in `viewx122.md:11` give no completed plan or required quantity.
- **Day 123.** Checked the first move, saved result, untouched pile and partner explanation against `d060.md:35-45`, `d121.md:43-55`, `d122.md:40-54` and `d123.md:39-53`. The decision and benefit required by `s12-X123` are modeled in the sorting, table and book tasks. The separate portraits and wide picture in `viewx123.md:11` give no lifting decision.
- Checked the student headings, supports, picture labels, teacher-only notes, home answer separation and generated slip/footer logic in `scripts/lesson.py`. No outside source was needed for the invented situations. No judgment here rests on an outside fact recalled from memory.
- Mechanical gates, timing and handoffs were outside this reader's assignment. No unsafe question was found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 121, 122 and 123 in order, including their teacher, student and home text. I compared the outgoing work from 120 and the receiving work on 124, followed the assessment links into 127 and 128, and checked the relevant item, material, error and handback records. The ordinary exit questions survive intact, and the three named first cuts match the section plan. Six additional FIRM findings concern promises lost on the day pages.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d121.md:53-65; d123.md:35-41,51-53 | FIRM | lost | `u12-2.md:104` explicitly assigns “What would an empty pocket tell us?” to 121 and “What shows the job is done?” to 123. Neither appears on its day or among `items.csv:644-652`. The existing questions ask about starting, choosing and explaining a benefit. None asks for the evidence identified by these two promised questions. | Add one spoken practice row for each question. Ask the first during the shared pocket comparison on 121 and the second during the saved-goal comparison on 123. Accept that an empty pocket alone cannot establish whether loose strips remain and that the result must be compared with the agreed target. |
| d121.md:93,103-115; d122.md:90,100-114; d123.md:89,99-115 | FIRM | lost | `u12-2.md:112` promises five sentence frames. The teacher pages recover “We want ___” and “We chose ___ so ___” but lose “First ___, then ___,” “___ can help” and “We will look for ___.” None of the three student pages carries its teacher's frame, including the additional result frame on 123. `LESSON-DAY.md:143-144,206-213` requires the teacher frames on the student page. | Put the goal, first/then, helper and check frames in the day 121 supports and beside its practice work. Put the choice-and-effect frame on day 122's student page and the result frame on day 123's. Read them aloud and cover practice frames before the exits. |
| d121.md:95-97; d122.md:92-94; d123.md:91-93 | FIRM | handoff | `LESSON-DAY.md:145-149,189-190` requires Tomorrow to name the sign that selects the next group and what changes in response. All three Tomorrow blocks announce a return without identifying the missed step. The day 122 handoff is especially consequential because its exit can show three different lettered errors (`wrongs.csv:724-726`). | On 121 name restarting instead of checking every easel, followed by the bin inspection on 122. On 122 separately name a missing action, missing helper and missing comparison, followed by their specific repairs on 123. On 123 name a rule without a benefit, followed by the split-job contrast on 124. Retain the more-than-a-third and small-group routes already in the headers. |
| d123.md:37-41,61 | FIRM | handoff | `u12-2.md:33,37-39` promises distinct repairs for A, B and E. `errors.csv:148` also explicitly assigns the “Keep sorting” versus inspection contrast to 123. The day models a correct sequence after “Tidy up,” then coaches an unspecified missing bin step. It never gives the promised restart-versus-inspect contrast or explicitly contrasts working alone with asking the reader. A correct demonstration alone does not identify those two different misses. | Use the existing 90-second practice-bin run to distinguish the three errors in order. Contrast “Tidy up” with gathering and tucking, working alone with asking the reader, and sorting again with inspecting for a loose strip. Have each child retry the missed move, then use the saved bin for the comparison. Name the corresponding step for the one-minute pull and retain the additional supported minute after a second miss. |
| d121.md:77-85; d122.md:74-82; d123.md:73-81 | FIRM | lost | The home versions retain the exit IDs but lose the materials that make the pictured tasks possible. Day 121 asks the parent to show hidden-top stands without naming *View X121*. Day 122 asks which bin has a strip without giving the parent the two practice bins, then calls for an empty snack area without naming *View X122*. Day 123 omits the two separate portraits from *View X123*. The generated home print line supplies the student page and ticket only (`scripts/lesson.py:2555-2560`), and the figures are separate pieces. | Name each corresponding View in its home Swap line or give exact hand-sketch directions. On 122 also name *The story table* and the saved goal card, or draw two bins with one loose strip in only one. On 123 name the saved goal card and show the separate portraits with the wide drawing. Keep the current independent exits. |
| d122.md:23; d121.md:22; pockets.md:7 | FIRM | lost | Day 122 asks for a spare pocket per child while keeping the saved bin out of view. The kit made on 121 supplies one practice pocket and one saved pocket per pair (`materials.csv:558`). Fifteen kits yield 15 available practice pockets for 30 children. The other 15 are being saved. No line makes the extra 15 or specifies their substitute. | Use one practice pocket per pair for the shared bin work and retain the independent mat or clay arrangement already specified on 122. If individual pocket testing is retained, prepare 15 additional practice pockets and list them in the kit and print directions. Leave the saved pockets untouched. |
| d122.md:20,23,68; d123.md:22,37 | SOFT | handoff | The general direction to keep no plan answers sits beside instructions to gather, mark, file and return the snack plans. `s12.md:65` and `frame.md:15` specifically protect SA7 and SA9 responses. The snack plan is SM4, so the intended distinction can be recovered from the upper layer. | Say “Keep no copies of private SA7 plans or SA9 interests. Return the fictional snack goal slips privately on day 123.” |
| d121.md:75; d122.md:72; d123.md:71 | SOFT | other | `u12-2.md:118` calls for one projected practice view at a time and a blank screen for exits. The no-printer substitutions are present. Only 121 explicitly mentions showing practice views singly, and none gives the projector shutdown instruction in Other rooms. The ordinary directions already cover or hide cues. | Add the shared projector direction to the opener for all three days. Keep the existing paper substitutions and the individual exits. |
| d122.md:54 | SOFT | lost | `days.csv:123` and `u12-2.md:79` assign saying “stop, think, choose” before both jobs to the pairs. “Review ... aloud” can be read as the teacher supplying both repetitions. The partners still carry out both decisions. | Write “Before each job, both partners say or sign ‘stop, think, choose.’” |

Counts: 6 FIRM, 3 SOFT. Repeated patterns are counted once on their first affected day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 121 | 4 | 1 |
| 122 | 1 | 2 |
| 123 | 1 | 0 |
| **Total** | **6** | **3** |

Data fixes for the lead:

- Add `items.csv` row `s12-P121-4`, stretch `12`, unit `12.2`, day `121`, check `practice`, n `4`, code `~CASEL.Self-Management.4`, part `goal`, judged `teacher`, path `spoken`, skill `g1-sm-set-goal`. Stem “What would an empty pocket tell us?” Answer “Nothing is in this pocket. We still need to look for loose strips.” Require distinguishing the pocket's contents from evidence of the whole goal. Accept another accurate explanation.
- Add `wrongs.csv` row `s12-P121-4`, shown “An empty pocket means the whole bin is ready.”, error `E`, note “Compare the whole bin with the target.”
- Add `items.csv` row `s12-P123-4` with the same stretch, unit, code, part, judgment, path and skill, day `123`, check `practice`, n `4`. Stem “What shows the job is done?” Answer “We checked the bin and found no loose strips.” Require evidence from checking the result against the goal. Accept a remaining strip as evidence that the job is unfinished.
- Add `wrongs.csv` row `s12-P123-4`, shown “We did the steps, so it must be done.”, error `E`, note “Check the actual result against the goal.”
- For both new items, put the stated look-fors in `steps` and the example answer and miss in `samples`. Keep the existing exit IDs and keys.
- No additional materials row is needed if day 122 uses one practice pocket per pair as recommended.

For the layer above: none beyond the section findings already reported.

Checked / not checked:

- All 18 ordinary parts match the planned role order and allocated minutes. The three `Show:` methods, three `drop_first` choices and three exit IDs agree with the section plan.
- The ordinary five-minute returns run from 120 to 121, 121 to 122, 122 to 123 and 123 to 124. The four-versus-six incoming recheck conflict is counted in the section report.
- Traced the E121 inspection error to 122, the E122 action, helper and comparison errors to 123, and the E123 choice-and-benefit error to 124. The headers provide another supported minute at work time after a second miss.
- Verified the saved goal and result sketch, the child-held bag plan, the three collected exits, the private record and teaching log, and the assessment ownership and response links for items 4 and 5.
- All three home versions retain their respective exit question. The home materials omissions are listed above.
- Both verbose day-shape reports were clear for the three days. The full lesson check could not obtain a writable temporary directory. `lesson_course.py` with printing disabled returned zero failures for the three days and eight pieces. `frame.py check` returned zero failures.
- Printed pagination, independent timing feasibility and blind question solving were not checked in this assigned read. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:121": {"courses/social-and-emotional-learning-grades-k-to-2/u12-2/d121.md": "fa01ad99b1bb748e"}, "day:social-and-emotional-learning-grades-k-to-2:122": {"courses/social-and-emotional-learning-grades-k-to-2/u12-2/d122.md": "a2ada37872da445f"}, "day:social-and-emotional-learning-grades-k-to-2:123": {"courses/social-and-emotional-learning-grades-k-to-2/u12-2/d123.md": "3d03c0e1bd55a46e"}} -->
