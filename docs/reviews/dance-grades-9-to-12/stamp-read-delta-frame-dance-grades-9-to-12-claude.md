STATUS: PASS
Line: delta frame:dance-grades-9-to-12
RIPPLE: yes (data changed under units 7 (day 170 goal), 8 (day 210 content note), 12 (days 356, 360, 362 led turns), 14 (end days 437, 438, 439), 15 (days 467 and 470 led turns; concerts days 471 and 472, week 31) and 18 (days 587 to 596 led turns))

Round 6 final read, nothing edited. I read the whole frame diff since the last passing read (stamp.py "delta frame:dance-grades-9-to-12", three hunks: lines 166-169, 183-185, 348-365) and change-log items 1 to 8 in r/ufix3/changes-frame.md (items 7, 9 and 10 touch s11.md and s04.md, outside this node). New since round 5 is only the unit 14 row (item 8): its end-of-unit assessment is now "(a showing day with the revision record, a peer discussion day, then the kept pieces)". It matches days.csv: day 437 is the showing with the revision record (DA:Cr3.1.IIIa), day 438 is the peer discussion with DA:Re9.1.IIIa marked live, and day 439 holds the kept pieces (DA:Re7.1.IIIb, DA:Re9.1.IIIa, DA:Cr3.1.IIIb). It also matches scope lines 339-341, and the row's id-by-id items (Cr3.1.IIIa as a kept piece with a look-for; Re9.1.IIIa as spoken and kept) fall on those days. The r/dd6f/ folder held no contributor report to check. I checked every unit row (1 to 19) against days.csv again:
- Day counts all match (12, 38, 34, 38, 34, 6, 40, 34, 40, 36, 6, 40, 34, 40, 36, 70, 24, 40, 22).
- Each mid and end day matches its row's evidence and codes.
- The "about day N" checkpoints match: unit 2 day 30 is unit day 18; units 16, 17 and 19 sit at unit day 10, unit 16 also at day 30, and unit 18 at day 596, which is unit day 20.
- All concerts are in week 31 (days 154, 313, 471, 472).
- The unit 12 led turns fall on days 356, 360 and 362.
- The unit 15 led turns are 15 on day 467, before the technical runs on days 468 and 469, and the rest on day 470.
- The unit 18 turns are five each on days 587, 589, 591, 593 and 595, with the last on day 596.
- Pavement's content note goes out before band day 210, the day it is described.

I re-opened both sources:
- Grupo Corpo's Benguelê page confirms 1998, the maracatu, candomblé and congado rhythms, and stomping, hip, shoulder and pelvic thrusts in place of classical steps.
- Kyle Abraham's Pavement page (kyleabrahamdancevanguard.org) confirms Homewood and the Hill District and "discrimination, genocide". Reviews (the Guardian, via inkl; the MacArthur Foundation page) support gang warfare, crack cocaine, gunshots and mock arrest.

unitplan.py check: all PASS, 0 FAIL. Verdict: PASS. No FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-9-to-12/frame.md:353 | SOFT | source | "Pavement (United States, 2012, hip hop and modern dance; the company's page)": the company's page names no dance style. This wording was there before this diff. | "(United States, 2012, hip hop and modern dance; the company's page and reviews)" |
| docs/courses/dance-grades-9-to-12/frame.md:350, 355, 360 | SOFT | clarity | The units 5, 10 and 15 end-of-unit parentheticals ("the concert(s), then the process record / the capstone") leave out the first end day: the dress rehearsal on days 153 and 312, and the led rehearsal on day 470. Each of those days is still named in its item, so there is no contradiction. | Optional: "(the dress rehearsal, the concert, then the process record)"; for unit 15, "(a led rehearsal, the concerts, then the capstone)" |
| data/plans/dance-grades-9-to-12/days.csv day 596 (layer below) | SOFT | data | The frame unit 18 row puts the last led turns on day 596. Days 587 to 595 cover 25 turns, but the day 596 note does not record the last five. | Append to the day 596 note: "The last five leaders' 5-minute led turns watched live today; marks close today." |
| data/plans/dance-grades-9-to-12/days.csv day 470 (layer below) | SOFT | data | The frame unit 15 row puts half the led turns on day 470, but the day 470 note does not record them. | Append to the day 470 note: "The other 15 students each lead a 90-second turn, watched live; marks close today." |
| data/plans/dance-grades-9-to-12/days.csv day 170 (layer below) | SOFT | data | The new Benguelê goal is about rhythm and hip and pelvic movement, but the day is still coded DA:Pr4.1.IIa (space in ground and aerial sequences). | Add to the goal: "...; how its group uses space on purpose, watched for day 200". Or recode the day to DA:Pr4.1.IIb. |

Counts: 0 FIRM, 5 SOFT.
Data fixes for the lead: none (the days.csv items are SOFT and optional).
For the layers below: days.csv days 470, 596 and 170 as in the table (SOFT).
Fixed and re-checked: none (final read)

<!-- read-kind delta -->

<!-- read-kind delta -->
<!-- read-hashes {"frame:dance-grades-9-to-12": {"docs/courses/dance-grades-9-to-12/frame.md": "b2b967b2acf71caa"}} -->
