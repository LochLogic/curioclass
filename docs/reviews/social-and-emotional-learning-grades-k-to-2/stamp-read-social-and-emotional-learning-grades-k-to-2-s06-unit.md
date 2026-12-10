STATUS: PASS
Line: unit social-and-emotional-learning-grades-k-to-2 6

I read the stored and data-rendered Unit 6 plan against its frame, scope and sequence, day rows, progression and SEL requirements. As found, Good choices was a starter with a populated day list and empty teaching and assessment fields. It failed the read. The eight findings below were fixed in the unit plan. Locations in the table refer to the file as found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:11 | FIRM | Teaching sequence | Fields 1 and 2 give no named sections or sequence for teaching and withdrawing the three groups of skills. | Restore the frame title and section names. Model on days 53, 57 and 60, rehearse with a partner, and remove the worked examples before individual Application turns on days 56, 59 and 62. |
| s06.md:27 | FIRM | Retrieval and handoff | Field 4 says there is no retrieval. Five day rows name earlier skills. Field 3 leaves the dependencies, fallback and later uses blank. | Give the earlier skill, prompt and key on days 53, 54, 55, 57 and 60. Place the ten-minute calm-cue bridge only at first use after an omission. Name the math, health and PE links, the two carried cards and their grade 1 returns. |
| s06.md:35 | FIRM | Missing assessment | All three day 62 and eight day 63 item cells are empty. There is no usable prompt or scoring decision for any sub-skill. | Supply the goal check, circle task and unseen rehearsal, then one new pictured prompt per sub-skill. Give a look-for, a meeting and missing response, an error letter and an accessible response route. |
| s06.md:37 | FIRM | Item ownership | Every row assigns ownership to 6.3, including skills taught in 6.1 and 6.2. | Give items 3 to 6 to 6.1 and items 7 to 9 to 6.2. Items 1, 2, 10 and 11 belong to 6.3. Keep observation and check on days 62 and 63. |
| s06.md:55 | FIRM | Daily evidence | The exit ticket and practice map is a writer instruction. A teacher cannot check any of the ten teaching days from it. | Write a fresh exit matched to each day's verb, give the key and a miss, and distinguish what students do in practice. Use the existing circle slip as day 62's exit. |
| s06.md:61 | FIRM | Marking and response | The register has one empty error row. Nothing allocates the rehearsals, eight page items, marking or reteaching for 30 children. | Map errors A through I to specific responses. Observe 12 pairs on day 62 and three on day 63. Allow 10 minutes for the page, 45 minutes of teacher marking after class, and day 64 for response. |
| s06.md:73 | FIRM | Materials and safety | The required paper cards, story records and access arrangements are placeholders. The day list names disclosure and shows running with scissors, but there is no teaching direction for handling the scene, private practice or the evidence sheet. | Name the original stories and paper supplies. Keep hazardous actions on paper, allow private participation, identify the reporting route and counselor, and discard the step sheet after response. |
| s06.md:77 | FIRM | Family handoff | Day 64 promises a family vote, but field 9 offers neither version of the note. | Supply the class cue and optional picture vote in English and Spanish, with all eight omitted skill ids for a school that leaves the unit out. |

Counts: 8 FIRM, 0 SOFT.

For the layer above: none
For the layers below: none

Checked:

- Compared the day span, section boundaries, kinds, goals, eight skill/code placements, retrieval cells and assessed days with the frame, scope and all 12 unit rows. All 72 displayed day-list cells match days.csv. The course calendar places the kindergarten check and response before this unit on days 51 and 52 and the grade 1 sample on day 81.
- Read the eight kindergarten progression rows and their eight grade 1 destinations, the eight named CASEL definitions, SEL STANDARD, APPROACH and lens, the unit-plan field rules and the read rules. No course DEFAULTS.md was present. Verified the tally limit, equal-count key, shared card wording, goal trial, and story-only safety and disclosure controls.
- Rechecked the daily exits, section ownership, teacher-judged samples and individual evidence after model withdrawal. Day 62 uses 4 + 3 + 10 + 3 = 20 minutes. Within the ten, 12 pairs at 45 seconds use nine minutes. Day 63 uses 4 + 3 + (8 × 75 seconds) + 3 = 20 minutes. Each child takes the pictured check and performs one unseen rehearsal.
- Initial unitplan.py output on rendered s06.md reported “TODO(writer) left” at lines 11, 33, 34, 35 and 36, “... and 25 more TODO(writer) lines” at 39, and “field 9 has no Spanish family note” at 122. It printed “FAIL docs/courses/social-and-emotional-learning-grades-k-to-2/s06.md (7)” and a separate exit-kind failure for the missing Goal map. After fixes it printed “PASS docs/courses/social-and-emotional-learning-grades-k-to-2/s06.md” and exited 0. No line named a unit 6 section file.

Not checked: section plans, days, items.

The read found 8 FIRM. Fixed in the unit plan and re-checked:

1. Fields 1 and 2 now name Good choices, its sections, the kindergarten limits, and the modeled, rehearsed and independent turns.
2. Fields 3 and 4 give the retrieval prompts, conditional bridges, cross-subject links and grade 1 handoffs.
3. Field 5 supplies eleven numbered assessment rows and the individual scoring evidence.
4. Field 5 assigns each row to the section that teaches its skill.
5. Field 5 maps each of the ten teaching days to an exit and a different practice task.
6. Fields 5 to 7 give the timing, error keys, privacy rules and day 64 response, including the one-child route.
7. Fields 8 and 10 identify the pictures and materials, paper alternatives, disclosure route and sensitivity controls.
8. Field 9 gives the bilingual family activity and leave-out notice.

unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.
<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:6": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s06.md": "0725fe571202a0f7"}} -->
