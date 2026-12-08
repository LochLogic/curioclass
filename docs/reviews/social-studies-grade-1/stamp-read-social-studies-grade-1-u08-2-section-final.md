STATUS: PASS
Line: section social-studies-grade-1 8.2 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-1/u08-2.md in full and its seven pieces (opener, Ama and Lena cards, ranked sets, bookshops and Shops C and D, My Choice Mat, My Two Shops Page, exit cards 85 to 87, repair cards), against s08.md, days.csv rows 85 to 87, items s08-X85 to s08-X87 and s08-E3a to s08-E4, wrongs.csv and sources.csv 85A to 87A. Days, codes, owned items 3 and 4, collection and revision days and the values-neutral handling of shops agree with the layers above. The copied exits did not: the E85 mark and spoken case, the E86 extra ask and the E87 second ask differed from items.csv. The Ines card set in the plan also differed from its piece. The day 85 exit picture cued the answer. All found FIRMs are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u08-2.md:31-32 | FIRM | copy of data | E85 mark was "Put tokens on what Neri can pay for", and the spoken ask was about Neri. Items s08-X85 (circle yes or no) and s08-X85b (a new case, Nia, 6 tokens, book 2, game 5) and the exit card say otherwise. | Rewrote E85 mark, spoken asks, answers and wrongs to match X85 and X85b (done). |
| docs/courses/social-studies-grade-1/u08-2.md:36, :40 | FIRM | copy of data | E86 had a second spoken ask not in s08-X86. The E87 second ask was "Who made each card, and what for?" where s08-X87 and the card say "Does Stall A's card prove it plants trees?" | Made E86 a single ask. Set E87 asks and answer to the item's (done). |
| docs/courses/social-studies-grade-1/u08-2.md:81 | FIRM | self-contradiction | Plan says Ines's set is "a bell, a ribbon spool, a sticker sheet"; the piece and day file use a button card (ribbon is the day 93 fresh-try case X93b). | "a bell, a button card, a sticker sheet" (done). |
| courses/social-studies-grade-1/u08-2/cards-exits-85-87.md:14 | FIRM | item gives away | The picture "a happy Neri with the puzzle" shows the outcome (one thing bought) for "can Neri pay for both?". It was left over from the old spoken ask. | Picture removed (done). |
| docs/courses/social-studies-grade-1/u08-2.md:47-48 | SOFT | minutes | Error table: C repair "Opening of 86, 3 minutes" (day 86 and handbacks give 2). M and N "Opening of 87, 3 minutes" (day 87 and handbacks give 4). Repair card file says 3 for both. | Set the table and repair card to 2 (C) and 4 (M and N). |
| docs/courses/social-studies-grade-1/s08.md:98 | SOFT | layer above | Goal map says day 86 practice uses "six tokens"; Ines has 7 (correct for her prices). | s08 goal map: "with seven tokens". |
| docs/courses/social-studies-grade-1/u08-2.md (days 85 to 87) | SOFT | check | plan.py shape-note FAIL, course-wide baseline. | Course-wide pass. |

Counts: 4 FIRM, 3 SOFT.

Items whose printed task or key changed: s08-X85 (exit card picture removed; stem and key unchanged)
For the layer above: sources.csv 86A "why" names a "ribbon spool": change to "button card". s08 field 5 exit table: day 85 spoken uses Neri and day 87 spoken asks differ from items X85b and X87; align the table to items.csv. s08 goal map day 86: "seven tokens".
For the layers below: day 85 file: if it describes the exit picture, drop "a happy Neri with the puzzle" (grep found none).

Checked:
- Plan vs s08, days.csv 85 to 87, items X85 to X87 and E3a, E3b, E4, wrongs C, D, M, N, handbacks.
- Token arithmetic on every card: Ama 5+6=11>8; Lena 6+5=11>9; Kofi, no two fit in 6; Ines, no two fit in 7; Sami, Reya; Neri 3+4=7>5; Nia 2+5=7>6.
- Shop cards say they are self-made; no shop is "the good one"; packet cases are not used.
- Minutes on each day.
- unitplan.py, plan.py, printday.py, keypages.py, gate.py.
Not checked: day files.

The read found 4 FIRM. Fixed and re-checked:
1. u08-2.md E85 rewritten to match s08-X85 and s08-X85b.
2. u08-2.md E86 single ask; E87 asks and answer match s08-X87.
3. u08-2.md day 86: ribbon spool changed to button card.
4. cards-exits-85-87.md: removed the "happy Neri with the puzzle" picture.
Checks: unitplan.py PASS for u08-2; plan.py only course-wide shape-note lines; printday.py and keypages.py no FAIL; gate.py 0 failing, no new failing lines, no "changed upstream". Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:8.2": {"courses/social-studies-grade-1/u08-2/cards-ama-and-lena-day-85.md": "71bafd1f78f9e3ed", "courses/social-studies-grade-1/u08-2/cards-bookshops-day-87.md": "c4700e9fb2b7c7be", "courses/social-studies-grade-1/u08-2/cards-exits-85-87.md": "ca20d83bdd690194", "courses/social-studies-grade-1/u08-2/cards-ranked-sets-day-86.md": "205514038804cce5", "courses/social-studies-grade-1/u08-2/cards-repairs-section-8-2.md": "d97d3744f8ff0d64", "courses/social-studies-grade-1/u08-2/opener.md": "15548f8da17fd174", "courses/social-studies-grade-1/u08-2/sheet-my-choice-mat-day-86.md": "30fe8780491315d2", "courses/social-studies-grade-1/u08-2/sheet-my-two-shops-page-day-87.md": "d15158328d426a18", "docs/courses/social-studies-grade-1/u08-2.md": "15d2e0932ee45bf3"}} -->
