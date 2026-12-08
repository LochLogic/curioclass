STATUS: PASS
Line: section social-studies-kindergarten 3.1 (trusted final read)

Read the section plan docs/courses/social-studies-kindergarten/u03-1.md in full and its pieces cards-exit-20-21.md, cards-wonder-wall.md, family.md, opener.md, picture-map-classroom.md and record.md, against s03.md, days.csv days 20 and 21, items.csv s03-X20, s03-X21, s03-X21b and s03-E1, the progression row ssk-position-words, DEFAULTS.md, UNIT-PLAN.md and the social studies lens. Verdict as found: one FIRM. The plan's E20 spoken prompt was different from the printed card, items.csv s03-X20 and the day it feeds. Everything else agrees: days, kinds, codes, the 4/6/8/2 day 20 split, the viewpoint and between controls, no home questions, and a family note that never asks for an address. Fixed; PASS after the fix.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u03-1.md:25 | FIRM | layer contradicts itself / data | E20 spoken was "Which child is between the drum and the easel? Say where that child is." But cards-exit-20-21.md:18 and items.csv s03-X20 ask "Where is the drum? Name the two things beside it." The plan's version also gives its answer away in the stem. | Spoken line and answer now copy s03-X20: "Where is the drum? Name the two things beside it."; answer: the drum is between the dotted-shirt and striped-shirt children; wrong "next to the striped child" (J). Done. |
| courses/social-studies-kindergarten/u03-1/picture-map-classroom.md:14 | SOFT | clarity | On a top-down map, "behind" and "in front of" read as nearer the top or bottom edge is a convention that a five-year-old could take as a fact about the room. | Add one line telling the teacher to say "on this page" each time these two words are used on the map. |
| courses/social-studies-kindergarten/u03-1/record.md:13 | SOFT | clarity | "the child's group day, 20 to 28: six children to each day" gives 54 slots for 30 children over nine days, so it is unclear which days a child repeats. | Say "five groups of six, rotating through days 20 to 28 (each child about twice)". |
| courses/social-studies-kindergarten/u03-1/cards-exit-20-21.md:22 | SOFT | consistency | Card 20 has the "This is a pretend card" line; card 21 has none. | Add the same line before card 21. |
| data/plans/social-studies-kindergarten/items.csv s03-E1 | SOFT | one ask | plan.py one-ask: the stem has two questions. This is data, so it is listed for the layer above. | See below. |

Counts: 1 FIRM, 4 SOFT.

Items whose printed task or key changed: none (the plan's E20 line now copies s03-X20; no piece or data item was changed).
For the layer above: s03.md field 5, exit table row 20: change the spoken part to "Where is the drum? Name the two things beside it." with the answer "the drum is between the two children (both named)". This matches items.csv s03-X20 and removes the stem that gives the answer away. items.csv s03-E1: split it into two asks, or accept it as one item with two look-fors.
For the layers below: none (d020 and d021 already use the s03-X20 and s03-X21/X21b prompts).

Checked:
- Days, kinds, goals, codes and minutes against days.csv and s03.md (day 20 split 4/6/8/2 as in the unit plan).
- E20 and E21 against items.csv, the cards and the key: one mark, a fresh case, a fair key, both errors lettered.
- Errors A, J and K against the register and contrasts; puppet-only wrong examples.
- Safety and sensitivity: no home questions, no photos of children, wonders unnamed, family note.
- Progression row ssk-position-words (eight words, the viewpoint).
- unitplan.py: u03-1.md PASS. plan.py: the shape-note FAILs for days 20 and 21 were there before this read (gate baseline). gate.py: 0 new failing.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked: (1) u03-1.md:25, the E20 spoken prompt, answer and wrong answer now match s03-X20 and the card.
Checks: unitplan.py PASS for u03-1.md; plan.py has no new lines for this file (shape-note was there before this read); gate.py reports 0 new failing findings and no "changed upstream" lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:3.1": {"courses/social-studies-kindergarten/u03-1/cards-exit-20-21.md": "1d97fcef691f6a8f", "courses/social-studies-kindergarten/u03-1/cards-wonder-wall.md": "bfa894b51b056af6", "courses/social-studies-kindergarten/u03-1/family.md": "1a6efbbbbfb8cc18", "courses/social-studies-kindergarten/u03-1/opener.md": "be5856323b4dab8c", "courses/social-studies-kindergarten/u03-1/picture-map-classroom.md": "2de4fbe83e77b564", "courses/social-studies-kindergarten/u03-1/record.md": "f6079ccd474cf670", "docs/courses/social-studies-kindergarten/u03-1.md": "6de372b44926741b"}} -->
