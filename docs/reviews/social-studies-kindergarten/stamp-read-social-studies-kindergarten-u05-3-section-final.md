STATUS: PASS
Line: section social-studies-kindergarten 5.3 (trusted final read)

I read the section plan docs/courses/social-studies-kindergarten/u05-3.md in full and its eight pieces: the opener, Two Celebrations, the same-and-different chart, the day 49 pictures, the exit cards for 48 and 49, the day 50 hearing cards and their key, and the day 51 fresh tries. I checked them against s05.md, the days.csv rows for days 48 to 51, and the items.csv and wrongs.csv rows s05-X48a to s05-X51j, s05-E1, s05-E2 and s05-E11 to s05-E13. I also checked DEFAULTS.md and UNIT-PLAN.md.

The tradition facts hold. I checked the museum's festival blog on 2026-12-08:
- The festival was January 8, 2023.
- It had a mochi pounding performance by Kodama Taiko and a koto performance.
- It had a large-scale calligraphy performance and hand-sculpted candy.
- It gives no reason for the pounding, which matches "the page does not say why".

Hanukkah is described and never practiced. No child is asked about a family tradition.

As found, the section failed on four FIRMs:
- Day 50's hearing could not deliver the unit plan's fresh turn to every child.
- Day 49 scored item 1, which the unit plan scores only on day 50 or 51. It also had no cards for item 7's scored hearing.
- Field 3's E48 and E49 contradicted the printed cards and keys.

All four are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u05-3.md:86-88, 97 (days 50 and 51); opener.md:16 | FIRM | cannot run / contradicts layer above | Day 50 gave each child one 30-second task ("the one the record shows blank"), so a child got item 1 or the unseen symbol, not both. The symbol was heard as "a one-sentence why", not in full. Item 8 was scribed for only ten children on the short route. Day 51 gave 20-second turns. The unit plan field 5 sets a 50-second fresh turn (item 1, 10 s; full symbol with item 2, 25 s; item 8, 15 s) for every child on both routes. That is 18 children on day 50 (15 min) and 12 on day 51 (10 min). | Day 50, day 51 and the opener rewritten to the unit plan's turn: 18 x 50 s = 15 min on day 50 and 12 x 50 s = 10 min on day 51, with the rest doing fresh tries on paper. Items 4 to 7 are asked only for missing parts, using the long route's minutes. The one-projector line was changed to match. |
| u05-3.md:77,80 (day 49) | FIRM | contradicts layer above | Day 49 listed "scored hearings for items 1 and 7". The unit plan scores item 1 only from the fresh scene on day 50 or 51. Item 7 was heard at 10 s each, but the unit plan sets 15 s (30 x 15 s = 7.5 min). | Day 49 now hears the second half of symbols (5 min), item 7 for every child at 15 s (7.5 min) and missing holiday explanations as practice (about 4 min). That is 16.5 of 17 minutes. Evidence line: scored hearings for item 7 only. |
| u05-3.md:77; courses/social-studies-kindergarten/u05-3/cards-day49-pictures.md | FIRM | piece missing | Item 7's scored hearing on day 49 is "on new cards", but no piece gave those cards. The only candidates were the pairs' just-completed Pond and Ridge comparison, which the unit plan forbids reusing. | Added a hearing pair to cards-day49-pictures.md: invented Bay Town (singing by the water) and Mill Town (drums in the square), with the prompt and a key. The plan names it. |
| u05-3.md:28-29 | FIRM | self-contradiction | E48 said Hill Town bakes bread, but the cards and s05-X48a say pies. E49's answer ("special food people share") was one that s05-X49b's key rules out (the doughnut card shows only a plate). | E48 now says pies. E49's answer is "both show special food for a special occasion". |
| opener.md:12 | SOFT | time | The opener says days 48 and 49 are 30 minutes, but day 48's parts sum to 25. | Say "day 48 is 25 minutes, day 49 is 30". |
| u05-3.md:67 | SOFT | time | Day 48's 2-minute exit holds the mark for all children plus six spoken asks at 20 s each (2 minutes). It is tight. | Hear part of the six during the last supported minute. |
| cards-day51-fresh-tries.md | SOFT | piece | The plan now has 18 children doing fresh tries "on paper", but most day 51 prompts are spoken only (s05-X51b, X51e to X51j). | Add a mark-only version of each, or hear these in the groups. |
| cards-day49-pictures.md (hearing pair) | SOFT | goal | Item 7 (traditions of people from different cultural backgrounds) is now heard on invented towns on day 49. The real-community cards are reserved for day 50. | Listed for the layer above. |
| u05-3.md:76; readaloud-two-celebrations.md:24 | SOFT | layer above | The unit plan's "song circle from the Jewish customs account" is cut, because the page shows no circle. It is replaced honestly with "people singing". | None in the section; listed for the layer above. |

