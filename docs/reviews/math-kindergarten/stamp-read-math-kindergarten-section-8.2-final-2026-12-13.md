STATUS: PASS
Line: section math-kindergarten 8.2

Read in full, cold: the section plan docs/courses/math-kindergarten/u08-2.md and every piece in courses/math-kindergarten/u08-2/ (opener, teacher-key pointer, key-teacher packet, four book pages, two story pages per day 144 and 145, number-clue-142, count-meaning-143, exit-140 to exit-145, practice-140 to practice-145). I judged them against s08.md, the days.csv rows for 140 to 145, the items.csv and wrongs.csv rows for the section, the course frame, scope and sequence and DEFAULTS lines, and section 8.1's register and roster where 8.2 picks them up. The plan agrees with the unit plan and data on days, kinds, goals, codes, owned items (B140 x3, B141, S144 x2, S145 x2, A142, A143, the day 142 transfer closure), tools (none), supplies, safety and minutes. Every count in every picture is right: 13 and 15 loops, 3+5 rings and 5+5 triangles, 12 crayons, 14 tabs, 9 pencils (5 and 4), 6 and 2 tiles, 8 flags, 18 rings, 17 and 18 squares. As found, the section had four FIRM faults: the plan's A142 read-aloud line did not match the data stem, and three standalone practice pieces were stale. practice-145 printed an unknown-position equation (4 = 3 + □), which the unit limits forbid. All four are fixed. One data fault remains for the lead: several practice "Shown" samples contradict their own keys. The key-teacher packet copies them word for word, so they can only be fixed in the data.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-kindergarten/u08-2.md:55 | FIRM | content | The A142 read-aloud line was "Show the row of fifteen by marking each loop in it." The items.csv stem, number-clue-142.md and key-teacher.md all print "Mark the row with fifteen loops." The plan contradicted its own piece and the data. | Changed the quote to "Mark the row with fifteen loops." The rest of the bullet (row selection and per-loop marks recorded separately) is kept. The check still tests the same thing. |
| courses/math-kindergarten/u08-2/practice-145.md:25 | FIRM | content | The P145-2 panel printed "4 = 3 + □", an unknown-position equation, which s08 Limits forbid ("No ... unknown-position equations"). It also contradicted the data and key ("Show supplied three strips/one arrival, incorrect 3 = 3 + 1") and the panel that day 145 actually prints. | Replaced the SVG with day 145's P145-2 panel: three strips, one arriving, the supplied wrong "3 = 3 + 1", and a correction box. |
| courses/math-kindergarten/u08-2/practice-144.md:25 | FIRM | content | The P144-2 panel had no moved-region box. The data and key say "separate moved-region box. Copy crossed-out disk there", which the piece could not support. | Replaced the SVG with day 144's P144-2 panel, which has the box at x=450. |
| courses/math-kindergarten/u08-2/practice-143.md:15 | FIRM | content | The P143-1 panel drew two closed boxes. The data and key call for "first already selected with a partial enclosing line open toward other group". | Replaced the SVG with day 143's P143-1 panel (open boundary M205,15H15V65H205). |
| courses/math-kindergarten/u08-2/exit-145.md:16 | SOFT | content | The plan says "eight on display, storage box empty" and the data says "Keep displayed/stored regions distinct", but the picture draws no storage region. A child can still solve it by crossing out, so this is SOFT. | Optional: draw a small labeled-by-picture empty box beside the flags. |
| courses/math-kindergarten/u08-2/exit-140.md:16 | SOFT | other | The data and day 140 call the boxes "tall". They are drawn 65 by 65, and the crayons are also tall outlines. | Optional: draw the boxes taller than wide, or say "the two big squares are boxes". |
| courses/math-kindergarten/u08-2/exit-142.md:16 | SOFT | key | The cube picture's front face is a drawn square. A child who traces only that face has traced four equal sides of a flat face. The key ("Both squares only ... not whole cube") does not say how to mark that. | Add to the X142 look-for (data) that tracing a solid's face alone gets a descriptive note, not shown or G. Left for the key reader. |
| courses/math-kindergarten/u08-2/practice-145.md:15 | SOFT | content | The key says "Enclose both supplied parts", but the arriving strip is only the text "+ 1", so only one part is drawn. | Optional: draw the one arriving strip. |
| courses/math-kindergarten/u08-2/number-clue-142.md (printed via d142 Side 2) | SOFT | rule4 | Day 142 prints the A142 rows on Side 2 just under the P142-3 practice row. The plan says to print each source on its named sheet and hold it. Children can see the rows during practice minutes. | Print number-clue-142.md as its own half sheet, as the plan's "Paper evidence" says. |

