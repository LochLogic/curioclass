STATUS: PASS
Line: section social-studies-grade-3 5.1 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-3/u05-1.md in full and every piece of the node (opener, cards-day90, blank-day90-record, cards-day91-strips, cards-day92-rounds, cards-exits-90-92, key-exits-90-92, key-day92-answers, record, family), against s05.md, the unit's days.csv rows, items.csv rows s05-E90 to s05-E92, s05-P90a to s05-P92f and s05-R1/R1b, sources.csv U5A and U5M, frame, scope, DEFAULTS, UNIT-PLAN.md and the lens. As found the section had two FIRMs: the plan said "Five" Alder Bay cards and listed four (the pieces have four), and the plan scored E90 as one item ("a group with no reason is shown with help") while the exit card, its key and items.csv score it as two items, E90 (group) and E90b (reason). Both are fixed in the plan. Strip arithmetic, century keys and every timeline key were checked and are right; the 40-minute days add up (40, 40, 40; day 92 compresses to 32); no child is asked about family, and the retrieval uses invented families.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-3/u05-1.md:67 | FIRM (fixed) | self-contradiction | Day 91 hook said "Five Alder Bay cards" and listed four; field 4 and cards-day91-strips.md have four. | "Five Alder Bay cards" changed to "Four Alder Bay cards". |
| docs/courses/social-studies-grade-3/u05-1.md:28 | FIRM (fixed) | plan vs key and items | E90 was one stem scored "group with no reason = shown with help"; the card, key-exits-90-92.md:12 and items s05-E90/s05-E90b score the group and the reason as two items, so one child got two different marks. | Rewrote the line as E90 and E90b with the item stems; "a group with no reason is shown on E90 and not yet seen on E90b". |
| courses/social-studies-grade-3/u05-1/cards-day92-rounds.md:10 | SOFT | false note | "None of these years is used on a day 91 card or an exit" is untrue: 1695 (Pell Harbor bakery), 1999 and 2026 are day 91 cards. | "None of these years is used on an exit." |
| courses/social-studies-grade-3/u05-1/cards-day90.md:10 (also cards-day91-strips.md:10, cards-day92-rounds.md:10, cards-exits-90-92.md:10) | SOFT | label wording | Pieces print "made up, for practice"; the plan (line 5) and s05.md field 5 say "invented for practice". The invented cards are labeled either way. | Print "invented for practice", or note in the plan that the course label is "made up, for practice". |
| courses/social-studies-grade-3/u05-1/record.md:13-15 | SOFT | unclear marking | Says "keep one marking scale: shown, shown with help, not yet seen", then scores "each look-for" 2, 1, 0, and ticks exits "heard from the day's six children", though every child writes each exit. | "Mark each child's exit shown, shown with help or not yet seen; score 2, 1, 0 only in the M, Q and R columns." |
| courses/social-studies-grade-3/u05-1/family.md:12 | SOFT | family note | Omits the cooperation and land loss that s05.md field 9 names. | Add "cooperation, land loss" before "slavery" (and in the Spanish). |
| docs/courses/social-studies-grade-3/u05-1.md:30 | SOFT | copy of data | E92 stem "Which century are both in?" differs from s05-E92 "Which century?". | Copy the item stem. |

Counts: 2 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above:
- s05.md field 5, exit row 90 and the day 120 D1.1 row still describe the Seloy exit ("with its Seloy fact"; Meets "whose homeland a settlement entered"), but the s05.md goal map row 90 and items s05-E90/E90b use the Mill Creek Dock Card. Change the exit row 90 to the Mill Creek Dock Card (E90 who, E90b why) and the D1.1 Meets to "a group the dock could touch, with a reason".
- items s05-R1 and s05-R1b: stems say "Day 90 record, revised. Who else needs the answer to our big question?", but the record (blank-day90-record.md) has no such box and the saved D1.1 evidence is the dock exit. Change the stems to "Day 90 exit, revised. Who besides the town clerk needs the answer?" and "... Why does that group need it?", or score them from P90c/P90d if the day 90 page is kept in the folder.
- s05.md field 5 Owner column names "section 5.1" on every row of both tables; sections 5.1, 5.2 and 5.4 give M1 to 5.4 and M2, M3, M4 to 5.2. Correct the Owner column.
For the layers below: none

Checked:
- Days 90 to 92 against days.csv (kinds, goals, codes, notes, retrieval) and the s05.md goal map.
- Every exit and practice key against its card; strip marks, tens and centuries recomputed.
- Rule 4: exit years (1640, 1680, 1530, 1550) are used on no teaching card.
- Seloy fact (U5A), century source (U5M); no photo of children, no family disclosure, no tool.
- Minutes: 40, 40, 40.
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u05-1.md:67, "Five" changed to "Four" Alder Bay cards.
2. u05-1.md:28, E90 rewritten as E90 and E90b to match the card, key and items.
Checks: unitplan.py PASS u05-1.md. plan.py: only the course-wide "shape-note" FAIL lines for days 90 to 92 (no "Shared shape" note), present in the stored baseline before and after, output unchanged. printday.py and keypages.py: no FAIL. gate.py: 0 failing findings, no new "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:5.1": {"courses/social-studies-grade-3/u05-1/blank-day90-record.md": "a8091ccd001ebacb", "courses/social-studies-grade-3/u05-1/cards-day90.md": "0057028e4d5b5bd1", "courses/social-studies-grade-3/u05-1/cards-day91-strips.md": "b60793e5829ddc86", "courses/social-studies-grade-3/u05-1/cards-day92-rounds.md": "c399c841f84ac7c8", "courses/social-studies-grade-3/u05-1/cards-exits-90-92.md": "046d6c957593f0ac", "courses/social-studies-grade-3/u05-1/family.md": "9643fcd85337e0cd", "courses/social-studies-grade-3/u05-1/key-day92-answers.md": "2e5772f6c75827bd", "courses/social-studies-grade-3/u05-1/key-exits-90-92.md": "4cc5ccd1bec9c925", "courses/social-studies-grade-3/u05-1/opener.md": "22e45391058b2605", "courses/social-studies-grade-3/u05-1/record.md": "bb5fd7eac912eca3", "docs/courses/social-studies-grade-3/u05-1.md": "dff762126db7745b"}} -->
