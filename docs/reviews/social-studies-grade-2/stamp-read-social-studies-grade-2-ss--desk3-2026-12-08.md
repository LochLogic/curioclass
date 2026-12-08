STATUS: PASS
RIPPLE: yes (unit 7: the generated day table in s07.md still shows the old day 90 note and needs `plan.py tables`; section 7.3/7.4 day 90 and day 92 pages need a look for the rotation split 7, 9, rest at day 91 and the day 92 second turn)

Small-change read of docs/courses/social-studies-grade-2/scope-and-sequence.md and data/plans/social-studies-grade-2/days.csv; parent diff none. The owner's answers are applied as decided. Day 91's first digital entries for the fourteen are practice, and their day 92 second turn is the scored one (day 92 note; items.csv s07-E19 agrees). The scope's rotation (seven on 89, nine on 90, the rest at their day 91 showing) matches the day 89 note. The Oceania counting rule is a clarification. The day 13 map moves the key-symbols part to s01-X13, which is the symbol exit, and drops it from the graph part, which X13 does not test. Day 65's "recorded memories (rights confirmed before printing)" is still covered by s05-X65. As found, there was one FIRM: the unchanged day 90 note still said "finish the digital rotation" and checked final digital versions on day 91. That contradicts the new split, where fourteen children make their first entry on day 91. It is fixed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| data/plans/social-studies-grade-2/days.csv:91 (day 90 note) | FIRM | "finish the digital rotation while others practice ... Final spoken and corrected digital versions are checked on day 91" contradicts the scope and day 89 note (nine on day 90, the rest at day 91) | Fixed: "continue the digital rotation (nine children today; the rest make theirs at their day 91 showing) while others practice ... Final spoken versions and the day 89 and 90 digital versions are checked on day 91". Goal quoted and unchanged: "Finish the report and practice presenting it; make a digital version of the claim and its two facts with an adult on the class's shared device" |
| data/plans/social-studies-grade-2/days.csv:93 (day 92) | SOFT | The day 92 second short turn for fourteen children is not placed in check_min (Read 5; Item 2 8; Item 3 8; Spare 4; Reflection 5 = 30). It fits only if an adult runs it during the independent items, or in the optional ten minutes | Name in the note when the turn runs (for example, an adult at the device during Items 2 and 3, about 30 seconds each) |

Fixed and re-checked:
- days.csv day 90 note (Python csv read-modify-write, newline='' and lineterminator='\n'). unitplan.py check: no social studies grade 2 failure. gate.py --course social-studies-grade-2: the same 19 lesson failing lines as before the edit (no baseline file for that gate, already there), no new failing line.

<!-- read-kind delta -->

<!-- read-hashes {"ss:social-studies-grade-2": {"docs/courses/social-studies-grade-2/scope-and-sequence.md": "42d1cdce8ee85c0b", "data/plans/social-studies-grade-2/days.csv": "0234f4e1733f6d08"}} -->
