STATUS: PASS
Line: unit social-studies-grade-2 01 (trusted final read)

Read docs/courses/social-studies-grade-2/s01.md in full against the frame's unit 1 row, seams, models and check 1, the scope and sequence unit 1 section and course-level checks, days.csv days 1 to 16 (and 46), the progression rows ss2-map-parts, ss2-projections, ss2-make-map, ss2-source-maker with their grade 1 assumes, and the named standards. Day span, sections, kinds, goals, codes, assessed day 15, readiness on day 1, respond day 16 and the California and Tennessee candidates all agree with the layers above; projection facts, scale arithmetic and exit keys are right. As found, the Goal map contradicted the exit table on five days (picnic spot vs lookout tower, island vs lake, photograph vs map, a graph mark vs planning a map, one mark vs two), a self-contradiction: one FIRM, fixed. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s01.md:108,113,115,117,120 | FIRM | self-contradiction | Goal map exit shapes for days 1, 6, 8, 10 and 13 describe a different exit from the exit table (lookout tower vs picnic spot; credit card for a map vs Room Photograph A; token on checkable statement vs circle the maker only; lake vs island; planning a map vs adding a graph mark) | Rewrote the five Exit shape cells to match the exit table (done) |
| s01.md:62,63 | SOFT | item design | Day 15 items 1 and 2 each carry several asks (four parts, a distance, two examples; identify, explain, choose, reason, limitation); DEFAULTS says three asks are three items | Split item 1 into its parts and item 2 into identify / choose-with-reason in the section plan's items, scored part by part as field 5 already says |
| s01.md:80,161 | SOFT | minutes | "twenty-minute task block" and field 7's 20+5+5 disagree with days.csv check_min for day 15 (set-up 3, tasks 22, hear 5, collect 3) | Say "22-minute task block, after 3 minutes set-up" and collect 3 |
| s01.md:62 | SOFT | minutes | Item 1 in eight independent minutes for about 30 grade 2 children who read little is tight if answers are spoken | Name pointing and labels as the default response mode for item 1; spoken parts from the rotating group |
| s01.md:99 | SOFT | exit | Day 12 exit writes five labels, beyond the field 5 rule of one mark in the final two minutes | Keep one or two labels in the exit; the full labeled map is the collected work |
| s01.md:31 | SOFT | carried | Returns does not name course check 1 (day 46), which re-asks map parts and the maker | Add "Check 1, day 46, re-asks the four parts and the maker and date" |
| s01.md:66 | SOFT | wording | "Name the publisher" starts with a capital mid-sentence | Lower-case "name" |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none
For the layers below: day 15 item split and minutes (22-minute block per days.csv check_min) to be carried in u01-4.md and items; day 12 exit length.

Checked:
- Day span 1 to 16, school days 2 to 24, sections 1.1 to 1.4, kinds (9, 5, 1, 1), goals and codes per day against days.csv; day list table matches data
- Readiness on day 1 only (31 minutes of 30 to 40), retrieval tasks, respond day 16 (30 minutes)
- Compelling question honest with more than one defensible answer; supporting questions
- Exit keys: compass (north right, stage left = south), scale (5 x 2 = 10; 2 x 3 = 6; 3 x 4 = 12), Mercator and Peters claims, rhumb-line limit
- Standards text for MA.2.T1.1 to T1.3, D2.Geo.1, D2.His.11, D3.2; check-set decisions (California 2.2.2 day 12, Tennessee 2.10)
- Sources: Boulder 1904 and Colton Vermont 1855 left as "to check" with transcription step; sensitivity line present
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md Goal map (field 5): Exit shape for days 1, 6, 8, 10 and 13 rewritten to match the exit table.
unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-2:1": {"docs/courses/social-studies-grade-2/s01.md": "44a21dc546adc09a"}} -->
