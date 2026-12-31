STATUS: FAIL
Line: days physical-education-grades-3-to-5 12-22

## Reader: clock (its own verdict: fail)

I read all eleven day files in order and walked their full, shortened, one-lane and applicable reduced-year schedules. The additional day-level faults concern the shortened partner round, live assessment recording and the shortened response lesson. Shared faults already counted in the section report are excluded from these counts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d022.md:46–64,76,97 | FIRM | timing | The 25-minute response gives six minutes to group teaching and five to independent retries. The four-group visit schedule requires 240 + 3 × 120 + 90 + 90 = 780 seconds against 360. Even dropping the entire 180 seconds of largest-group practice leaves 600 seconds. The independent record requires 30 × 16 + 60 = 540 seconds against 300. With the transition minute retained, only 15 children can be watched. The exit immediately requires each child's retry mark. Reserving unspecified time for unseen retries does not supply those marks before the exit. | Give the short version a separate scheduled supervised continuation before the exit. Preserve the four-group visits and nine-minute independent observation block. Allocate at least seven additional minutes for visits and four for independent observation if retaining the printed rotation. Return marks and run the exit only after those turns. Alternatively provide a fully timed second-adult rotation covering the same evidence. |
| d020.md:50–60,92–94 | FIRM | one-adult | The visit instructions add comparison with day 12 for each of three cues while the teacher watches the throws, feeds and records. For Brook through Reed, 25 children × three baseline marks × three seconds = 225 seconds just to consult the earlier marks. The visits leave five 15-second marking/change allowances and five spare seconds, totaling 80 seconds. Even spending the entire two-minute repeat block gives 200 seconds, still short before changes and replacement feeds. The 30-minute version loses the repeat block. | Record the observed throws and catches during the visits. Move the comparison with the three earlier marks into the existing after-class file review, explicitly allowing at least nine seconds per child for that comparison. Increase `mark_min` if the remaining file work exceeds the available time. Apply the same procedure to Sky's later throws. |
| d016.md:61–65,96 | FIRM | timing | The shortened final partner round lasts 120 seconds. Its last 30 seconds prepare the exit, leaving 90. The two 45-second feedback turns already consume 90 seconds. Even two single throws at four seconds each bring the round to 128 seconds including preparation, before fetching, marking or switching. The short directions reduce throws but leave the feedback allowance unchanged. | Specify a shortened final exchange. Give each partner 15 seconds for feedback, allow two four-second throws, 15 seconds to fetch, 17 seconds to trade and mark, 20 seconds for a shadow retry and 30 seconds for ticket preparation. That totals 120 seconds. |
| d021.md:54–66,100–102 | SOFT | timing | The 25-minute two-adult route has considerable unassigned time when no additional access or replacement turns are needed. Even retaining a minute for collection, the five minutes of edges, four minutes of asking and writing, and three 150-second visits leave 450 seconds. A third private answer reduces this to 405 seconds. The page gives stepping during private answers but no specific sequence for the unused reserve. | Give an explicit no-repeat branch using the section's six footwork changes, with a signal to change each minute, then equipment collection and cooling. Keep the reserve available for interrupted or adapted turns first. |
| d017.md:18–22; d018.md:98; d019.md:18–22,92; materials.csv:24,30 | SOFT | other | The returned day 16 slips and day 18 sketches exist and the receiving pages describe their return. The materials records describe fresh writing supplies and numbered files without explicitly tracking the scored papers on their normal and alternate return dates. | Add to the `private file` material note that it carries the day 16 slips to day 17, 18 or 19 according to route, and the day 18 sketches to day 19 when taught. Name those returns in the receiving print lines on the alternate paths. |

Counts: 3 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 12 | 0 | 0 |
| 13 | 0 | 0 |
| 14 | 0 | 0 |
| 15 | 0 | 0 |
| 16 | 1 | 0 |
| 17 | 0 | 1 |
| 18 | 0 | 0 |
| 19 | 0 | 0 |
| 20 | 1 | 0 |
| 21 | 0 | 1 |
| 22 | 1 | 0 |

