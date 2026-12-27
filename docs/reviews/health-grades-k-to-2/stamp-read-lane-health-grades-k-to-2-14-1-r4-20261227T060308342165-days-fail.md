STATUS: FAIL
Line: days health-grades-k-to-2 74

I read day 74 in full against the section plan, all 38 non-day pieces, unit 14, the relevant course rules and CSV rows, and the earlier teaching and hand-offs. The regular assessment covers the intended skills, keeps the scored responses independent and provides enough observation time across the scheduled sessions. One FIRM remains on the folded schedule. The repair promised for day 72 disappears when day 73 is folded. Day 74 needs that hand-off restored before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d074.md:101 | FIRM | handoff | Section plan `u14-1.md:95` explicitly requires the five-minute E72 mural repair in classroom routine time before day 74 when day 73 folds. `d072.md:95` sends the puppet tickets and error F to day 73. Their only receiving instructions are `d073.md:37-39`, which disappear on this schedule. Day 74 starts its folded instructions with finishing assessment pictures. The children who kept arguing lose the named repair before item 7 tests seeking help again. | Add to the folded instructions, before the check, “Before day 74, use five classroom routine minutes for the day 73 mural opening. Return day 72 puppet tickets privately. Model asking the recess teacher for help, give two partner rounds and have everyone check and cover the correction.” Keep the mural picture and folded tickets available. Allow 1 minute for return and model, 2 × 90 seconds for practice and retry, and 1 minute for the private correction. Preserve all 30 assessment minutes. |
| d074.md:103 | SOFT | timing | The 20-minute version says to “finish hearings” without stating how many remain or explicitly moving the response into routine time. The section plan at `u14-1.md:96` supplies the intended sequence. A teacher following the day alone could retain the regular six-turn reservation despite having heard nobody during the shortened meeting. | Replace the sentence with “For 20 minutes, distribute in 2, present pictures in 8 and draw for 10. In routine time allow 4 more to finish, 1 to collect and 20 one-minute private turns. Keep the marking break and five-minute response in routine time.” |
| d074.md:75 | SOFT | handoff | “Point out the marked detail” leaves the object of that feedback implicit. `d073.md:57,91` and `u14-1.md:194` identify it as the child's playground drawing. The drawing remains in the folder, so the return is feasible. | Say “Open the folded tapping ticket beside yesterday's playground drawing. Have each child find the detail you marked privately.” Place the folded returns with the drawings before the response. |
| d074.md:115 | SOFT | content | “Health guidance from 2021” does not identify the background references as required by `LESSON-DAY.md:310-311`. Both sources are identifiable in `sources.csv:183-184`. | Replace the credit with “Curio Class. Informed by HECAT 2021, Mental and Emotional Health and Violence Prevention.” |

**Counts:** 1 FIRM, 3 SOFT. Day 74: 1 FIRM, 3 SOFT.

**Data fixes for the lead:** none. The folded repair is already specified in the section plan. Keep the regular `s14-X72` handback and the day 74 assessment allocation unchanged.

**For the layer above:** none.

**Checked / not checked:**

- **Mechanical checks.** Both verbose `dayshape.py report` runs returned zero mismatches, covering 50 teaching days and 55 plan days. The check engine was examined separately against `ENGINES.md:107`.
- **Sandbox limitation.** The filtered `lesson.py check` stopped because no usable temporary directory was available. `frame.py check health-grades-k-to-2` passed with zero failures. Direct, read-only execution of the lesson checker’s day and piece validation functions found zero failures across section 14.1. Printed page fit was not verified.
- **Engine.** The assessment uses the check engine, which exempts ordinary retrieval, instructional Show and exit requirements. The additional privacy signal at `d074.md:36-38` has a teacher response. Children work independently before feedback. The private retry remains separate from assessment evidence.
- **Regular timing.** Preparation is 4 + 3 + 3 = 10 minutes. Class time is 2 + 8 + 14 + 1 + 3 + 2 = 30 minutes. Picture time is 75 + 5 × 60 + 15 + 45 + 45 = 480 seconds. Progress scans take 30 × 5 = 150 seconds during independent drawing. Each group requires at most 25 seconds within its scene. Observation time covers 10 earlier + 14 in class + 6 routine turns = 30 children. Other children finish pictures or draw quietly.
- **Response and marking.** The response uses 60 + 90 + 30 = 180 seconds for modeling, simultaneous pairs and covering, then 60 + 60 = 120 seconds for the private retry and check. Marking 30 sets × 10 components × 5 seconds = 1,500 seconds, or 25 minutes. Five more minutes total the observations, followed by the separate routine comparison minute and 30 minutes for records and grouping. These are planned allowances, untested in a classroom.
- **Alternate schedules.** The folded observation split is 10 + 9 + 11 = 30. Five rehearsal minutes plus nine observation minutes preserve the 14-minute block. The fourteen additional picture minutes and eleven routine hearings are stated. The missing earlier repair is finding 1. The 20-minute meeting permits 2 + 8 + 10 minutes, with the remaining work outside class. Home time is 22 + 5 = 27 minutes.
- **Materials and access.** The assessment sheets provide three spaces and five spaces respectively. The latter separates advice from its reason. The teacher retains the printed prompts. `lesson.words()` counts 59 words on the student page including questions. Both drawing sheets contain only their single-letter labels. The teacher reads the prompts aloud. Loose symbols are mixed, duplicated and unordered. Private clarification, alternate communication and additional routine time are provided.
- **Safety.** The invented situations, paper figures, adult-only pressure lines, available helpers, disclosure instructions and permission to pass preserve the unit’s safeguards. No personal disclosure is required. No factual conflict was found in the picture content. Drawing quality was outside this read.

