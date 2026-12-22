STATUS: PASS

Line: days computer-science-grade-1 7-14

I read cold the teacher and student pages of d007 to d014, with the section plan, s02 and every piece they use. Part minutes sum to 30 and match check_min on every day (day 13 is 3/5/18/4; day 14 is 3/8/2/10/5/2). I recomputed the one-adult, 30-child hearing arithmetic. The Partners hearing, the day 11 and 12 observation visits, the day 13 table visits (6 x 30 s per table) and the day 14 table visits and 25-minute path all fit. The four invariants hold on every day: retrieval warm-up, Show with a teacher move, an On your own floor, and an Exit ticket with a Tomorrow hand-off. The exits are new cases, hand-offs match both ways, and the safety and disclosure lines match days.csv. No key marks a right answer on a child page. No FIRM fault was found. I made two SOFT-level fixes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d009.md:71 | SOFT | safety | At home said "Cut a paper pencil." with no adult named for the scissors. | Fixed: "An adult cuts a paper pencil." |
| d014.md:69 | SOFT | exit | The Exit ticket collected X14a2 and X14a10, but days.csv names s02-X14 (the ribbon reason) as the day exit. | Fixed: added "The day exit is the ribbon reason [[s02-X14]]." |
| d012.md:65 | SOFT | timing | The exit adds to exactly 4 min. The scan of 30 held-up slips (about 10 to 15 s) is not budgeted. | Not changed (a day-12 plan edit would be needed too). Scan while the first partner explains. |
| d014.md:50 | SOFT | timing | "Groups: return and repair" in 2 min packs returning four sets of papers, a rehearsal, reading Jobs and Ribbons, and marking. | Trim to returning two sets, or accept as is. |
| d010.md Teach | SOFT | timing | The 3-min Teach is dense: assigning 15 pairs, reviewing the grid, modeling and a scan. | Cut the jotted sketch from Teach into Together. |
| d007.md Together | SOFT | timing | The 4-min Together is tight: show cards, elicit parts, draw 4 actions. | Draw 3 actions. |
| d011.md and d012.md share ranges | SOFT | share range | Teach plus Together 36.7% (range 25 to 35). Partners 16.7% on days 7, 8 and 11. The minutes come from days.csv. | None here. Data owns it. |

Counts: 0 FIRM, 7 SOFT. Per day: d007 1, d008 0, d009 1, d010 1, d011 1, d012 2, d013 0, d014 2. (The share-range line counts once, for d011 and d012; d007 and d008 also carry the Partners share, which I count with d011.)

Items whose printed task or key changed: none.

Data fixes for the lead: none.

For the layer above: none.

Checked / not checked:
- Checked: the day pages against days.csv (check_min, exit, opens, retrieves, supplies, safety), items.csv, handbacks.csv and errors.csv. Piece geometry and text for the keyed pictures. The first-grade reading load. US spelling, no em dashes, "Curio Class" in full, no product names.
- Not checked: art quality. The outside sources for the day 11 claims online.

The read found 0 FIRM. Fixed and re-checked:
1. None. Two SOFT edits made (d009 adult cuts; d014 names s02-X14). One extra word cap failure in d014 (452 words against 450) from my first wording was shortened and cleared.

Checks after fixes: clean. daycheck reports d007 to d014 0 failures and 0 FAIL lines. dayshape triage ok 21. `unitplan.py check` PASS.

<!-- read-hashes {"day:computer-science-grade-1:10": {"courses/computer-science-grade-1/u02-1/d010.md": "536193a6455e44fb"}, "day:computer-science-grade-1:11": {"courses/computer-science-grade-1/u02-1/d011.md": "c4509001243c3b32"}, "day:computer-science-grade-1:12": {"courses/computer-science-grade-1/u02-1/d012.md": "49238ff8c69372c6"}, "day:computer-science-grade-1:13": {"courses/computer-science-grade-1/u02-1/d013.md": "b109666bc89eeed0"}, "day:computer-science-grade-1:14": {"courses/computer-science-grade-1/u02-1/d014.md": "51e9311c9556447f"}, "day:computer-science-grade-1:7": {"courses/computer-science-grade-1/u02-1/d007.md": "bb22241db7481bc2"}, "day:computer-science-grade-1:8": {"courses/computer-science-grade-1/u02-1/d008.md": "5dc3cf7ba68b096b"}, "day:computer-science-grade-1:9": {"courses/computer-science-grade-1/u02-1/d009.md": "fe2ddf7f769685b9"}} -->
