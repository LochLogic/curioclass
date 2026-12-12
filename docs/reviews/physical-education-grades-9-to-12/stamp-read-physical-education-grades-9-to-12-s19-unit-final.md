STATUS: FAIL
Line: unit physical-education-grades-9-to-12 19

I read s19.md in full, both as written and through plan_facts.py. I judged it against: the frame (the unit 19 row, Assessment, Readiness and retrieval, Space and equipment, Required access, Safety read, Seams, Handed on, Models carried, and the grade 12 mid-year and year-end check rows); the scope's unit 19 section, course-level checks and shorter path; days.csv days 240 to 254 plus 278 to 280 and 308 to 309; the progression rows g12-lifelong-skills and g12-fitness-technique and the rows they assume (g11-chosen-activity-skills, g11-training-form); and the context pages. The plan agrees with the layers above on all of these: day span, kinds, codes, readiness and retrieval days, baseline cue, check and respond days, conduct (S3.12.4 review recorded on 244), the product cycle (draft 243, feedback, revision 245, scored 252), the cue card withdrawn on 251, safety, and the shorter path. The minutes add up on every day. One FIRM: field 4 carried its own version of unit 20's readiness check for day 254 (a stage-crew item set). It contradicted the different item set that s20.md field 4 gives for the same ten minutes, so two plans in the same layer disagreed. Fixed in s19.md. Verdict after the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s19.md:48 (was 48 to 54) | FIRM | plans in the same layer contradict each other | The "For unit 20" paragraph and table gave unit 20's day 254 readiness items (stage crew) and a 255 repair. s20.md field 4, which owns that check (UNIT-PLAN field 4), gives different items (walking week, seven-day schedule, bird walks) and a different repair. A teacher on day 254 gets two item sets. | Replaced the paragraph and table with: "On 254 the last ten minutes give unit 20's readiness check, only to students without grade 11. Its items, keys and the repair on 255 are in s20.md field 4. Others file their session and reflect." (done) |
| s19.md:14 | SOFT | content choice | The S1.12.1 case is a basketball defensive slide with no opponent. By SHAPE's 2014 glossary, lifetime activities are outdoor pursuits, individual-performance activities, aquatics, net/wall games and target games, so invasion games are left out (from memory, source to check). The four-option menu also leaves out the activity the student chose in grade 11 (volleyball, target golf, disc, badminton), and field 4's retrieval expects that activity ("joining forearms"). | Make the S1.12.1 case a net or target skill from unit 3 or 13 (for example the forearm pass, "platform, angle, legs lift"), or let the student keep their grade 11 activity with its own two-part cue sheet. |
| s19.md:15 | SOFT | content choice | Mirror Gate is a Curio Class game invented for this unit. It does not clearly count as an activity "the student will keep after school" (frame unit 19 row). | Offer a unit 4 backyard game (disc, bean-bag toss, badminton) as the S1.12.2 option. |
| s19.md:38 | SOFT | wording | The label "Start-of-year check:" is reserved for unit 1 (UNIT-PLAN field 4). Here the check is placed correctly (day 241, lead call 14) but labeled as unit 1's. | "Given: day 241, last ten minutes after the hook, only without grade 11 (lead call 14)." |
| s19.md:44 | SOFT | item kind | The R3 prompt says "describe" but the Meets column describes a performance. | Make the prompt "Show a safe static stretch after a warm walk" or make the Meets a description. |
| s19.md:69 | SOFT | reuse | Day 253 reverses the lane side, so the item becomes guarding to the right: the same case the 241 hook demonstrates ("step right as though guarding an open lane"). | Give day 253 a different start, such as a diagonal lane or a different signal, rather than the hook's side. |
| s19.md:63, 222 | SOFT | thin evidence | The designed session's strength part is two shallow body-weight bends. That is thin evidence of S1.12.6 "strength and muscle endurance training" form. | Allow a short set (for example 6 to 8 controlled bends or band rows) in the design and sample two of them in the watch. |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none (days.csv writes grade 12 S1 codes without "~" on teaching days while the frame says "None owned". The generated field 2 lines and day 252's marking note handle this, so no change is asked).

For the layers below: none (no u19 section file exists).

Checked:
- Day list matches days.csv word for word (gate PASS). Header kinds are understanding 3, fluency 1, application 7, check 2, respond 1. Weeks are 1 to 6.
- Retrieval on 242 for g11-chosen-activity-skills and g11-training-form. The no-grade-11 readiness check sits in day 241's last ten minutes (3 x 3 + 1 = 10). The reteach is warm-up plus the first five focus minutes on 242. Rule 6 holds.
- Skill arc: first tries watched (241, 247). Cards withdrawn on 251, before the check. Baseline cue (the first movement part) repeated as the skill task.
- Items 1 to 10: each has one ask, look-fors and a Meets and Misses sample, uses a new start or signal, and is assessed only after teaching. The knowledge task is the revised sheet from 245, so the scored work was made on an earlier day.
- Map key checked: tent ahead and cart right, with the map showing tent left and cart up, needs a clockwise quarter turn. Pulse and stretch facts follow units 1 and 7.
- Time: regular day 2+3+5+29+2+2+2 = 45. Days 241 and 254: 1+3+5+21+2+2+1+10 = 45. Days 248 and 249 focus: 2+7+6+1+7+6 = 29. Check watch per group: 90+120+15+60+15 = 300 s, and 3 x 5 = 15 minutes. 35-minute versions: 4+4+4+15+3+2+3 = 35 and 1+2+3+15+2+1+1+10 = 35. Moderate to vigorous activity at least 23 of 45 minutes.
- Safety: no maximal lift, body weight and inspected bands, mats or a standing option, wet-weather and bare-room versions, heat and water, injury roles, counselor, disclosure steps, changing policy, recording privacy. Cost $0, as the frame says.
- APPROACH fields present: ids in our own words, cues, settings, outcome checks, movement words with a sentence frame, family note in English and Spanish, sources.
- Shorter path: 246, 249 and 250 dropped; 246 and 249 folded; matches the scope.
- unitplan.py check: PASS on s19.md before and after the fix.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s19.md field 4: unit 20's duplicate readiness table and repair replaced with a pointer to s20.md field 4 (line 48).
unitplan.py check: 0 failures on s19.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:19": {"docs/courses/physical-education-grades-9-to-12/s19.md": "91848b5daf7563d0"}} -->