Counts: 4 FIRM, 5 SOFT.

Items whose printed task or key changed: none. The new Bay Town and Mill Town hearing pair is a practice hearing card, not an items.csv item. A blind key reader may want to see it, since item 7 is scored on it.
For the layer above:
1. In s05.md field 5, exit 48 says bread but items.csv s05-X48a says pies. Align them.
2. items.csv s05-E11 and E12 name only the reserved dreidel and calligraphy cards, but the unit plan scores item 7 on day 49 "on new cards". Either add a day 49 hearing item, or let s05-E11 and E12 say "the day 49 hearing pair, or for a child not yet heard, the reserved cards". Also consider naming real-community cards for day 49.
3. Change "a printed picture of a song circle" in s05.md field 5 to "people singing at Hanukkah, as the page says".
4. items.csv s05-X51c and s05-X51h fail plan.py's one-ask rule. Split them.
For the layers below: d049, d050 and d051 should follow the new timings: day 49 is 5 + 7.5 + about 4 minutes; day 50 is 18 x 50 s; day 51 is 12 x 50 s. They should also use the Bay Town and Mill Town hearing pair. I did not open the day files.

Checked:
- Days, kinds, goals and codes against days.csv. Exits against items.csv and wrongs.csv. Owned items 7 and 8, and the hearings of items 1 to 6.
- Minutes:
  - Day 48: 25.
  - Day 49: 30.
  - Day 50: 20 on the short route and 30 on the long route.
  - Day 51: 20.
  - Hearing arithmetic as in the table.
- Tradition facts against the museum blog.
- Care: no practice of religion, no disclosure, and no tradition ranked.
- Shape notes added for days 48, 49 and 51.

Not checked: day files.

The read found 4 FIRM. Fixed and re-checked:
1. Day 50 and day 51 hearing rewritten in u05-3.md, plus opener.md line 16.
2. Day 49 hearing and evidence lines in u05-3.md.
3. Bay Town and Mill Town hearing pair added to cards-day49-pictures.md.
4. u05-3.md field 3 E48 and E49 aligned with the cards and keys.

Checks: unitplan.py PASS for u05-3.md. plan.py reports no lines naming u05-3.md (shape-note cleared). gate.py reports 0 failing findings against the baseline and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:5.3": {"courses/social-studies-kindergarten/u05-3/cards-day49-pictures.md": "a4506d8088d72541", "courses/social-studies-kindergarten/u05-3/cards-day51-fresh-tries.md": "8b0eb0f1971aa7a7", "courses/social-studies-kindergarten/u05-3/cards-exit-48-49.md": "9a72471f0aab20e4", "courses/social-studies-kindergarten/u05-3/key-pages-day50-hearing.md": "7ba63073cb30b910", "courses/social-studies-kindergarten/u05-3/opener.md": "48adf5c4a346912b", "courses/social-studies-kindergarten/u05-3/pages-day50-hearing.md": "4d71ebe1ca1ea7f3", "courses/social-studies-kindergarten/u05-3/readaloud-two-celebrations.md": "c6e073978f44078d", "courses/social-studies-kindergarten/u05-3/sheet-same-and-different-chart.md": "9f02d82051473548", "docs/courses/social-studies-kindergarten/u05-3.md": "b9161bf530e11289"}} -->
