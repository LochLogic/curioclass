STATUS: PASS
Line: delta ss:science-grade-8
RIPPLE: none
Nodes read: ss:science-grade-8

What I checked

- The diff against origin/main. Only rows 26 to 46 changed. Changed columns: supplies, safety, opens, opens_min, holds, by_hand, exit, shows, check_min and retrieves. No goal, skill, code, kind, assess, unit, note or tool value changed.
- Unit 2 in the scope page against the rows: days 27 to 46, four sections, 8 Understanding, 10 Application, 1 Check and 1 Respond day, all as the scope page says. Order and standards agree with the standards table.
- Assessment days. Day 26 gives wave and light-ray readiness, with responses on days 28 and 32. Day 43 holds the individual senses synthesis. Day 45 is 10 minutes to finish the comparison and 40 for the assessment. Day 46 responds, then gives unit 3 readiness, with misses taken up on day 48. All agree with the scope page.
- Every name in `retrieves` for rows 26 to 46. All 11 different names are real skill_id values in data/progressions/science.csv. The grade 4, 6 and 7 skills come from earlier grades. The four grade 8 skills are first taught in unit 1 (s8-design-evaluate from day 18, the other three from day 1), before the days that retrieve them.
- Safety against supplies, row by row. Goggles and wipes are in supplies on every day whose safety cell asks for goggles (27, 29, 30, 31, 32, 34, 37, 39, 40, 41, 44), and the same days are in materials.csv. The allergy question on day 26 comes before the rice and bands on day 27 and later. No row uses a laser, a vacuum pump or a loud sound, as the scope page requires.

Hard faults

None.

Small points (none fails this read)

1. Day 38 retrieves s6-particle-temperature as well as s7-reactions-atoms. The scope table lists s6-particle-temperature for days 13 and 57 only. An extra retrieval does not break the order. Day 38 could be added to the scope table when that page is next edited.
2. Some supplies cells leave out kept things that materials.csv says are used that day: the question board on days 29, 30, 39 and 44, the sound model page on days 36, 41 and 44, and the class source chart on day 44.
3. Days 30, 31, 32, 37 and 41 use rice and say nobody eats it, but only day 27 points back to the day 26 allergy answers. A short reminder on day 30 would help a substitute teacher.
4. For the layer above, not a fault here: the scope page's unit 2 cost estimate does not name the spring, tuning fork, buzzer, table clamps or water bags that the rows use. The page already calls its estimates provisional.

<!-- read-kind delta -->
<!-- read-hashes {"ss:science-grade-8": {"data/plans/science-grade-8/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "266a195abfa4988c", "docs/courses/science-grade-8/scope-and-sequence.md": "a92fa714d8eb5c95"}} -->
