STATUS: FAIL
Line: unit computer-science-grade-1 2

I read the stored and rendered Unit 2 plan against the frame, scope and sequence, day rows, progression and computer science requirements. As found, it was a starter with a correct six-day list but no usable checks or response plan. Eight faults were fixed in the unit file. One remains in the shared facts inserted into field 2: the rendered plan reproduces the four CSTA statements verbatim despite the frame's own-words rule. The unit needs a contributor reread after that rendering changes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:8 (rendered field 2), scripts/unit_skeleton.py:1798 | FIRM | Standards wording | Every owned id is followed by the full licensed statement. The grade 1 frame at line 44 and STANDARD.md at line 47 require the id and a short action in the course's own words. Editing the Markdown does not change the inserted text. | In the shared computer science generator, render the four ids without the statement text. Field 2 now gives each action in the unit's own words. Regenerate the read view and compare it with the four source lines before rereading. |
| s02.md:45 (as found) | FIRM | Assessment placement | The two observation tables placed first-taught pattern and activity rows under assessment on days 11 and 12. The frame assigns only the already-taught explanation of a changed order to these observations. | Hear half the class on each day for E1-ALG-IM-03. Record those marks on day 13, which assesses the other three owned codes and samples Unit 1. |
| s02.md:50 (as found) | FIRM | Missing assessment | The item cells were blank, with no way to show whether a child could divide a job into parts before ordering steps. The other owned actions also lacked prompts, keys and scoring evidence. | Supply the new order traces, a two-mark build, a machine choice and card guess, an activity sort and a spoken reason. Give teacher look-fors and examples, and include the two Unit 1 samples. |
| s02.md:11 (as found) | FIRM | Teaching sequence | No worked tower algorithm, withdrawal, first unaided work or usable handoff was supplied by the author. | Trace the tower, change one card, exchange newly built plans, test the first difference, and keep the rug and tower plans for days 16 and 20. Show the pattern counterexample before the independent guess. |
| s02.md:36 (as found) | FIRM | Retrieval | All six openings named an earlier skill but left the prompt and response to a miss blank. | Supply one three-minute opening per day, including the pretend login on day 9 and the rule scene on day 10. |
| s02.md:65 (as found) | FIRM | Daily evidence | Every teaching day lacked a goal-map entry and an exit. | Give each day a fresh exit, a key or sample response, an error and a different practice task. |
| s02.md:71 (as found) | FIRM | Marking and response | An empty error register and missing time allocation left no way to hear 30 children or act on a missed component. | Distinguish the errors by letter, budget individual listening inside partner time, give the full day 13 sitting and reserve day 14 for repairs and fresh evidence. |
| s02.md:91 (as found) | FIRM | Source support | Day 11 requires a dated teacher source for each real use. Neither the book recommendation nor the generated cat picture had one. | Cite the Turin library study and the cat-image experiment in field 10. Identify the provisional base mapping and outstanding third-party file checks separately. |
| s02.md:83 (as found) | FIRM | Materials and sensitivity | The supply and teacher-note fields were placeholders. They did not tell a teacher how to run the required paper activities or protect children during the account and feelings examples. | Specify pair materials, individual check copies, a paper pretend account and feelings belonging to fictional characters. Fill the family summary and name what the sensitivity read checks. |

Counts: 9 FIRM, 0 SOFT.

For the layer above: In the shared kit, suppress the full CSTA statement in computer science field 2 at scripts/unit_skeleton.py:1798 and in starter assessment rows populated from the same statement at line 2054. Keep the ids and use the authored action phrases. Verify against data/standards/csta-2026-statements.txt lines 9, 10, 11 and 21. The frame, scope, days.csv and progression can stand.

For the layers below: none.

Checked:

- Compared each of the six day-list columns on all six days with days.csv, including the full goals, code strings and notes. Checked the skills, kinds, section ownership, retrieval, observation flags, seam to Unit 3, one-hop progression links, grade limits and school-day span. Unit 2 has no cross-subject prerequisite.
- Traced the two tower orders, the cloth and star, and the two frog runs. Checked all six exits and the day 13 items against their verbs, keys, teaching dates and accommodations. The day 13 build scores finding parts separately from ordering the actions within them.
- Checked six unplugged sessions, the first independent attempt, role switch, fictional people and accounts, technical needs, access and the source boundaries. Opened Speciale et al. (2023), abstract, and Lee et al. (2022), supplement figure A.1. The partial base remains provisional as the frame states.
- Checked the load for 30 children. On each observation day, 15 answers at 20 seconds plus one minute for moves and marks take 6 of 14 partner minutes. On day 13, 3 + 5 + 18 + 4 = 30 minutes. Five spoken groups at 3 minutes take 15 of the 18 picture-work minutes. The 25-minute path moves the fifth group to day 14 before reteaching.
- Initial unitplan.py output for s02.md flagged TODO(writer) in the rendered plan at lines 29, 30, 31, 32 and 35, summarized 24 more beginning at line 36, printed FAIL s02.md (6), and separately failed the missing goal map. The final run printed PASS docs/courses/computer-science-grade-1/s02.md. It printed no u02 section findings. The course has no DEFAULTS.md.

Not checked: section plans, days, items.

The read found 9 FIRM. Fixed in the unit plan and re-checked:

1. Field 5 places the spoken observations on days 11 and 12 and the end-of-unit assessment on day 13.
2. Field 5 supplies the assessment items, keys, teacher examples, ownership and supports.
3. Fields 2 and 3 specify the worked example, independent work, practices, limits and handoffs.
4. Field 4 supplies the six retrieval prompts and immediate repairs.
5. Field 5 maps all six teaching days to fresh exits and distinct practice.
6. Fields 6 and 7 supply the register, marking times, response moves and shorter paths.
7. Field 10 cites the two real uses and identifies which source files and rights still await inspection.
8. Fields 8 to 10 specify supplies, paper access, family communication and the sensitivity controls.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL. The shared field 2 renderer still inserts the four full standards.

<!-- read-hashes {"unit:computer-science-grade-1:2":{"docs/courses/computer-science-grade-1/s02.md":"c95c9f055153460c"}} -->
