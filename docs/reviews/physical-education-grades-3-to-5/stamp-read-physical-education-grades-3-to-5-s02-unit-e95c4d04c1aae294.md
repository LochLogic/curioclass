STATUS: FAIL
Line: unit physical-education-grades-3-to-5 2

I read the Unit 2 plan with its rendered facts, all 11 day rows, the frame, scope and sequence, progression handoffs, six indicator entries and the shared PE and unit-plan guidance. As found, the day list and retrieval placements matched. The catch key added a scoring condition, three timing directions departed from the course schedule, and the rendered standards list gave the wrong ownership for the conduct review. The first four faults were fixed in the plan. The rendered ownership conflict remains.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:10, rendered field 2 | FIRM | Ownership | The facts label ~SHAPE.S3.5.4 “begun here” and owned later. The frame assigns it to Unit 1, the day 20 note calls it review, and the authored sentence correctly identifies Unit 1. | In the generated field 2 entry, label ~SHAPE.S3.5.4 “review of safe equipment use, owned in grade 3 Unit 1.” Keep the later-owner label for ~SHAPE.S1.5.17. |
| s02.md:49 | FIRM | Catch key | The key counts only catches made with all cues. A child who secures three feeds across both heights can miss the written key even though the progression specifies “catches three of five tosses.” | Count each secure catch, record its height and mark the three cues separately. Keep five reachable feeds and evidence at both heights. |
| s02.md:64, as read | FIRM | Short check period | The day 21 visits last 2 minutes 40 seconds each. The frame specifies three to four minutes per group. Six three-minute visits plus the separate four-minute finish would take 22 minutes out of the 20 available. | Give group six its catches in the first two minutes. Use six three-minute visits for the roll, underhand throw and partner observation. Observe one of group six's five required overhand throws for the partner item. |
| s02.md:97, as read | FIRM | Conduct rotation | The 35-minute schedule sets aside four minutes to run all six groups through conduct. The frame calls for one mark during practice with no extra rotation. | Watch one group on each signal during the regular warm-up practice. Use the four minutes for practice and repeat feeds. |
| s02.md:101 and 109, as read | FIRM | Short teaching and respond periods | Both schedules allocate 35 minutes. A 25-minute class is ten minutes short, and the only short-period directions cover the two check days. | Allocate 5 minutes for the opener, 2 for warm-up, 11 for practice, 3 for equipment, 2 for cool-down and 2 for the closure watch or private sheet. |
| s02.md:58 | SOFT | Underhand sample | The look-fors include the opposite-foot step. The passing example mentions only the swing and the result. | Show both in the example, such as “Steps with the left foot, swings the bag forward with the right hand and lands it in the hoop.” |
| s02.md:99, as read | SOFT | Partner observation | The directions have the teacher record one observed part. A child may accurately mark a different part of the same throw. | Record which of the three cues the thrower showed so any accurate choice can be credited. Fixed with the day 21 rotation edit. |

Counts: 5 FIRM, 2 SOFT.

For the layer above: Correct the generated field 2 ownership label for ~SHAPE.S3.5.4 to “review, owned in grade 3 Unit 1.” The frame, scope and day 20 row already distinguish it from passing toward ~SHAPE.S1.5.17 in grade 4.

For the layers below: none

Checked:

- All six displayed day-list columns matched the 11 CSV rows word for word. Checked skills, assess and retrieval columns separately, the single section and all item owners, both shorter-year schedules, the grade 3 checks on days 43, 44 and 63, and the later handoffs.
- Checked first tries under teacher observation, the baseline, changes in distance and height, the two-person target game, the day 19 card withdrawal and the day 22 response. The exit prompts use new cases. The check distinguishes overhand throwing, catching, rolling, underhand throwing, naming the cues and observing a partner.
- Checked the knowledge, movement and conduct marks, sample responses, ordinary and shortened period budgets, timing for 30 children, access, private records and the family note in both languages.
- Checked one-way throwing and fetching on signal, spacing, ready partners, soft equipment, wet and hot weather, medical and injury adaptations, dry-land activity and the room without equipment. The unit names its safety sources for a later flying-object read. It names no cultural game or dance.
- Re-ran the facts command after the edits and confirmed that the generated ownership conflict remains. The unit-plan checker printed PASS for s02.md and no Unit 2 section-file diagnostics.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Field 5, line 49. The day 20 goal specifies “three of five catches, at a middle and a high level, marked apart.” The frame calls for “three of five catches at a middle and a high level.” Item 2 now records the catch count and height alongside separate cue marks.
2. Field 5, lines 68 and 70. The short day 21 check takes 2 minutes for group six's catches plus 6 visits of 3 minutes, totaling 20. Group six's final visit includes five 30-second turns and two 15-second group fetches. The five overhand attempts, roll, underhand throw, recall and partner observation are retained.
3. Fields 5 and 7, lines 64 and 103. Conduct is marked in ordinary practice. The short opener and warm-up accommodate six 25-second turns. The full day allocates 5 + 20 + 4 + 3 + 3 = 35 minutes.
4. Field 8, line 115. The teaching and respond schedules now also fit 25 minutes. Retrieval, the named practice, equipment handling and closure each have time.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-3-to-5:2": {"docs/courses/physical-education-grades-3-to-5/s02.md": "e95c4d04c1aae294"}} -->
