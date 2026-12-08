STATUS: PASS
RIPPLE: yes (sections 2.1 and 2.5 are read in this same job; for 2.2 (day 24 exit), 2.3 (Q1 presentation, Q3 judge part, Q4) and 2.4 (day 30 retrieval, Q5a/Q5b) I checked the plans and they already agree with the new text, so a light delta read is enough)

The diff in s02 changes six things. Day 30's retrieval uses a fresh case (poster paper and chalk, not grade 3's cocoa). The key is right: the chalk is the next-best option given up. Q2a now sits on a first sheet that is collected before Q2b to Q6, which name D and E, are handed out, and the pair is chosen by the two tests from days.csv day 19. The owner column moves Q1, Q3's judge part, Q4, Q5 and Q6 to the sections that teach them, and this matches the field 1 section days and the Day list codes (2.2 on days 23 to 26, 2.3 on 27 to 29, 2.4 on 30 to 33, 2.5 on 34 to 35). Day 24's exit and its goal-map row both now read "from the office records", which matches the days.csv goal (compare the governments of Canada and Mexico with the United States). J moves to day 18, which matches the day 18 exit's error code J. The section 5 assessment text matches the days.csv day 37 goal word for word, and Q5a covers "how rising orders increase reliance, what a late delivery changes". The parent diff is empty. No hard fault.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-4/s02.md:52 | SOFT | "a pair with F fails both tests": F clearly fails test 2 (undated). Test 1 needs a reason: D and F are both seller-side (workshop and seller), so they do not add a buyers' view. As written, a reader could object that F's "helps everybody" differs from D's losing rival. | Optionally add "(D and F both speak for sellers)" after "fails both tests". |
| docs/courses/social-studies-grade-4/s02.md:107 | SOFT | The days.csv goal for day 30 includes "why the three countries trade", but the day 30 exit leaves "why" to practice. This was not changed in this diff, and Q5a still asks it. | None needed. |

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-4:2": {"docs/courses/social-studies-grade-4/s02.md": "fd3e2746b1ff2cf5"}} -->