Data fixes for the lead: Amend `materials.csv`, row `private file`, with the return dates above. Preserve the current assessment and error rows. Update day 20 `check_min` when the shared conduct schedule is corrected.

For the layer above: `s02.md:118` assigns only eleven practice minutes to the 25-minute response. The four-group schedule and individual recording require 13 + 9 = 22 minutes. Specify an additional supervised block before the response exit or an independently timed staffing arrangement. Retain the requirement that each child receives the retry evidence before choosing the next cue.

Checked / not checked:

- Walked every timed block, including equipment handling, waiting work, movement changes, private alternatives, feedback, retries and paper collection.
- Checked the five-session reduction, the 64-session year, 25- and 30-minute provisions, narrow-room variations and the one-child home schedules. The course supplies no separate once-a-week schedule.
- Verified the day 18 exit arithmetic of 6 × 63 + 42 = 420 seconds and the day 21 visit arithmetic of 5 × 150 + 240 = 990 seconds. Those sums fit their stated blocks.
- Checked the explicitly conditional two-adult check route separately. A single adult is directed to use longer periods or additional supervision.
- Mechanical gates and independent question and hand-off judgments were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 12 through 22 in order, including the student and home text, all 29 item rows and their wrong-answer rows. I traced the questions to earlier instruction and checked what a child could see or hear before responding. Five FIRM findings remain. They concern correct observations or demonstrations that the existing keys can reject, and one additional movement requirement on the end-of-unit assessment. The sorting fault originating in the section plan is counted only there.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d012.md:51,87`; `items.csv:62` | FIRM | key | `s02-P12-4` asks “What stayed the same at the far spot?” The required answer specifies the opposite step. The teacher also demonstrates the sideways start and follow-through at the different distances. “You still turned sideways” is a correct answer to the question asked, yet it lacks the required step. The home expectation has the same problem. | Ask “What stayed the same about my step at the far spot?” At home ask “What stayed the same about your step farther away?” Retain the opposite-step criterion. |
| `d013.md:43`; `d019.md:45`; `items.csv:63,70` | FIRM | key | `s02-P13-1` and `s02-P19-1` ask children to show how to begin moving. Both keys make walking necessary. Unit 1 explicitly accepts other fitting starts, including building from marching in `u01-1/d003.md:58`. A child who starts with easy marching in place and increases the pace has shown the taught progression but fails the literal walking requirement. | In both keys require an easy moving start that builds gradually toward the activity. Give walking, marching, appropriate gentle reaches and the agreed accessible movement as examples. Retain walking as the positive sample. |
| `d015.md:86-87` | FIRM | key | The home question asks which foot the child actually stepped with. The expected answer is always the opposite foot. A right-handed child who stepped right and accurately identifies the right foot has answered the observation question correctly. The expectation instead answers which foot the child should have used. Section plan lines 12 and 45 distinguish observed movement from the prescribed pattern. | Ask “Show which foot you should step with on your next throw.” Expect the opposite foot or the agreed movement equivalent. Alternatively, accept the actual foot first and then coach the next throw separately. |
| `d021.md:62`; `items.csv:55` | FIRM | key | `s02-E21-5` makes a low backswing compulsory in addition to the forward swing, opposite step and landing. Unit plan `s02.md:58` requires the low forward swing with the opposite step toward the hoop. Section plan `u02-1.md:39` repeats that criterion. A child starting with the bag already low behind the hip can swing forward, step opposite and land inside, satisfying the assessment above without a separate backward swing. The current key can deny that success. | Score a low forward underhand swing with an opposite step and a landing inside the hoop. Keep the backswing in teaching and as an optional coaching observation. Remove it as a separate necessary condition from the answer, required steps and day 21 marking direction. |
| `d022.md:44`; `items.csv:71` | FIRM | key | `s02-P22-1` asks only for the pace the child would **start with**. Its required answer adds an increase in pace. A child demonstrating easy side steps and stopping to await feedback has answered the complete printed question but has not supplied the second action the key demands. Day 8 taught the progression, so the problem is the ask. | Ask “Show how you would start the side steps and build up to a brisk pace.” Retain the existing gradual-build criterion. |
| `d013.md:49`; `tasks.md:10-14,34-38` | SOFT | content | The teacher is told to review three cues on the catch card. The giving and tracking pictures are separate cards, and neither holds a separate hands-out prompt. The teacher's spoken demonstration supplies all three, so the question remains teachable. | Say “Show the two catch pictures. Demonstrate hands out, eyes on it and soft hands.” |
| `d015.md:45`; `items.csv:65` | SOFT | key | The weaving question asks how many cues to give. The key specifies raising one finger. The day allows signs, and the intended quantity is clear, but the key would be clearer if it distinguished the answer from the response method. | Credit any unambiguous indication of one cue. Keep one raised finger as the sample. |
| `d017.md:86-87` | SOFT | key | “Show where you let go on the roll” can mean showing the release just made or demonstrating the intended release. The parent expects only a low release. A child who dropped the ball high may interpret this as reporting what happened. | Ask “Show where to let go for a smooth roll.” Expect a release near the floor or the agreed accessible equivalent. |

Counts: 5 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 12 | 1 | 0 |
| 13 | 1 | 1 |
| 14 | 0 | 0 |
| 15 | 1 | 1 |
| 16 | 0 | 0 |
| 17 | 0 | 1 |
| 18 | 0 | 0 |
| 19 | 0 | 0 |
| 20 | 0 | 0 |
| 21 | 1 | 0 |
| 22 | 1 | 0 |
| **Total** | **5** | **3** |

The shared walking requirement on days 13 and 19 is counted once, on day 13. Day 19 still needs the corresponding key correction.

Data fixes for the lead:

| `items.csv` item ID | Field | Replacement |
|---|---|---|
| `s02-P12-4` | `stem` | What stayed the same about my step at the far spot? |
| `s02-P13-1` | `answer` and required portion of `steps` | Begin with easy movement and gradually increase the pace. Accept a suitable walking, marching, reaching or adapted start. |
| `s02-P19-1` | `answer` and required portion of `steps` | Build up gradually from an easy movement suited to the routine. Accept walking, marching or an equivalent accessible start. |
| `s02-E21-5` | `answer` | Swing forward from low down with the opposite step and land the beanbag inside the hoop. |
| `s02-E21-5` | `steps` | Replace the first required sentence with the revised answer above. Preserve the documented step adaptations, open-evidence direction and assessment shape. Put a separate backswing observation under `Extra, never required` if retained. |
| `s02-P22-1` | `stem` | Show how you would start the side steps and build up to a brisk pace. |
| `s02-P15-1` | `answer` and required portion of `steps`, optional | Indicate one movement cue by a finger, word or equivalent sign. |

Keep the `Needed for has it:` prefix on required steps. Preserve IDs and increment each edited item's version and corresponding day version. Existing wrong-answer examples remain applicable. No change to `days.csv`, `parts.csv`, `wrongs.csv` or the assessment thresholds is needed.

For the layer above: none

Checked / not checked:

- Checked every practice, exit and end-of-unit item, plus the live demonstrations, partner observations, independent attempts, retries, home questions and family activity. Compared each with the available student text, pictures, earlier demonstrations and teacher key.
- Verified earlier teaching of the overhand sequence in K to 2 `u16-1/d171.md:51`, catching in `u03-1/d026.md:44-48`, and movement description in `u21-1/d220.md:74`. Checked the grade 3 safety, pace and feedback retrieval against unit 1. Source 1D, [Warm Up, Cool Down](https://www.heart.org/en/healthy-living/exercise-and-physical-activity/fitness-basics/warm-up-cool-down), supports gradual changes in pace.
- Checked the two knowledge responses separately. Day 16 closes the picture cards before recall. Day 18 requires the last throw of a different partner. Day 21 collects the first response before observation and uses a separate blank card for the adjacent thrower's first overhand attempt. The keys accept an accurately observed departure from the model. I found no directly copyable answer to those scored questions.
- Checked the distinction between movement and outcome on the throwing, rolling and catching tickets. The new targets, changed feeds and live attempts require actual demonstrations. A prior picture of the movement alone does not perform the task for the child.
- Verified from `scripts/lesson.py:2557-2560,2574-2577` that the home assessment view includes every end item and reserves the answers for the parent. Checked the blank drawing backs, half-slip instructions and teacher observation logs.
- Source checks and memory qualifications are recorded in the section report. No additional unsupported factual claim or immediate safety fault established in the questions.
- Mechanical checks, timing and inter-page promises were assigned to the other readers. I did not run those checks or inspect generated output. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read every day in full, including the headers, teacher and student pages, home and alternative-room directions, shorter calendars and Tomorrow sections. I traced the preceding day 11 exit and the next section's day 23 plan. The ordinary sequence returns the two paper exits and both assessment cards on their intended dates. The remaining failures concern promises lost in delivery, especially the home record, the specified repair changes and the outgoing private cue.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d012.md:81-88, d020.md:84-86, d021.md:92-94, d022.md:84-91 | FIRM | handoff | Day 22 at home requires a comparison with the first throws, a check entry and a returned folded sheet. Day 12 asks the adult to watch two throws but never provides or starts that record. Day 20 saves unspecified notes and day 21 saves cards. No home page creates the folded sheet that day 22 returns. This loses the baseline-to-check comparison promised by `u02-1.md:48,238`. | On day 12 name **My private skill sheet** or its hand-drawn equivalent. Record start, step and finish separately during the two watched throws and keep the sheet. On day 20 record the same cues in the check column. On day 21 keep the two cards with the sheet. On day 22 open that same sheet, compare the entries, record the retry and return it to the child. |
| d012.md:47,57, d013.md:45,55, d014.md:45,57, d020.md:48, d021.md:46,56 | FIRM | lost | `u02-1.md:99` specifies a changing job for every waiting visit on days 12 to 14 and a separate six-job footwork rotation for the checks. The days give repeated stepping or a single shadow movement. `opener.md:20` gives only general stepping. The teacher never receives the promised rotation. | Put the six waiting jobs and their order in the opener, including the substitution for an untaught movement. Explicitly direct days 12 to 14 to change jobs with each visit. Give days 20 and 21 the separate marching, heel lifts, toe taps, side steps, knee lifts and choice rotation without throwing patterns during assessment visits. |
| d012.md:51-53 | FIRM | handoff | `u02-1.md:113` allocates one minute to the hoop challenge and two to the cue demonstration and check. Day 12 instead gives the challenge two of the three minutes. The remaining allocation differs from the one the section promises for the cue work. | Restore the one-minute challenge and two-minute cue demonstration, whole-class step check and correction. Keep the three practice questions after the three-distance demonstration. |
| d012.md:81-88 and At home blocks through d022.md:84-91 | FIRM | lost | `u02-1.md:274` promises that the adult and child sketch the lane together. The home directions draw individual targets or clear a space, but never make the shared lane sketch. | Have the adult and child sketch the start, target, waiting place and walking return together in day 12's opening. Keep the sketch and direct later home sessions to adjust it when the lane, gate, feed spot or target changes. |
| d013.md:21,49 | FIRM | content | Day 13 tells the teacher to review three cues “on the catch card.” The supplied **One cue at a time** has a giving card at `tasks.md:10-14` and a separate tracking card at `tasks.md:34-38`. Neither presents the three-cue sequence or a hands-out picture. `materials.csv:28` specifies using only the current card. | Model hands out live, use the tracking card for eyes on it, then use the giving card for soft hands. Show one at a time and put both away before the exit. Alternatively supply an explicitly identified three-cue demonstration card and update the materials row. |
| d013.md:43-45, d014.md:43, d015.md:43, d017.md:43-45, d018.md:45 | FIRM | handoff | `u02-1.md:78` promises that each full five-minute repair ends with a retry from a new spot, side or height. These pages schedule a retry but leave the changed condition unspecified. Following the printed directions permits the same practice try again. The shorter-calendar versions inherit the omission. | Use a different starting mark for Step, a different reachable self-toss height for Give, a second floor line for Floor, a different imagined starting spot for Parts and a changed reachable height for Track. State these changes in the existing retry minute, including when Parts or Floor moves to another day. |
| d015.md:81-88, d016.md:83-90, d018.md:85-92 | FIRM | lost | Home practice requires pointing to a step picture, showing the throw pictures one at a time and checking a pictured movement. The home supply directions never identify **Key parts of an overhand throw** or **Watch your partner**, or provide their hand-drawn substitutes. The student pages do not contain those pictures. The home generator's ordinary print list at `scripts/lesson.py:2574-2577` does not supply these pieces automatically. | Day 15 should name the step picture from **Key parts of an overhand throw** and say to keep the card. Day 16 should reuse its three pictures. Day 18 should name **Watch your partner** and a pencil. Give a hand-drawn alternative for each and hide them before evidence. |
| d016.md:96, d019.md:90-94 | FIRM | lost | The 64-session route calls for “day 15 Floor” on day 16, although day 15 is omitted. The five-session reduction calls for “three minutes per day 17 task” without spelling out those omitted tasks and their feedback. `s02.md:19` and `u02-1.md:206` require the work to move into the surviving lessons. `LESSON-DAY.md:312-313` requires the teacher to be able to run the day from the page and opener. | On day 16 spell out the five-minute low-release return, line practice and fresh retry while partners describe the roll. On day 19 name the three three-minute jobs, low release at the patch, opposite step at the wall hoop and tracking a steady middle feed. Include the card swap and private feedback. Keep the separate 64-session game and the ordinary circuit. |
| d022.md:76,109 | FIRM | handoff | `handbacks.csv:23` promises a private check of the child's chosen movement on day 23. Day 22 ends with pointing, possible reselection and clipping the return. It never tells the child or teacher to record the final choice in the available next-cue field at `skill.md:38,46`. A changed choice can disappear when the folder closes. The receiving plan at `u03-1.md:108-110` also omits the promised minute. | Have each child mark the final chosen cue on the folded sheet as part of the last selection and filing. Keep the teacher's retry mark separate. Carry the marked choice into the first minute on day 23 exactly as `handbacks.csv:23` specifies. |
| d015.md:98,118-122, d016.md:100,120-126 | SOFT | handoff | The step frame is in Words and supports and on `parts.md:22`, but neither student page repeats it as `LESSON-DAY.md:207-208` specifies. The issued practice card still makes the frame available. | Put “My step is with the ___ foot.” on both student practice pages and retain the instruction to cover practice supports before evidence. |
| d012.md:108 through d019.md:108,110,112 | SOFT | handoff | The Tomorrow paragraphs generally name the cue or paper and receiving day but do not consistently describe the actual miss as `LESSON-DAY.md:145-148` requests. The receiving warm-ups do contain the relevant contrasts, so the ordinary repair routes remain identifiable. | Add the observable miss and destination to each Tomorrow paragraph, using A, B, D, A, F, H, G and D in day order. Preserve the existing alternate dates for skipped lessons. |

**Counts: 9 FIRM, 2 SOFT.**

Repeated patterns are counted once on their first affected day. The table identifies every affected day.

| Day | FIRM | SOFT |
|---|---:|---:|
| 12 | 4 | 1 |
| 13 | 2 | 0 |
| 14 | 0 | 0 |
| 15 | 1 | 1 |
| 16 | 1 | 0 |
| 17 | 0 | 0 |
| 18 | 0 | 0 |
| 19 | 0 | 0 |
| 20 | 0 | 0 |
| 21 | 0 | 0 |
| 22 | 1 | 0 |
| **Total** | **9** | **2** |

**Data fixes for the lead**

- `materials.csv`, row `private file`, append `23` to `used_days` for the folded-cue return. Add to `note` that on day 23 only the numbered folder and folded cue are required.
- Retain `handbacks.csv:23` with its existing one-minute allocation. The receiving lesson needs to implement it.
- The assessment stem, administration and day 12 duration corrections are listed in the section report.

**For the layer above**

- The next section plan, `u03-1.md:108-110,206-208`, needs to reserve the first minute of day 23's warm-up for the incoming folded cue. Follow `handbacks.csv:23` with 20 seconds to check the choice and close the folder and 40 seconds of easy steps recalling the movement. Retain the landing retrieval and give the shortened version an explicit allocation. Day 23 itself was not yet written.
- Carry the section report's one-lane bounce retry and clarification of the protected day 12 solo minutes into the day fixes.

**Checked / not checked**

- Read all eleven complete day sources in order, including every home block and student page. Compared the timed part headings, minutes, `Show:` lines, goals, materials and cut instructions with the section plan.
- Traced all assessment and exit IDs, the private baseline, the paper returns on days 17 and 19, the two-date check return on day 22, and the outgoing day 23 cue. Checked both reduced calendars and the 25- and 30-minute assessment arrangements.
- Confirmed that day 11 promises moving warm-up before the target work and that day 12 provides it. Confirmed the scheduled day 22 repair groups cover A through H, with a separate independent retry block. The lesson check's assessment-group notes do not themselves constitute failures.
- Both requested shape reports had zero findings in the assigned scope. The structural frame check passed. The normal lesson check hit the sandbox's temporary-directory restriction. The nonprinting course check reported zero failures across the assigned days and pieces. Printed fit was not verified.
- Independent question solving, comprehensive timing analysis, rendered art and external safety verification were outside this reader's assigned work. No finding relies on an outside claim from memory.

**Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)**

<!-- read-hashes {"day:physical-education-grades-3-to-5:12": {"courses/physical-education-grades-3-to-5/u02-1/d012.md": "ff9c16a873301694"}, "day:physical-education-grades-3-to-5:13": {"courses/physical-education-grades-3-to-5/u02-1/d013.md": "98306a35cdaf175b"}, "day:physical-education-grades-3-to-5:14": {"courses/physical-education-grades-3-to-5/u02-1/d014.md": "4949824132aca6d5"}, "day:physical-education-grades-3-to-5:15": {"courses/physical-education-grades-3-to-5/u02-1/d015.md": "0f9a3cfbb515a4ad"}, "day:physical-education-grades-3-to-5:16": {"courses/physical-education-grades-3-to-5/u02-1/d016.md": "b19662728611e9ef"}, "day:physical-education-grades-3-to-5:17": {"courses/physical-education-grades-3-to-5/u02-1/d017.md": "d8d26015c370632f"}, "day:physical-education-grades-3-to-5:18": {"courses/physical-education-grades-3-to-5/u02-1/d018.md": "434244b6c62f4d6d"}, "day:physical-education-grades-3-to-5:19": {"courses/physical-education-grades-3-to-5/u02-1/d019.md": "de072e49fa39d454"}, "day:physical-education-grades-3-to-5:20": {"courses/physical-education-grades-3-to-5/u02-1/d020.md": "087bd4e9fcedb065"}, "day:physical-education-grades-3-to-5:21": {"courses/physical-education-grades-3-to-5/u02-1/d021.md": "1565d4efaedba2cc"}, "day:physical-education-grades-3-to-5:22": {"courses/physical-education-grades-3-to-5/u02-1/d022.md": "78a221991d159946"}} -->
