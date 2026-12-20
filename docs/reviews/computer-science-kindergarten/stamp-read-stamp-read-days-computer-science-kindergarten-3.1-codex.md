STATUS: FAIL
RIPPLE: none

# Computer Science, Kindergarten, section 3.1
## Independent full read of days 14 to 22

The nine lessons have a coherent teaching sequence. The principal faults concern assessment validity, the shorter teaching path and one missing error handoff. The full-length lesson totals and the independently checked answer keys agree with the planning records.

## FIRM faults

### 1. Day 20 can ask a child to identify a nonexistent wrong card

**Location:** `d020.md:57-59,76`, `key-paths20.md:13,21`, `u03-1.md:49-51`, `items.csv:154-156`.

The choice between the original strip and the altered copy depends on whether the token reaches the star. That confuses a program error with an execution error.

For example, a child correctly lays forward, right turn, forward. The child mistakenly turns left while running it and misses the star. The key directs the child to use the original strip. Every card on that strip is correct. There is no valid answer to `s03-X20d`, and no valid correction for `s03-X20e`.

The reverse is possible too. A child can lay the wrong turn and reach the star by physically making the correct turn.

**Exact fix:** Record execution separately. Determine which strip to debug by tracing the original commands literally from the specified start. If the original program works, supply the altered copy regardless of the child's execution. Otherwise retain the original and accept its first departure from the correct program. Carry the same rule into the home activity, section plan, teacher key and affected item rows.

### 2. Day 14 prints the answer on the exit card

**Location:** `d014.md:14,63,83`, `check14.md:9`, `key-paths14.md:13-15`.

The first exit asks what the pictured sign requests. Its child-facing sheet is headed **Quiet tent**. The required answer is to be quiet. The heading supplies the interpretation being tested.

The preparation instruction cuts between the pictures but never removes the heading. The blank-piece builder prints the heading on the student sheet (`scripts/lesson.py:3257-3261`).

**Exact fix:** Change the child-facing heading and accessible label to **Reading tent**. Retain the gesture and the existing question. Until the piece is corrected, require the adult to remove or conceal the heading before presentation, including at home.

### 3. The shorter teaching path does not fit its stated period

**Location:** `d014.md:89`, `d015.md:87`, `d016.md:85`, `d017.md:92`, `d018.md:90`, `d019.md:88`, `d020.md:82`.

The course's `scope-and-sequence.md:180-187` provides a 20-to-25-minute path, with two minutes for retrieval and four minutes retained for putting away equipment. These seven pages offer only general instructions to shorten repetitions or replays.

The following arithmetic gives the pages unusually generous cuts. I shortened the opener to two minutes and removed an entire activity in each case.

| Day | Whole activity removed for the calculation | Minutes still needed |
|---|---|---:|
| 14 | Together | 23 |
| 15 | Together | 24 |
| 16 | Together | 22 |
| 17 | Together | 25 |
| 18 | Together | 26 |
| 19 | Partners | 25 |
| 20 | Groups | 21 |

Even those cuts, which would themselves remove required teaching or practice, do not produce a 20-minute lesson.

Day 20 is particularly clear. Retrieval, the five-minute handback, two minutes of independent planning, five minutes of exit work and four minutes of cleanup already consume 18 minutes. That leaves two minutes for the initial instruction and the entire partner prediction, testing, debugging and reporting sequence.

**Exact fix:** Replace each generic shortening sentence with a timed alternate sequence. Identify the retained model, individual response, repair, independent attempt, exit and cleanup explicitly. Preserve the assessed action and both partner roles. Where those requirements cannot fit in 20 minutes, obtain a revised allocation from the layer above before presenting the shorter path as teachable.

### 4. Days 21 and 22 have an unworkable short assessment and response schedule

**Location:** `d021.md:32-48,70-72`, `d022.md:36-73,93-95`, `s03.md:48-50,88-90`.

On a short day 21, the teacher must hear 18 children from minute 7 through minute 19. At 40 seconds each, that consumes exactly 720 seconds. The same adult must also supervise the remaining paper tasks, collect work and move among tables.

Day 22 then schedules 12 children in eight minutes. That consumes exactly 480 seconds.

The larger contradiction is the shortened respond period. Both versions of the opening consume ten minutes. The subsequent work still requires:

