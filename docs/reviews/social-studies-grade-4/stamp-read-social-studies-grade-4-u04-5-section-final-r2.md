STATUS: PASS
RIPPLE: yes
Small-change read of section 4.5 after the layer-above pass. The full read's blocker was day 76's practice, where children wrote two paragraphs from scratch. On the row side it is gone: items.csv s04-P76-1 now asks children to repair two supplied paragraphs under "Different source kinds answer different questions", and the rebuilt teacher-key.md P76-1 entry matches the row, u04-5 day 76, field 7 and s04 field 2. The pass did not change practice-76.md or opener.md, so they still set the old write-from-scratch task, against the new row and key. Both are own non-day pieces, so I fixed them and re-checked them. s04 field 5 now names section 4.5 as owner of Q6 (D3.4, D4.1), with the D1.1 part owned by 4.1. That agrees with u04-5.md:23 and line 45. sources-78.md's Las Casas wording for D is now supported by s04-JOURNAL-ABSTRACT.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| courses/social-studies-grade-4/u04-5/practice-76.md:15 | FIRM | Card 1 still asked children to choose two sources and write two paragraphs about emphasis. It contradicted the changed s04-P76-1 row, its key, u04-5 day 76 and s04 field 2. | Card 1 now prints the supplied claim and two supplied paragraphs. Paragraph 1 holds the whetstone detail with its reason, plus the misplaced Cartier commission detail. Paragraph 2 holds only the unsupported reason "every record tells the whole story". The card ends with the item stem. Repairing it gives exactly the key's answer. The footer no longer says "all cases made up". It credits Source CAMP and Source CARTIER, as practice-75.md does (done). |
| courses/social-studies-grade-4/u04-5/opener.md:15 | FIRM | "Day 76 writes two linked paragraphs about an account's emphasis" contradicts the plan and the row. | Now "Day 76 repairs two supplied linked paragraphs under the supplied claim ..." (done). |
| courses/social-studies-grade-4/u04-5/teacher-key.md:71 | SOFT | Own-file change checked: P76-1's stem and answer match items.csv. | none |
| courses/social-studies-grade-4/u04-5/sources-78.md:33 | SOFT | D's Las Casas wording is now supported (s04-JOURNAL-ABSTRACT). This closes the earlier SOFT. | none |

For the lower layers: d076's student page and steps still follow the old write-from-scratch P76-1. Move them to the repair task and print practice-76.md's card 1, as the full read noted.

