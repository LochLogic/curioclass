STATUS: PASS
RIPPLE: yes (u01-1 E3 and E5 wording, u01-3 and d009 day 9 error wording, d015 transcript against the packet line; see below)

Small-change read of s01.md own diff and the scope-and-sequence parent diff. The parent change (days 89 to 91 digital rotation) is unit 7 only and touches nothing in unit 1. Item 5 now carries the owner's answer (the confirmed Colton imprint, no unknown path): the key (J. H. Colton and Company, 1855, New York; Card 4: Curio Class, a school office) matches sources.csv 15A and items.csv s01-E15 to E17. Day 15 minutes now read 3, 22 (8, 6, 4, 4), 5 and 3, which match days.csv check_min and u01-4. The rewritten exits for days 1, 3, 4, 5, 7, 9, 10, 13 and 16 are keyed right (south; 18 blocks; ramp and steps; 14 paces) and match items.csv. None tests less than its days.csv goal. Day 9's goal reads "A round Earth cannot be drawn flat without stretching something: a peel laid flat beside the globe". The answer was applied in field 6 but not carried into the field 5 packet line or the field 10 study list, which still called the imprint unverified and unread. Both now say what was read.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-2/s01.md:69 | FIRM | The packet line still said the maker, street and year were unverified and told the maker to read the imprint before layout. Item 5 (line 66) and sources.csv 15A give the read imprint, so the file contradicted itself. | Replaced with the imprint words read on 8 December 2026 (sources.csv 15A); the transcript uses them. |
| docs/courses/social-studies-grade-2/s01.md:181 | FIRM | The field 10 study list put "Vermont imprint" under not reached. Item 5 cites it as read. | Moved it to reached, citing sources.csv 15A, 8 December 2026. |
| docs/courses/social-studies-grade-2/s01.md:96 | FIRM | The day 9 exit's error line said "Circling the ball is G", but the new card shows a star, a balloon and a bowl (items.csv and wrongs.csv s01-X9 tag the balloon and the bowl G). | Now "Circling the balloon or the bowl is G". The answer is unchanged. |
| days.csv day 9 note | SOFT (for the layer above) | The note says "new Two Pictures Card", but the exit card now shows three pictures. | The ss read should reword it to "new Pictures Card". |
| docs/courses/social-studies-grade-2/u01-1.md:31 | SOFT (for the lower layers) | E5 asks "use or change"; the plan and X5 say "built something to use". | Align at the section read. |
| docs/courses/social-studies-grade-2/u01-1.md:29 | SOFT (for the lower layers) | E3 keeps a stale note about the skeleton's "kiosk". The plan now says "snack stand". | Drop the note at the section read. |

Fixed and re-checked
- s01.md:69, :96 and :181 as above. unitplan.py check social-studies-grade-2 gave 32 PASS and no FAIL. gate.py --course social-studies-grade-2 showed no new failing lines (59 against 60 in /tmp/desk/post).

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-2:1": {"docs/courses/social-studies-grade-2/s01.md": "c297290d34148704"}} -->