| Work | Minutes |
|---|---:|
| Return and sort | 3 |
| Repair, including private practice | 8 |
| Fresh evidence | 5 |
| Cleanup | 4 |
| **Total after the opening** | **20** |

The proposed short day 22 consequently remains a 30-minute day. Even a 25-minute period falls five minutes short.

**Exact fix:** Give the short assessment a supervised collection procedure and an interview allowance that includes transitions. Supply a separate, timed short respond schedule. Preserve completion of the original interviews before feedback, individual fresh evidence for every missed item, and cleanup. The required additional time or redistribution needs resolution above the day pages.

### 5. Day 19's wrong-direction error disappears from the handoff

**Location:** `d019.md:96-98`, `d020.md:43-45`, `wrongs.csv:155`, `handbacks.csv:92`, `errors.csv:36`.

A child who moves toward the page top when the bridge robot faces left demonstrates error I on `s03-X19a`. The handback explicitly routes that error to day 20.

Day 19's Tomorrow names unchanged endings and extra steps. Day 20 addresses those two errors, J and H, but omits the fixed-page interpretation of forward.

**Exact fix:** Add “moves toward the page top instead of following the nose” to day 19's Tomorrow. In day 20's existing first two repair minutes, contrast a fixed upright arrow with a left-facing robot, advance one square left, then stop when the cards end. Retain the three-minute nearer-star repair.

### 6. The required standards credit is absent throughout the section

**Location:** Credit sections of `d014.md:101-103`, `d015.md:99-101`, `d016.md:97-99`, `d017.md:104-106`, `d018.md:102-104`, `d019.md:100-102`, `d020.md:94-96`, `d021.md:84-86`, `d022.md:107-109`.

The course frame at lines 35-41 and scope and sequence at lines 52-54 expressly prescribe a standards credit for lessons drawing on the statements. These lessons teach, assess or revisit the four programming standards, and the unit records their use. None carries the prescribed line.

**Exact fix:** Add the required line under Credit on each applicable day:

> Standards: 2026 CSTA PK-12 Computer Science Standards (CC BY-NC-SA 4.0)

Keep the original-work designation and the separate movement-curriculum acknowledgments. The standards' license is confirmed in the [published standards](https://csteachers.org/wp-content/uploads/2026/07/2026-CSTA-PK%E2%80%9312-Computer-Science-Standards.pdf).

## SOFT notes

1. **Day 16, lines 49-55.** “Hide models” can be read as removing the reference arrows along with the completed blocks. Specify that the arrows remain available until every child has independently reconstructed and tested the block line.

2. **Day 18, lines 51-57.** Restore the section plan's explicit point just beyond the shortened program. In the independent task, ask children to find the first mismatch before identifying block three and its replacement as the teacher's expected answer.

3. **Student pages, all nine days.** The student-word goals appear in the headers but are absent from the student-page bodies. The builder does not insert them automatically. Days 14, 15 and 16 also omit the sentence frames supplied under Words and supports. Restore these within the reading cap. Day 22 already uses 58 of its 60 words, so shorten headings or provide its goal through an equivalent accessible presentation.

4. **Day 22, lines 48-57.** Four groups rotate in parallel while one adult joins the largest. The repair tabs identify stations, but the directions for carrying out each repair could be clearer for the three groups without adult support. Demonstrate each routine before rotation.

5. **Day 22, lines 79-89.** The home view automatically supplies only the two explicitly referenced exit questions. Name the Day 22 key, the matching fresh panels and the preceding retry prompts more explicitly so the parent can locate all missed components.

6. **Day 20, lines 57-59.** The five working minutes of the exit are fully allocated. Three commands in 30 seconds create a demanding observation window for 30 children. Retain the required pauses after each command and explicitly distinguish observed movement from an inferred final result. Classroom feasibility remains untested.

## For the layer above

