STATUS: FAIL
Line: unit physical-education-grades-3-to-5 12

I read s12.md in full, including its rendered facts, against the grade 4 frame, scope and sequence, ten day rows, progression and PE guidance. The starter contained the day list but left the teaching sequence, checks and response as writer prompts. The revised unit passes the mechanical check. Two contradictions remain outside the editable file. The required copy of day 113 teaches the wrong hand position for a set, and the rendered plan denies a model the frame explicitly carries. Table locations refer to the file as first read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:86 | FIRM | Wrong skill cue | The copied day 113 goal says “get under it, hands together, push up.” The plan line above it, frame.md:294, gives the same cue. The governing row g4-hands-strike-levels requires open, separated hands for a set and joined hands for a bump. | In the frame and day 113 goal replace “hands together” with “hands open and apart above the forehead.” Then refresh the verbatim day list. The teaching card and key now use the progression cue. |
| s12.md:8 (rendered field 2) | FIRM | False mechanical field | The facts say “the frame names no model for this unit.” Frame.md:268 includes unit 12 in the motor units using cue-words, and both owned rows carry that model in and out. | Have the plan-facts rendering recognize Unit 12 in the frame's “12 to 16” range and return cue-words. Field 2 now names and withdraws it, but the generated statement still contradicts the frame. |
| s12.md:45 | FIRM | Incomplete end-of-unit assessment | The four assessment rows have no items or keys. The required picture task appears only in the summary. A teacher cannot distinguish the child's high contact, low contact, serve, knowledge or conduct. | Give section 12.1 the five check entries with prompts, look-fors, contrasting samples and access options. Carry the five-serve watch from day 120, observe the other performances on 121 and compare the same volley cue with day 113. |
| s12.md:70 | FIRM | Space, safety and access | The repeated equipment line gives no runnable setup for paddle clearance, a crowded room, a child unable to strike, or play in hot or wet conditions. Sources and the safety-read hazards are also blank. | Specify directional lanes, signal-only retrieval, inspected equipment, dry footing, shade and water, a low-equipment task and an empty-room rehearsal. Supply access roles, a way to collect deferred motor evidence, print materials and the safety source to check. |
| s12.md:10 | FIRM | Skill progression | Prompts take the place of a demonstration, a baseline cue, feedback, withdrawal and independent performance. The teacher cannot tell what to model or when children are ready to use it. | Set out the watched first tries on days 113, 114 and 116, the partner cue work, withdrawal on day 118 and the cooperative application before the two unaided watches. |
| s12.md:58 | FIRM | Marking and response | No error has a meaning or repair. The plan gives neither a workable observation schedule for 30 children nor a response path for a child with a missed cue. | Link letters A to H to specific errors and new tasks. Use six 2½-minute groups for the serve and six four-minute groups for the check. Keep response on day 122, with a private record and a one-child version. |
| s12.md:21 | FIRM | Handoffs and retrieval | Both prerequisite skills are named, but neither retrieval has a prompt or action on a miss, and the unit leaves its course-check and grade 5 handoffs blank. | Supply the high catch on 113 and short-paddle contact on 116 with immediate retries. Identify the weaker Unit 11 link, the unscored mid-year carry, the day 143 return and Unit 19's day 188 retrieval. |
| s12.md:52 | FIRM | Daily evidence | All eight teaching days lack the required goal map. There is no exit to match to a goal or distinguish from its practice. | Supply eight rows with a goal verb, exit kind, fresh task and different practice shape. Link observable responses to the cue or picture key. |
| s12.md:1 | FIRM | Unit identification | The heading gives “Unit 12” as its own title in place of the frame's title. The nearby header leaves its 66 to 84 school-day span unlabeled while the day list uses band numbers. | Use “Volley, bump and serve” and identify both school-day scales, 226 to 244 across the band and 66 to 84 in grade 4. |
| s12.md:74 | FIRM | Missing required family note | A writer prompt stands in place of the family note in both languages. The checker flags the missing Spanish note. | Give the same optional active break and empty-hand version in English and Spanish. |

Counts: 10 FIRM, 0 SOFT.

For the layer above: At frame.md:294 and days.csv:114 (course day 113), change the overhead-set cue to “get under it, hands open and apart above the forehead, push up.” Keep joined hands for the underhand bump. In the mechanical facts, resolve the frame.md:268 range “12 to 16” so rendered field 2 returns “cue-words” for Unit 12. The progression already gives the correct cues and model.

For the layers below: none.

Checked:

- Frame and scope unit rows, grade 4 outcomes, course checks, shorter paths, safety and cross-subject lines. No separate Unit 12 cross-subject prerequisite is placed.
- All ten CSV rows, including skills, kinds, codes, retrieval and assessment. The six printed day-list columns match the source word for word. Section 12.1 owns days 113 to 122.
- The two owned progression rows, the grade 3 catch and short-tool prerequisites, the grade 5 net-and-wall handoff, and the four named SHAPE codes. Read the PE standard, lens, approach, unit-plan fields and read-severity rules. No course DEFAULTS.md was present.
- The demonstration, cue withdrawal, height-choice responses, private baseline comparison, safe access, translated family note and sources. No named cultural game, in-water activity or body measurement occurs.
- Day 120: six groups of five in 15 minutes, five rounds per group for five attempts per child. Day 121: six groups of five in 24 minutes, five children at 40 seconds each plus 40 seconds of reset time per group. The remaining 11 minutes cover equipment, warm-up, cool-down and closure.
- Final checker line: `PASS docs/courses/physical-education-grades-3-to-5/s12.md`. No checker line named a u12 section file.

Not checked: section plans, days, items.

The read found 10 FIRM. Fixed in the unit plan and re-checked: 8.

1. Field 5 supplies separate check tasks, keys, samples and accommodations.
2. Fields 8 and 10 specify safe setup, room and weather alternatives, access, print materials and safety sources.
3. Field 2 teaches the three skills, establishes the baseline and withdraws the card before the check.
4. Fields 6 and 7 connect errors to response tasks and budget the teacher's watches.
5. Fields 3 and 4 locate the incoming skills, retrieval tasks and later uses.
6. Field 5 maps each teaching day's goal to an exit and practice.
7. The header gives the frame title and distinguishes band and grade school days.
8. Field 9 gives the home activity in both languages.

unitplan.py check: 0 failures on s12.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-3-to-5:12": {"docs/courses/physical-education-grades-3-to-5/s12.md": "d1ec79e45064d8ef"}} -->
