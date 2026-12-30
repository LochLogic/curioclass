STATUS: FAIL
Line: section physical-education-grades-3-to-5 1.1

## Reader: clock (its own verdict: fail)

I read the section plan, all 22 supporting pieces, the unit plan and the relevant course rules and ledger rows. The ordinary schedule totals 35 minutes each day. Three timing faults remain in the section plan. The shortened day 7 loses required repair time, and both private checks on day 11 exceed their allocations with one teacher and 30 children.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u01-1.md:78,187,202` | FIRM | timing | The 25-minute day 7 gives Signal three minutes. The stipulated replay takes 60 + 180 + 60 = 300 seconds, including the retry. The short version provides 180 seconds. Restoring the missing 120 seconds makes 27 minutes. Entry has the same problem when day 6 is omitted. | Combine the replay and changing tag into six minutes after the two-minute return. Use one minute to contrast, three changed rounds of 80 seconds each, including the signed answers and stopped changes, and one minute to retry and collect cards. Use the first three minutes of movement for the replay. Keep the 15 card minutes and two-minute cool-down. Total 2 + 6 + 15 + 2 = 25. |
| `u01-1.md:234` | FIRM | one-adult | The private sort requires 30 initial indications, correction of mismatches and a second check. At three seconds per indication, 30 × 3 + 10 × 3 = 120 seconds. That exhausts the block before naming the symbols, opening folders or giving ten private corrections. | Give Return and sort three minutes. Allow 20 seconds for the symbols and folders, 90 for the first scan, 60 for ten corrections and rechecks, and ten to release groups. Keep everyone stepping on their spots. Take the extra minute from paired retry. |
| `u01-1.md:243` | FIRM | one-adult | After the minute of copying, six groups of five get ten seconds each. That is two seconds per child. Looking at 30 individual selections alone takes 30 × 3 = 90 seconds against 60 available. Private responses, slip returns and collection still remain. | Give the exit four minutes. Keep 60 seconds for copying, allow six groups of 25 seconds for individual looks, gestures and slip returns, then 30 seconds for parallel collection and closing folders. Take another two minutes from paired retry. With the preceding fix, day 11 becomes 3 + 5 + 6 + 5 + 9 + 3 + 4 = 35 minutes. |
| `u01-1.md:50,152,163` | SOFT | timing | The dock and island exits leave little margin for recording. The fifth child starts 4 × 3 = 12 seconds into a 35-second wave. That leaves 23 seconds for the final approach, shared signal, observations, recording and clearing. The numbered roster and short routes make this possible, but the detailed group is especially tight. | Prelabel the five roster positions in wave order. Use separate shorthand ticks for missed cues during each wave and transfer the detailed marks during the existing after-class marking time. |
| `u01-1.md:199` | SOFT | timing | Directions and turns occupy 60 + 6 × (5 × 10 + 10) = 420 seconds, exactly seven minutes. Folding 30 feedback slips has no remaining time here. Day 8 places that work after class. | Change the final sentence to “Fold the feedback during the ten minutes of marking after class.” |

Counts: 3 FIRM, 2 SOFT.

**Data fixes for the lead**

- `handbacks.csv:10`, day 9 to 11, change `minutes` from `2` to `3`.
- `handbacks.csv:11`, day 10 to 11, retain `minutes=0` and change the note to refer to the same three minutes as the day 9 return.
- `handbacks.csv:12`, day 11 to 11, change `minutes` from `1` to `3` for the feedback and collection portion after copying.
- Retain the five-minute Signal and Entry repairs.

**For the layer above**

`s01.md:88` fixes day 11 at two minutes for setup, 23 for response and two for closure. Change those allocations to three, 20 and four respectively, retaining the five-minute warm-up and three-minute cool-down. The private checks above establish the need. The five-minute paired retry can still give each partner one minute to try and receive feedback, one full minute to revise and retry, and one minute overall for switches.

The shorter-period rule in `scope-and-sequence.md:483-485` also needs a workable two-check-day schedule. The day-level arithmetic appears below.

**For the layers below**

Apply the day 7 replay and day 11 timing corrections to `d007.md` and `d011.md`. Additional day-specific findings follow in the days report.

**Checked / not checked**

- Checked all 11 ordinary schedules, shorter periods, the five-session reduction and the 64-session path.
- Checked equipment quantities, numbered returns, teacher records, card sets and the work available to children outside the teacher's group.
- Checked the movement engine's timing requirements using `dayshape.py shape`.
- No once-a-week schedule was specified for this section.
- Mechanical checks, independent question solving and the broader hand-off review were outside this reader's assignment.
- Timing estimates use the brief's stated allowances and the printed activities. No classroom trial or outside factual research was conducted.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all 22 supporting pieces, the unit plan, the relevant course rules and ledger rows, and the questions and keys for days 1 through 11. Two FIRM findings affect the assessment. The section adds a location requirement to the move-naming question and does not explicitly teach one of the equipment behaviors the assessment scores. The section needs correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u01-1.md:212` | FIRM | key | The day 9 plan requires a “move and place phrase.” The unit plan at `s01.md:44` asks “What move did you make?” The teacher points to the place. The section's own line 27 and `items.csv:14,19` accept an action alone. A child who says “I turned” meets the question but misses the additional requirement at line 212. | Replace the sentence with “After the stop, point to the spot and accept a word, phrase or sign naming the action actually made. No place or direction is required.” Keep the separate movement marks. |
| `u01-1.md:33-34,160-161` | FIRM | ladder | Item 2 requires independent use of the marked start **and** the boundary. `s01.md:45`, `parts.csv:5` and `items.csv:16` explicitly require both. Line 34 promises visible teaching of each habit elsewhere. The day 5 model, `safety.md:10` and the following practice teach leaving the boundary fixed. They never show how to use a designated starting mark in play. The earlier map dots identify drawing origins. They do not teach this equipment behavior. | Add a distinct flat starting mark to the familiar day 5 practice lane. In the existing equipment demonstration, show starting at that mark and leaving the far boundary fixed. Have every child demonstrate both during the equipment round. Add the start to the equipment panel of `safety.md` and carry the same demonstration into the day 5 home version. Preserve the unseen assessment layout. |
| `sort.md:12` | SOFT | content | “Take smaller dance steps” identifies the matching activity by name. A child can match that strip to the turning dance without considering which movements fit. The child still has to decide whether it belongs at the beginning or end, so the complete answer remains unavailable. | Change the caption to “Make the steps smaller and slower.” Keep the movement picture and accept other suitable matches. |
| `detour.md:12` | SOFT | content | The card says “Name your move there.” The day 11 practice plan at lines 237 and 241 asks for both the action and its location. The spoken directions supply the missing request, but the card alone does not. | Use “Name your move and where you made it.” Keep this extra practice separate from the assessment's action-only criterion. |