**Question-by-question teaching and answer check**

| Item | Where taught | Where the answer was checked |
|---|---|---|
| `s14-E1b` | `d071.md:42-56`, `d073.md:51-53` teach and rehearse the limit, repeat, leaving and report. | `d074.md:59`, `flag.md:8-13`, `people.md`, `symbols.md`. The repeated removal is revealed after the first response. No ordered solution is shown. |
| `s14-E2` | `d071.md:38,44-50,56` teaches moving clear and reporting the continuing action. `d072.md:36` rehearses finding available space. | `d074.md:46,130`, `room.md:8-15`, `first.md:8-13`. The obstruction and available adult are given. The route, limit and report remain the child's work. |
| `s14-E3` | `d071.md:42,50`, `d072.md:42,60-64` teach immediate compliance. | `d074.md:46-47,132`, `slide.md`, `first.md`. The chair response is covered. The friend's request supplies the situation. The listener's action remains open. |
| `s14-E4` | `d069.md:44-46,58-62`, `d070.md:37,61-65` teach contrasting reactions to a shared event. | `d074.md:48,134`, `library.md`, `first.md`, `symbols.md`. Eli's reaction is given. Noor's reaction is neither printed nor spoken. |
| `s14-E5` | `d070.md:47,59`, `d071.md:62-64`, `d072.md:38,44-54` teach agreements that respect both participants. | `d074.md:52,138`, `tank.md`, `next.md`. The shared wish and completed listening are given. No feeding arrangement is supplied. |
| `s14-E6` | `d070.md:39-47,51-57`, `d071.md:60` teach calming before speaking. | `d074.md:53,140`, `tower.md`, `next.md`, `symbols.md`. The urge to shout is given. The calming card is hidden and no preparation is prescribed. |
| `s14-E7` | `d072.md:44,50,56` teaches seeking help after an agreement fails. `d073.md:37-39` supplies the regular repair. | `d074.md:54,142`, `wagon.md`, `next.md`. The failed plan is given without naming the next action. The folded repair omission is counted once above. |
| `s14-E8a` | `d069.md:44-52`, `d072.md:44-54` teach hearing both perspectives before proposing an arrangement. | `d074.md:55,144`, `parade.md`, `next.md`. The first advice mark precedes the reason. It is recorded as context without a separate score. |
| `s14-E8b` | `d069.md:44-46`, `d070.md:47`, `d072.md:44-54` connect a decision to differing feelings or needs. | `d074.md:55,146`, `parade.md`, `next.md`, and the child's own first mark. The reason must connect the advice to a unit idea. No particular advice is required. |
| `s14-P74-2` | Same teaching as item 1b. | `d074.md:67`, `bookmark.md:8-13`. The reserve scene is private and the adult supplies no response. Only one completed observation is kept. |
| `s14-P74-3` | `d074.md:75-79` models and rehearses the selected gap following independent assessment. | `d074.md:81-83`, `repair.md`, `lines.md:24`. The detail changes, the model is covered and the retry is recorded separately. |

The privacy prompt `s14-P74-1` retrieves the familiar covering routine from `d073.md:39,53,63`. I also checked the teacher-only scripts, opener, record, loose symbols, home instructions and earlier work restrictions for answers to the scored questions. No same-question answer disclosure was found.

**Sources and limits.** The cited [CDC HECAT 2021 Mental and Emotional Health module](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_meh.pdf), pages MEH-1, MEH-3 and MEH-30, supports the feelings, listening and self-control background. The [CDC HECAT 2021 Violence Prevention module](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_v.pdf), pages V-1, V-3 and V-28, supports nonviolent conflict management, refusal, moving away and seeking trusted adult help. The particular four-step sequence and invented cases are curriculum applications. I checked the NHES descriptions against `data/standards/nhes-2024.txt:45,76,79`. The anticipated errors A through H are marked **from memory** in the unit register. No finding depends on an unverified outside factual claim.

The day 75, 83 and 84 pages are not yet written. Their receiving instructions could not be checked directly. The corresponding `days.csv` and `handbacks.csv` rows agree with day 74’s outgoing instructions.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:health-grades-k-to-2:74": {"courses/health-grades-k-to-2/u14-1/d074.md": "89583e8a08d104a7"}} -->
