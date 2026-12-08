STATUS: PASS
Line: section social-studies-grade-2 5.3 (trusted final read)

Read in full: the section plan u05-3.md and its ten pieces (blank-dated-strip-65, blank-two-charts-67, cards-day-66, cards-exits-63-67, cards-immigrant-sort-63, cards-nations-64, cards-repairs-64-68, cards-summaries-newcomers, key-exits-63-67, opener), judged against s05.md, the days.csv rows for days 63 to 67, the items.csv rows s05-X63 to X67c and s05-P63 to P67, DEFAULTS.md, UNIT-PLAN.md and the social studies lens. Days run 35 minutes each. Several real-person cards were checked against their sources:
- Catherine (NPS EI-116a): Poland, 1920, age 10, interviewed 17 November 1991; "beautiful and clean"; ribbons; sloppy children, perhaps orphans; dirty streets.
- Rahaf (the Learning for Justice transcript): interviewed by her sister Raghad on 3 June 2018; born in Homs; moved at 16 and a half; a safer place and better education; misses the caring people; would visit, not live there.
- The Eastern Band (NPS Great Smoky Mountains page): about 11,000 members on the Qualla Boundary.

As found: two FIRM. Field 3 had gone stale against items.csv on eight items. Two of the stale copies would score a right answer wrong: X67 keyed "Paragraph 1" where the row keys "Clean streets", and X65b had a different card and answer. The dated-strip piece also gave a wrong fact about Ellis Island. Both are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-2/u05-3.md:27-37 | FIRM | copy of data / key | The field 3 copies of X63, X63b, X64, X64c, X65b, X66, X67 and X67b did not match items.csv. X67's answer (Paragraph 1) and X65b's card and answer (a cousin as friend) would score against the key. | Each stem and answer set to its row, with the wrongs as keypages builds them (X67 wrong: "Crowded ships is circled (L)"). (done) |
| courses/social-studies-grade-2/u05-3/blank-dated-strip-65.md:29 | FIRM | wrong fact | "It was open from 1892 to 1924 and was the largest and busiest in America." The NPS Ellis Island fact sheet says it opened on 1 January 1892 and was in operation until 1954. | Now reads "It opened in 1892 and closed in 1954.", credited to the NPS fact sheet. (done) |
| courses/social-studies-grade-2/u05-3/cards-repairs-64-68.md:12; opener.md:29 | SOFT | error letter | Error "P" (a visitor or a person born here called an immigrant) is not in the s05.md register; wrongs.csv also uses P for E13 and E14. | Add P to s05.md field 6 (layer above) or refile under an existing letter. |
| wrongs for s05-X66b (key-exits-63-67.md:57) | SOFT | error filing | "Lin chose to be held (N)" is a wrong answer to X66 (why Lin was held), not to X66b (how two hopes are alike). | Move that wrongs.csv row to s05-X66 (layer above). |
| docs/courses/social-studies-grade-2/u05-3.md:130, :133 | SOFT | self-consistency | X67c is heard in the pairs work, and its stem needs Catherine's expectation, while line 133 says her expectation "appears on the exit only". | Hear X67c after X67 is marked, or reword line 133. |
| courses/social-studies-grade-2/u05-3/cards-exits-63-67.md:34-35 | SOFT | wording | The X65b card says "I'd like that" and its ask reads "On the Newcomer Card, what do you think Zeb hopes...". The row has "I would like that. Say what you think Zeb hopes will happen with the cousin." It is the same ask. | Align with the row at layout. |
| courses/social-studies-grade-2/u05-3/cards-exits-63-67.md:48, :22 | SOFT | weak exit | The X67b card line holds the answer word for word, and the X64c and Keetoowah lines carry "today", so these exits can be passed by matching words. | Accept as source reading, or reword the card at layout. |
| plan.py notes, day 63 | SOFT | goal coverage | The goal pieces "at different times" and "still do" are shown by no day 63 exit, only by end items E13, E14 and E19. | Optional: a day 63 exit asks "when" or "still today". |

Counts: 2 FIRM, 6 SOFT.

Items whose printed task or key changed: none (only the plan's copies changed, now matching the rows; no printed item or built key was touched)
For the layer above: (1) wrongs.csv: move "Lin chose to be held" (N) from s05-X66b to s05-X66. (2) s05.md field 6: add letter P, "a visitor or a person born here called an immigrant", or refile E13 and E14's wrongs and the day 64 repair under an existing letter.
For the layers below: none

Checked:
- days, codes, kinds, minutes, the retrieval on day 63 and its day 64 repair, against days.csv and s05.md
- X63 to X67c: copies now match the rows; one ask each; new cases; keys fair
- facts: Catherine, Rahaf and Anna against their pages; Eastern Band numbers; Ellis Island dates; Chickasaw 1837, 1856 and 1983 (as cited)
- sensitivity: no status questions, no child's origins, nations in the present tense, no poem copied, recent accounts dated
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u05-3.md field 3: eight item copies set word for word to items.csv (X63, X63b, X64, X64c, X65b, X66, X67, X67b).
2. blank-dated-strip-65.md: the Ellis Island sentence corrected to "It opened in 1892 and closed in 1954." Surrounding text re-read: the plan's day 65 line ("two plain sentences, an inspection station in New York harbor") still fits.
Checks: unitplan.py PASS u05-3.md; plan.py reports only the two day 63 notes (no FAIL) for this section; printday.py and keypages.py report no FAIL; gate.py reports 0 new failing findings and no "day changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:5.3": {"courses/social-studies-grade-2/u05-3/blank-dated-strip-65.md": "ce9596f00d90bf3e", "courses/social-studies-grade-2/u05-3/blank-two-charts-67.md": "4000aaf7563b53f2", "courses/social-studies-grade-2/u05-3/cards-day-66.md": "21dd995b6b7f5041", "courses/social-studies-grade-2/u05-3/cards-exits-63-67.md": "1a402ee8e1f30743", "courses/social-studies-grade-2/u05-3/cards-immigrant-sort-63.md": "3cd6a0c57b479e57", "courses/social-studies-grade-2/u05-3/cards-nations-64.md": "02f54e3d92fdbac3", "courses/social-studies-grade-2/u05-3/cards-repairs-64-68.md": "0101390da9f38265", "courses/social-studies-grade-2/u05-3/cards-summaries-newcomers.md": "7c56863c5fbd3313", "courses/social-studies-grade-2/u05-3/key-exits-63-67.md": "815948d262de6803", "courses/social-studies-grade-2/u05-3/opener.md": "a4af7cf53cc97cbf", "docs/courses/social-studies-grade-2/u05-3.md": "7842a3a7ba973399"}} -->
