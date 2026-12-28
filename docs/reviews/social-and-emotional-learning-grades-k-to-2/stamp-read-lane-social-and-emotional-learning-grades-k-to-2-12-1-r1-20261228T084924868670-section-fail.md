STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 12.1

## Reader: clock (its own verdict: fail)

I read the section plan, all 14 supporting pieces, the unit plan and the relevant course rules and ledger rows. I walked the full, shortened, kindergarten omission and weekly schedules for one adult and 30 children. The stated totals fit, but several checks exceed their allotted minutes, and two activities leave children without enough work. The section needs revision before final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u12-1.md:71,87–89,103–104 | FIRM | timing | The individual checks exceed their slots. On 118 the two gesture scans cost 2 × 30 × 3 = 180 seconds, all three retrieval minutes before either prompt, modeling or retry. On 119 the support check and a second look at ten missed points cost 90 + 30 = 120 seconds before building or moving the cup. On 120 Kit's choices and the photo points each require 30 × 3 = 90 seconds in separate 60-second slots. These checks survive the shortened lessons. The weekly opening on 118 inherits the first problem. | On 118 use 10 seconds for the opening, 10 for prompts, 180 for scans, 10 for modeling and 30 for a combined retry by ten children. On 119 give Together three minutes and the first Partners block four, using one tower exchange with a role swap and one stroke exchange. On 120 divide Warm-up into 30 seconds for opening folders, 165 for stroke practice and repair and 105 for Kit. Give Together two minutes and the first Partners block four. Keep two exchanges there and move the third into the optional block. Carry these splits into the day pages and weekly opening. |
| u12-1.md:89 | FIRM | timing | The three exchanges take 3 × 2 × 45 = 270 seconds. Nesting and closing cards take 30 more. That fills all 300 seconds before the teacher models the stroke. Even a five-second demonstration makes 305 seconds. Dropping the later repeat saves nothing inside this block. | In the revised four-minute block above, use 90 seconds for the tower, 30 for nesting, 10 for the model, 90 for the stroke exchange and 20 for the change of materials and directions. |
| u12-1.md:91 | FIRM | one-adult | The three-minute solo assignment calls for one fresh stroke, a comparison and one dot. Even allowing a quick child 15 seconds to make the stroke, 30 to compare and 15 to mark and cover leaves 180 − 60 = 120 seconds without another assigned action. The same gap remains when the repeat is cut. | Give the class three one-minute rounds. Try the tip, make another stroke changing its starting position, then compare the attempts and mark one. The returning group joins for the last two rounds and makes its first independent stroke in round two. |
| u12-1.md:108 | FIRM | one-adult | The teacher must begin checking at 60 seconds to see 30 plans at ten per minute. The first checked child finishes by about 66 seconds. Even allowing ten seconds to fold and put away the plan leaves 240 − 66 − 10 = 164 seconds without work. This also affects the four-minute weekly application slot. | Give everyone two minutes to draw and two minutes to privately trace, test and revise the order and helper while the teacher checks. Specify that children already checked rehearse a second workable order on scrap. Reserve the final seconds for folding and move remaining private looks to a counted work-time slot before feedback. |
| u12-1.md:72 | SOFT | timing | The tower's two minutes leave 120 − 90 = 30 seconds for the story, opening question, drawing, building, possible restacking and request for help. It is particularly tight on the restack branch. | Give the tower 150 seconds and each of the two remaining demonstrations 45 seconds. Have the cup sets and picture views ready. |
| u12-1.md:58,72,75 | SOFT | other | The pictures are supplied per pair. The plan does not say how both children independently display the same card choice or how one child retains Kit's picture without removing a shared card. The available individual blanks make both steps recoverable. | Have each child use two loose blanks for the row/helper signal and sketch Kit's choice on the private page. Keep the picture sets with their pairs. |

Counts: 4 FIRM, 2 SOFT.

Data fixes for the lead:

- `days.csv`, day 119, change `check_min` to `Warm-up 5; Together 3; Partners 4; Partners 2; On your own 3; Exit ticket 3` and `opens_min` to `3`.
- `days.csv`, day 120, change `check_min` to `Warm-up 5; Together 2; Partners 4; Partners 2; On your own 3; Exit ticket 4` and `opens_min` to `2`.
- Keep the existing five-minute hand-back allocations.

For the layer above: none.

For the layers below: Carry the four section findings into the corresponding day pages. The additional day-specific faults are reported below.

Checked / not checked:

- Checked the 20-minute full and 18-minute shortened paths, the ten-minute omission bridge, and the weekly combination against `s12.md:40,106`, `u12-2.md:100` and `u12-3.md:166`.
- Checked 15 simultaneous pairs, 75 cups, individual papers, private alternatives, small-group coverage, preparation and marking allocations.
- Checked the teaching shape with `dayshape.py shape`. Mechanical reports and question and hand-off reviews were assigned to the other readers.
- No unsafe activity identified. The timing estimates use the supplied review allowances and arithmetic, without classroom observation. No outside source or memory-based factual claim was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 15 supporting pieces, the unit plan, the relevant course rules and ledger rows, and days 118 through 120. The three exit tickets use fresh problems and have defensible keys. Three FIRM findings remain in the section's practice questions and pictures. Two give away answers before students respond. The tower illustration contradicts the physical relationship students must identify.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u12-1.md:87`, `d119.md:39`, `items.csv:639-640` | FIRM | key | The warm-up explicitly compares “Build it” with spreading cups, adding a row and turning to a builder **before** asking where Ren could start and who could help. Students have just heard both keyed answers to `s12-P119-1` and `s12-P119-2`. This breaks `lessons.txt:37,41-42` and defeats the retrieval required by `s12.md:35`. | Keep the private bridge recheck first. Show only Ren's fallen cups. Ask both retrieval questions and scan responses before revealing the worked tower pictures or demonstrating either answer. Then contrast “Build it” with the two actions and helper, and replay missed moves. Change the order in both the plan and day page. |
| `frame.md:9` in `u12-1/`, `u12-1.md:104`, `d120.md:45`, `items.csv:643` | FIRM | key | The student-facing title “The sliding photo” supplies the entire answer to `s12-P120-2`, “Which part slips?” The key requires identifying the photo. The title prints on the student sheet under `scripts/lesson.py:3705-3710`, and the day directs the teacher to read or sign everything. This breaks `lessons.txt:37,41`. | Retitle the piece “A photo and a frame.” Keep the explanation of the movement in the teacher note. Show the picture, or demonstrate the movement silently, and ask which part slips before naming the moving object. |
| `tower.md:11`, `d118.md:57`, `d119.md:43-47`, `items.csv:641` | FIRM | content | The fourth SVG shows both upper cups floating above the lower cups. The upper bottoms are at y = 34.8 and the lower rims at y = 40. Even allowing for both strokes leaves 4.48 drawing units of empty space. Day 118 explicitly tells listeners to check that each upper cup rests on two below. The day 119 key requires support beneath the cup. The picture contradicts the relationship being taught, breaking `lessons.txt:55`. | In the fourth SVG change `translate(22 12)` to `translate(22 17.2)` and `translate(50 12)` to `translate(50 17.2)`, retaining scale 0.4. Both upper bottoms will meet the lower rims at y = 40. Check that each still spans two lower cups. |

Counts: 3 FIRM, 0 SOFT.

Data fixes for the lead:
- `sources.csv:447`, `s12-1-frame`, change `title` to `A photo and a frame`.
- `materials.csv:557`, change `material` from `The sliding photo` to `A photo and a frame`.
- `days.csv:121`, day 120, replace that material name in `supplies`. Make the matching change to `d120.md:18`.
- No changes to the keyed answers or error letters are needed for these three findings.

For the layer above: none.

For the layers below: Apply the day 119 retrieval reorder and the day 120 neutral picture introduction described above. The tower correction serves both days 118 and 119. These are counted once at their source.

