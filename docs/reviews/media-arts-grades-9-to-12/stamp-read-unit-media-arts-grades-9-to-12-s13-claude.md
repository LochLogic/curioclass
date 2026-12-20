STATUS: PASS
Line: unit media-arts-grades-9-to-12 13

I read docs/courses/media-arts-grades-9-to-12/s13.md in full and its merged view (`plan_facts.py`). I checked it against the frame (Units row 13, Seams, Models carried, the Level 3 mid-year check, Scored evidence on tool-use observation), the scope and sequence (Unit 13), the days.csv rows for days 359 to 396 (all columns), the arts.csv rows ma-g11-ideas, ma-g11-craft, ma-g10-ideas and ma-g10-craft, the words-file lines for the five ids, APPROACH.md, STANDARD.md, UNIT-PLAN.md and AGENTS.md. The day list matches days.csv. The counts are right (U9, F4, A21, C2, R2 = 38). All five ids have the frame's evidence form. The two critique stages (377, and 382 team to team) are each followed by a revision (378, 383). The tool-use look-for is observed on 390 to 392 only: 10 students x 90 s = 15 min of a 37-minute working session, and never on day 395. The checkpoint is 6 teams x 4 min = 24 at one table, and the screening is 39/45. "Innovative" from the IIIc words line is covered by naming one innovative tool or method. The hazards (no strobe, cleared public space, low-power lamps) match the frame. Facts: Molnár (1924 to 7 December 2023), *(Des)Ordres* 1974 (concentric squares disrupted by chance; the V&A holds a sheet, E.271-2011); Lozano-Hemmer (born 1967), *Vectorial Elevation*, Zócalo 1999 to 2000, 18 searchlights directed online. All are right. `unitplan.py check` prints PASS. The verdict is PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:17, 140 | SOFT | source | The Molnár links are bare domains (centrepompidou.fr, toledomuseum.org). I found no Pompidou holding of *(Des)Ordres*, and Toledo's "Infinite Images" page lists the sheet as a private collection. The frame asks for "a museum's page" for the work. | Link the V&A's own record, `https://collections.vam.ac.uk/item/O1193781/desordres-drawing-vera-molnar` (E.271-2011), and keep Toledo's essay page as secondary. |
| s13.md:14 (and day list 368) | SOFT | data-agreement | Day 368 ("Framing the question ... the question card") is coded MA:Pr5.1.IIIc in days.csv. Framing the question is IIIb's action. The plan copies the code, so the IIIb study days are only 359 and 369. The ids are still taught and assessed, so this is not a gap. | See the data fix below. Then Parts reads "`MA:Pr5.1.IIIb` (study 359, 368, 369 ...)" and drops 368 from IIIc. |

Counts: 0 FIRM, 2 SOFT.
Data fixes for the lead: days.csv day 368, codes `MA:Pr5.1.IIIc` -> `MA:Pr5.1.IIIb` (the goal is "Framing the question"; the words line for IIIb is "frame questions and solve complex challenges").
For the layer above: none
Checked / not checked:
- Checked: day list, counts and codes; frame evidence per id; critique and revision order; tool-use observation arithmetic; checkpoint and screening minutes; the mid-year sample (397, Cr2.1.III); safety against the frame's hazards; family note EN/ES and leave-out ids; maker facts via V&A, Toledo and search; gate PASS.
- Not checked: the lozano-hemmer.com page itself; whether "Molnart" names the 1974 program (not confirmed and not flagged).
The read found 0 FIRM. This is a no-edit final: nothing was changed.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:13": {"docs/courses/media-arts-grades-9-to-12/s13.md": "7e70a0a8bd908d5c"}} -->
