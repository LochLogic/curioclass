STATUS: FAIL
RIPPLE: yes (day 14 and 22 assessment cues, day 20 debugging and repair, shorter-period schedules and the corresponding teacher pages)

# Computer Science, Kindergarten | Section 3.1

**Robot paths, days 14 to 22**

The sequence is coherent, and the intended robot routes work. Four FIRM findings remain. The most serious is a debugging task that can ask a child to identify a nonexistent error.

File references below use `u03-1.md` for the section plan and individual filenames for the pieces in `courses/computer-science-kindergarten/u03-1/`.

## FIRM faults

### 1. A correct program can leave the child with no possible answer

**Location.** `u03-1.md:49–53,197–198`, `key-paths20.md:13–23`, `copy.md:7`, `items.csv:152–157`.

Day 20 chooses which program to debug according to whether the token reaches the star. This confuses an error in the program with an error in executing it.

The child can lay forward, right turn, forward, the correct program, but move down during the turn (error D). The final forward then takes the robot one square beyond the star. The directions retain the original strip because the token missed. All three cards are correct. There is no first wrong card to mark.

This is particularly consequential because the register explicitly anticipates this execution error.

**Exact fix.** Retain the goal in `days.csv:21`, “Plan a path to a new star, run it, find the first wrong step and fix it,” and the unit's instruction in `s03.md:23` to introduce a fault in a working route. Replace the branching directions in the plan and both pieces with:

> Keep the original strip. If its cards are forward, right turn, forward, give the changed copy even if the child moved the robot incorrectly. Otherwise use the original strip. Record a movement error separately. Ask the child to mark the first wrong card before offering help.

Apply the same distinction to the wide-lane partner task. Retain independent credit for planning, prediction, execution and identifying the fault.

### 2. The shorter period cannot accommodate the specified work

**Location.** `u03-1.md:194–198,206–222`, `key-paths.md:35`, `scope-and-sequence.md:180–187`, `s03.md:48–50,88–90`.

The full schedules add correctly. The shorter path does not.

On day 22, the adjustment after a short assessment replaces three minutes of retrieval and seven minutes of interviews with two and eight. That saves no time.

| Day 22 activity | Minutes |
|---|---:|
| Retrieval | 2 |
| Twelve outstanding interviews at 40 seconds each | 8 |
| Return and grouping | 3 |
| Repair, including private practice | 8 |
| Fresh evidence | 5 |
| Cleanup | 4 |
| **Total** | **30** |

A 20-minute period leaves six minutes after retrieval, interviews and cleanup. Fresh evidence consumes five of those six minutes.

Day 20 also needs a genuine shorter version. With two minutes of retrieval, four of cleanup, three of teaching, seven of independent work and five of active exit work, it already requires 21 minutes before the partner task begins.

**Exact fix.** Supply a timed 20-minute paper version for each teaching day, preserving the independent evidence and the role switch. For day 20, a candidate allocation is two minutes retrieval, five combined repair and goal review, two independent planning, four paired testing with a midpoint switch, three independent exit work and four cleanup. Specify the abbreviated actions within those blocks and verify them.

For day 22, retain the required evidence and repair allocation. Obtain the additional time identified under **For the layer above** and state exactly where it falls. Retain the rule withholding feedback until the sitting closes.

### 3. Two assessment cues disclose the expected action

**Location.** `check14.md:9–11`, `key-paths14.md:13–15`, `key-paths22.md:13,29`, `u03-1.md:25,74`.

The student sheet is titled **Quiet tent**. Its accessible image label repeats that title. The answer to the first question is “Be quiet.” The student-sheet builder prints the heading (`scripts/lesson.py:3257–3261`). Cutting between the scenes leaves the heading with the first scene.

On day 22 the teacher introduces the chair picture with “At seating time” immediately before asking which action the picture requests. Sitting is one of the six named answers.

**Exact fix.** Change the day 14 student heading and image label to “Reading tent.” Keep the finger-to-lips picture and existing question. Replace the day 22 spoken introduction with “In the classroom.” Continue to name all six choices and keep the bracketed adult labels silent.

### 4. The day 19 forward-direction error has no matching repair on day 20

**Location.** `u03-1.md:45,91,196`, `wrongs.csv:155`, `handbacks.csv:92–95`, `errors.csv:36`.

The bridge exit anticipates a child moving toward the page top while the robot faces left. The ledger assigns I and routes it to day 20. The five-minute repair specifies stopping after the last instruction (H) and shortening the high bend (J). Neither explicitly corrects treating forward as a fixed page direction.

A child can stop exactly when the cards run out and still make error I on every step.

**Exact fix.** Use the first two minutes for a combined I/H contrast. Face the robot sideways, leave the forward card upright, point along its nose, advance once per card and freeze when the cards end. Have each affected child repeat with a different facing. Keep the three-minute J repair. Add day 20 to I's return instruction in field 4 and synchronize the handback note.

## SOFT notes

1. **`u03-1.md:21`.** The two sentences about bracketed labels appear twice consecutively. Delete the duplicate.

