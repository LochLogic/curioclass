STATUS: FAIL
Line: unit physical-education-grades-3-to-5 2

The cold read covered the written and rendered Unit 2 plan, its frame and scope, the eleven day rows, the placed progression skills and their immediate handoffs, the six named standards, and the PE planning guidance. As found, the day list was accurate, but the file was a starter. A teacher could see what students were due to learn without having tasks to give or evidence to mark. The written plan now supplies those parts and passes the unit check. One generated statement still assigns the safety outcome to the wrong unit. Locations below refer to the file as found unless marked “rendered.”

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:18 (rendered) and s02.md:47 (written) | FIRM | Standard ownership | Field 2 says ~SHAPE.S3.5.4 is begun here and owned later. The original day 20 item says the same. The scope names grade 3 unit 1 as owner, and day 20 calls it a review. | The written item now samples the unit 1 behavior. In the shared facts renderer, use the earlier owner and day note to label this code “review from unit 1.” Keep the day 18 pass to a stepping partner labeled “begun toward” grade 4. The rendered fault remains. |
| s02.md:79 | FIRM | Safe participation | The day list names one throwing direction and a fetch signal, but the plan provides no way to arrange partner feeds, clear the return path or replace an unsafe or medically restricted task. | Teach the stop/fetch routine before sending. Offset partners facing the same end, clear flight and rebound paths, provide accessible and weather alternatives, and leave unobserved movement marks open. |
| s02.md:45 | FIRM | Assessment evidence | All item cells are placeholders. A teacher cannot mark the four motor performances separately, compare the throw to baseline, or distinguish recalling a cue from seeing it in a partner's try. | Supply five-attempt throw and catch records, separate roll and underhand marks, one conduct observation and two independent knowledge prompts. Give each item a look-for, meeting and missing examples, and its section owner. |
| s02.md:75 | FIRM | Assessment time | No rotation allocates one teacher's time. The overhand and catch tasks alone require 30 × (5 + 5) = 300 observed attempts across the two days, before the other tasks. | Put five groups of five through the four-minute rotation on day 20 and the sixth on day 21. Reserve a further 6 × 3 minutes on day 21 for every child's roll, underhand send and observed partner throw. Budget marking and changes of group. |
| s02.md:10 | FIRM | Skill progression and handoff | The question, first watched tries, cue practice, withdrawal, limits and later uses are writer instructions. A teacher has no sequence for getting from the grade 2 pattern to independent grade 3 use. | Model and watch the first skill tries on days 12 to 14, follow with stations and the day 18 pair game, and withdraw the card on day 19. Name the later retrievals and course checks. |
| s02.md:35 | FIRM | Retrieval | The two scheduled openers have no prompts, evidence of a miss or repair. | Retrieve the overhand throw and bounce catch on day 12 and movement description on day 16. Give a cue-specific retry in the five-minute opener. |
| s02.md:61 | FIRM | Teaching-day evidence | There are no exit tasks for days 12 to 19. In particular, the teacher has no roll task or look-for for the named groups on day 19. | Supply eight goal-map rows with one fresh performance or response, the look-for and two examples. Watch a roll to a newly placed target on day 19. |
| s02.md:67 | FIRM | Response | The error register is blank and day 22 has no usable link from a teacher mark to the child's next practice. | Use letters A to G for distinct errors, connect each to a new practice task and provide the extension and one-child path. |
| s02.md:83 | FIRM | Family note | Both language versions of the required home activity are missing. | Give families the short rolled-sock target activity in English and Spanish. |
| s02.md:87 | FIRM | Sources and required reads | The flying-object safety read required by the frame is missing from field 10. There is no source or rights account for the movement tasks. | Identify the original tasks, the progression cues and the cues supplied from memory. Name the frame's two safety guides and the hazards and adaptations still to check. |
| s02.md:1 | SOFT | Title | “Unit 2: Unit 2” does not tell a teacher which plan is open. | At the next title edit, use “Unit 2: Throw, roll, catch” from the scope. |

Counts: 10 FIRM, 1 SOFT.

For the layer above: In the shared unit-plan renderer, render ~SHAPE.S3.5.4 as “review from unit 1” for this unit. The frame, day 20 row and progression ownership need no change. Separately, change “Only Fluency days” in scope-and-sequence.md:456 to “Fluency days first, then the Application days named below.” This reconciles the sentence with its own day 18 entry and the frame's shorter-path rule.

For the layers below: none.

Checked:

- Section 2.1, course days 12 to 22, school days 24 to 44, weeks 5 to 9, kinds, goals, skills, codes and assessment days. Compared all six stored day-list cells on each of the eleven rows to days.csv. All matched.
- Both owned progression skills, three prerequisite skills, five direct handoffs, retrieval on days 12 and 16, the stepping-partner limit, short paths, and the grade 3 mid-year and year-end checks. Neither owned row names a cross-subject lean. No course DEFAULTS.md is present.
- Six SHAPE ids against their own-words lines. Read the subject standard, lens, approach and unit fields. Checked first watched tries, private baseline, partner practice, card withdrawal, independent cases, answer examples and access. No named cultural game, sport origin or water activity requires a source check.
- One teacher and 30 children. Day 20 totals 5 + 4 + 20 + 3 + 3 = 35 minutes. Day 21 totals 5 + 2 + 4 + 18 + 3 + 3 = 35. Each three-minute visit on day 21 allots 5 × 25 seconds plus 55 seconds for retrieval, recording and transition. Knowledge marking takes another 15 minutes after class. These are plan timings and have not been classroom-tested.
- Initial unitplan.py output for s02.md reported the TODO lines at rendered lines 29, 30, 31, 32, 35 and 36 (plus 22 more), the missing Spanish note at line 128 and a missing goal map. The final check printed `PASS docs/courses/physical-education-grades-3-to-5/s02.md`. It named no Unit 2 section file.

Not checked: section plans, days, items.

The read found 10 FIRM. Fixed in the unit plan and re-checked:

1. Field 8 now gives a safe throwing setup and access options.
2. Field 5 now gives the motor, knowledge and conduct items, including the correct written label for the conduct review.
3. Field 7 budgets all assessment turns and the teacher's marking.
4. Fields 2 and 3 now connect watched practice, withdrawal, limits and later checks.
5. Field 4 now gives both retrieval prompts and repairs.
6. Field 5 now gives eight teaching-day exits with evidence.
7. Fields 6 and 7 now link each recorded error to day 22 practice.
8. Field 9 now gives both family notes.
9. Field 10 now names sources and the prepublication safety and sensitivity work.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL. Nine FIRM were fixed. The shared renderer still reports the wrong owner for the day 20 conduct review.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:2": {"docs/courses/physical-education-grades-3-to-5/s02.md": "4dc8146f5b06ab36"}} -->
