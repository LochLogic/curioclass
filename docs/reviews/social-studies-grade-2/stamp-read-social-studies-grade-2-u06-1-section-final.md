STATUS: PASS
Line: section social-studies-grade-2 6.1 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-2/u06-1.md in full and all 15 pieces in courses/social-studies-grade-2/u06-1/ (opener, family note in English and Spanish, record sheet, culture chart, Music Here and Posadas Card, Hana's street, Beck's street, Ms. Bell and Mr. Okoye, repair cards 73 to 75, fact cards day 75, four-box card, interview sheet, home sheet, exit cards 72 to 75 and its built key). I judged them against s06.md, the days.csv rows for days 72 to 75, the s06-X72 to X75c and P72 to P75 rows of items.csv, and key-pages.csv. Days, kinds, codes, goals, minutes (35 to 37 a day, arithmetic checked), exits and their copies agree with the data. The sensitivity controls hold: any trusted adult, the teller may pass, there are no status, money or religion questions, and invented people are marked. As found, the section had 2 FIRM, both in pieces: the record sheet names five rotating sixes but schedules only four, so one group of six is never heard on a spoken exit; and Beck's street card tells the teacher to ask the six a different question from the plan's X72b during the sort.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-2/u06-1/record.md:13 | FIRM | contradiction / evidence gap | "Group the class into five rotating sixes" but only four sixes get days (72, 77, 81; 73, 78; 74, 79; 75, 76). The fifth six is never heard on any spoken exit in the unit. | Done: "first six on days 72 and 77, second six on 73 and 78, third six on 74 and 79, fourth six on day 76 and fifth six on day 81; all thirty are heard in the day 75 round". This matches each section's days (day 75 hears everyone in five rounds, per 6.1). |
| courses/social-studies-grade-2/u06-1/cards-beck-street.md:10 | FIRM | piece contradicts plan; spoken ask | The piece tells the teacher to ask the rotating six "Where does this one go?" during the sort. The plan (day 72, 7 min) hears the six on X72b in that slot, so a teacher following the piece never asks X72b. | Done: the six are heard one at a time on the day 72 spoken exit ask (on the exit cards), not on these cards. |
| courses/social-studies-grade-2/u06-1/cards-exits-72-75.md:22, 29 | SOFT | known prep item (answer text printed) | The X73 and X74 answer strings appear on the child card only as printed choices: "What year did you come to this town?" is one of three question cards, and "He came by bus for a job." is one of three notes. A choice item has to print its options, so there is no answer line to move. The key already sits only on key-exits-72-75.md. The X74 stem in items.csv itself holds the answer string. | No piece change. For the layer above: reword the answer column so it no longer equals an option. s06-X73: "The third card, the question that asks what year she came." s06-X74: "The first note, the one that holds only bus and job." Then rebuild the keys. |
| courses/social-studies-grade-2/u06-1/cards-exits-72-75.md:31 | SOFT | copy wording | The spoken X74b on the card reads "Mr. Quill said he came for a job". The items.csv stem reads "came to this town for a job". The plan's day 74 line (u06-1.md:102) has the same short form. The score is unaffected. | When the card is next laid out, print the items.csv wording. |
| docs/courses/social-studies-grade-2/u06-1.md:68 | SOFT | sourcing wording | Day 72 says the Posadas facts are "sources 72B to 72D, checked", but field 1 says no sources.csv rows exist, so every real fact is "source to check". | Write "source to check (72B to 72D)" until the rows exist. |
| docs/courses/social-studies-grade-2/u06-1.md:28 | SOFT | ownership against the unit plan | The plan gives items 1 and 3 to 6.3 and item 2 to 6.2. s06.md field 5 has "section 6.1" as Owner for all three groups, and items.csv has unit 6.3 for every s06-E row. | See For the layer above. |

Counts: 2 FIRM, 4 SOFT.

Items whose printed task or key changed: none (the record and the Beck card carry no item text).
For the layer above: (1) s06.md field 5 table, Owner column: change "section 6.1" to "section 6.3" for items 1 and 3 (s06-E1 to E7, E11 to E20). For item 2 (s06-E8 to E10), use either "section 6.3" to match items.csv, or "section 6.2" to match u06-2.md, and then make the other one agree. (2) items.csv answer column: s06-X73 "The third card, the question that asks what year she came."; s06-X74 "The first note, the one that holds only bus and job." Then run keypages.py build.
For the layers below: day files that print the record sheet's rotation should follow the new five-six schedule (fourth six on 76, fifth on 81).

Checked:
- days.csv rows 72 to 75 (kind, goal, codes, note, shows) against the plan; exits X72 to X75c word for word against items.csv (one wording gap, SOFT)
- minutes: 35, 35, 37 and 35, with 30 children in five rounds of 5 minutes on day 75
- pieces against the plan (Hana, Beck, tellers, repairs, fact cards against P75-1, sheets, record, family note, opener)
- exit items: one ask each, new cases, a choice item has one right option, the key credits open answers, no answer printed on a child card beyond the choices
- sensitivity: no disclosure, a pass counts as a full answer, "we have always lived here" counts, beliefs uses a non-religious example
- the Posadas Card facts against the plan's source notes
- unitplan.py, plan.py, printday.py and keypages.py checks; gate.py

Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. record.md: five-six rotation, all five groups scheduled.
2. cards-beck-street.md: the six are heard on X72b in the sort, as the plan says.

Checks: unitplan.py PASS (u06-1.md); plan.py has no line naming the section beyond unit-wide notes ("error rests on memory", word count); printday.py check: every check item prints on its own day; keypages.py check: 0 lines; gate.py: 0 failing findings against the baseline and no "day changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:6.1": {"courses/social-studies-grade-2/u06-1/blank-four-box-card.md": "5c8507dfd3b37e59", "courses/social-studies-grade-2/u06-1/blank-home-sheet.md": "6ff9933e63f4de9a", "courses/social-studies-grade-2/u06-1/blank-interview-sheet.md": "f5abe7c8b26a344c", "courses/social-studies-grade-2/u06-1/cards-beck-street.md": "54a84265af578554", "courses/social-studies-grade-2/u06-1/cards-culture-chart.md": "1b7601a483a3cc39", "courses/social-studies-grade-2/u06-1/cards-exits-72-75.md": "eca3c6418d2b367e", "courses/social-studies-grade-2/u06-1/cards-fact-day-75.md": "dce6e44300193f2d", "courses/social-studies-grade-2/u06-1/cards-hana-street.md": "9504291841b4ba08", "courses/social-studies-grade-2/u06-1/cards-music-here.md": "7fa19c5c9227e753", "courses/social-studies-grade-2/u06-1/cards-repairs-73-75.md": "c8c77e84d78abba3", "courses/social-studies-grade-2/u06-1/cards-tellers-73-74.md": "5ebcdc4dd853defa", "courses/social-studies-grade-2/u06-1/family.md": "a9fc445015a7fb3d", "courses/social-studies-grade-2/u06-1/key-exits-72-75.md": "144e901cb8897621", "courses/social-studies-grade-2/u06-1/opener.md": "acbfd7f8eeb7cb5a", "courses/social-studies-grade-2/u06-1/record.md": "587ce79617c89198", "docs/courses/social-studies-grade-2/u06-1.md": "2c7d6367183f30eb"}} -->
