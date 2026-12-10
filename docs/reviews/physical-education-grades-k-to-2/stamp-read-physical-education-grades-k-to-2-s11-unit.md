STATUS: FAIL
Line: unit physical-education-grades-k-to-2 11

I read Unit 11 in full with its rendered facts, frame, scope and sequence, ten day rows, progression handoffs and four named indicators. The day list matched the ledger word for word. The read found seven hard faults. Five were corrected in the unit plan. Two remain in the facts a teacher receives with it: day 122 omits the calm-step code and sensitivity flag, and the rendered ownership note places the kindness standard after Unit 11.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv:123, s11.md:119 | FIRM | Response-day data | Day 122 names a calm step in the goal and includes g1-calm-steps in skills. Its codes cover only the two motor skills. Its note drops the emotions flag even though the children act out a new hard moment, so the rendered sensitivity list ends on day 121. | Append SHAPE.S4.2.9 to the day 122 codes and copy the day 121 emotions and sensitivity sentences into the day 122 note. Regenerate the day list and recheck the rendered flag. |
| s11.md:6, rendered field 2 | FIRM | Standard ownership | The rendered note says ~SHAPE.S3.2.5 begins here and is owned later. The frame assigns it to Unit 10, the day 121 note calls it review, and the authored plan at line 12 gives the correct owner. | Render this occurrence as “review of Unit 10.” Use the owning unit to distinguish review from preparation when rendering a tilde code. |
| s11.md:78 | FIRM | Short-period timing | On day 121 alone the prescribed six 3-minute visits take 18 minutes. The scope's 2-minute warm-up and 2-minute cool-down already bring that to 22, before the instant activity and closure in a 20-minute period. | Keep all six groups. Use a 12-minute watch on days 120 and 121, with timed individual turns, and reserve the other 8 minutes for the rest of the session. Budget day 122 separately. |
| s11.md:40 | FIRM | Prompt and key | The partner was told to “give” the ball. A child could follow that direction with the very throw the key marks F. | Ask the child to hit the ball from the new spot into the partner's reach. Leave the flat hand and upward direction for the teacher to observe. |
| s11.md:30 | FIRM | Retrieval evidence | The teacher was to detect missing contact when both the paddle and the balloon were imaginary. | Watch whether the empty hand travels through the imagined balloon's space. Model the follow-through and give another try if the hand stops short. |
| s11.md:90 | FIRM | Heat control | Providing water and shade left out the warm-weather drinking break required by the frame at line 90. | Give every group a water break in the shade during a practice turn. |
| s11.md:3 | FIRM | Calendar | The header called 66 to 84 the school days, while the identically labeled day-list column runs from 226 to 244. | Label 226 to 244 as band school days and 66 to 84 as grade 1 school days. Use the scope's 2.5 meetings per week. |
| s11.md:16 | SOFT | Handoff | The frame credits Units 9 and 10 for fixed-spot control. The handoff paragraph names Unit 10 and skips Unit 9's contribution. | Add that Unit 9's balances prepared children to hold their spot while reaching for a ball. |

Counts: 7 FIRM, 1 SOFT.

For the layer above: In data/plans/physical-education-grades-k-to-2/days.csv, append SHAPE.S4.2.9 and the day 121 emotions and sensitivity sentences to their respective day 122 fields. In the shared plan-facts output, render ~SHAPE.S3.2.5 as review of Unit 10. The frame and progression already agree on that owner.

For the layers below: none.

Checked:

- Section 11.1 covers days 113 to 122. Compared kinds, goals, skills, codes, assessment, retrievals, equipment and safety notes with the ledger. All ten printed rows still match after the edits.
- Traced the three owned skills, their kindergarten prerequisites and grade 2 handoffs. Checked the grade 1 SEL card, Unit 10 review, the mid-year carry and the year-end sample.
- Followed the watched first tries, partner practice, day 119 routine and day 120 card withdrawal. Checked each exit and assessment prompt against its goal, observable answer and practice example. The three day 120 marks carry separately from the live bounce and knowledge tasks on day 121.
- For 30 children, day 120 has six 2-minute groups. On a full day 121, five 30-second turns plus 30 seconds for marking and switching give 3 minutes per group. In a short period, two 30-second knowledge prompts, 50 seconds for the five bounce turns and 10 seconds to switch give 2 minutes per group. Checked the 64-session folds and the single day 118 fold separately.
- Checked space, partner spacing, covered balloons and latex substitution, weather, injury roles, body talk, optional resets, a room with no equipment, family notes and source labels. The unit introduces no water activity, named sport or cultural game. No course DEFAULTS.md was present.
- The course check printed `PASS docs/courses/physical-education-grades-k-to-2/s11.md`. It printed no Unit 11 section-file lines.

Not checked: section plans, days, items.

The read found 7 FIRM. Fixed in the unit plan and re-checked:

1. Field 1 distinguishes the band and grade calendars.
2. Field 4 gives day 116 a visible retrieval cue and a matching retry.
3. Field 5 asks for the partner hit that the key judges.
4. Field 7 fits days 120 to 122 into the shorter periods and retains every individual observation.
5. Field 8 schedules the outdoor water break.

unitplan.py check: 0 failures on s11.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:11": {"docs/courses/physical-education-grades-k-to-2/s11.md": "274670b9c2afcfeb"}} -->