**Counts: 2 FIRM, 2 SOFT**

**Data fixes for the lead:** No change to the assessment criteria. The existing `s01-E9-2`, `s01-E10-2` and `s01-E9-4` rows preserve the unit requirements. The existing flat marks cover the additional practice demonstration.

**For the layer above:** None.

**For the layers below:** Apply the marked-start correction to `d005.md:45-53,79` and specify the marked start in `d009.md:75` on both home routes. The other question findings are in the days report.

**Checked / not checked:**

- Read the eleven section day blocks, assessment definitions, practice descriptions, alternate paths and all supporting pieces. Inspected the SVG code, labels, scene text, response spaces and teacher records.
- Checked the section's standards and safety sources against [National Physical Education Standards](https://shapeamerica.org/standards/pe/new-pe-standards/), [New Brunswick's physical education safety guidelines, pages 149-150](https://www2.gnb.ca/content/dam/gnb/Departments/ed/pdf/K12/curric/Health-PhysicalEducation/SafetyGuidelinesElementaryMiddleCurricular.pdf#page=149) and [Manitoba's grade 1 outcomes](https://www.edu.gov.mb.ca/k12/cur/physhlth/grade_1.html). The cited material supports the relevant general movement, signal and safety guidance.
- Verified the movement and muscle explanations against [Warm Up, Cool Down](https://www.heart.org/en/healthy-living/exercise-and-physical-activity/fitness-basics/warm-up-cool-down) and [Cleveland Clinic's tendon explanation](https://my.clevelandclinic.org/health/diseases/10915-de-quervains-tendinosis). Verified the water and heat guidance against [Preventing Drowning](https://www.cdc.gov/drowning/prevention/index.html) and [Heat Illnesses](https://wwwnc.cdc.gov/travel/page/travel-to-hot-climates).
- Checked the adult guidance against the [988 Lifeline](https://988lifeline.org/) and [Childhelp](https://childhelphotline.org/).
- The activities and invented scenes are identified as original in source row `1H`. Error examples A through N are explicitly from memory in the register. No factual finding here rests on memory.
- Read the course engine shape. Mechanical checks, timing and handoffs were outside this reader's assignment. I did not inspect rendered output or assess drawing quality.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 22 supporting pieces, the unit plan, the applicable course rules and the section's ledger rows. I traced the promises into days 1 through 11 and the planned opening of day 12. The ordinary sequence largely carries its teaching and assessment tasks forward. Seven FIRM findings remain, including the day 6 engine order, missing opportunities to establish prompted assessment marks, and gaps in the private record and return arrangements.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u01-1.md:48,212,223,234 | FIRM | handoff | The scoring rule distinguishes independent performance, success after one prompt and performance needing more help. The visits provide the independent observation. Neither assessment day schedules the subsequent prompted attempt needed to distinguish the latter two marks. Day 11 returns marks and assigns groups before its retries. The additional slots on line 224 cover picture dictation. | Reserve a named, timed second observation for missed conduct and naming cues before finalizing the marks. Specify which supervised slot receives unfinished observations, including absences, and carry the arrangement into days 9, 10 and 11. Keep independent evidence separate. |
| u01-1.md:78,182,187 | FIRM | handoff | The 25-minute day 7 gives Signal three minutes after the two-minute return. The regular plan promises five minutes of replay, as does `handbacks.csv:7`. The short allocation is 2 + 3 + 3 + 3 + 10 + 2 + 2 = 25. Keeping the promised replay separately makes 27. The same problem arises when Entry replaces Signal. | Make the first five minutes one integrated return and replay. During minute one read the cue and contrast, during minutes two through four move while acting on it, and during minute five retry. Apply the same split to Entry and repeat it on day 7. |
| u01-1.md:172-175 | FIRM | mechanical | Both required shape reports flag day 6. Together follows Partners, outside the movement engine's order. The same fault appears at `d006.md:54`. | Make the two-minute final game `Partners: observed halts` in both files. Keep six 20-second observations, the independent shared halt and separate marking. Update the practice description of `s01-P6-1`. |
| skill.md:12-22 | FIRM | lost | `frame.md:90-92` requires the child's baseline and check marks per cue. `s01.md:86` and `u01-1.md:48` separate space and control. The child's sheet has one first-turn blank and one later-turn blank, although `record.md:30-33` distinguishes the two components. A child cannot tell which component changed from the combined marks. | Give both first and later turns separate Space, Control and overall Turn fields. Retain the separate action, conduct and picture fields. Have days 2 and 11 transfer the corresponding marks in that order. |
| u01-1.md:243; skill.md:8-28 | FIRM | handoff | The plan collects the personal skill sheets at the final exit. `handbacks.csv:12` returns the cue slip only. `scope-and-sequence.md:64` says the private skill sheet travels with the child through grade 6. There is no return for the collected original. | Have children file their completed skill sheets in their own numbered folders during closure. Collect the teacher's records separately. Make the same change at `d011.md:70` and identify the retained sheet in the handback note. |
| u01-1.md:212 | FIRM | content | The day 9 visit requires a move **and place** phrase. `s01.md:44` has the teacher point to the spot and asks for the move. `items.csv:14` expressly requires no place or direction. `d009.md:51` accepts one word or sign. The plan would cause a teacher to demand additional evidence. | Replace the phrase with “Point to the spot and accept a word or sign naming the action actually made. No place name is required.” Keep naming separate from movement. |
| order.md:12-14 | FIRM | lost | The order sheet asks two questions that children answer during day 8's paired leads. Neither has an item row. `LESSON-DAY.md:54-56` requires a row for every question a student answers. The only day 8 practice row is the moving-start retrieval. | Register the two observation questions as unscored practice items, reference them from the sheet and the paired-leads instructions, and give the teacher the expected observation for each. Preserve the private, unscored use. |
| u01-1.md:50,78,136-187; handbacks.csv:4,7 | SOFT | handoff | The register uses five minutes for Order and Signal, whereas the receiving pages identify a separate two-minute return and five-minute replay. Elsewhere, such as Path, it records the two-minute return and explains the separate replay in the note. The ordinary pages provide both activities, but the accounting convention changes. | Specify in both notes which minutes are for opening and filing the paper and which are for the replay. Use one convention across the register. |
| u01-1.md:106-244 | SOFT | other | Most day blocks do not identify the first reduction made on the corresponding day page. Day 7 gives a specific 25-minute version, but there is no comparable list of first cuts for the other teaching days. | Add a short reduction line for each teaching and respond day matching its `drop_first` and preserving the return, check and retry. |

**Counts:** 7 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s01-P6-1`, `practice` → `Partners: observed halts after tag, six waves of five for 20 seconds.`
- `items.csv`, add `s01-P8-2` and `s01-P8-3` as day 8 practice observations for “What came first?” and “What came last?” respectively. Use the actual first and last movements of the observed lead as the answers. Keep both unscored.
- `handbacks.csv`, `11 → 11`, `s01-X11-1`, retain the one-minute immediate feedback and append `Child files the completed skill sheet in their numbered folder.`
- `handbacks.csv`, `3 → 4` and `6 → 7`, clarify the ordinary return and replay allocations in `note`. Include the integrated five-minute short return for day 7.
- Record the additional assessment observation slot in the assessment allocations and corresponding rows once its placement is settled.

**For the layer above:**

- `scope-and-sequence.md:483-485` promises a 25-to-30-minute period that keeps every day. The prescribed two-minute warm-up and cool-down leave day 9 at 2 + 2 + 24 + 2 + 1 = 31 minutes and day 10 at 2 + 2 + 9 + 8 + 8 + 2 + 1 = 32 minutes. `s01.md:40,47` assigns those assessment blocks explicitly. Supply a short-period assessment allocation in the unit plan, including supervised completion arrangements, before requiring the section to implement it.
- `days.csv:10` describes the day 9 skill task as watched in six groups. `s01.md:40,47` assigns only three skill groups that day and the remaining three on day 10. Clarify the day 9 goal to say that conduct is watched in six groups and the skill task in the first three. The section follows the explicit unit allocation.

**For the layers below:** Day 6 shares the mechanical finding above. Days 7, 9, 10 and 11 share the corresponding plan faults. Additional day-only findings follow in the days report.

**Checked / not checked:**

- Read the required kit lessons first, the section and unit plans, all supporting pieces, applicable frame and scope rules, course defaults, engine and lesson rules, and relevant ledger records.
- Compared the 65 timed parts against the day files. Part names and full-period minutes agree.
- Traced the assessment prompts, exits, error letters A through N, materials, return records, alternate calendars and day 12 handoff.
- Both shape reports completed. Day 6 was the sole in-scope shape finding. The frame check returned zero failures.
- The ordinary lesson check could not create a temporary print directory. Its read-only rerun with printing disabled reported zero failures for the section's pieces. The repository-wide command exited 1 outside the filtered results.
- No rendered-page inspection or independent outside-source verification. This assignment was limited to promises and mechanical checks. No findings rest on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:physical-education-grades-3-to-5:1.1": {"courses/physical-education-grades-3-to-5/u01-1/activities.md": "9a50fa94d847cec0", "courses/physical-education-grades-3-to-5/u01-1/court.md": "c37835742dbf98aa", "courses/physical-education-grades-3-to-5/u01-1/detour.md": "f234d46390daeeb7", "courses/physical-education-grades-3-to-5/u01-1/faces.md": "a8d4fd3dc97287c4", "courses/physical-education-grades-3-to-5/u01-1/family.md": "38a91e2df8d4a916", "courses/physical-education-grades-3-to-5/u01-1/feedback.md": "b778738a9ea166ec", "courses/physical-education-grades-3-to-5/u01-1/museum.md": "0942e30028c67e15", "courses/physical-education-grades-3-to-5/u01-1/opener.md": "0fa05acf22814c44", "courses/physical-education-grades-3-to-5/u01-1/order.md": "dbdc96b3bd67ce15", "courses/physical-education-grades-3-to-5/u01-1/path.md": "82c58cdb5cd27e69", "courses/physical-education-grades-3-to-5/u01-1/quick.md": "a89d7ebb1268143c", "courses/physical-education-grades-3-to-5/u01-1/record.md": "79b8ee6944f3ffc1", "courses/physical-education-grades-3-to-5/u01-1/retry.md": "81814b226f70fdb3", "courses/physical-education-grades-3-to-5/u01-1/room.md": "6baa49779a87941a", "courses/physical-education-grades-3-to-5/u01-1/routine.md": "102b3ff70f74b274", "courses/physical-education-grades-3-to-5/u01-1/safety.md": "c9cd532643e7b5c0", "courses/physical-education-grades-3-to-5/u01-1/skill.md": "f128967d611d3c99", "courses/physical-education-grades-3-to-5/u01-1/skip.md": "e82437ff3edc8375", "courses/physical-education-grades-3-to-5/u01-1/sort.md": "91778723df9ebce4", "courses/physical-education-grades-3-to-5/u01-1/stations.md": "18c41fe9c85f01d8", "courses/physical-education-grades-3-to-5/u01-1/tactics.md": "e8ffec8adb2c9885", "courses/physical-education-grades-3-to-5/u01-1/trade.md": "3ad9695793489f99", "docs/courses/physical-education-grades-3-to-5/u01-1.md": "7dcc7de00bad07dc"}} -->
