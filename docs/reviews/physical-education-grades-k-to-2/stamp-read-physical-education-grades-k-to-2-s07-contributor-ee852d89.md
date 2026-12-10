STATUS: FAIL
Line: unit physical-education-grades-k-to-2 7

I read Unit 7, Moving and feeling, with its rendered facts, the K to 2 frame and scope and sequence, the ten day records, the relevant progression rows and the four named standards. The day list matched word for word. As found, two assessment directions and the short-period schedule needed repair. The unit plan now addresses all three. Two statements that the shared renderer adds to field 2 still contradict the frame.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s07.md:14, rendered field 2 | FIRM | Indicator ownership | The rendered facts say ~SHAPE.S1.2.2 and ~SHAPE.S3.2.3 begin here and are owned later. The frame assigns both to Unit 1 (line 230), and Unit 7 samples them in review (line 236). | Render both as “review of an indicator owned in Unit 1.” Resolve the owner before labeling a tilde code. |
| s07.md:8, rendered field 2 | FIRM | Carried model | The rendered facts say the frame names no model. Its cue-words row says “Every later unit” (frame.md:217), and its Unit 7 row calls for the Unit 1 landing cue. | Include `cue-words` as carried from Unit 1 when rendering Unit 7. |
| s07.md:78 | FIRM | Short-period timing | The scope keeps all days in 20- to 25-minute periods. The six visits alone took 18 minutes. Adding the required two-minute warm-up and two-minute cool-down gives 22 minutes before the opening or any extra response time. Day 80 likewise reserved 22 minutes for rotations and individual practice before opening or closing. | Give both days a 20-minute schedule that keeps all six groups and the closure. Put extra minutes in individual responses or practice when 25 are available. |
| s07.md:41 | FIRM | Prompt and scoring | “What movement activity would you put in a puppet show to show a feeling?” could be fully answered with an activity alone. The day 79 goal and the key also require the feeling. | Ask for one move paired with the feeling it shows. Give partial credit for either half alone and align error A with that rule. |
| s07.md:62 | FIRM | Day 75 scoring | The exit asks how the chosen move helps, but the guide used the same expressive-walk example on days 71 and 75. It gave the teacher no way to distinguish the complete day 75 response from a move that only showed a feeling. | Give day 75 its own look-fors and two samples, one linking the move to a benefit and one showing only the expressive choice. |
| s07.md:3 | SOFT | Calendar wording | “About 2 a week” understates the schedule across 32 weeks. The span and school-day numbers are correct. | Say “two or three sessions a week, averaging 2.5.” |
| s07.md:45 | SOFT | Conduct example | “Makes room in silence” can also describe a child who signed a complete reply. The next sentence already accepts signing. | Say “makes room without asking or replying” for the partial example. |

Counts: 5 FIRM, 2 SOFT.

For the layer above: The lead should correct the shared facts renderer in two places. For Unit 7, identify both tilde indicators as reviews owned in Unit 1, and carry `cue-words` from the frame's “Every later unit” entry. The frame, scope, day records and progression already supply the evidence.

For the layers below: none

Checked:

- Verified section 7.1, days 71 to 80, school days 142 to 160, day kinds, skill and code assignments. All ten day-list rows matched the six displayed CSV fields exactly. Retrieved rows fall on days 71, 73 and 76. The 64-session path folds practice into day 77 and retains the unsigned picture wall.
- Traced `k-express-feel` to `g1-together-favorites` on day 154. Kindergarten's year-end check is on days 68 and 69, with response on day 70. Unit 7 assesses its two S4 indicators on day 79 and responds on day 80.
- Checked teacher observation of first tries, changes of animal and tempo, the day 75 routine from memory, the soft-landing baseline and repeat, the single practice conduct mark, the eight teaching-day exits and the three unaided assessment prompts. Checked samples, accommodations, family notes and source attributions against the unit fields and PE guidance.
- Checked scarf and swing clearance, one-way sending, soft-surface landings, heat and water breaks, wet-weather and empty-room alternatives, injury roles, privacy and the counselor referral. All activities are on dry land.
- Verified the standard day 79 schedule: 3 + 3 + 18 + 3 + 3 = 30 minutes, with five 30-second observations and a 30-second change per group. The short version is 1 + 2 + 13.5 + 1.5 + 2 = 20. The short respond day is 1 + 2 + 12 + 3 + 2 = 20.
- The checker printed `PASS docs/courses/physical-education-grades-k-to-2/s07.md` before and after the fixes. It printed no Unit 7 section-file findings. A fresh facts render still showed the two field 2 discrepancies.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:

1. Field 7 now gives both the check and the respond day a 20-minute schedule and accounts for the five extra minutes in a 25-minute period. Field 5 keeps every child's responses individual.
2. Field 5 item 1 now explicitly asks for the move and the feeling. Field 6 error A covers either missing half.
3. Field 5's day 75 guide now shows a complete answer and a partial answer against that day's goal.

unitplan.py check: 0 failures on s07.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:physical-education-grades-k-to-2:7": {"docs/courses/physical-education-grades-k-to-2/s07.md": "ee852d892bcc3307"}} -->
