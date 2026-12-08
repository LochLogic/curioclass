STATUS: PASS
Line: section social-studies-grade-3 1.3 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u01-3.md in full and its 8 pieces (blank-school-grounds-frame, cards-exits-7-10, cards-fern-hollow, cards-landmark-statements, cards-maple-park-map, cards-route-cards, key-exits-7-10, opener), against s01.md, days.csv rows 7 to 10, items.csv s01-E7 to E10d and Q1 to Q2g. Exits and keys agree. Arrow and direction work (E7b west) checks. Minutes are 40 a day, and the school-grounds work is public and supervised. As found, the section had 1 FIRM: the opener said day 7 teaches only the legend and day 8 the arrow and scale, but E7 checks the arrow and the bar count on day 7 (an exit asked before it is taught if a teacher followed the opener). The opener's error list also named I (not met here) and left out L (met on day 10). Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u01-3/opener.md:12, :32 | FIRM | piece contradicts plan | Day 7/8 split contradicts plan days 7 and 8 and E7; errors list I instead of L | Day 7 now reads the four parts incl. whole-bar scale; day 8 practices distance and features; I replaced by L |
| courses/social-studies-grade-3/u01-3/key-exits-7-10.md:67; cards-landmark-statements.md:14 | SOFT | practice key | Card 3 is "might suggest only if the photograph shows people walking", but no bakery photograph is described | Key card 3 as "cannot tell" or describe the photograph |
| courses/social-studies-grade-3/u01-3/opener.md:8 | SOFT | title | "Section 3 opener" | "Section 1.3 opener" |
| docs/courses/social-studies-grade-3/u01-3.md:33; cards-fern-hollow.md:10 | SOFT | spelling | "metres" | "meters" |
| docs/courses/social-studies-grade-3/u01-3.md:102 | SOFT | tight minutes | 8 minutes hold a walk, a pace count and listing four features | Move the feature list into part 3 if the walk runs long |

Counts: 1 FIRM, 4 SOFT.

Items whose printed task or key changed: none
For the layer above: s01.md field 5 card G says "One square is 10 meters" and Q2's key "labeled 10 meters". But items.csv s01-Q2d and the packet print 15 meters, and Fern Hollow teaches 10 meters, so 10 would reuse a taught number. Change s01.md G and Q2 to 15 meters.
For the layers below: none
Checked:
- days, kinds, codes, exits E7 to E10d, Q1/Q2 ownership, L and G never taught
- keys against cards (Clover Court arrow geometry, Reed Pond, Mill Road caption, Stone Yard)
- safety: public places only, no home maps, school supervision policy on day 10
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. opener.md: the day 7 and day 8 description and the error letters now match the plan.
Checks: unitplan.py PASS for u01-3; plan.py prints no line naming u01-3; printday.py and keypages.py clean; gate.py 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:1.3": {"courses/social-studies-grade-3/u01-3/blank-school-grounds-frame.md": "57aa89c0578fc1d4", "courses/social-studies-grade-3/u01-3/cards-exits-7-10.md": "7b6d77a0603ef847", "courses/social-studies-grade-3/u01-3/cards-fern-hollow.md": "0e4d1ff6db31d515", "courses/social-studies-grade-3/u01-3/cards-landmark-statements.md": "76f1d3493315ad6e", "courses/social-studies-grade-3/u01-3/cards-maple-park-map.md": "c7aa0041992d066d", "courses/social-studies-grade-3/u01-3/cards-route-cards.md": "0a579e33fd357c05", "courses/social-studies-grade-3/u01-3/key-exits-7-10.md": "4416f279a83ba8f7", "courses/social-studies-grade-3/u01-3/opener.md": "25bef982b1ec6e1a", "docs/courses/social-studies-grade-3/u01-3.md": "6fbbd5f8331085ae"}} -->