Checked / not checked:
- Checked the section's stated questions, candidate answers, alternatives, error examples, and the SVG code of every supporting picture.
- Checked the three exit scenes against `sources.csv:407-409`, the practice materials against `sources.csv:440-447`, and the original-case records in `ledger.csv:1307-1315`.
- Checked the intended assessment items against `s12.md:50-58` and their corresponding item and wrong-answer rows.
- The stories and pictures are Curio Class originals. No external factual source was required. The anticipated errors are identified as from memory in the unit and section records.
- Mechanical checks, timing and handoff audits were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 15 non-day pieces, the unit plan, the relevant course rules and CSV rows, and the receiving sections. The three ordinary exits have matching prompts and named receiving days. Three promises remain unresolved in the section plan, including the missing fluency exit on the weekly calendar.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u12-1.md:112 | FIRM | lost | The weekly session combines days 118 and 119 but keeps only E118. The first Application keeps E120. Neither `u12-2.md:100` nor `u12-3.md:166` restores E119. This loses the independent try-and-tip record promised by `s12.md:72` and `days.csv:120`. The shorter-path rule in `scope-and-sequence.md:120` preserves assessed work. | Give the combined session four minutes to open, six to build, two for one stroke exchange and its mark, two for the private page, three for E119 and three for E118. Name both exit sheets. Return E119 with its cue and rehearse C and K during the next school day's chart practice, reserving five minutes there. Keep the E118 return in weekly session two. |
| u12-1.md:58,89-90,105-106 | FIRM | handoff | The plan promises six children heard over three exchanges, or four over two after the cut. Days 119 and 120 each prescribe three exchanges before the optional fourth. Their teacher pages say to hear a different pair each exchange. That gives eight children on the full path and six on the short path. The teacher would record different children depending on which instruction is followed. | Specify the observation schedule by day. Keep day 118 at three observed pairs or two after the cut. On 119 and 120 hear one pair in each of the first three exchanges and leave the optional fourth for independent partner practice. Say that the short path on those days still hears six. Carry that exception into both day headers. |
| u12-1.md:72,87 | FIRM | handoff | `s12.md:31` requires a kindergarten model followed by a different picture on a retrieval miss. The fan retrieval makes that change on 118. Lee and Kit receive a model or supplied answer without the promised new-picture try. On 119 the instruction is to replay the missing move on Ren's same sequence. | Within the existing retrieval minutes, change the picture after modeling a miss. For Lee, use a second beat picture and have the child show how to slow it. For Kit, offer a different pair of the existing topic pictures. For Ren, switch to Bo's fan for a fresh start-and-helper gesture. Put the same branches on the day pages and supply the additional beat picture in `starts.md`. |
| u12-1.md:60,76 | SOFT | other | The preparation line calls for scrap for E118, while the day uses the generated half slip with the bridge picture on its reverse. Both provide blank drawing space, but they give different copying directions. | Name the half slip as the ordinary paper and scrap as the hand-drawn alternative. Keep the bridge scene and the blank response area on opposite faces. |
| u12-1.md:75,107 | SOFT | handoff | The plan permits attaching Kit's picture to the starter page. `starts.md:7` supplies one set of pictures per pair, and no attachment supply is named. Drawing the choice is already possible. | Say to draw or trace Kit's choice in the first box. If a loose choice is needed, use a personal shape and have the child draw its meaning before resetting it. |

Counts: 3 FIRM, 2 SOFT

Data fixes for the lead: Update `sources.csv` row `s12-1-starts` and `materials.csv` row `Bo and Kit pictures` to describe the second beat picture when it is added. Preserve the existing ordinary-calendar handback rows. Add the weekly E119 return exception to the note on `handbacks.csv:119` if the proposed weekly schedule is adopted.

For the layer above: none. The unit plan allows combined rehearsal and retains the grade's practice-and-tip goal.

For the layers below: Carry the corrected observation schedule and retrieval branches into days 118 to 120. Restore the planned discussion questions, sentence frames, absence handoff, child-held page arrangements, and complete chart repair described in the days report.

Checked / not checked:
- Checked all section pieces against their promised uses, the three dated exits, assessment ownership, error register, records, family note, and subsequent unit pages.
- Checked the two ordinary return paths into this section and the outgoing return on day 121. Checked the weekly substitutions and the kindergarten omission bridge.
- Both `dayshape.py report` commands found no fault in section 12.1. Their only finding concerned day 27. `frame.py check` reported zero failures.
- The repository-wide filtered `lesson.py check` had not finished in the sandbox. Direct execution of its section-piece checks found zero failures. Print rendering was disabled to preserve read-only operation.
- No outside source was required for this handoff read. The error examples are identified as from memory in the supplied plan and register. No finding relies on outside recollection.
- Detailed timing, independent question solving and visual quality were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:12.1": {"courses/social-and-emotional-learning-grades-k-to-2/u12-1/chart.md": "5e322223626610ae", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/family.md": "bfccafa77f74ff55", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/frame.md": "22758722143e0d93", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/goal.md": "4280302be6d4427b", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/like.md": "0acedebbf12568e8", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/log.md": "a0b887400da66c9f", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/opener.md": "52dcc79575d51149", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/record.md": "cc840c8d5a44feb9", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/shapes.md": "114c38eec06d4056", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/starts.md": "78ed31173a393483", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/tower.md": "9aec2b53cc7d2fcf", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/try.md": "091e79a28f555f2f", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/viewx118.md": "fe884dd000095d76", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/viewx119.md": "d802b8b7e99f0c0d", "courses/social-and-emotional-learning-grades-k-to-2/u12-1/viewx120.md": "d5ae771c6413a020", "docs/courses/social-and-emotional-learning-grades-k-to-2/u12-1.md": "846edb3474ebce30"}} -->
