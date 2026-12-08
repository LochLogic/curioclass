# Key read: social-studies-grade-2, unit 1 (Claude, 2026-12-08)

- Run: social-studies-grade-2-u01-20261208-1
- Kind: full read, cold (ids = all, no directions file, no open points)
- Items: 65. Solved cold: 62. Unsolved: 3 (s01-X6, s01-X6b, s01-X6c). Exposed: none.
- Reader: Claude, a new reader. I had not written, read, reviewed or fixed any part of this unit.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: my job file (/tmp/ss-sec/g2-key-u1.md), packet.md, answers.csv, and these pages through `keyread.py view`: u01-1/cards-readiness-pictures.md, u01-1/cards-exits-1-2.md, u01-1/cards-exits-3-5.md, u01-2/cards-exits-6-8.md (refused, see below), u01-4/cards-room-photograph.md, u01-2/cards-credits-and-photographs.md, u01-2/d006.md, u01-3/cards-exits-9-12.md, u01-4/cards-exits-13-14-16.md, u01-4/packet-assessment.md, u01-4/blank-familiar-place-map.md, u01-4/blank-count-and-graph-sheet.md, u01-4/d014.md, u01-3/blank-claim-frame.md, u01-4/blank-purpose-cards.md, u01-4/d015.md, u01-4/d013.md, u01-4/blank-self-check-strip.md, u01-1/d001.md. The view tool showed only the student side of each day page.

After reveal I opened reveal.md, AGENTS.md and u01-2/cards-exits-6-8.md.

## Result

Apart from the three unsolved items, my answers match the keys on all 62 items. The faults below are in the keys, the stems or the pages, not mismatches in my answers.

## Blocking faults

1. **s01-E15 and s01-E17 (page and data).** The stems ask for the "publisher" and the "place of publication", then add a second task: say unknown and point to the maker or drawing place on Card 4. But response page lines 14 and 16 ask "Who made it?" and "Where was it made?", so a child cannot tell whether to write Colton / New York or unknown for the Vermont map. That makes two questions in one, and the words publisher, cartographer and publication are beyond grade 2. The keys name no value, and the E15 wrong answer names an archive that Card 3 does not show. Suggested change: split each item in two. (a) "Who printed the Vermont map?" / "Where was it printed?" (key: J. H. Colton / New York). (b) "Does the Vermont map say who drew it? Point to who drew Card 4." (key: no, it does not say, and Curio Class / a school office). Make response lines 14 and 16 match, and use a wrong answer that a child could really give from Card 3.
2. **s01-E16 (data and page).** The stem says "the verified imprint", but Card 3 says the transcript is "provisional until a person reads the imprint off the full image". The key also adds a copyright-year case that the card never raises. Because the answer, 1855, rests on an unverified transcript, it could change the score. Suggested change: verify the imprint against the source image and record it in a source row. Then drop "verified" from the stem ("Point to the year printed on the Vermont map"), state 1855 in the key, and remove the copyright-year clause.
3. **s01-E9 (data).** Card 2 names neither projection, but the stem names "the Peters map". A child who picked the wrong map on E7 will describe the other map here and lose credit twice. E12's key allows for this carry-over, but E9's key does not. Suggested change: add to the key "If the child chose Map Y on item 8, accept a description of Map Y's change consistent with that choice; item 8 carries that error", or ask "What does the map that is not the Mercator map change?"
4. **s01-E10 (page).** The stem asks about South America and Europe, but Card 2 labels only Greenland and Africa, and a grade 2 child may not be able to find unlabeled continents. The key also says "the Peters map", while the response page uses X and Y. Suggested change: label South America and Europe on both maps of Card 2, and write the key as "Map Y (the Peters map)".
5. **s01-E13 (page and data).** The key scores "a compass rose set by the wall north" ("title, key and rose that work"). The Familiar Place Map sheet has no rose space, only "North is the ______ wall", so it is unclear whether a child who fills that line but draws no rose earns that part. Suggested change: add a small rose box to blank-familiar-place-map.md, or state in the key that the filled north-wall line plus an arrow counts as the rose.

## Small faults

- u01-3/cards-exits-9-12.md: the day 10 card heading says "two islands", but the card shows two lakes, and the s01-X10b key says "not that the island really is bigger". Change both to "lakes" / "lake" (page and data).
- u01-4/cards-exits-13-14-16.md: the day 13 heading says "a courtyard and its graph", but the card has no graph. Change it to "a courtyard" (page).
- s01-R2 key: "no capital-city recall is needed" is a stray clause with nothing to do with this item. Delete it (data).
- Possible reuse (UNIT-PLAN rule 4, not confirmed): Room Photograph A (day 6 exit) and the day 13 fallback room photograph card print the same credit, "Photograph by Curio Class, 2026, made in a school doorway". If it is the same photograph, use a different one for one of them (page).
- s01-E13 key: "Accessible participation counts equally" is vague for scoring. Say what an accessible form of the map is (data).

## Withheld page (tool note, not a course fault)

reveal.md lists u01-2/cards-exits-6-8.md as held back because it prints the s01-X8b answer. That page is the student exit card. It must print both statements for the child to choose between, and it marks neither one as checkable, so it is not a giveaway. Holding it back hid Room Photograph A's credit line, so I could not solve X6, X6b and X6c. After reveal I checked them against the card: the keys (2026, Curio Class, a school doorway) match it.

## Unsolved items

s01-X6, s01-X6b, s01-X6c: the picture and credit are printed only on the withheld exit card page.

## Earlier-work items

For E13, E14 and E21 I made up samples, labeled "Sample for checking keys only. Not class data." The keys score what the sheets ask for, apart from the E13 rose point above.

## Not checked, and rules

- Ledger reuse (step 6): not checked. My job file allows only keyread.py commands, so I did not run ledger.py.
- Source rows: I opened no source. I only judged the facts: Boulder 1904 map, Colton's Vermont map 1855 (see E16), and the Mercator and Peters properties.
- Held passages before their checks: the packet held no texts. I saw only the student sides of d001, d006, d013, d014 and d015, and did not check the other day pages.
- Rules: I filled answers.csv with the Edit tool rather than Python's csv module, as my job file directs. I broke no other rule.
