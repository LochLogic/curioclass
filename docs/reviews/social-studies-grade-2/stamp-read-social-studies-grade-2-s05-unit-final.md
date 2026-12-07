STATUS: PASS
Line: unit social-studies-grade-2 05 (trusted final read)

Read in full: docs/courses/social-studies-grade-2/s05.md (People on the move, days 58 to 71), against the frame's unit 5 row, seams, models, checks and sensitivity lines, the scope and sequence's unit 5 section and course-level checks, the days.csv rows for days 58 to 71, the progression rows ss2-why-people-move, ss2-nation-of-immigrants and ss2-two-accounts (with ss2-claim-sources and ss2-source-maker one hop), the lens, STANDARD.md, DEFAULTS.md and AGENTS.md. As found, the read was FAIL on four FIRMs. The Day list table was stale against days.csv (notes on days 58, 61 and 64; day 69's goal carried a clause days.csv does not have). The retrieval table left out day 58's retrieval task, which days.csv names. Item 5's answer named a "Tao card" and a "Choctaw Nation card", which contradicts the packet key (Antin and Lau, and a Native nation card) and the look-for. The day 65 exit said Anna's memory was used "in her words", which contradicts the plan's rule that the Ellis Island memories appear only as summaries in our words until a rights statement is found. A fifth fault was fixed with them: day 69's exit codes left out MA.2.T3.1, which days.csv gives that day. All of these are fixed. The inquiry arc, hard-history handling (plain facts, no simulation, living nations), the day 70 minutes (25 + 5 = 30) and the day 71 minutes (5 + 15 + 5 + 5 = 30) hold.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:183-196 | FIRM | mechanical field against data | The Day list did not match days.csv: day 58's note was missing its retrieval task; day 61's note named only "the Cherokee nations' own pages"; day 64's note was missing "study every nation named on day 61 from its own sources"; day 69's goal added "answer the compelling question with a claim naming its sources" | Rows for this unit only rebuilt from days.csv (unit_skeleton.build plus swap_day_list for s05 alone) |
| s05.md:42 | FIRM | retrieval day against days.csv | days.csv day 58 names a retrieval task (ss1-citizens, ss1-united-diverse, used again on day 63); the plan listed only day 63, and the scope says each unit opens with retrieval inside its first day | Added a day 58 row with a prompt after the hook, and a miss carried to day 63 at no added time |
| s05.md:56 | FIRM | plan contradicts itself | Item 5's answer named "the Tao card (an invented family from Asia)" and "the Choctaw Nation card"; the packet (line 69) keys Antin and Lau and "a present-day Native nation living in its homeland", and the look-for says Lau. The Choctaw Nation of Oklahoma is not in its original homeland | "the Lau card (Koon T. Lau, from Asia); the Native nation card shows" |
| s05.md:94 | FIRM | plan contradicts itself (rights) | The day 65 exit used Anna's memory "in her words", but line 100 says Anna appears only in summaries in our words until a rights statement is found | "Anna's held-back cookie memory, summarized in our words," |
| s05.md:98 | FIRM | codes against days.csv | The day 69 exit codes left out MA.2.T3.1 (days.csv: D2.His.6.K-2; MA.2.T3.1) and listed review codes as if they were the day's own | "D2.His.6.K-2; MA.2.T3.1 (review: D2.His.11.K-2; D3.2.K-2; D4.1.K-2)" |
| s05.md:89 | SOFT | fact to check | The day 60 exit key "built a farm and learned a trade" for Venture Smith: the 1798 narrative tells of farming, wood cutting, fishing and trading by boat, so "learned a trade" may not be supported, and "sailed for fun" as the decoy is close to his real boat trade | At layout, word the pictures from the narrative's own paragraphs (for example "bought land and farmed", "traded by boat") |
| s05.md:90, 95 | SOFT | exit gives the answer away | The day 61 caption says "forced" and the ask is "chosen or forced"; the day 66 card says "A law kept ... so officers held Lin" and the ask is "why was Lin held" | Take the key word out of the card |
| s05.md:52-58 | SOFT | one ask per item (DEFAULTS) | Items 1, 4, 5 and 7 each put several asks in one spoken stem (item 7 has five) | Split them into numbered sub-items at the items layer |
| s05.md:172-175 | SOFT | check set | No Tennessee row in the comparison table (the frame says all three states are compared); the scope already settles "none to keep" | Add a Tennessee row, or "not yet compared, source to check" |
| s05.md:88, 115 | SOFT | exit against goal map | The day 59 exit (circle the reason, circle the chosen card) does not ask for the chain the goal map names; on day 65 the timeline placement in the goal map is missing from the exit | Align the exit and the goal map rows |
| s05.md:136, 138, 140 | SOFT | repair slot | Day 67's warm-up holds two repairs (L and N), and the response rule allows "five to ten minutes", above DEFAULTS' one warm-up repair of at most 5 minutes | Route N to day 67's first teaching minutes; cap the warm-up at 5 |
| s05.md:83 | SOFT | wording | "About six heard a day, so each child about weekly": at three lessons a week that is 18 a week, so each child about every 1.7 weeks | "about every two weeks" |

Counts: 5 FIRM, 7 SOFT.

For the layer above: Two notes, neither blocking. (1) The day 65 goal in days.csv says "from public-domain memories", but the NPS Ellis Island oral-history pages carry no stated rights (the plan, line 163, says "hosting does not prove public domain"). Suggested days.csv day 65 goal: "Ellis Island: what newcomers long ago said about arriving, from their recorded memories; dates of moves on a timeline". (2) None that makes the plan impossible.
For the layers below: items.csv s05-E13, s05-E14 and s05-E16 (with wrongs.csv s05-E16) use "Tao", "Mali", "Ned" and "Cleo" cards, not the plan's Example Cards (Antin, Lau, a Native nation card, a forced-arrival card, two decoys); sources.csv 70G (Choctaw Nation of Oklahoma) cannot be "a present-day Native nation living in its homeland" as the packet asks; split the multi-ask items 1, 4, 5 and 7 into one ask each.

Checked:
- Header (days 58 to 71, school days 89 to 112, sections, kinds 9/3/1/1) against days.csv
- Codes on each exit row against days.csv; assessed day 70 and respond day 71; retrieval on days 58 and 63
- Inquiry arc: the compelling question has more than one defensible answer; supporting questions cover the sections; chosen and forced moves told from more than one account
- Each exit and end item: one ask, new case, taught before it is assessed
- Facts: Antin 1894 journey (Polotzk, Hamburg, Boston, father ahead three years), The Promised Land 1912; Venture Smith 1798 narrative; Cherokee removal 1838 to 1839 and three Cherokee tribes today; the five nations removed; Angel Island detention; Kingdom of Serbs, Croats and Slovenes renamed Yugoslavia in 1929
- Minutes on days 70 and 71; marking load
- Sensitivity: no role play, no disclosure, living nations, refugees, sensitivity study list
- unitplan.py check

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:
1. s05.md Day list: rows for days 58, 61, 64 and 69 rebuilt from days.csv (this unit only).
2. s05.md:42: day 58 retrieval row added.
3. s05.md:56: item 5 answer now names the Lau card and the Native nation card.
4. s05.md:94: Anna's memory is summarized in our words.
5. s05.md:98: day 69 exit codes now match days.csv, with the review codes marked as review.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:social-studies-grade-2:5": {"docs/courses/social-studies-grade-2/s05.md": "9f6cab25a29f88a6"}} -->
