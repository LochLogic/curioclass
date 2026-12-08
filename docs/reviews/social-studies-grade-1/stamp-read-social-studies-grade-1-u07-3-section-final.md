STATUS: PASS
Line: section social-studies-grade-1 7.3 (trusted final read)

Read cold: docs/courses/social-studies-grade-1/u07-3.md in full and every piece of the node (opener, exit cards 75 to 77, Mo story and quality cards, Pratt read-aloud, stepping stones and helper account, source cards and judgment sheet, near/region/far strip with fallback packets, repair cards), against s07.md, days.csv rows 75 to 77, and items.csv and wrongs.csv rows s07-X75, X76, X76b, X77 and s07-E2, E3, E4. As found, the section failed:
- Day 75's "News" part used an invented record. This breaks the plan's own limit, "No invented news report", and s07 field 5, "do not substitute an invented news report".
- Day 76's supported-work source card was an invented school record, where days.csv day 76 and the plan ask for a verified school bulletin.
- E75 and E76 in the plan did not match the item rows. E76 had benches where the item has a bike rack, and its spoken key credited only "the care picture" where the item credits either picture.
- The Pratt "before" picture asserted "a city with no free library", which the source does not support.
The Pratt facts were checked against the library's history page: businessman, opened January 1886, 32,000 volumes, four branch libraries. All FIRMs are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u07-3.md:58 | FIRM | contradicts unit plan and own limits | Day 75 News read "an invented, dated record ... (no real bulletin was found)" | The teacher now reads a real, dated bulletin from the school's or district's own site, printed with its address and date (unit field 5). The invented reading-buddies record is used only for the pairs' matching. The two bulletins were added to "Still to make" (line 114) |
| courses/social-studies-grade-1/u07-3/cards-source-and-judgment-sheet-day-76.md:13,20 | FIRM | contradicts days.csv and the plan | Source card 2 was "An invented school record card"; days.csv day 76 asks for "verified school-news" | Card 2 is now a line from a real, dated school or district bulletin, different from day 75's; the sheet's choices read "story / news / our log" |
| courses/social-studies-grade-1/u07-3/opener.md:26 | FIRM | contradicts unit plan | "Real news ... cut ... Without one, the invented cards ... carry the day" | Rewritten: news is never invented; the teacher prints two dated pages before day 75; the helper account is invented and labeled |
| docs/courses/social-studies-grade-1/u07-3.md:25,60 | FIRM | contradicts data | E75 listed a "Mark 2" (pick a quality in the record) that s07-X75 and the card do not have, with "two marks (2 minutes)" | E75 is now one mark plus the spoken ask on the read-aloud record; the exit line reads "the mark (1 minute)" |
| docs/courses/social-studies-grade-1/u07-3.md:26 | FIRM | contradicts data; key marks a right answer wrong | E76 used benches and shaded seating; its spoken answer, "consideration or care; the care picture", would mark the rack picture wrong, which s07-X76b credits | E76 now uses the bike-rack case; answer "care or responsibility, with either true picture" |
| courses/social-studies-grade-1/u07-3/readaloud-enoch-pratt-day-76.md:18 | FIRM | claim the source does not support | Before picture: "a city with no free library; people with empty hands" | Now "the city long ago, before the Pratt library opened; people wishing for books to borrow" |
| docs/courses/social-studies-grade-1/u07-3.md:71 | SOFT | heading | "A real helper" introduces an invented helper account | Rename the part "A helper account" |
| courses/social-studies-grade-1/u07-3/cards-exits-75-77.md:16 | SOFT | layer above | X75's spoken ask uses an invented record where s07's exit row asks for an actual verified school bulletin | See "For the layer above" |
| docs/courses/social-studies-grade-1/u07-3.md (days 75-77) | SOFT | checker | plan.py shape-note FAIL on days 75, 76 and 77. This is course-wide and in the baseline | Add a "Shared shape" note when the course does it |

Counts: 6 FIRM, 3 SOFT.

Items whose printed task or key changed: none. The plan copies of X75 and X76 were aligned to items.csv; no item row was changed.
For the layer above: s07.md field 5, day 75 exit row, and items.csv s07-X75 disagree. The unit row requires the spoken ask to use "an actual verified report: a real dated page from a school or district site". The item uses an invented Class 1B record. Either change the X75 stem to "a real, dated school or district bulletin printed by the teacher (pick a quality and say the detail)", or change the s07 row to allow an invented record for this practice exit.
For the layers below: d075 and d076 should use the real bulletin for News and for source card 2 rather than invented ones; check what they print. d076 "A real helper" heading.

Checked:
- Plan against s07 (MA.1.T1.10's four sources, D2.Civ.14 and D4.6, errors G, B, L, C, O and J, the item 2 collection and revision).
- Pieces against the plan; exits against items.csv and wrongs.csv.
- The Pratt facts against prattlibrary.org (fetched 2026-12-08).
- Respectful portrayal of the far places in the fallback packets.
- Minutes: 75, 76 and 77 each sum to 30.
Not checked: day files.

The read found 6 FIRM. Fixed and re-checked:
1. u07-3.md day 75 News uses a real bulletin.
2. Day 76 source card 2 is a real bulletin line.
3. The opener's news paragraph was rewritten.
4. E75 aligned to X75, with the exit minutes.
5. E76 aligned to X76 and X76b.
6. The Pratt before picture was reworded.
Checks: unitplan.py PASS. plan.py: only the course-wide shape-note lines. printday.py and keypages.py: no FAIL. gate.py: 0 failing findings against the baseline, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:7.3": {"courses/social-studies-grade-1/u07-3/cards-exits-75-77.md": "3326dd28658f6cc6", "courses/social-studies-grade-1/u07-3/cards-repairs-section-7-3.md": "9fb51c7c25f62656", "courses/social-studies-grade-1/u07-3/cards-source-and-judgment-sheet-day-76.md": "e3a4dbd0411e2456", "courses/social-studies-grade-1/u07-3/opener.md": "99f63ad72f1b6bef", "courses/social-studies-grade-1/u07-3/readaloud-enoch-pratt-day-76.md": "da293a380574da45", "courses/social-studies-grade-1/u07-3/story-mo-and-quality-cards-day-75.md": "debcdf5e28b85f07", "courses/social-studies-grade-1/u07-3/story-stones-and-smooth-path-day-76.md": "8ab445bd4fad2065", "courses/social-studies-grade-1/u07-3/strip-near-region-far-day-77.md": "d432d52e0e54ef56", "docs/courses/social-studies-grade-1/u07-3.md": "c08c53926f1e86a9"}} -->
