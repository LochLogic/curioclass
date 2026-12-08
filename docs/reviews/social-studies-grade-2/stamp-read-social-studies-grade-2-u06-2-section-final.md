STATUS: PASS
Line: section social-studies-grade-2 6.2 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-2/u06-2.md in full and all 11 pieces in courses/social-studies-grade-2/u06-2/ (opener, dated strip, strip event cards, Ines and Tavo, Tavan and Pell, bag or person cards, Language Today, town picture and cards, repair cards 77 and 78, exit cards 76 to 78 and its built key). I judged them against s06.md, the days.csv rows for days 76 to 78, items.csv rows s06-X76 to X78c and P76 to P78, and key-pages.csv. Days, codes, goals and minutes (37, 35 and 37) agree. The real cards check out at grade level: Seneca Nation constitution of 1848 and language classes; Cherokee Nation self-government and the Cherokee Immersion School. Native nations are in the present tense and there is no ranking. As found, the section had 4 FIRM: the unit plan's and data's exit s06-X76d (corroboration) was missing from the plan's exits and from day 76; the exit card printed X76d's answer ("Key: one, Lio."); the plan said tables use six strip cards including the gate, against the piece and practice row P76-1 (five cards, gate in the teacher's model only); and section 11's plan points described an old day 77 exit and an old day 78 nation-card rule that contradict section 3.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-2/u06-2.md:34, 78, 84 | FIRM | exit missing (spoken ask never asked) | s06-X76d (Lio, Kay and the copied note) is in items.csv, the s06.md day 76 exit row and key-exits-76-78.md, and is printed as card 4. The plan never lists or times it. | Done: added the X76d bullet, copied from items.csv. Day 76's 5-minute slot is now "Two more asks": three of the six on X76c, the other three on X76d (about 4.5 minutes, as card 4 already says). Evidence line now ends X76d. |
| courses/social-studies-grade-2/u06-2/cards-exits-76-78.md:17 | FIRM | answer printed on a child card | Card 4 ended "Key: one, Lio." The page itself says the key is never printed on a child's card. | Done: removed "Key: one, Lio."; the ask is unchanged. |
| docs/courses/social-studies-grade-2/u06-2.md:76, 82, 84 | FIRM | plan contradicts piece and data | The plan has "six strip event cards" and "each table holds six cards", and says the practice cards include "a gate" with no year. The piece and P76-1 give five table cards, with the gate in the teacher's model only. | Done: "the five strip event cards", "five cards"; the shared shape now lists crosswalk, mailbox, tree, playground and reading corner, "and the gate with no year is in the teacher's model only". |
| docs/courses/social-studies-grade-2/u06-2.md:146 | FIRM | section contradicts itself | Plan points said the day 77 exit "becomes song, boots, pan and a rolled map" (it is teapot, rug, rolled map and folktale) and that the day 78 nation card comes from the local nation, or is asked in E78b's place (it is the reserved Seneca card). | Done: plan points now describe the real X77 and X76d, and the Seneca card, never the local nation. |
| courses/social-studies-grade-2/u06-2/cards-exits-76-78.md:32 | SOFT | stem wording | The printed X78b and the plan say "added to the town". items.csv and the built key say "do for the town". The same answer scores either way. | For the layer above: change the s06-X78b stem to "added to the town", which matches s06.md and the card. |
| key-exits-76-78.md (built) X78 wrongs | SOFT | error label | A token on card 1 (night market) or card 2 (orchard) is tagged L ("nation passed over"). That is not error L as the register defines it ("Native nations are gone"). | For the layer above: wrongs.csv for s06-X78, card 1 or 2: tag as "card that shows another group" (M or a new note), not L. |
| courses/social-studies-grade-2/u06-2/cards-strip-events-day-76.md:21 | SOFT | wording drift | Pip's J and C lines (2022 before 2010; "say 2016") differ from the plan's register (2021 before 2016; "say 2015"). | Use one pair of lines; either works. |
| courses/social-studies-grade-2/u06-2/cards-bag-or-person.md:12 | SOFT | practice row | The piece has eight cards (adds "a recipe told aloud"); P77-1 lists seven. | For the layer above: add "a recipe told aloud" to the P77-1 stem and answer. |
| docs/courses/social-studies-grade-2/u06-2.md:105, 106 | SOFT | sourcing wording | "sources 72B to 72D, checked" and "78A to 78C, checked" against field 1's "source to check". | Write "source to check" until the sources.csv rows exist. |

Counts: 4 FIRM, 5 SOFT.

Items whose printed task or key changed: s06-X76d. The ask is unchanged; the answer printed on the child card was removed.
For the layer above: (1) items.csv s06-X78b stem: "Say what the families who have always lived in Eddyford added to the town." (2) wrongs.csv for s06-X78, cards 1 and 2: replace error L with a fitting letter. (3) items.csv s06-P77-1: add "a recipe told aloud" to the cards and to the "in a person" answer. (4) s06.md field 5, item 2 Owner (see the 6.1 report).
For the layers below: day 76 should hear X76c from three of the six and X76d from the other three in its last ask slot, and give the tables five strip cards (gate in the teacher's model only).

Checked:
- days.csv rows 76 to 78; exits X76 to X78c word for word against items.csv (X76d added, X78b wording SOFT)
- minutes per day, including the rotating six at about 45 seconds each
- pieces against the plan and practice rows
- real cards (Seneca, Cherokee, Posadas day 78 line), Native present tense, no ranking, town lines only by teller permission with names off
- keys credit open answers
- unitplan.py, plan.py, printday.py and keypages.py checks; gate.py

Not checked: day files.

The read found 4 FIRM. Fixed and re-checked:
1. u06-2.md: X76d added to the exits, timed on day 76 and added to the evidence line.
2. cards-exits-76-78.md: "Key: one, Lio." removed from card 4.
3. u06-2.md: five strip cards, gate in the teacher's model only.
4. u06-2.md: section 11 plan points corrected.

Checks: unitplan.py PASS (u06-2.md); plan.py has no section-specific line; printday.py and keypages.py pass; gate.py: 0 failing findings against the baseline and no "day changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:6.2": {"courses/social-studies-grade-2/u06-2/blank-dated-strip.md": "a0460b044bfca230", "courses/social-studies-grade-2/u06-2/cards-bag-or-person.md": "dd7542e30af8c20b", "courses/social-studies-grade-2/u06-2/cards-exits-76-78.md": "8d66ca192c962be7", "courses/social-studies-grade-2/u06-2/cards-ines-tavo.md": "43170eb468fcdc05", "courses/social-studies-grade-2/u06-2/cards-language-today.md": "18767aabd21b736a", "courses/social-studies-grade-2/u06-2/cards-repairs-77-78.md": "72f17086c36e6b4b", "courses/social-studies-grade-2/u06-2/cards-strip-events-day-76.md": "e9b240f920b4ad62", "courses/social-studies-grade-2/u06-2/cards-tavan-pell.md": "8e7915ebd98748f7", "courses/social-studies-grade-2/u06-2/cards-town-day-78.md": "ed4ce1f53edf3fbe", "courses/social-studies-grade-2/u06-2/key-exits-76-78.md": "c67f46ab7ac33bfe", "courses/social-studies-grade-2/u06-2/opener.md": "526a4f0c3055996a", "docs/courses/social-studies-grade-2/u06-2.md": "61e61ac87614239f"}} -->