2. **`u03-1.md:23,158,198`.** The day 20 allowance of 30 seconds for three simultaneous moves leaves very little observation time compared with day 17. Specify which intermediate positions everyone must hold, particularly the pivot. Keep unobserved components blank.

3. **`commands.md:7–11`, `check15.md:11`, `check20.md:11`.** The loose cards and the answer spaces have different proportions at equal print widths. Give a simple sizing instruction for these sheets, as already supplied for day 16 in `materials.csv:72`. Check that three loose cards can stay distinguishable above the corresponding marking boxes.

4. **`u03-1.md:103,197,230`.** The optional three-device rotation fits its keyboard windows. Its two-minute driver sequence allocates every second to running, changing, retesting and reporting. Explicitly place the change drawing in the surrounding paper time.

## For the layer above

**The short respond-day allocation needs a lead decision.** The unit plan preserves the interviews, three-minute grouping, eight-minute repair, five-minute recheck and four-minute cleanup. The scope promises 20-to-25-minute periods. With the stated arrangements, day 22 requires another ten minutes at the shortest length or five at 25 minutes.

Allocate a separate completion block of the necessary length, or revise the assessment and response arrangements at the unit and scope levels. Preserve individual collection, fresh evidence for every miss and the prohibition on feedback before outstanding answers are collected.

The 20-minute day 21 interview schedule also has no spare time. Eighteen turns consume all twelve minutes from minute 7 through minute 19. Explicitly provide for paper collection, movement between tables and accommodations in the revised arrangement.

## For the lower layers

- **`d020.md:45,55,59,76`.** Carry the corrected I/H repair and program-based choice of debugging strip into classroom and home directions.
- **`d014.md:89`, `d015.md:87`, `d016.md:85`, `d017.md:92`, `d018.md:90`, `d019.md:88`, `d020.md:82`, `d022.md:95`.** Carry the verified shorter schedules into the day pages. The existing suggestions to trim repetitions do not establish the required savings.
- **Credit headings in `d014.md:101`, `d015.md:99`, `d016.md:97`, `d017.md:104`, `d018.md:102`, `d019.md:100`, `d020.md:94`, `d021.md:84`, `d022.md:107`.** The source files omit the standards credit specified in `scope-and-sequence.md:52–54` and `frame.md:39–41`. Add the prescribed credit where the lesson leans on the standards. Retain the partial-base credits on days 15, 16, 19 and 20.

These lower-layer observations do not determine the section verdict.

## What I checked

### Assessment

Read all 41 named pieces and the section plan in the requested order. Compared the 53 section item rows, 56 expected wrong-answer rows, error register, handbacks, materials and standard parts.

All 42 prompts and answers appearing in the nine teacher keys match their corresponding item rows. All exit and end-of-unit wrong-answer entries have registered letters. Six unscored practice responses use the permitted `x` designation.

I independently traced the commands, including alternative choices, using the starting positions and orientations in the SVG source.

| Case | Verified result |
|---|---|
| Single print | Left turn, forward, right turn |
| Look back | Two steps left, then face down |
| Folded windows | Center facing up, then above center facing up |
| Side tracks | First card wrong |
| Long bridge | Three steps left, extended to four |
| Tower star | Forward, right turn, forward |
| Corner Star | Forward, left turn, forward |
| Three Squares | Left, middle, right, ring right |
| Follow the prints | Second card wrong |
| Low corner | Forward, left turn, forward |
| Two snapshots | Center, then left of center |
| Double pivot | Second card wrong |

The intended routes and ordinary keys are correct. I found no identical worked case reused as a scored case. The day 20 branching fault remains despite the correct intended answer.

### Sequence and classroom

All nine full schedules match `days.csv` and total 30 minutes individually. The five understanding days precede modification and independent design. The step-card handoff, block reconstruction, removal of models, later retrieval and day 23 follow-up are identifiable.

The room has a workable paper alternative, simultaneous paired mats, seated participation, direction marks independent of color, a one-screen alternative and a one-child arrangement. The three-device schedule has no overlapping keyboard assignments. The counted section prose is 1,128 words against the 1,600-word cap.

### Sensitivity and sources

The privacy task uses a puppet and an empty label. I found no request for a child's personal information, home circumstances, family finances, body information or religion. The section directs teachers to discuss invented mistakes and provide both participation roles. I checked the disclosure instruction against `docs/courses/health/APPROACH.md:80–83`.

