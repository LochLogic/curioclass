STATUS: PASS
Line: section social-studies-grade-3 6.1 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-3/u06-1.md and all twelve pieces in courses/social-studies-grade-3/u06-1/ (readiness, opener, family, cards-day125, record-card-day125, record, cards-repair-day126, cards-day126, strip-day126, cards-day127, cards-exits-125-127, key-exits-125-127). I judged them against s06.md, the days.csv rows for days 124 to 127, the s06 rows of items.csv and wrongs.csv, DEFAULTS.md, the lens and the ss3-founding-ideas and ss3-timeline progression rows. The facts and quotes check out: the consent, taxation and "Life, Liberty" lines; the 1774 Boston harbor act and the Resolves' "unjust and cruel"; the committee and July 4, 1776. The strip arithmetic is right (1 cm a year: 1776 sits 6 cm after 1770, 1774 sits 4 cm after it, Plymouth is 80 cm before 1700). Each day adds up to 40 minutes. As found, there were 3 FIRM: one printed frame contradicted its item, the error B repair had no eagle card, and the record sheet's 2/1/0 scale contradicted the unit plan. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u06-1/cards-day127.md:44 | FIRM | piece contradicts item and unit plan | The claim line printed "Government needs ___ because ___". The item s06-P127c printed beside it (and the unit plan goal map, "finishes a claim about the colonists") asks "The colonists wanted a say because ___", so the page gave two different frames and the key fit only one. | Frame changed to "Finish: The colonists wanted a say because ___." (done) |
| courses/social-studies-grade-3/u06-1/cards-repair-day126.md:20 | FIRM | piece missing what plan says | The section plan (day 126 repair; error B row "a fresh eagle picture and caption") and unit plan Gap B ("connect an eagle image to the supplied explanation of strength and freedom") need an eagle card. The piece had only a heron banner with no caption and a lantern flag, so the B block could not run as planned. | Added an "Eagle card": a fresh eagle on a seal with the caption "The eagle's strong wings stand for strength and freedom", its ask, the right answer and the B wrong answer. (done) |
| courses/social-studies-grade-3/u06-1/record.md:13,15 | FIRM | piece contradicts layer above | The sheet scored every look-for "2 alone, 1 with a content prompt, 0 missing". The unit plan field 5 and key-day135 score "2 every look-for, 1 some without a false claim, 0 absent or contradicted". On an unaided day 135 no prompt is possible, so the sheet's scale changes scores. | Shown scale kept for exits and practice. Day 135 prompts and revised records now use the unit plan's 2/1/0 with the missing part and letter. (done) |
| u06-1 pieces, every "made up, for practice" label | SOFT | wording | The section header and unit plan field 5 say invented cards are printed "invented for practice"; the pieces print "made up, for practice". The meaning is the same. | Pick one wording course-wide. |
| docs/courses/social-studies-grade-3/u06-1.md:33 | SOFT | key narrower than unit plan | E126 look-for 2 asks for "wanting a government with a say". The unit plan key is "injustice and an argument for separation", so "it was unfair, so they wanted to rule themselves" may be marked down. | See For the layer above. |
| courses/social-studies-grade-3/u06-1/readiness.md:16-22 | SOFT | readiness differs from unit plan item | The unit plan item is a Statue of Liberty outline and a chair, with codes MA.1.T3.2 and ss1-national-symbols. The page (following items RD1 and RD1b) uses a flag and a chair plus an eagle coin, coded D2.Civ.8. | See For the layer above. |
| docs/courses/social-studies-grade-3/u06-1.md:77 | SOFT | time | Three minutes for two written exit asks, after the Harbor Card is read aloud, is tight for grade 3. | Take a minute from the strip part if pilots run over. |
| docs/courses/social-studies-grade-3/u06-1.md:81-91 | SOFT | plan gap | The day 127 claim line (P127c) is a record but has no part or minutes in the day 127 rows. | Name it inside the 10-minute "complaint to a government" part. |
| courses/social-studies-grade-3/u06-1/cards-repair-day126.md:16-18 | SOFT | fresh pair | The "fresh pair" reuses the flag from the readiness page and the picture sort. | Use a different national symbol in the pair. |

Counts: 3 FIRM, 6 SOFT.

Items whose printed task or key changed: s06-P127c (printed frame aligned to its item stem; the stem and key are unchanged).
For the layer above:
- s06.md field 5 exit table, day 126 row: it says the year is 1776 and the source is a Declaration fragment; its own goal map, items s06-E126b and the section use the 1774 harbor card. Change the row to "the 1774 harbor card; mark 1774".
- s06.md field 4 readiness item: align it with items s06-RD1 and RD1b (flag and chair; eagle coin), or the other way round, and settle one code.
- items.csv s06-E126 steps: "unfair treatment | wanting a government with a say" could become "unfair treatment | wanting to separate or govern themselves".
- s06.md names Q1a and Q1b; items.csv has s06-Q1, Q1b and Q1c. Use one set of names.
For the layers below: Day files that print the day 127 claim frame, the day 126 repair cards or the record scale should be re-checked against the changed pieces (the gate showed no "changed upstream" line).

