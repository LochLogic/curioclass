STATUS: PASS
RIPPLE: yes (sections 5.1, 5.2 and 5.3: their "Unit assessment items owned" lines still quote field 5 as one owner per item, while field 5 now splits items 2, 3 and 6 by part; 5.3's map C piece and day 54/55 pieces follow the C, B and day 55 changes)

Read the own diff of s05.md (field 5 owner split, map C without the ocean, items 2 and 3, day 50 exit, day 55 split, Werpoes and Jefferson cuts); no parent diff. The owner split matches the items.csv `unit` column row for row (E1 to E2 and E6 to E11 in 5.1; E3 to E5, E12 to E16 and E21 in 5.2; E17 to E20 in 5.3). Day 55 now sums 5+10+10+3+2 = 30. Day 50's exit fits the days.csv goal. 49F and 48C/48F exist in sources.csv. One hard fault: item 6's Owner cell still said 5.3 alone while the field 5 text, changed in this diff, gives item 6's spoken reason (E21) to 5.2. Fixed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/s05.md:61 | FIRM | Item 6 Owner "5.3" contradicts field 5 (line 48): 5.2 owns item 6's spoken reason, s05-E21 | Owner cell "5.3 and 5.2" (done) |
| docs/courses/social-studies-grade-1/s05.md:75 | SOFT | Day 50 exit no longer circles our country, which the days.csv goal names | none needed |

For the lower layers: u05-1.md:28, u05-2.md:28 and u05-3.md:30 cite field 5 as naming one Owner per item. Their part lists already match items.csv, but each line should name the split. courses/social-studies-grade-1/u05-3/d054.md:35 still says "Map B: Los Angeles"; items.csv s05-E12 says New York City.

Fixed and re-checked
- s05.md:61 item 6 Owner "5.3" to "5.3 and 5.2". unitplan.py check, printday.py check and keypages.py check are clean. gate.py --course social-studies-grade-1 shows 0 failing findings against the baseline and no new failing lines.
<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-1:5": {"docs/courses/social-studies-grade-1/s05.md": "6a9e3577c34b89cb"}} -->
