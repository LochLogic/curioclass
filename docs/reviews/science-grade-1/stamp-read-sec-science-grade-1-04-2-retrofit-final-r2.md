STATUS: PASS
Line: section science-grade-1 4.2

Read in full: the section plan docs/courses/science-grade-1/u04-2.md and every piece in courses/science-grade-1/u04-2/ that is not a day (cards-check-35-37, cards-day33, cards-exits-32-34, cards-motion-sequence, cards-repair, cue-cards, key-cards-exits-32-34, opener, sheet-account, sheet-two-box, sheet-two-panel). I judged them against the unit plan s04.md, the days.csv rows 32 to 37, items, wrongs, handbacks and errors rows, DEFAULTS.md, ENGINES.md, the dayshape shape and UNIT-PLAN.md. Days 32 to 34 were read only as context. The plan's day blocks match days 32 to 34 part for part and minute for minute. Day 32 is `explicit`, explain phase: Warm-up 5, Teach and Together 11, On your own 7 with the day 31 misses named as the small group, Partners 4, and a `Show: fingers` with a real check and reteach. Day 33 is a Check day. Day 34 is `respond`: On your own 8, at or above the floor of 7, with `Show: fingers` and a redirect. The plan agrees with the unit plan (item ownership, the 30 x 1 minute and 30 x 30 second marking budgets, the error routing, safety and clean-up), and the pieces agree with the plan and with each other (odd and even group roles on day 33, the cue finger signals, exit keys against wrongs.csv). Verdict as found: no FIRM. The mechanical checks are clean. lesson.py has 0 failures on every u04-2 day. The only NOTE is on d033, a Check day, about the respond part, and it is information only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/science-grade-1/u04-2.md:47 | SOFT | other | The mid-year course check and respond days 35 to 37 (unit C) are filed in u04-2/ but have no `## Day` block here or in any plan. Their shape rests only on days.csv check_min and scope-and-sequence line 156. | Lead's call: either note under "## 2. Where it sits" that days 35 to 37 are course-level days planned in scope and sequence, or give course checks a plan home. |
| courses/science-grade-1/u04-2/key-cards-exits-32-34.md:13 | SOFT | key | The s04-X34a key reads "no, a waving hand can show that a fan was also blowing". It reads as if the hand were evidence. The key itself (no) is right. | Reword to "Key: no. A fan was also blowing, so sound is not the only thing that changed; a child may show the fan with a waving hand." |

Counts: 0 FIRM, 2 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: days.csv day 35 opens_min 3 -> 2, to match its own check_min "Launch 2" and d035's 2-minute Launch (the row contradicts itself).
For the layer above: none
For the layers below: none. Days 35 to 37 carry SOFTs only (see the days report).
Checked / not checked:
- Checked: the plan's fields in order, its day blocks against d032 to d034 headings and minutes, the engine floors for days 32 and 34, Show: lines with teacher moves, error routing against handbacks.csv and errors.csv, the s04-X32 and X34 keys against wrongs.csv, the day 33 turn arithmetic (6 x 180 s, with each turn's 30 + 45 + 30 + 5 x 12 + 15 seconds coming to 180), the marking budgets, safety (eye protection, ruler, speaker, rice seal, film), and no em dashes or UK spellings.
- Not checked: the bison photo licence online, and the printed rendering of the SVGs (only their geometry was read).
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: clean (no fixes made; dayshape report and --plans name no u04-2 day; lesson.py: 0 failures, 1 NOTE on d033)

<!-- read-hashes {"section:science-grade-1:4.2": {"courses/science-grade-1/u04-2/cards-check-35-37.md": "55c9956e1488ddee", "courses/science-grade-1/u04-2/cards-day33.md": "df67e44b3079d735", "courses/science-grade-1/u04-2/cards-exits-32-34.md": "4a4150e5e2d52445", "courses/science-grade-1/u04-2/cards-motion-sequence.md": "10c8428511c3ed37", "courses/science-grade-1/u04-2/cards-repair.md": "48330b22c42e8a0b", "courses/science-grade-1/u04-2/cue-cards.md": "5a5e90ff3b36f86f", "courses/science-grade-1/u04-2/key-cards-exits-32-34.md": "cdf0e50dd1104640", "courses/science-grade-1/u04-2/opener.md": "2e986df629eda16d", "courses/science-grade-1/u04-2/sheet-account.md": "b0c6a9f3583a6bab", "courses/science-grade-1/u04-2/sheet-two-box.md": "c7ad721390fb17e0", "courses/science-grade-1/u04-2/sheet-two-panel.md": "9a864f2e18b06154", "docs/courses/science-grade-1/u04-2.md": "674788fd68cd039f"}} -->