I verified the four programming IDs and their boundaries against the [2026 CSTA PK-12 Computer Science Standards](https://csteachers.org/wp-content/uploads/2026/07/2026-CSTA-PK%E2%80%9312-Computer-Science-Standards.pdf). The unplugged sequencing, interpretation, tracing and fault-identification tasks fit the stated kindergarten depth.

The archived [Moving a robot unit](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot) and its six public lesson summaries were accessible. I checked [Buttons](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot/buttons), [Directions](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot/directions), [Forwards and backwards](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot/forwards-and-backwards), [Four directions](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot/four-directions), [Getting there](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot/getting-there) and [Routes](https://www.raspberrypi.org/curriculum/archived/key-stage-1/programming-a-moving-a-robot/routes). Their public objectives support the partial-base mapping. Downloads require sign-in. The [published terms](https://teachcomputing.org/terms-conditions) include third-party exceptions. The section appropriately retains original materials.

The participation guidance is consistent with [United Spinal Association's Disability Etiquette](https://unitedspinal.org/disability-etiquette-putting-people-first/).

**From memory.** The curriculum identifies errors A through K as memory-based. I checked their internal use without treating them as researched prevalence claims. The timing estimates remain untested with children.

**Gates.** Frame, unit plan, lint, computer science ledger and skills checks passed. The course-filtered plan check stopped at missing Python module `markdown`. The full gate writes output and was excluded under the read-only instruction.

**Not checked.** Classroom trials, physical print fit, rendered artwork quality, the pending picture-block tool, restricted lesson downloads and third-party asset rights. I inspected the day pages for alignment only. No files were changed.

<!-- read-hashes {"section:computer-science-kindergarten:3.1": {"courses/computer-science-kindergarten/u03-1/actions.md": "2f789e2949c438e7", "courses/computer-science-kindergarten/u03-1/bend.md": "a3b58767b5d34c2d", "courses/computer-science-kindergarten/u03-1/blocks.md": "b640fff8006883fb", "courses/computer-science-kindergarten/u03-1/change.md": "e17332f332bb55f9", "courses/computer-science-kindergarten/u03-1/check14.md": "fba9f45dd284ac49", "courses/computer-science-kindergarten/u03-1/check15.md": "a5389c50d71eb852", "courses/computer-science-kindergarten/u03-1/check16.md": "aeca04f4707622c1", "courses/computer-science-kindergarten/u03-1/check17.md": "483d90510e3e17e2", "courses/computer-science-kindergarten/u03-1/check18.md": "dca616a033c35e0e", "courses/computer-science-kindergarten/u03-1/check19.md": "c63f0b42682b6e30", "courses/computer-science-kindergarten/u03-1/check20.md": "d155c684bbcd1b31", "courses/computer-science-kindergarten/u03-1/check21.md": "385d9e543b48af07", "courses/computer-science-kindergarten/u03-1/check22.md": "9b8e0db343fc9bc3", "courses/computer-science-kindergarten/u03-1/commands.md": "a6d2ad554b61f2fb", "courses/computer-science-kindergarten/u03-1/copy.md": "39ecc8aa598348bb", "courses/computer-science-kindergarten/u03-1/cues.md": "39c3b666792105e3", "courses/computer-science-kindergarten/u03-1/family.md": "c1624518612c5152", "courses/computer-science-kindergarten/u03-1/fork.md": "0e67a106b00350a4", "courses/computer-science-kindergarten/u03-1/grid.md": "9de01126d986f63d", "courses/computer-science-kindergarten/u03-1/hall.md": "9c0025a6565386d8", "courses/computer-science-kindergarten/u03-1/key-paths.md": "a0577324d0213401", "courses/computer-science-kindergarten/u03-1/key-paths14.md": "dfe1dfc67a2fa44d", "courses/computer-science-kindergarten/u03-1/key-paths15.md": "d55d087d75acf3f5", "courses/computer-science-kindergarten/u03-1/key-paths16.md": "426ae5eb8350d752", "courses/computer-science-kindergarten/u03-1/key-paths17.md": "d3fdb6947837d881", "courses/computer-science-kindergarten/u03-1/key-paths18.md": "617ea304b694bcca", "courses/computer-science-kindergarten/u03-1/key-paths19.md": "f9446364fa32d70f", "courses/computer-science-kindergarten/u03-1/key-paths20.md": "2f014d373ffbd296", "courses/computer-science-kindergarten/u03-1/key-paths22.md": "01d07e08fbc77a10", "courses/computer-science-kindergarten/u03-1/lane.md": "d8dc66b36107c456", "courses/computer-science-kindergarten/u03-1/maker.md": "5375313e2b5b5c33", "courses/computer-science-kindergarten/u03-1/opener.md": "688dbdfc7cf71588", "courses/computer-science-kindergarten/u03-1/pivots.md": "0a1fe1332ba0fa73", "courses/computer-science-kindergarten/u03-1/puppet.md": "1ee846df4b120da3", "courses/computer-science-kindergarten/u03-1/record.md": "19aadcd7a074bf09", "courses/computer-science-kindergarten/u03-1/repair.md": "0f46643bb0bd6808", "courses/computer-science-kindergarten/u03-1/signals.md": "79cc0d8c25d41621", "courses/computer-science-kindergarten/u03-1/snapshots.md": "3ffc44c158ab355e", "courses/computer-science-kindergarten/u03-1/squares.md": "67fe40f33570ed52", "courses/computer-science-kindergarten/u03-1/windows.md": "5a13c52eaa2e62b8", "courses/computer-science-kindergarten/u03-1/wrong.md": "54c51700fac63a43", "docs/courses/computer-science-kindergarten/u03-1.md": "92a6dc4fa398c796"}} -->
