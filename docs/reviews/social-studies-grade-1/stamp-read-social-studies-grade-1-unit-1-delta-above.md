STATUS: PASS
RIPPLE: yes (sections 1.1, 1.2, 1.3: exits 5, 7, 10 and look-for 1 now copy the items; item 2's paper part; courses/social-studies-grade-1/u01-3/d009.md:30 and :54 still run E2 as "Say two smaller questions")
Small-change read of s01.md. Look-for 1, items 1, 2, 4, 5 and exits 5, 7, 10 now match s01-R1, E1, E2, E4 to E7c, X5/X5b, X7, X10 in items.csv. Parent diff empty. One hard fault: the field 5 run paragraph said item 2 is "say two smaller questions" while the same paragraph says the only spoken part on day 9 is item 6, and s01-E2 is a circle-two-of-three paper mark. Fixed in place.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/s01.md:57 | FIRM | Item 2 paper part "say two smaller questions" contradicted "the only spoken part on day 9 is the item 6 claim" (same paragraph) and s01-E2 | Now "item 2, from three question cards read aloud, circle the two smaller questions that help answer it, draw the fact each needs and set its word card beside it (role, rule);" |
| docs/courses/social-studies-grade-1/s01.md:67-68 | SOFT | Items 4 and 5 print the questions and "One ask per data item" while field 5 makes them paper marks | Say "one paper mark per data item" when next opened |
| docs/courses/social-studies-grade-1/s01.md:84 | SOFT | Day 5 exit no longer asks a supporting question though its code keeps D1.3.K-2 and days.csv day 5 maps "using a supporting question" to s01-X5 (also true before the change) | For the layer above: days.csv day 5 shows could drop s01-X5 from that part |

For the lower layers: u01-3/d009.md:30, :54 (E2 is now circle two of three read-aloud cards, "Is field day fun?" the third). Key s01-X5b still says "ask 3 to 4 children".

Fixed and re-checked
- s01.md:57 item 2 paper part, as above. unitplan.py check PASS (unchanged), printday.py check clean, keypages.py check 0 lines, gate.py --course social-studies-grade-1 exit 0, 0 failing findings; one new note line (unit 1 prose word count).
<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-1:1": {"docs/courses/social-studies-grade-1/s01.md": "c07685323ea8e47d"}} -->
