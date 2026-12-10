STATUS: FAIL
Line: unit health-grades-3-to-5 9

I read docs/courses/health-grades-3-to-5/s09.md in full along with its plan_facts view. I judged it against the frame row for unit 9 and every frame line that names unit 9 (conditions and vaccine controls, the doing-indicator evidence for NHES.S1.5.4, the sensitivity read, the carried cards and the mid-year check). I also checked the scope section and course-level checks, the days.csv rows for days 35 to 39, the four owned progression rows and their assumes/hands_on links, the health APPROACH, the lens and the AGENTS.md read rules. The plan matches the layers above on all of these: day span, section, kinds, codes, behavior outcomes, retrieval days, card hold and withdrawal, self-check days, seams and later uses (days 42, 44, 59, 68, 72, 73, 81). The day list matches days.csv word for word. Every exit and check item is taught before it is assessed, and each teacher-judged item has look-fors and two sample answers. The day minutes add up. One FIRM was found: field 8 said to use pictures of "medical devices", which contradicts the frame's conditions control ("Pictures only of inhalers and injectors"). It is fixed. Verdict as found: FAIL on one FIRM. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/health-grades-3-to-5/s09.md:128 | FIRM | safety control contradicts frame | "Use pictures of food, gear and medical devices." The frame's unit 9 control says "Pictures only of inhalers and injectors." | Replace with "Use pictures of food and gear; condition pictures show only inhalers and injectors." (done) |
| s09.md:51 | SOFT | stem gives away | Item 1B names "A supervised open-air area is available" and 1D names the fountain beside the creek, so the stem points to the answer; only the "why" is a real test. | Drop the open-air sentence from 1B, or ask only for the why. |
| s09.md:52 | SOFT | stem gives away | Item 2 says "head injury", which cues the helmet. | "What gear step would make a bad fall less harmful, and why?" |
| s09.md:55 | SOFT | stem gives away | Item 5 says "Eli is about to eat", which gives the "when" of handwashing. | Optional: "Eli comes in from handling shared equipment and lunch is next." |
| s09.md:25 | SOFT | wording | "Return Unit 3's help-steps card on day 36": the card's first use in this unit is day 37 (g4-s-decide-with-help). Day 36's link through find-resources is defensible. | Optional: say "day 36 (where to go list) and day 37 (pick a helper)". |
| s09.md:136-138 | SOFT | family note | English says "an imaginary child" and Spanish says "un personaje". Neither names where a family can find help (APPROACH: "Every unit names where students and families can find help"); field 8 names the teacher or counselor only for students. | Add "School staff, such as the nurse or counselor, can help." with its Spanish. |
| s09.md:132 | SOFT | words | The progression words "compare", "result", "help", "team", "allergy", "asthma" and "diabetes" are used but are not in the taught-word list. | Optional: swap one listed word for "compare". |

Counts: 1 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: section plan u09 should use the same picture limit (inhalers and injectors only, no real devices) for the day 36 panels, including the blood sugar check panel.

Checked:
- Day list against days.csv for days 35 to 39: all six columns match exactly (script compare).
- Kinds, codes, skills, retrieval rows and days, the assess day, self-check cards on days 37 and 38, the decision-steps card hold on day 38 and its withdrawal for the last case, sensitivity flag day 36.
- Frame row: "Out" limits (how vaccines work in the body, treatment), conditions and vaccine controls, NHES.S1.5.4 evidence (written case on day 36, revised day 37, routine record added, carried to day 39 and the mid-year check).
- Later uses against days.csv: 42, 44, 59, 68, 72, 73 and 81.
- NHES and HECAT ids and wording against the standards files.
- Facts and sources: spread routes, handwashing (20 seconds), cleaner air, chilling, water, vaccines, sleep, helmet fit, screening, loud sounds. Each is dated or marked undated, and each has a facts-in-use item. No web fetch was needed.
- Time: days 35 to 39 each total 30. Day 36: 30 demonstrations x 20 s = 10 min inside 13. Day 39: 27 working minutes for 8 sitting items.
- APPROACH fields: standards, behavior outcomes, three objectives, one skill with steps, dated facts, scenarios, teacher-judged check with facts-in-use and valuing, marking and response, tools, bilingual family note, sources, eight words, frames for each step.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s09.md line 128 (field 8): "Use pictures of food, gear and medical devices." became "Use pictures of food and gear; condition pictures show only inhalers and injectors." A longer first wording pushed the field over the 1,600-word cap, so it was shortened.
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:health-grades-3-to-5:9": {"docs/courses/health-grades-3-to-5/s09.md": "6a861228f551ddad"}} -->
