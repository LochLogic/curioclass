STATUS: FAIL
Line: unit physical-education-grades-6-to-8 2

I read the merged unit 2 plan, including its generated facts, against the frame, scope and sequence, day ledger, progression and PE guidance. Section 2.1 covers the correct 11 days. The day 16 baseline and day 23 repeat use the same landing cue, and all 11 printed day rows match the ledger word for word. The read found five faults in the written plan and four in the generated facts. The five local fixes pass the plan check. The four generated conflicts remain.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:22, rendered field 4 lines 52 to 55 | FIRM | Retrieval | The table assigns g5-fitt, g4-pulse-body, g5-tech and g5-food-drink to day 24. Its retrieval cell is empty. The note explains earlier uses and assigns pulse retrieval to unit 3 on day 25. | Render g5-fitt on day 15 and the rules review on day 22 from the retrieval cells. Remove all four day 24 entries. |
| s02.md:28, rendered field 5 line 65 | FIRM | Check time | The generated instruction puts the check items under one eight-minute limit. The day 23 note gives those minutes to knowledge alone. Thirty individual skill turns at 35 seconds already take 17 minutes 30 seconds. | Label the eight minutes as the whole-class knowledge task. Keep the skill rotation separate and carry the conduct observation from day 22. |
| s02.md:6, rendered field 2 line 16 | FIRM | Standard coverage | The facts assign the whole of SHAPE.S3.8.7 to this unit. The frame assigns it to unit 1. Unit 2 observes safe conduct in a new setting on day 22 and closes that mark on day 23. | Display SHAPE.S3.8.7 as a conduct review for rules and spacing. Mark only the three unit-owned indicators as whole-standard coverage here. |
| s02.md:86, rendered field 8 line 130 | FIRM | Supplies | The generated inventory says the ledger names no supplies. Every unit 2 day note names tape ladders and activity sort cards. | List tape ladders and activity sort cards as supplies. Keep the instrument list empty. |
| s02.md:142 | FIRM | Agility relay | The day 22 goal calls for “an agility relay with no lines.” The written relay passed a signal while everyone stepped in place. No one changed direction. | Give each mover a side-step out, a controlled change of direction, and a return before signaling the next mover. Keep each path clear and the group stepping. |
| s02.md:134 | FIRM | Short-path practice | The frame requires “one drill per part.” The 64-session route drops day 17's coordination and speed drills and day 20's mixed circuit. Day 14 introduced the aims, while day 16 practiced the other four skill parts. | Try coordinated hand taps with steps and a short straight speed drill under the teacher's eye on retained day 14. |
| s02.md:37 | FIRM | Drill cue | The day 23 goal asks for “one skill-related drill with its cue and the power jump's soft landing.” Item 1a used the ladder, but the only cue students supplied was for the jump. | Ask for the ladder cue in 1c and keep the observed soft landing in 1b. |
| s02.md:46 | FIRM | Closure time | The 45-minute check left one minute for the scope's three-minute closure. With the original 24-minute circuit, the required blocks totaled 47 minutes. | Use a 22-minute circuit. Six rotations of 220 seconds each allow five 35-second turns and 45 seconds for moving or rechecking. |
| s02.md:90 | FIRM | Weather protection | The plan offered water and shade outdoors. The frame requires a water break and sun care outdoors, and the scope calls for a break in warm weather. | Pause for water in warm weather. Outdoors, use a station change for a shaded water break and follow the school's sun protection routine. |
| s02.md:118 | SOFT | Exit case | Day 22's exit uses the same partner signal and side step as practice. Only the order changes. | Use an unfamiliar signal, such as a pause in a clapped rhythm, to prompt one controlled step into clear space. |
| s02.md:88 | SOFT | Supply cost | The teacher can see what to use but cannot see the frame's class estimate for tape. | Add the frame's $5 tape estimate alongside the existing-floor-line option. |

Counts: 9 FIRM, 2 SOFT.

For the layer above: The lead should correct the shared rendered facts for fields 2, 4, 5 and 8. Show the conduct code as review, take retrieval days from the retrieval cells, apply the eight-minute budget only to knowledge, and include the two supplies named in the day notes. The frame, scope, progression and day ledger already give the intended content.

For the layers below: none

Checked:

- Unit fields and merged section fields against the PE STANDARD, lens, APPROACH and UNIT-PLAN guidance. No course DEFAULTS.md was present. Compared the three owned rows, the conduct review, their claimed handoffs and the four named standards.
- Section 2.1, days 14 to 24, school days 22 to 37, kinds, goals, skills, codes, check and retrieval cells, and exact day-list text. Checked the day 25 and 26 handoffs, mid-year sampling on days 49 and 50, health outcome 3, and both shortened-year routes.
- Teacher-watched first tries, the day 16 baseline, day 22 card withdrawal and conduct watch, private individual growth, the ten sort keys, the movement and stretch prompts, teacher look-fors and contrasting responses, and the full day 24 response.
- The 45-minute check now totals 8 + 5 + 22 + 3 + 3 + 4. The 35-minute check totals 8 + 3 + 21 + 3. Both schedules allow all 30 individual turns. Reviewed the no-equipment and wet-weather versions, landing clearance, heat, contact, medical limits, privacy and the named safety sources to check before use.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. U6, day 22, adds a change of direction to the signal relay in each mover's own space.
2. U6, day 14, keeps a watched coordination drill and speed drill on both the full and shortened routes.
3. Field 5, item 1c, now checks the ladder cue while item 1b preserves the landing comparison.
4. Field 5 gives closure three minutes and fits six groups into 22 minutes.
5. Field 8 places the warm-weather water break and the outdoor sun protection routine.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL. A fresh render still shows the four mechanical conflicts above.
<!-- read-hashes {"unit:physical-education-grades-6-to-8:2": {"docs/courses/physical-education-grades-6-to-8/s02.md": "d8bf8e72f73d7097"}} -->
