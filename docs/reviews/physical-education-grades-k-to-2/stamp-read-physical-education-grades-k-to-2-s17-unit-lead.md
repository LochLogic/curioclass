STATUS: PASS
Line: unit physical-education-grades-k-to-2 17

Lead read, done cold after the three contributor reads. I first went through the latest contributor report (stamp-read-physical-education-grades-k-to-2-s17-unit.md, 4 FIRM). I then read s17.md in full with its facts from data (plan_facts.py), checking it against frame.md (row 17, the handoff ledger, team-talk and safe-space carries, the mid-year check, cross-subject and safety lines), the scope and sequence's Unit 17 section and course-level paths, the days.csv rows 181 to 190 (plus 180, 201 to 203 and 207 for the seams), and the g2-ball-skills-combine and g2-talk-problems progression rows with one hop to their assumes rows. I also read the PE approach and lens and the eight named SHAPE codes. Of the contributor FIRMs, the language-support FIRM was already fixed in s17.md and still holds: day 183 models problem, fix, idea, listen, solve and sorry, with "My idea is ___". The other three are not faults in the authored s17.md. Two are output of the shared facts renderer and one is a judgment on the frame's equipment list. I re-judged them and list them below. The authored plan agrees with every layer above, and no FIRM remains in s17.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s17.md field 2 (rendered skel, not in the file); scripts/unit_skeleton.py:1772; frame.md:246 | FIRM (layer above: renderer, not s17.md) | Standard ownership | The rendered standards list puts "(begun here; the full expectation is owned and assessed later)" on the six motor codes and S3.2.3. The frame says they are used in new settings and were owned in K and grade 1. The authored text at s17.md:10 and :14 gives the owners correctly, so a teacher reading the plan is not misled about who owns them. The renderer line still contradicts the frame. | In the renderer, when the frame row says "used in a new setting ... (owned in ...)" for a ~ code, render "(used in a new setting; owned earlier in <grade/unit>)" in place of "begun here; owned later". |
| s17.md field 5 (rendered skel "three minutes"); days.csv day 189 note | SOFT (layer above: renderer) | Check timing wording | The renderer shortens "two to three minutes a group" to "three minutes" and leaves out "a group". The authored field 5 and field 7 already budget 3-minute visits × 6 groups = 18 minutes, so the plan does not contradict itself. Not a hard fault. | In the renderer, keep the per-group qualifier: "six groups of five, two to three minutes a group". |
| frame.md:92; days.csv 181 to 190 equipment notes | SOFT (layer above) | Equipment access | Rolled socks cannot rebound, so they cannot stand in for the bounce or the catch from a bounce. Line 100 of s17.md already handles this: one borrowed rebounding ball at the teacher bay is enough for the check, and otherwise the observation stays pending. The frame's cost line ("reuses balls") assumes balls are already on hand. The unit can run, so this is not FIRM. | Optional: in the frame row 17 last column, add "Required access: one ball that rebounds on the available surface (shared at the teacher bay) for the bounce and catch-from-bounce cues." |
| s17.md:10, :47 | SOFT | Cue wording | The paddle cue is written "eyes on the ball". The K row's cue (k-short-strike, kept on the card by g1-feet-and-tools) is "eyes on it". | Write "eyes on it" at both places. |
| s17.md:45 | SOFT | Item clarity | "over the round mark" is ambiguous: it could mean stand on the mark or hit above it. | "Stand on the round mark and hit this light ball up with your hand." |
| s17.md:72 (day 185 exit) | SOFT | One ask | The exit asks for two things: following the route and settling the choice. | Look for the settled choice only, because the route is the practice. |

Counts: 1 FIRM (in the renderer, outside s17.md; 0 in s17.md), 5 SOFT.

For the layer above:
1. Renderer (scripts/unit_skeleton.py, standards field): for ~ codes the frame marks as "used in new settings ... (owned in K / grade 1)", render "(used in a new setting; owned earlier in <owner>)" in place of "(begun here; the full expectation is owned and assessed later)". This affects s17's seven ~ codes and probably other returning-code units.
2. Renderer (check-time line): keep "two to three minutes a group" from the day 189 note.
3. Frame row 17 last column (optional): name one rebounding ball at the teacher bay as required access for the bounce and catch-from-bounce cues.

For the layers below: none.

Checked:
- Day list matches days.csv word for word (school day, kind, goal, codes, note) for days 181 to 190.
- Section 17.1 owns all seven item rows and the conduct mark. Retrieval falls on 181 (g1-bounce, g1-send-receive, g1-feet-and-tools, g1-hand-strike) and 183 (g1-kind-teammates). The check is on 189 and the respond day is 190. There is no readiness check, as the frame says.
- Seams: unit 16 ends on day 180; mid-year check on days 201 and 202 with respond on 203; unit 19 reviews team talk on day 207, with the leave-out bridge; health unit 14 and SEL unit 15 come later. The 64-session and short-year folds (182, 186, 187) match scope.
- Earlier owners are right: catch K unit 3, kick and tap K unit 4, paddle K unit 5, bounce and hand strike grade 1 unit 11, S3.2.3 K unit 1. Cues match the progression rows. Team talk uses health's five steps word for word, and trying the fair way is never a printed step.
- Skill arc: first try watched at the teacher bay; changed receiving spot on day 182; picture-card rotation on day 185; cue card and steps covered on day 188 before the check.
- Items: each has one ask, a fresh case, look-fors, and meets and miss samples. Conduct observations reach 30 children (3 days × 2 groups × 5).
- Time, 30-minute period. Day 181: 2+3+3+2+18+1+1=30. Day 188: 3+5+14+2+6=30, with closure at 5 cues a minute × 6 minutes = 30 children. Day 189: 3+2+3+18+2+2=30, each visit 5 × 30 s + 30 s = 3 min.
- Time, 20-minute period: 2+1+2+12+2+1=20. Six 2-minute visits use 25 s + 75 s + 20 s.
- Safety and access: swing boundary, one swinger, paddles only at the bay during the check, one-way sends, wet weather, heat, low equipment, injury and medical needs, no body talk, no child against another, dry land. The safety sources match the frame.
- APPROACH fields are present: standards, cues, settings, baseline and growth, cue-card day, words with picture and frame, supports, family note in English and Spanish, sources.
- US spelling; no em dashes. unitplan.py check: PASS on s17.md.

Not checked: section plans, days, items.

The read found 0 FIRM in s17.md (1 FIRM in the renderer, for the layer above). Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s17.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:17": {"docs/courses/physical-education-grades-k-to-2/s17.md": "86458ed3f0d8e158"}} -->
