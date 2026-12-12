STATUS: FAIL
Line: unit physical-education-grades-9-to-12 11

Read s11.md in full with its facts from data (plan_facts.py), against the frame's unit 11 row and the water safety, readiness, space, supports and safety read lines; the scope's unit 11 section, shorter path tables, the shorter period and course-level checks; days.csv days 133 to 160; the progression rows g10-water and g8-water (with grade 6 to 8 days 268 to 274 opened to confirm the retrieval and repair day); SHAPE.S1.12.9, S2.12.17, S3.12.3, S1.8.20 and S2.8.22; and the PE STANDARD, APPROACH, lens, DEFAULTS and UNIT-PLAN fields. As found, the unit fits the layers above: the day list, kinds, codes, readiness on day 134, the single check day 140 with the reach mark carried from day 139, the respond day 141, dry land only, and the 64-session drop of 138 into 139 all match. The cue card is withdrawn before the day 139 stations. Each new skill is first tried with the teacher watching. Every item has look-fors and a meets and a miss sample, and the check-day rotation adds up to 45 minutes (4 + 6 + 30 + 3 + 2). The fact sources are named. One FIRM was found: the plan contradicted itself on day 135's readiness repair (five minutes of focus in field 4, three in U6, so U6's focus summed to 28). It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s11.md:154 | FIRM | self-contradiction, minutes | Field 4 puts the reteach in "five minutes of warm-up and the first five of focus" on 135; the U6 row said "three minutes", so focus summed to 3 + 1 + 24 = 28 and the active count used 3 | Changed to "five minutes of brisk travel ... : 5 + 1 + 24 = 30" and "+ 5 repair + 4 × 3.5 brisk = 26" (done) |
| s11.md:28 | SOFT | readiness item, two asks | Item 1 asks to draw the help and also what to do first | Keep one ask: "Draw how you would help, starting with your first step." |
| s11.md:54 | SOFT | check item, many asks, tight | Item 5 bundles first action, next move, boundary, three risks and two labeled sketches into 4 working minutes | Split the sketches into item 5b, or accept spoken phrases as the default |
| s11.md:29, 54 | SOFT | rule 4 closeness | Readiness item 2 and check item 5 share the same case shape (signaling beyond pole range, ring with line); item 5 adds current and cold | Change item 5's aid or distance (for example a throw bag beside a low bridge rail) |
| s11.md:133 | SOFT | exit, two asks | The 136 exit asks for the jacket fix and the difference between the floor motions | Move the motions question to U7 talk |
| s11.md:73, 75 | SOFT | goal map wording | Goal verbs "do", "calling", "acted", "checking" are not the verbs of the days.csv goals | Use "reach", "throw and call", "act out", "check" |
| s11.md:150 | SOFT | activity level | All four brisk stations are marching variants, so the moderate to vigorous count (16 minutes) leans on marching | Swap one station for a jog in place or jumping-jack variant, with a no-jump option on hard floors |
| s11.md:158 | SOFT | wording | "Send the card after the exit ticket" on 139 can be read as the cue card withdrawn that day | "Send the family water-safety card home after the exit ticket." |
| s11.md:41 | SOFT | tight timing | 30 seconds to put on, close, adjust and fit-test a jacket at the teacher station | The plan's own fallback (start during changeover) covers it; consider 35 seconds and a 20-second changeover |

Counts: 1 FIRM, 8 SOFT.

For the layer above: none
For the layers below: the section plan should keep the day 135 repair at five minutes of focus and name which jackets (two stations of five) are staged on 139; check that u11 days carry the 139 partner-fit observation as practice with feedback, since item 2 is scored from it.

Checked:
- Header, day span, kinds (U3 F1 A1 C1 R1), school days and weeks against days.csv and the scope
- Day list rendered from days.csv; codes per day; check day 140 and respond day 141
- Readiness on day 134 (g8-water, last used grade 8) with two items and a reteach on 135 per rule 6; retrieval of cold-water shock on 137 (grade 6 to 8 day 268 confirmed)
- Skill arc from teacher-watched first tries to scenes; cue card withdrawn on 139 before the check
- Items 1 to 6: one code each, assessed after teaching, look-fors and meets and miss samples, carried marks with written feedback and a retry
- Check-day minutes 45 and 35, with the moderate to vigorous share; marking and respond minutes
- Safety: dry land, gear inspection, one throw lane, no human targets, touch by permission, form option, hard floors, heat; fear or loss helper role; 18 and over
- Facts: reach while lying on the stomach, call first, throw beyond with the line held, jacket fit below the chin, cold shock gasp, hypothermia, face-up float; each with a named source
- APPROACH fields present; unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s11.md:154 (U6, day 135): the repair is set to five minutes, with the focus sum 5 + 1 + 24 = 30 and the active count 26.
unitplan.py check: 0 failures on s11.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:11": {"docs/courses/physical-education-grades-9-to-12/s11.md": "c393b8524202e423"}} -->
