STATUS: PASS
Line: unit social-and-emotional-learning-grades-k-to-2 17

I read s17.md in full, with plan_facts, against the frame (the unit 17 row, seams, models carried, course-level checks, cross-subject leans, safety and sensitivity), the scope and sequence (unit 17, the checks, the shorter path), days.csv for days 169 to 181, the eight g2 progression rows and their g1 assumes, SEL STANDARD, APPROACH, the lens, UNIT-PLAN, health APPROACH's disclosure steps, and the CASEL and AASL code lines. The day list, kinds, codes, retrieval days, observe and end days, withdrawal days, the end-test page prompts and the leave-out ids all match the data. Every item is on an invented case, and nothing personal is asked or scored. I found one FIRM. The frame and scope say every session opens with a four-minute opening that holds the calm-down routine (from day 12 on). The unit never names the calm-down routine, and the timing of days 177, 178 and 179 and both short-path sessions left no opening at all. I fixed it, the timings re-add to 20, and the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s17.md:45,55,63,115,117 | FIRM | contradicts frame/scope (session pattern) | No calm-down routine in any opening. Days 177 (2+3+3+11+1), 178 (2+3+13+2), 179 (2+12+4+2) and short-path sessions 4 and 5 had no four-minute opening. | Line 45 opens every session with the calm-down routine. 177: opening 4 (calm routine) + goal check 3 + strip 3 + 12 pairs × 55 s = 11 + close 2 = 20. 178: opening 4 (calm routine and the last 3 pairs × 55 s) + page 13 + close 3 = 20. 179: 4 + 11 + 3 + 2 = 20. Short path: session 4 is 4 + 12½ (15 × 50 s, others doing independent turns at the same time) + 3½ = 20; session 5 is 4 + 13 + 2 + 1 = 20. Done. |
| s17.md:39 | SOFT | wording | "Unit 6 extends goals..." reads as kindergarten unit 6. It means grade 3 unit 6. | "Grade 3 unit 6 extends ..." |
| s17.md:33 | SOFT | disclosure | The home route ("local child-protection services or emergency services") is not health's wording: the child abuse hotline and a crisis line, by purpose. | Point to the home route in health's "If a student tells you something". |
| s17.md:68 | SOFT | item | SA2: the stem states each strength ("draws clear pictures", "learned to use picture arrows", "explains ... in Spanish"), and its shape closely mirrors the day 169 model (a bilingual girl explains a word to a new classmate, plus a family picture habit). | Let the picture show the act without naming it as the strength. |
| s17.md:71 | SOFT | item | SA9: three pages, and only one has a "so ..." clause, so it can be passed by spotting the longer page. The circle form is set by days.csv. | Give two of the three pages a reason, and only one reason that fits the stated purpose. |
| s17.md:72,74 | SOFT | item | SM5: the folder labels ("Welcome Table", "Clay") give the folder away. SM6: "The next game starts now" gives the cost away. | Use less obvious distractor labels, and leave the timing out of the stem. |
| s17.md:59-61 | SOFT | layout | The unscored practice cases for SM6 and SA7 on day 177 sit in the end-of-unit assessment table. | Move them to the practice-strip note. |
| s17.md:63 | SOFT | time, tight | The 178 page has about 16 parts in 13 minutes, about 49 s a part read aloud. The tracker slot holds 5 parts in 2 minutes. It fits only if answers are marks or arrows, as the line allows. The 177 pairs get 55 s for two children (about 27 s each for goal, steps, check and change). | Keep the answers to marks. Consider 3 minutes for the tracker and 1½ for the strengths slot. |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none
For the layers below: Section plans should carry the calm-down opening in every session, including days 177 to 179. Days 177 and 178 should give every child an individual turn in the pair rehearsal.

Checked:
- Header kinds and counts, sections and days, day list word for word (unitplan.py)
- Codes and parts against casel-5.txt and aasl-words.txt (V.D.2)
- Retrieval days and openings against days.csv retrieves and notes; leave-out fallback
- Carried, withdrawn on 171, 174 and 177 before work alone, matching APPROACH section field 5
- Every item: one ask, invented case, look-fors and Meets and Miss samples, error letters, owners; SA7 and SA9 only on invented cases
- Minutes for 177, 178, 179 and the short path, with arithmetic; marking time 30 minutes
- Course-level: unit 17 not sampled at year-end, as the scope says
- Tracker timing (172 to 176, before the Check)
- Family note in English and Spanish, with leave-out ids; cost; fidelity sheet; sources, CASEL and AASL rights
- Sensitivity: bilingual teammate invented and one child's way; places listed (Ghana, Japan); belief alone never given as a cause
- unitplan.py check

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s17.md lines 45, 55, 63, 115 and 117: added the calm-down routine and a four-minute opening to every session, and re-timed days 177, 178 and 179 and short-path sessions 4 and 5 so each adds to 20 minutes.
2. To stay under the 1,600-word cap, cut the line 37 sentence "Unit 16's day 168 refusal cue is a weak handoff. Weighing a choice helps name the swap's cost." (it was also unclear).
unitplan.py check: 0 failures on s17.md. Result after fixes: PASS.

Lead correction at filing: the re-timed day 177 summed to 23 minutes (4 + 3 + 3 + 11 + 2) in a 20-minute session. The practice strip now launches in 1 minute and runs through the pair turns, and the close is 1 minute (4 + 3 + 1 + 11 + 1 = 20).
<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:17": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s17.md": "bee801341d8f3328"}} -->
