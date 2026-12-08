STATUS: PASS
Line: section social-studies-grade-3 5.5 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-3/u05-5.md and its four pieces (cards-days106-110.md, cards-exits-106-110.md, key-exits-106-110.md, opener.md), judged against s05.md, the days.csv rows for days 106 to 110, items.csv and wrongs.csv rows s05-E106 to s05-E110 and the practice rows of those days, DEFAULTS.md, UNIT-PLAN.md and the social studies lens. Timing fits on every day (106: 10+6+7+10+5+2; 107: 10+4+8+10+6+2; 108: 5+5+10+10+8+2; 109: 5+5+10+10+8+2; 110: 10+8+10+10+2; all 40). Facts on the cards (Winthrop Fleet 1630, Eliot's praying towns, Ponkapoag 1657, Metacom sachem 1662 to 1676, Boston Latin 1635, the 1642 law, Boston enslaved labor) are right and sourced. As found the read had three FIRMs: the opener misdefined two error letters, the plan's day 107 record asked a reason for Metacom that the pieces say is not on the source page, and the pieces never drew the Pilgrim and Puritan line the unit plan's limits require. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u05-5/opener.md:25 | FIRM | wrong content | "AB is a child describing their own home. O is naming only changes, never what stayed." The register says AB is home and work taken as the same then as now, and O is schooling taken as identical to today, the opposite of the gloss. | Glosses now read "AB is thinking home and work were the same then as now. O is thinking colonial schooling was the same as school today. (No child describes their own home.)" Done. |
| docs/courses/social-studies-grade-3/u05-5.md:84 | FIRM | section contradicts itself | Record frame "Metacom ___ because ___" asks a reason that the cards (line 52) and opener (line 19) say is not on the source page and is not taught, so children would have to invent one. | Frame now "Winthrop ___ because ___. Metacom ___." with a note that no "because" is asked for him. Done. |
| courses/social-studies-grade-3/u05-5/cards-days106-110.md:18; opener.md:16 | FIRM | contradicts layer above | The unit plan's limit is "Distinguish Pilgrim separation from Puritan reform", and the plan's day 106 row says the Pilgrims "had left the church". The pieces only say "a different group", and their Puritan line ("free from ... the Anglican Church") reads like the Pilgrims' reason. | Added: "Pilgrims ... had left the Church of England. Puritans had not left it; they wanted to change its ways." (card); the same wording in the opener. Done. |
| u05-5.md:34; cards-exits-106-110.md:20 | SOFT | weaker exit | E107 compares Governor V with Captain W, both non-Native invented leaders, so the exit checks comparing choices but not the "colonial and Native" part of the goal (that part is carried by R8). The card aligns with items.csv; the unit plan has "Sachem W". | None here (the card's choice avoids inventing a Native leader); see For the layer above. |
| cards-exits-106-110.md:28 | SOFT | item shape | E108 holds two asks, and the second ("Tell whether one book shows how every child learned") hints at the G answer. | Leave; if it is reworded later, ask only "What does Jo's book show about learning at home?" |
| u05-5.md:30 | SOFT | wording | "Unit assessment items owned: Q1 ... Q4", but items.csv puts Q1 to Q4 in 5.8 and the unit plan's Owner column says 5.1. | "Items this section feeds:" would be clearer. |
| u05-5.md:95 | SOFT | plan and piece | Plan columns are "who, where, with what"; the card and P108b use "which children, who taught, with what". | Align the plan to the card at the next edit. |
| cards-days106-110.md:86 | SOFT | practice support | Ned's card gives no "who decides", but the P109a key says "Ned and the family agreed". | Add "Ned signed an agreement for four years" at the next edit, or change the P109a key. |
| u05-5.md:65-120 | SOFT | script baseline | plan.py "shape-note" FAIL on days 106 to 110 (no "Shared shape" note); this is in the stored baseline (91 course-wide). | Add the Shared shape notes in a later pass. |

Counts: 3 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above: (1) s05.md field 5: the E107 row says "Sachem W asked for a shared field", E108 says "a child's wooden writing board" and Q1 says "Sachem U", while items.csv s05-E107 (grazing rule), s05-E108 (Jo's prayer book) and s05-Q1b (Captain U) differ. Align the unit plan text to items.csv, or the rows to the plan. (2) s05.md Owner column says "section 5.1" for every day 105 and day 120 item; items.csv puts them in 5.4 and 5.8. (3) s05.md day 107 and Q1 ask for "Metacom's defence of his people" as his interest, but the section's source page gives no reason: either source the interest or drop it.
For the layers below: d106 should carry the Pilgrim and Puritan sentence; d107's record frame should match "Metacom ___."; P109a's "who decides" needs card support.

Checked:
- the plan in full against s05.md fields 2 to 10, days.csv 106 to 110 (goals, codes, notes), items and wrongs rows E106 to E110
- every piece, every card fact and its source, invented people and places marked
- exits: one ask, new case, kind fits the verb, taught before asked, key credits every right answer
- safety and sensitivity: no role play, stop card and right to pass, no home or family disclosure, conversion told plainly, King Philip's War named once
- time on each day for about 30 children

Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. opener.md: the error glosses for AB and O now match the register.
2. u05-5.md day 107: the record frame no longer asks a reason for Metacom.
3. cards-days106-110.md and opener.md: the Pilgrim (left the church) and Puritan (stayed, wanted change) distinction added.

Checks: unitplan.py PASS for u05-5.md; plan.py lines naming u05-5.md are only the baseline shape-note FAILs (days 106 to 110) and notes; printday.py and keypages.py checks report no FAIL; gate.py 0 new failing lines against the baseline, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:5.5": {"courses/social-studies-grade-3/u05-5/cards-days106-110.md": "f3d2d37a3e4c0099", "courses/social-studies-grade-3/u05-5/cards-exits-106-110.md": "da04ecbce02f9760", "courses/social-studies-grade-3/u05-5/key-exits-106-110.md": "50ff830ae7fddd61", "courses/social-studies-grade-3/u05-5/opener.md": "aa3feb893f5b6c88", "docs/courses/social-studies-grade-3/u05-5.md": "1399dfa8117756fb"}} -->
