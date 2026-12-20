STATUS: FAIL
RIPPLE: none

# Physical Education, grades K to 2, section 3.1
## Full read of days 24 to 34

Two FIRM faults. The main concern is preserving the independent seated-partner roll on the shorter path. The assessment keys, recorded calls and scheduled minutes otherwise agree with the section plan.

## FIRM faults

### 1. Days 29 and 30 can rehearse the reserved assessment task

**Files:** `d029.md:13,84`, `d030.md:13,92`, `d031.md:65–69`.

**Why.** When day 28 drops, day 29 or 30 takes its partner-roll practice. Both replacement days allow partners to stand or sit, without specifying the receiver's position for these rolls. A teacher following those directions can practice rolling to a seated receiver before X31a.

Section plan `u03-1.md:25,57,69–71` expressly reserves that receiving condition for assessment. Day 28 protects the distinction on the full path. The replacement practice loses it.

**Exact fix.** Add this instruction to both replacement branches.

> Practice rolls to standing partners who may adjust within their bays. For seated access, reserve a different partner and distance for day 31.

Add to day 31's preparation instructions.

> Check earlier seated-access turns. Change both the receiver and approach distance for those senders.

Keep the seated assessment, its low-release requirement and its reach criterion unchanged.

### 2. Day 28 omits a required replacement turn

**File:** `d028.md:54–58`, with the same omission at `d028.md:72`.

**Why.** The day directs a repeat when the receiver misses a reachable roll. It omits the second condition required by `u03-1.md:57`, where the receiver moves unnecessarily. A receiver can step toward a perfectly reachable roll and collect it. That observation cannot establish the required stationary reach, and the sender must receive another independent turn.

**Exact fix.** Replace the repeat instruction with:

> If the receiver moves unnecessarily or misses a reachable roll, repeat without coaching. Give the sender no error for the receiver's action.

Use the corresponding first-person instruction in At home. Retain the existing change of partner and distance for seated access.

## SOFT notes

1. **`d030.md:46–52,92`.** The shorter station schedule leaves no spare adult time. Eight private observations, drawings and readings at 20 seconds each consume all 160 seconds of each round. Specify how the teacher coordinates the stops and observes the paired gestures within those turns. The arithmetic fits, but the schedule needs a classroom trial.

2. **`d024.md:70–76`.** State that strips are covered again before each new side begins. This preserves the placement-before-reveal sequence for all six waves.

3. **`d025.md:94`, `d027.md:88`, `d028.md:88`, `d029.md:88`, `d030.md:96`, `d034.md:95`.** The sentence frames in Words and supports are absent from the corresponding student pages. `LESSON-DAY.md:207–208` calls for both copies. Add the incomplete frames to Side 1 for oral practice, then hide the pages before independent evidence. Day 26's practice frame at line 58 would benefit from the same treatment.

4. **`d024.md:116`, `d025.md:102`, `d027.md:96`, `d028.md:96`, `d029.md:96`.** Tomorrow often names a general movement without distinguishing the observed errors. Name the relevant signs and preserve the existing next-day repair branches. For example, day 28 should distinguish a high release, a wide send and an aligned roll stopping short.

5. **`d031.md:93`, `d032.md:86`, `d033.md:86`.** Home permits skipping day 31, but the following assessment requires its evidence. Tell the adult to leave the combined judgments pending until the missing watches are completed.

## For the layer above