Counts: 4 FIRM, 5 SOFT.
Items whose printed task or key changed: s08-P143-1, s08-P144-2, s08-P145-2. Only the pictures in the standalone practice pieces changed, synced to the day pages, which already printed the corrected pictures. No stem or key changed.
Data fixes for the lead:
- items.csv `samples`: replace the "Shown:" sample (and in wrongs.csv the `shown` text) so each matches its own key:
  - s08-P140-2 and s08-R141: "16 ... sixteen" -> "18 ... eighteen" (both Shown and Not yet seen).
  - s08-P141-1 and s08-R142: "two further ones, twelve" -> "seven further ones, seventeen"; Not yet seen "with two outside" -> "with seven outside".
  - s08-P141-2: "Shown: 12; 12 = 10 + 2" -> "Shown: 17; 17 = 10 + 7"; Not yet seen -> "Calls one token and seven more eight".
  - s08-P142-3: "Shown: 12; twelve selected paper squares" -> "Shown: 18; eighteen selected squares"; Not yet seen "eleven" -> "seventeen".
  - s08-Q140 to s08-Q145: the Shown stretch "six, seven, eight" (and "eight, nine, ten", "twelve, thirteen, fourteen", "sixteen, seventeen, eighteen", "thirty-six ...", "forty-six ...") -> that day's own supplied stretch from the key.

  key-teacher.md copies these word for word, so it self-contradicts until the data changes. Regenerate it afterward.
- items.csv s08-B141-teen `steps`: "practice repairs supplied twelve model" -> "practice repairs supplied seventeen model". The plan, practice-141 and day 141 all use seventeen.

For the layer above:
- s08.md field 6, I (day 140): "nineteen written with its digits swapped ... beside the 19 numeral card". If day 140 shows a 19 card, day 141's exit E141 (nineteen tabs) is no longer a fresh case (rule 4). Change to "eighteen ... beside the 18 numeral card", which is what u08-2 uses.
- s08.md field 6, F (day 141): "one counter and four called fourteen instead of ten counters and four" uses the B141-teen case (fourteen tabs) as a teaching example. Change to "one counter and seven called seventeen instead of ten counters and seven".
For the layers below: day faults, all fixed in the days report:
- Exit observation rosters on all six days contradicted the plan's rotation.
- d140: "error x" for a backward run, and no P repair slot.
- d141 and d142: wrong quantities at home and in Tomorrow.
- d143: A143 given four minutes, not five.
- d144: the S144 notation ask and same-version telling were missing.
- d145: share and explain turns were missing, and C was in the wrong slot.
Checked / not checked:
- Checked: every plan field against s08 and the days.csv rows; every piece's stem against items.csv; every count in every SVG; the key packet's stems and keys against data; safety (large paper pieces, adult cuts, no food, no home or family questions); "Invented for practice." on every child page; no key on a child page.
- Not checked: lines 153 to 510 of key-teacher.md (the G game cards copied from data) were skimmed, not solved; that is the blind key read's job. Pieces of section 8.1 were read only where days lean on them. Noted, not mine: u08-1.md line 135 sets day 139 to roster 13 to 18, but d139 uses 25 to 30. 8.2 now follows its own plan (19 to 24 on day 140).
The read found 4 FIRM. Fixed and re-checked:
1. u08-2.md:55, A142 quote set to the data stem.
2. practice-145.md, P145-2 panel replaced: no unknown-position equation; matches key and day.
3. practice-144.md, P144-2 panel now has the moved-region box.
4. practice-143.md, P143-1 panel now has the open boundary.
daycheck.py after fixes: clean