Checked:
- The plan against s06.md, days.csv 124 to 127, items and wrongs rows (s06-RD1 to P127c, Q1 to Q1c, R1)
- Every exit stem, word for word, against items.csv; the built key block left untouched
- Facts and quotes against the archives.gov transcripts and the 1774 Resolves, from knowledge
- Strip arithmetic, minutes per day, the family note (under 150 words in each language), safety and sensitivity (no patriotic act, no personal questions)
- Error routing from E125, E126 and E127 to the next day's repair part
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. cards-day127.md: the claim frame now matches s06-P127c.
2. cards-repair-day126.md: the eagle card for error B was added.
3. record.md: the scoring scale now matches unit plan field 5 (shown scale for exits and practice; 2/1/0 by look-fors for day 135 and revised records).
Checks: unitplan.py PASS for u06-1.md. plan.py: the only lines naming this file are FAIL shape-note for days 125 to 127, which are in the stored baseline and course-wide (91 lines). printday.py and keypages.py report no FAIL. gate.py reports 0 new failing lines and no "changed upstream" line. Result after fixes: PASS.

## Re-check after the layer-above changes (small-change read)

RIPPLE: none

Delta read of section 6.1 against the changed s06.md and rows. I read the section plan, opener, readiness, record and key-exits-125-127 with the Read tool. The own-file change is right. key-exits E126 and the plan's E126 key now match the new items.csv s06-E126 answer word for word. The plan's E126b key ("between 1770 and 1780, nearer 1770, two years before the 1776 card") agrees with the new s06.md day 126 exit row (the 1774 harbor card, U6Q). The readiness page (flag and chair; eagle coin) now agrees with the new s06.md items RD1 and RD1b. Gap A and Gap B still match the day 126 repair part. The record sheet's Q1 to Q5e and R1 to R4b columns fit the new item names. One FIRM: the plan still claimed the old assessment ids, and it is fixed. Day files were not read.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u06-1.md:29 | FIRM | The plan said the section owns "Q1a and Q1b (MA.3.T6.3)". The unit plan now names Q1, Q1b and Q1c (section 6.1), so the plan named an id that no longer exists and left out Q1c ("Who holds the right to do that?"), which changes what the section owns for scoring. | Changed to "Q1, Q1b and Q1c (MA.3.T6.3)". (done) |
| courses/social-studies-grade-3/u06-1/readiness.md:14-20 | SOFT | The cards print "made up, for practice". The header and s06.md field 5 say "invented for practice" (this was already found in the full read). | Pick one wording course-wide. |

Fixed and re-checked:
1. u06-1.md:29: the owned items now read Q1, Q1b and Q1c, which matches the s06.md field 5 table (owner section 6.1). I re-read the paragraph against the table. unitplan.py check social-studies-grade-3: PASS for every file, u06-1.md included. printday.py check: the only FAILs are s05-S1 to s05-S8 (day 120, unit 5), none in this section.

<!-- read-hashes {"section:social-studies-grade-3:6.1": {"courses/social-studies-grade-3/u06-1/cards-day125.md": "c35785edc6e258d9", "courses/social-studies-grade-3/u06-1/cards-day126.md": "7ede80d28807ede9", "courses/social-studies-grade-3/u06-1/cards-day127.md": "00d363108c329e50", "courses/social-studies-grade-3/u06-1/cards-exits-125-127.md": "5f593f01d3213f12", "courses/social-studies-grade-3/u06-1/cards-repair-day126.md": "191675536abb15a3", "courses/social-studies-grade-3/u06-1/family.md": "6f4e4a7a93d0178d", "courses/social-studies-grade-3/u06-1/key-exits-125-127.md": "95de8026fabc7e2e", "courses/social-studies-grade-3/u06-1/opener.md": "0e9f08ff4ea2a6a1", "courses/social-studies-grade-3/u06-1/readiness.md": "6819e585d382dfc6", "courses/social-studies-grade-3/u06-1/record-card-day125.md": "f293ca7118585644", "courses/social-studies-grade-3/u06-1/record.md": "189c17f52aad2390", "courses/social-studies-grade-3/u06-1/strip-day126.md": "7a97f4b0091353e4", "docs/courses/social-studies-grade-3/u06-1.md": "6b67e3c4719edd95"}} -->