- **Assessment branching.** The Day 20 execution-versus-program fault originates in `u03-1.md:49-51` and the matching private key. Correct the decision rule across those records. Preserve the existing goal of locating the first wrong command.
- **Short periods.** Reconcile the 20-to-25-minute commitment in the scope and sequence with the section's repair allocations and the unit's assessment schedule. A day writer cannot preserve every specified duration within that shorter period.
- **Freshness of Tower Star.** Day 18's fork model and day 19's repair deserve another look against the Day 20 reservation. Immediately after the opening right turn, the robot occupies the same starting square and faces right. The remaining wrong program is forward, left turn, forward, and the correction is forward, right turn, forward. Those are precisely Day 20's altered copy and solution for the same relative destination. Day 20 adds independent design, but its debugging contrast is already familiar. Consider rotating the assessment layout while preserving the planning and debugging demands.
- **Generated teacher headers.** `scripts/lesson.py:2130-2147,2274-2275,2296-2299` determines optional coverage from explicit item references in the teacher's timed prose. Because these pages frequently direct the teacher to a separate key, required work is labeled “on a branch or Longer only.” Day 20 receives that label for all three main programming standards. The same lookup also admits matching part descriptions from other units. Correct the shared lookup and recognize mandatory exit-key references.
- **Language access.** Section plan line 239 requires neutral translation before coding vocabulary-dependent errors. Put this diagnostic instruction into the opener or matching private keys, especially for direction and distance errors.

## What I checked

- Read `AGENTS.md`, `LESSON-DAY.md`, the unit and section plans, course defaults, relevant frame and scope provisions, and every day page from 14 through 22 in order.
- Checked all 41 non-day section pieces, their written instructions, labels and dependencies, the relevant earlier-unit materials, and the handoffs from day 13 and into day 23.
- Compared all nine day headers and part durations with the planning records. All nine full schedules total 30 minutes. Home schedules total 16 to 20 minutes.
- Matched all 53 item rows to day references or assessment keys. All 42 exit, assessment and retry prompts and answers match their private keys. All 127 listed dependency references resolve.
- Independently traced the given programs and wrong runs, including the alternate block choices and changes in starting direction. Exhaustive enumeration confirmed the intended solutions for both three-command star problems, the Low Corner retry and the four-command wide lane.
- Checked the privacy prompt, disclosure instructions, fictional framing, public participation choices and seated alternatives. I found no request for a child's personal or family information and no instance of a child being presented as the mistake.
- Verified the outside teaching references against [Moving a robot](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot), including its public [command](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot/buttons), [direction](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot/directions), [movement](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot/forwards-and-backwards), [turning](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot/four-directions), [debugging](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot/getting-there) and [planning](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot/routes) summaries.
- Checked the access and disclosure references against [Disability Etiquette](https://unitedspinal.org/disability-etiquette-putting-people-first/), the [Childhelp National Child Abuse Hotline](https://childhelphotline.org/) and [SAMHSA's crisis support information](https://www.samhsa.gov/mental-health/988).

**Gates:** Frame, unit-plan and unit 3 print-day checks passed. The day-shape report flagged only days 9 and 10 outside this read. The full course gate writes files and was not run. The ordinary plan command lacked the Markdown dependency, but its non-rendering checks and the scoped lesson checks ran in memory with zero failures.

**Limits:** I did not render or judge images, print PDFs, test physical card fit, operate the pending picture-block tool, inspect restricted lesson downloads or conduct a classroom trial. The error register identifies its predicted misconceptions as memory-based. I have not independently established their prevalence. The timing findings use the written allocations and arithmetic.

No files were edited, created or deleted.

<!-- read-hashes {"day:computer-science-kindergarten:14": {"courses/computer-science-kindergarten/u03-1/d014.md": "645d6c0bf957d9d5"}, "day:computer-science-kindergarten:15": {"courses/computer-science-kindergarten/u03-1/d015.md": "f98464096d57ba65"}, "day:computer-science-kindergarten:16": {"courses/computer-science-kindergarten/u03-1/d016.md": "645a2039c737faf1"}, "day:computer-science-kindergarten:17": {"courses/computer-science-kindergarten/u03-1/d017.md": "8046423881dac666"}, "day:computer-science-kindergarten:18": {"courses/computer-science-kindergarten/u03-1/d018.md": "845f60aa08cecc16"}, "day:computer-science-kindergarten:19": {"courses/computer-science-kindergarten/u03-1/d019.md": "ac0c851dbbda59b7"}, "day:computer-science-kindergarten:20": {"courses/computer-science-kindergarten/u03-1/d020.md": "f57fe505868a4898"}, "day:computer-science-kindergarten:21": {"courses/computer-science-kindergarten/u03-1/d021.md": "912a04baa6b833d9"}, "day:computer-science-kindergarten:22": {"courses/computer-science-kindergarten/u03-1/d022.md": "462e8e64125a3eb5"}} -->
