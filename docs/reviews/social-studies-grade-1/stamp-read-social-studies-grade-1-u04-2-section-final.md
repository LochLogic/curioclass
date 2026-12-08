STATUS: PASS
Line: section social-studies-grade-1 4.2 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-1/u04-2.md in full and all nine pieces in courses/social-studies-grade-1/u04-2/ (opener, cards-offices-and-helpers, key-cards-offices-and-helpers, story-town-card-and-jar, story-term-strip-and-citizens, readaloud-navajo-nation, cards-exits-35-37, cards-repairs, sheet-draw-everyone-uses), against s04.md, days.csv rows 35 to 37, items.csv and wrongs.csv rows s04-X35 to s04-X37, sources.csv (35C to 35F, 36D, 37B to 37D), the standards text and the ss1-elected-leaders progression row. Facts are right and sourced. The President's four-year term and the duty to see that laws are carried out are Article II, sections 1 and 3. The Navajo Nation elects a President, a Vice President and Council delegates by district, in the present tense, with no numbers. Belonging is kept apart from voting, and no status is asked. Minutes fit. As found there were three hard faults: (1) "Each is chosen by voters in an election" for all four offices contradicted the section's own "a mayor is elected in many cities, not all"; (2) E37's spoken ask and answer in the plan differed from the item data and the printed card, and E35's differed too; (3) the plan's E36 answer left out "runs the pool", a right answer the data credits. All three are fixed. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u04-2.md:62; courses/social-studies-grade-1/u04-2/cards-offices-and-helpers.md:18 | FIRM | wrong fact; contradicts itself | "Each is chosen by voters in an election" (captain, mayor, governor, President). Some mayors are chosen by councils and many captains are appointed; the section's limits and card note say "many, never all". | "Each can be chosen by voters in an election, as the garden captain was." (done) |
| u04-2.md:29 (E37) | FIRM | contradicts layer above | Plan's spoken "Who decides whether the mayor keeps the job?" with answer "voters" differs from items.csv s04-X37 and the printed card ("What is one thing about the mayor's work that could help people decide?"). | Spoken and answer copied from the item: "...one thing voters could weigh, such as what the mayor did well or did not finish"; wrong "The mayor decides, because everyone likes the mayor" (O). (done) |
| u04-2.md:27 (E35) | FIRM | contradicts layer above | Plan's spoken "Do voters choose the town librarian too?" differs from s04-X35b and X35c and the card ("A made-up town has a mayor and a librarian. Which one do voters choose? Say why."). | Spoken, answer and wrong answer now match the items and wrongs.csv. (done; fixed with E37 above) |
| u04-2.md:28 (E36) | FIRM | key marks a right answer wrong | Plan answer "makes the rules, or pays workers" leaves out "runs the pool", which s04-X36 credits. | "runs the pool, makes the pool rules, or pays workers who keep it clean" (done) |
| u04-2.md:41-45 (field 4) | SOFT | repair routing | E, N, G and P are routed to repairs but no exit of the section tests them, so "if many made it" can never trigger. The 3-minute day 38 warm-up also takes up to three repairs. | Name the evidence for E, N, G and P (day 37 spoken talk), or mark them as said once to all; one repair per warm-up. |
| s04.md field 5 vs items | SOFT | layer above | The unit plan's day 35 and 37 exit rows (spoken: "Explain the governor's job..."; "Who should weigh the mayor's work?") differ from items.csv. | See "For the layer above". |
| plan.py day 36 note | SOFT | repair slots | Hand-backs need 12 minutes in the 4-minute day 36 warm-up (handbacks.csv rows 98 to 103). | Route fewer repairs there (data change). |
| cards-exits-35-37.md:26 | SOFT | exit strength | The E37 "voters choose again" choice repeats the day 37 term-strip card 3 picture (a ballot box), so it is passable by matching the picture. | Draw a different scene for the key choice. |

Counts: 3 FIRM, 4 SOFT.

Items whose printed task or key changed: none. Only the plan's copies changed, to match items.csv; no piece's item stem, picture or key changed.
For the layer above: (1) s04.md field 5, exit rows for days 35 and 37: copy the items.csv stems (s04-X35, X35b, X35c; s04-X37). Day 35 should read "a story card tells that the governor asked everyone to stay off the icy roads ... A made-up town has a mayor and a librarian. Which one do voters choose? Say why." Day 37 should read "What is one thing about the mayor's work that could help people decide?" (2) s04.md field 10 gives "24 Council delegates", but sources.csv 37B says the Council and history pages give different counts (24 and 88) and prints no number. Drop the number from the unit plan. (3) plan.py shape-note FAILs for u04-2.md days 35 to 37 are baseline and course-wide.
For the layers below: d037.md at-home part asks "Who decides?" (expects "the voters, in a new election"). That is the old plan wording; align it with s04-X37 in the day's own read.

Checked:
- Days, kinds, goals, codes and notes (own-state method; offices not people; sensitivity read for day 37) against days.csv and s04.md.
- Standards quotes against data/standards (MA.1.T1.7, T1.8, D2.Civ.5.K-2, D2.Eco.12.K-2).
- Exits against items.csv and wrongs.csv.
- Facts on cards and read-aloud against sources.csv rows and their read notes.
- Navajo Nation shown by its own name, in the present tense, with no pictures of people and no role play, and not generalized.
- No child or family status asked; taxes with no sums.
- Minutes: day 35 4+4+7+5+5+5, day 36 4+8+6+7+5, day 37 4+6+6+7+2+5.
- unitplan.py, plan.py, printday.py, keypages.py, gate.py.
Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. u04-2.md line 62 and cards-offices-and-helpers.md line 18: "Each is" became "Each can be".
2. u04-2.md lines 27 and 29: the E35 and E37 spoken asks, answers and wrong answers now match items.csv and the printed cards.
3. u04-2.md line 28: the E36 answer now credits "runs the pool".
Checks: unitplan.py PASS for u04-2.md. plan.py: only the baseline shape-note lines (days 35 to 37) name this file. printday.py and keypages.py: 0 failures. gate.py: 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-1:4.2": {"courses/social-studies-grade-1/u04-2/cards-exits-35-37.md": "57edb2b5d9267b4f", "courses/social-studies-grade-1/u04-2/cards-offices-and-helpers.md": "3366bc08f18ff525", "courses/social-studies-grade-1/u04-2/cards-repairs.md": "bd8d6acf2deb6d52", "courses/social-studies-grade-1/u04-2/key-cards-offices-and-helpers.md": "f8a39f6919ecf005", "courses/social-studies-grade-1/u04-2/opener.md": "9538dbc74b31339b", "courses/social-studies-grade-1/u04-2/readaloud-navajo-nation.md": "4efd1734a784a6dc", "courses/social-studies-grade-1/u04-2/sheet-draw-everyone-uses.md": "415431325d5ebf5f", "courses/social-studies-grade-1/u04-2/story-term-strip-and-citizens.md": "c6b6a82b0a11112c", "courses/social-studies-grade-1/u04-2/story-town-card-and-jar.md": "fa700cedf21d2668", "docs/courses/social-studies-grade-1/u04-2.md": "1240aa7ae1bde586"}} -->
