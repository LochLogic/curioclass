STATUS: FAIL

Math grade 4. Nodes: day:43 (full; FIRM 1, 2), day:44 (full; FIRM 1, 3, 4), section:3.4 (small change; FIRM 1, 3).

## Findings

### FIRM 1 (days 43 and 44, section 3.4). The item 2 equations have no marker
Item 2 (s03-E4) has the look-for "Two true equations in twelfths". Day 43 says not to circle a short answer. Day 44 has students check answers and equations, but neither its board list nor the plan's "items 1, 3, 4, 5 and 6" has item 2. A wrong equation in item 2 then has no circle and no x, so the cell can be 2, 0 or blank. Before the commit the teacher marked it by the look-fors.

- `courses/math-grade-4/u03-4/d043.md`
  - Old: "- Do not circle a short answer. Students check those tomorrow. You write the marks on the record tomorrow too."
  - New: "- Circle a wrong equation in item 2. Do not circle other short answers. Students check those tomorrow. You write the marks then."
  - Room: 796 of 800 words by lesson_course.py; this adds 2 (798).
- `courses/math-grade-4/u03-4/d044.md`
  - Old: "- **A drawing or reason:** write 2 if it has no circle."
  - New: "- **A drawing, renaming or reason, or an item 2 equation:** write 2 if it has no circle."
  - Room: 1,412 of 1,440; this adds 5.
- `docs/courses/math-grade-4/u03-4.md`, day 43 preparation line
  - Old: "Leave the short answers for students to mark on day 44. Circle only the drawings and reasons that are not shown,"
  - New: "Leave the short answers for students to mark on day 44, except the item 2 equations. Circle only the drawings, reasons and item 2 equations that are not shown,"

### FIRM 2 (day 43). The student page contradicts the teacher page
The teacher page and plan say the first sheet comes first, and it is collected at 22 minutes. A student who follows the student page may have an empty first sheet then.

- `courses/math-grade-4/u03-4/d043.md`, student page
  - Old: "2. Answer the items in any order. Work alone."
  - New: "2. Do the first sheet first. Work alone."
  - Room: student page 56 words; this takes 1 away.

### FIRM 3 (day 44, section 3.4). Item 3 loses its mixed-number rule
The key for 3a and 3b says 65/10 or 41/12 "alone it does not finish the item, which asks for a mixed number". Day 44 tells students any equal name is right, and the mark now rests on that check. So 65/10 gets a check and a 2 on day 44, but not by the key.

- `courses/math-grade-4/u03-4/d044.md`
  - Old: "An equal name for a number is right too, such as 63/10 meters in item 6."
  - New: "An equal name for a number is right too, such as 63/10 meters in item 6. But item 3 needs a mixed number."
  - Room: adds 6.
- `docs/courses/math-grade-4/u03-4.md`, day 44, first part
  - Old: "and then correct it. The letter at the top"
  - New: "and then correct it. Item 3 needs a mixed number. The letter at the top"

### FIRM 4 (day 44). Item 1 counts one mistake twice
The key for s03-E3 says "If the first total is wrong, do not count the same mistake again in the second equation." Day 44's rule (2 if every answer has a check, 1 if some do, 0 if none do) gives such a student 0. The key gives credit for the second equation.

- `courses/math-grade-4/u03-4/d044.md`
  - Old: "- **A short answer:** see that each check or x is true."
  - New: "- **A short answer:** see that each check or x is true. In item 1, count the second equation if it follows from the first total."
  - Room: adds 13. All three day 44 edits add 24, to 1,436 of 1,440. Run lesson_course.py after them.

- SOFT, day 43. "A letter still on the plot": day 42 now writes letters only on the record, so say "the plot's letter on the record".
- SOFT, day 43. A student absent on day 43 has 43 minutes on day 44 before the exit, against 45 plus reading. This is older than the commit.
- SOFT, day 44. 20 s a student is tight for about 20 columns and the check of each x.

## What was checked and is right
- day:43. 10+45+5 = 60. 5 + 16 + 3 = 24 in class; 25 x 35 s = 15 after; 40 if none. Short answers stay hidden from absent students.
- day:44. 5+10+10+12+6+17 = 60. 16 in class, 15 after, 31 if none. Every board answer matches items.csv.
  - Exit s03-X44: taught by repair box B, the day 44 product work and day 29. The board is erased and pages are away.
- section:3.4. Minutes and marking agree with days 42 to 44. The opener's letter list agrees with the items.

RIPPLE: none

<!-- read-kind delta -->
<!-- read-hashes {"section:math-grade-4:3.4": {"courses/math-grade-4/u03-4/assessed-plot.md": "ffbec9c908ecf92d", "courses/math-grade-4/u03-4/assessment-packet-large-b.md": "5e9abc69ed2476c9", "courses/math-grade-4/u03-4/assessment-packet-large.md": "e6da33e468be91f6", "courses/math-grade-4/u03-4/assessment-packet.md": "f07158203f48cf78", "courses/math-grade-4/u03-4/exit-41.md": "5bcd39c84454cffb", "courses/math-grade-4/u03-4/exit-42.md": "7e38c5552bfdac9f", "courses/math-grade-4/u03-4/exit-44.md": "07f2329352693748", "courses/math-grade-4/u03-4/key-practice.md": "e175c3985bb10a09", "courses/math-grade-4/u03-4/leaf-lengths.md": "008720f4324ec81a", "courses/math-grade-4/u03-4/opener.md": "10eeda12500d77ca", "courses/math-grade-4/u03-4/repair-and-new-numbers.md": "2a1267268536de10", "docs/courses/math-grade-4/u03-4.md": "df205065f78667c6"}} -->
