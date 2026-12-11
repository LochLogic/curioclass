STATUS: PASS
Line: unit physical-education-grades-3-to-5 12

This was a lead read of unit 12, "Volley, bump and serve" (days 113 to 122). I read the latest contributor report first and listed its 5 FIRMs. Then I read the unit against the frame row and seams, the scope section, the course-level checks and the shorter path, the days.csv rows for days 111 to 123, 188 and 189, the two owned progression rows and their one-hop neighbors, the four named standards, and the PE APPROACH. As found, the unit had 2 FIRMs. Day 113 taught "open both hands apart." The frame's cue and the verbatim day list say "hands together," so the plan contradicted its own day list and the frame. The day 120 time note also sent day 117's folded practice into day 120's stations, which contradicts the 64-session paragraph and the scope's next-practice-day rule. Both are now fixed. The contributor's serve-scoring and 64-session-opener FIRMs had already been fixed and still hold. Its two generated-field FIRMs (the field 2 model line and the field 8 supply-day list) come from scripts/unit_skeleton.py, so they are generator notes, not faults in the unit. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:8 | FIRM | Cue contradicts layers above | Day 113 said "open both hands apart above the forehead." The frame cue and the day list say "hands together," and the progression says "hands open and apart." Read side by side with the day list, a teacher gets two opposite hand cues. | Changed to "hands together above the forehead but open and apart, never clasped, with a small window between the thumbs, push up with the finger pads. That is the frame's 'hands together.'" This is the correct set shape, and it reconciles the frame, the progression and error B. |
| s12.md:76 | FIRM | Self-contradiction, shorter path | "In a year ten school days short, use the ten station minutes for day 117's folded practice." Line 78 and the scope fold day 117 into day 118 and day 119 into day 120. | Replaced with "On the 64-session path, the ten station minutes open with day 119's folded challenge (below)." |
| s12.md:50 | SOFT | Day 115 exit | Day 115 practices both the volley and the bump, but the exit samples only the volley. | "Return the next two feeds to your partner," with one high feed and one low feed, noting each contact. |
| s12.md:39 | SOFT | Item 4 wording | "says 'set' for the first height and 'bump' for the second" is ambiguous because the pictures come in varying order. | "says 'set' (or 'volley') for the ball above the forehead and 'bump' for the ball below the waist." |
| s12.md:39, 80 | SOFT | Item 4 giveaway | Only two height pictures are used. Children waiting in the same group of five can hear earlier answers. | Ask the picture questions out of the group's hearing, or vary the pair of pictures within the group. |
| s12.md:53 | SOFT | Day 118 exit | The goal is choosing the hit in play, but the exit is picture recognition only. | Add a movement exit: play one unannounced feed and name the hit. |
| s12.md:64 | SOFT | Error B wording | "Joins hands overhead" sits close to the frame's "hands together" cue. | "Clasps or interlocks the hands overhead." |
| s12.md:82 | SOFT | Time, tight | In the 25-minute day 121, each group gets 3 minutes (180 s). Five movement turns at 25 s each take 125 s. That leaves 55 s for ten picture answers plus retrieval and changeover. It fits only if each picture answer takes about 3 s. | Flash both pictures to each child in a single 5 s turn, or move the picture task to the day 122 opener for any child not reached. |
| s12.md:84 | SOFT | Respond day, private sheet | days.csv says each child marks the check on their own private skill sheet. "3 to enter the marks privately" reads as the teacher's task. | "3 for each child to mark the check on their private skill sheet." |

Counts: 2 FIRM, 7 SOFT.

For the layer above: frame.md:294 (unit 12 cues) and days.csv day 113 goal: change "get under it, hands together, push up" to "get under it, hands together but open (a window), push up". That matches the progression's "hands open and apart above the forehead" and does not read as the clasped error. This is not a FIRM against the unit, because the plan now reconciles the two wordings. Generator notes for scripts/unit_skeleton.py: field 2 renders "the frame names no model for this unit," but frame.md (the Models carried table, about line 268) carries `cue-words` into unit 12. Field 8 lists only day 116 as naming supplies, but the notes on days 113 to 122 all name 15 light trainer balls and a net or rope.

For the layers below: none.

Checked:
- The day list matches days.csv word for word. Days 113 to 122, school days 226 to 244, weeks 14 to 17, section 12.1, kinds 3/3/2/1/1, skills, codes and assess placement all match the frame and scope.
- Retrieval on day 113 (g3-throw-roll-catch) and day 116 (g3-strike-tools). No readiness check is placed. The mid-year check carries the unit unscored (day 123's row agrees). Day 143 samples S1.5.13 to S1.5.15, and day 188 retrieves both rows for unit 19 and g5-net-wall-skills.
- Skill arc: first tries watched by the teacher (113, 114, 116), alone, then wall, then partner, then changing heights and a cooperative volley. The cue card goes away on day 118, before the closure watch and the check. Net-game rallies are left to grade 5.
- The five check items each have one ask, look-fors, a meets sample and lettered miss samples. Each is taught before it is checked. Volleys and bumps are marked apart, the serve is carried from day 120, the knowledge task is scored separately, and conduct is marked once.
- Time: day 120 is 4+4+10+2+15 = 35 min, and 30 children x 30 s = 15 min. Day 121 is 4+4+24+2+1 = 35 min, and 6 groups x 4 min, with 5 x 40 s leaving 40 s per group. Day 122 is 4+5+20+3+3 = 35 min. The 25-minute versions add up (3+2+2+18).
- 64-session path: days 115, 117 and 119 are dropped and fold into 116, 118 and 120 respectively, per the scope.
- Safety: light balls, one serving direction, swing space, stable supports, retrieval on the signal, boundaries, wet and warm weather, allergies for balloons, medical guidance, and private grouping. The safety source is marked "to check." The plan has the empty-room path, the APPROACH fields, and the family note in English and Spanish.
- Standards paraphrases match shape-pe-2024.txt. unitplan.py check: PASS on s12.md, with no u12 lines.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s12.md:8, day 113 set cue: now "hands together above the forehead but open and apart, never clasped, with a small window between the thumbs," tied to the frame's wording.
2. s12.md:76, day 120 short-path sentence: now sends day 119's folded challenge into the station minutes, matching line 78 and the scope.
Contributor FIRMs: serve scoring (line 38) and 64-session openers (line 78) were already fixed and still hold. Field 2 and field 8 are generator notes (unit_skeleton.py), not unit faults.
unitplan.py check: 0 failures on s12.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:12": {"docs/courses/physical-education-grades-3-to-5/s12.md": "d864fff914ffe56f"}} -->