Fixed and re-checked:
1. practice-76.md card 1 now prints the supplied claim, the two flawed paragraphs and the item stem, and it credits CAMP and CARTIER (re-read: the repair yields the key's answer).
2. opener.md:15 now describes the repair task (re-read).
Checks after the edits: unitplan.py check social-studies-grade-4 gives PASS on every file. printday.py check: every check item prints on a page of its own day.

## The full read this re-check completes (its one unfixed FIRM, s04-P76-1, is now fixed above)

Line: section social-studies-grade-4 4.5 (trusted final read)

Read cold: docs/courses/social-studies-grade-4/u04-5.md in full and every piece in courses/social-studies-grade-4/u04-5/ (exit-75 to exit-77 with exit-76-map.svg, practice-75 to practice-77, claim-sheet, assessment, sources-78 with assessment-route-map.svg and assessment-grid.svg, assessment-sources, response-moves, retry-1 to retry-4 with retry-3-line.svg, teacher-key, opener), judged against s04.md, days.csv rows 75 to 79, the s04 item rows, DEFAULTS.md and UNIT-PLAN.md. Day 78 holds 5+10+6+8+3+8 = 40 minutes and day 79 holds 5+20+10+5. The Q1 to Q6 keys match s04, and the Q4 offsets were recomputed. As found, the read had 3 FIRM. Two were fresh-attempt pages that printed their own answers, and both are fixed. One stays: day 76's practice has children write two paragraphs from scratch, against the section plan and the unit plan. Fixing it needs a change to items.csv, so the read fails.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-4/u04-5/practice-76.md:15 (also opener.md:15; items.csv s04-P76-1) | FIRM, unfixed | contradicts the plan and the layer above | Card 1 and the item row s04-P76-1 ask children to "Write two linked paragraphs explaining how these sources change an account's emphasis": a claim, two sourced details, reasons and a limit. The opener says the same. u04-5 day 76 and field 7 plan a repair instead: repair and recopy two supplied paragraphs under the claim "Different source kinds answer different questions". s04 field 2 says "No one writes a full argument before E76 or Q6." | Needs an item change above (see "For the layer above"). Then change card 1 to print the two supplied paragraphs, and change opener.md:15 to "Day 76 repairs two supplied linked paragraphs." |
| courses/social-studies-grade-4/u04-5/retry-1.md:13 | FIRM | page prints the answer | "find location missing" printed the key of s04-R79-1, "Its recorded find location and context". | Now reads "Made-up register: clay lamp fragment, listed by size and color only." (done) |
| courses/social-studies-grade-4/u04-5/retry-3.md:13 | FIRM | page prints the answer | "a marker halfway between 1500 and 1510" handed over the reading that s04-R79-3 checks (1505). | Now reads "Made-up diagram: someone wrote 1508 over this marker." The SVG shows the marker's position (done). |
| courses/social-studies-grade-4/u04-5/sources-78.md:33 | SOFT | source attribution | D says "Las Casas's later abstract". This matches s04's packet, but the cited Hanover page does not state it. | Listed for the layer above (s04-JOURNAL). |
| courses/social-studies-grade-4/u04-5/assessment.md:15 | SOFT | usability | The response sheet carries no Q1 to Q6 labels, while the key and record use E ids. | Add the Q numbers in front of the prompts. |
| docs/courses/social-studies-grade-4/u04-5.md:134 | SOFT | time | Q5's three parts (maker and date, audience, purpose) get 3 minutes. This matches s04 but is tight. | Watch it in the first trial. |
| courses/social-studies-grade-4/u04-5/exit-75.md:17 | SOFT | answer near the stimulus | The provenance line states the copying outright. The unit plan's E75 case allows this. | none |

Counts: 3 FIRM (1 unfixed), 4 SOFT.

Items whose printed task or key changed: s04-R79-1, s04-R79-3 (stimulus lines only; stems and keys unchanged)
For the layer above: (1) items.csv s04-P76-1: change the stem to "Repair the two supplied paragraphs: replace one misplaced detail and one unsupported reason." Make the answer the repaired paragraphs under "Different source kinds answer different questions", and make the steps "replacement detail fits its source kind | connecting reason added | distinct makers kept". (2) s04.md Day list row 78 is stale against days.csv ("say why rulers paid for them" against "use a source clue to judge a ruler's aim"): regenerate it. (3) s04.md field 5 Owner column: Q6 (E6a, E6b, E6c) to section 4.5, and the other rows as in the u04-1 report. (4) sources.csv s04-JOURNAL: give a checked source for the Las Casas abstract, which packet D needs.
For the layers below: d076's student page and steps follow the write-from-scratch P76-1, so they must move to the repair task once the item changes.

Checked:
- Plan fields against s04 and days.csv 75 to 79: goals, kinds, codes, exits, minutes.
- Q1 to Q6: rows, keys, source packet content, word budget, grid and route map positions against the keys.
- R79-1 to R79-4 and P79-1 to P79-4 against the plan bank.
- Made-up cases are labeled. Consent is never inferred. G is attributed to one person. There is no role play or disclosure.
Not checked: day files (d076 was opened only to confirm the finding).

The read found 3 FIRM. Fixed and re-checked:
1. retry-1.md: the stimulus no longer names the missing record.
2. retry-3.md: the stimulus no longer states the marker's position.
Remaining FIRM: day 76 practice against the plan (needs the items.csv P76-1 change).
Checks: unitplan.py PASS for u04-5. plan.py prints no line naming u04-5. printday.py check passes, and keypages.py check gives 0 lines. gate.py has 0 failing findings and no "changed upstream" line. Result after fixes: FAIL (one FIRM waits on the layer above).

<!-- read-hashes {"section:social-studies-grade-4:4.5": {"courses/social-studies-grade-4/u04-5/assessment-sources.md": "e45867a9a83866ae", "courses/social-studies-grade-4/u04-5/assessment.md": "a0d3d9059543a03c", "courses/social-studies-grade-4/u04-5/claim-sheet.md": "6383dc3d1e9e5dd2", "courses/social-studies-grade-4/u04-5/exit-75.md": "eaefca390ac4306c", "courses/social-studies-grade-4/u04-5/exit-76.md": "2f1574b2641f1cbc", "courses/social-studies-grade-4/u04-5/exit-77.md": "e313ffa7cfe36abe", "courses/social-studies-grade-4/u04-5/opener.md": "8991456be15d5741", "courses/social-studies-grade-4/u04-5/practice-75.md": "8836716709b1ae95", "courses/social-studies-grade-4/u04-5/practice-76.md": "a9550c3f774d4a57", "courses/social-studies-grade-4/u04-5/practice-77.md": "9f6c99ff615a33d9", "courses/social-studies-grade-4/u04-5/response-moves.md": "b3566af2d4fab0d7", "courses/social-studies-grade-4/u04-5/retry-1.md": "081e926012f062a9", "courses/social-studies-grade-4/u04-5/retry-2.md": "61b2dee38159b477", "courses/social-studies-grade-4/u04-5/retry-3.md": "932459763345f689", "courses/social-studies-grade-4/u04-5/retry-4.md": "ec24a04de95b5e58", "courses/social-studies-grade-4/u04-5/sources-78.md": "ffb96767cf320214", "courses/social-studies-grade-4/u04-5/teacher-key.md": "19700a8da6d499e5", "docs/courses/social-studies-grade-4/u04-5.md": "aca68c24ab3fabc8"}} -->