## Lead data fixes (2026-12-13)

- items.csv samples (and wrongs.csv `shown` where the Not yet seen line changed) now match each key: s08-P140-2 and s08-R141 (18, eighteen); s08-P141-1 and s08-R142 (seven further ones, seventeen; with seven outside); s08-P141-2 (Shown: 17; 17 = 10 + 7); s08-P142-3 (Shown: 18; eighteen selected squares; Not yet seen: records seventeen); s08-Q140 to s08-Q145 Shown stretches set to each day's supplied stretch (Q144 and Q145: one, two, three, ... to fifty and one hundred).
- s08-P141-2 Not yet seen is "Calls one token ten and seven more seventeen." (the error F pattern of the original row and errors.csv), not the report's "Calls one token and seven more eight", which the F register does not describe. Item-level choice.
- items.csv s08-B141-teen steps: supplied twelve model -> supplied seventeen model.
- key-teacher.md (u08-2) synced word for word for all thirteen rows.
- Not applied: the optional Q145 steps change (echo only the bridges); it is a timing choice, not a disagreement. s08.md field 6 I and F examples (layer above).

Checks after: plan.py tables (0 files changed; s08.md unchanged); plan.py check 12 FAIL, the same 12 known same-stem lines; daycheck.py 8.1, 8.2, 8.3 no FAIL lines.

<!-- read-hashes {"section:math-kindergarten:8.2": {"courses/math-kindergarten/u08-2/book-blocks.md": "131fc05f1420f04e", "courses/math-kindergarten/u08-2/book-empty.md": "63a248ea31919be2", "courses/math-kindergarten/u08-2/book-tabs.md": "63cad30b3d89fe13", "courses/math-kindergarten/u08-2/book-teen.md": "9746f9109a5baf19", "courses/math-kindergarten/u08-2/count-meaning-143.md": "077831699322c8c1", "courses/math-kindergarten/u08-2/exit-140.md": "2aba56941f6635f8", "courses/math-kindergarten/u08-2/exit-141.md": "61d76a69015a5757", "courses/math-kindergarten/u08-2/exit-142.md": "cb7ddf33b2fcff23", "courses/math-kindergarten/u08-2/exit-143.md": "792e8c6faac1d3b8", "courses/math-kindergarten/u08-2/exit-144.md": "9e317b815b7860bd", "courses/math-kindergarten/u08-2/exit-145.md": "d144fc2e821ce5cd", "courses/math-kindergarten/u08-2/key-teacher.md": "f50d5727c238f4b9", "courses/math-kindergarten/u08-2/number-clue-142.md": "48d587667b381d49", "courses/math-kindergarten/u08-2/opener.md": "801f91bc05e6d8b1", "courses/math-kindergarten/u08-2/practice-140.md": "ec5c405f8e69195e", "courses/math-kindergarten/u08-2/practice-141.md": "2096fff71303d14d", "courses/math-kindergarten/u08-2/practice-142.md": "7431e058e8cc80e8", "courses/math-kindergarten/u08-2/practice-143.md": "bc95d9016792dc1b", "courses/math-kindergarten/u08-2/practice-144.md": "631c35eadc1a1711", "courses/math-kindergarten/u08-2/practice-145.md": "38086a3b0616be6f", "courses/math-kindergarten/u08-2/story-144-join.md": "26ff11ce341999b6", "courses/math-kindergarten/u08-2/story-144-take.md": "e71b8556ccab6353", "courses/math-kindergarten/u08-2/story-145-join.md": "2a46c4219047138b", "courses/math-kindergarten/u08-2/story-145-take.md": "a3c6ea7b1a1206fe", "courses/math-kindergarten/u08-2/teacher-key.md": "007d9c20bd47ea78", "docs/courses/math-kindergarten/u08-2.md": "3b13c381a2ab46c4"}} -->