- **Day 26 equipment conflict.** `days.csv:27`, `source-map.csv:27` and `s03.md:17,100` retain the balloon task. The generated teacher and home goals therefore request a balloon even though `materials.csv:29`, `sources.csv:23`, the opener and `d026.md:24,44,79` specify the light ball. The progression permits the light-ball alternative. Resolve the upstream goal and associated mappings in favor of the light latex-free ball. The [Consumer Product Safety Commission guidance](https://www.cpsc.gov/Newsroom/News-Releases/2023/CPSC-Reminds-Early-Holiday-Shoppers-to-Follow-These-Top-Safety-Tips) supports keeping balloons away from children under eight.

- **Unrelated paddle instruction.** `parts.csv:11,20` repeats the equipment code and part across units 3 and 5. `scripts/lesson.py:2274–2275` selects both descriptions. I reproduced the resulting paddle-sharing instruction in the teacher headers for days 24, 25, 30, 31 and 34. Scope the selection to the applicable unit.

- **Student type size.** `DEFAULTS.md:8` requires 18-point type. `scripts/lesson.py:1060,2302–2303` assigns 14-point type to the standard student output and 18-point type to the large-print output. Make 18 points the kindergarten default.

## What I checked

- Read both governing documents, both plans, all 11 days in order, all eight section pieces, the earlier bubble card, and the incoming and outgoing handoffs on days 23 and 35.
- Cross-checked all 42 spoken items, including 13 practice items, 17 exit items and 12 end-of-unit items. All 29 exit and assessment calls match the private record. Checked their keys, samples, 72 wrong-answer rows, errors A through J, materials and handbacks.
- Recalculated the full and shortened rotations, including the one-ball bounce rounds, day 31 closure and both response arrangements on days 32 and 33. Every class day totals 30 minutes. Home versions total 18 or 20 minutes.
- Found no child-facing answer key, personal disclosure requirement, public ranking or child used as the mistake. All 11 teacher pages carry the required disclosure wording.
- Checked the [national PE indicators](https://shapeamerica.org/standards/pe/new-pe-standards/), [primary-grade safety guidelines, pages 113–114](https://www.princeedwardisland.ca/sites/default/files/publications/eelc_physed_safety_k-12.pdf#page=120), [heat guidance](https://www.cdc.gov/heat-health/risk-factors/heat-and-athletes.html), [child abuse support guidance](https://www.childhelphotline.org/) and crisis-support purpose at [https://988lifeline.org](https://988lifeline.org?oai_link_source=model_response_hotline). The activity directions are credited as original. The error examples are explicitly **from memory** in `errors.csv`.

**Gates.** The full gate stopped at its required output-directory creation. The frame, unit plan, section plan, lint, skills and health-PE ledger checks passed. With the unavailable Markdown import omitted in memory, the nonrendering day and piece checks returned zero findings here. Both course-plan failures concerned day 45.

**Not checked.** Rendered art, printed pagination, actual room conditions, individual access arrangements and live teaching speed. No files were changed.

<!-- read-hashes {"day:physical-education-grades-k-to-2:24": {"courses/physical-education-grades-k-to-2/u03-1/d024.md": "090b7f71f0ecaeee"}, "day:physical-education-grades-k-to-2:25": {"courses/physical-education-grades-k-to-2/u03-1/d025.md": "df790a674c256a46"}, "day:physical-education-grades-k-to-2:26": {"courses/physical-education-grades-k-to-2/u03-1/d026.md": "32bc5aae0f1b7892"}, "day:physical-education-grades-k-to-2:27": {"courses/physical-education-grades-k-to-2/u03-1/d027.md": "a027394230cdb0e8"}, "day:physical-education-grades-k-to-2:28": {"courses/physical-education-grades-k-to-2/u03-1/d028.md": "00f3dc455d392d2c"}, "day:physical-education-grades-k-to-2:29": {"courses/physical-education-grades-k-to-2/u03-1/d029.md": "8aaaa043c1b8616f"}, "day:physical-education-grades-k-to-2:30": {"courses/physical-education-grades-k-to-2/u03-1/d030.md": "81d7f62035d9ea98"}, "day:physical-education-grades-k-to-2:31": {"courses/physical-education-grades-k-to-2/u03-1/d031.md": "733d9d19b1847f49"}, "day:physical-education-grades-k-to-2:32": {"courses/physical-education-grades-k-to-2/u03-1/d032.md": "81f46460e2c86c92"}, "day:physical-education-grades-k-to-2:33": {"courses/physical-education-grades-k-to-2/u03-1/d033.md": "d1a848c63cbc2933"}, "day:physical-education-grades-k-to-2:34": {"courses/physical-education-grades-k-to-2/u03-1/d034.md": "edb39ef4405ac229"}} -->
