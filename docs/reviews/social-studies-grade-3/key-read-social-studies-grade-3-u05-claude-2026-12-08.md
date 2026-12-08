# Cold key read: social-studies-grade-3, unit 5 (full read)

- Reader: Claude (cloud job file g3-key-u5), 2026-12-08. I did not write, read, review or fix any part of this unit before.
- Run: social-studies-grade-3-u05-20261208-1
- Items: 87 (ids = all). Solved cold: 86. Exposed: 1 (s05-R4). Unsolved: 0.
- Directions file: none. Open points given: none.

## Exposure

- **s05-R4, exposed.** The teacher card courses/social-studies-grade-3/u05-7/cards-days113-116.md, opened with `view --for` (it is listed as a page I may ask for), ends with "Record. Why did ships and goods gather at ports? Sea access and trading skills; and some people were also moved by force." That is R4's key ("sea access and trading skills"). The tool did not cut it because it is not written as a key line. I saw it before I answered R4.
- No other answer seen. Teaching lines on the cards pages (for example "Only the church members are called Pilgrims", the Salt Cove worked chain, the day 121 written moves' teacher line about the salt house) are teaching or belong to practice cases, not to a check item.

Project files opened before reveal, all through the tools allowed:
- The job file /tmp/ss-sec/g3-key-u5.md (CLAUDE.md came in with the session).
- _scratch/keyread/social-studies-grade-3-u05-20261208-1/packet.md and answers.csv.
- Through `keyread.py view`, each with `--for` its items: u05-1 d090, blank-day90-record, cards-day90 (none), cards-day91-strips, d091, d092, cards-day92-rounds; u05-2 cards-day93-reasons, d093, cards-day94-routes, blank-day94-map, d094, cards-day95-accounts, d095, cards-day96-maps, d096; u05-3 cards-days97-99, d097, d098, d099; u05-4 cards-days100-103, d100, d101, d102, d103, d104; u05-5 cards-days106-110, d106 to d110; u05-6 cards-days111-112, d111, d112; u05-7 cards-days113-116, d113 to d116; u05-8 cards-day117-sources, d117, d118, blank-day118-claim-sheet, d119, d121, cards-day121-fresh, written-moves-day121.
- No pictures: the packet named none. E116's map is described for the map maker only; I solved from that text.

After reveal: reveal.md and AGENTS.md, and `ledger.py show` with term filters (step 6). No key page, items.csv, wrongs.csv or plan was opened.

## Class data and earlier work

Per the job file, four items rest on a child's own earlier work. I made a sample for each, labeled "Sample for checking keys only. Not class data.", and solved with it: E121 and E121b (a Group A child, Passage A, a missed overlap year), Q8d (a supporting question of my own) and R2 (a day 117 record). The other folder items (M4 to M8, R1 to R9) I answered as what finished work must show, from the day pages.

## Results

My answers agree with the key on 83 of 87 items. The four mismatches are keys that score a part the stem never asks for.

### Blocking faults (in `--bad`)

All four are on the S1 to S8 strip, where the packet says "Each child answers on the strip with one mark, word, line or arrow." Each stem asks one closed question, and the key's second step scores something the stem does not ask. A child who answers the question fully loses a step. So the key marks a right answer partly wrong.

1. **s05-S1.** Stem: "Were both there in 1690?" Steps: "yes | the shared years". The stem never asks for the shared years, so "Yes." loses a step. Change: make the steps "yes" alone, with "the shared years are a plus, not needed". Or change the stem to "Were both there in 1690? Say the years both ran." Stage: data (item key row).
2. **s05-S5.** Stem: "Was every passenger a Pilgrim?" Steps: "no | the hired worker named". "No." answers the stem in full. Change: steps "no", with naming the barrel maker as a plus. Or add "Say who was not." to the stem. Stage: data.
3. **s05-S7.** Stem: "Name one hardship it shows." Steps: "a hardship | the boy or his mother". The stem does not ask who faced it, and the key's own answer ("They had to farm and build a home at the same time.") names neither person, so it fails its own second step. Change: steps "a hardship", or change the stem to "Name one hardship and who faced it." Stage: data.
4. **s05-S8.** Stem: "Did the meal make lasting peace?" Steps: "no | the later land quarrel". "No." answers the stem. Change: steps "no", with the land quarrel as a plus. Or add "Say how you know." Stage: data.

### Small faults (logged, not in `--bad`)

5. **s05-R4, page.** The teacher card cards-days113-116.md prints R4's key as its last "Record" line, and `view` shows it to a reader. It is a teacher page, so children do not see it, but a key reader does. Change: move the line into key text the pack tool cuts (or into the key file), leaving "Record: Why did ships and goods gather at ports?" Stage: page.
6. **s05-R4, key.** The step "skills" is narrower than the teaching. Days 115 and 116 teach "harbor, work, trade", and the day 116 frame is "Ships and goods gathered at ports because: ___". A child who writes "ships could come in, and there was work and trade" has not said "skills". Change: steps "sea access | work or trade". Stage: data.
7. **s05-M6.** The answer field says "the Wampanoag or another Native nation, who did not sign", but the step is "a group that did not sign". Day 101 taught the case "a ship far away that never agreed", which the answer field would not take. Change: answer field "a group that did not sign, such as the Wampanoag or a ship that never agreed". Stage: data.
8. **s05-M3.** The steps score "up the river", but the stem says only "from France in 1608 to Quebec". The route map shows the river, so a careful child will follow it, but nothing asks for it. Change: stem "Trace his route with arrows, across the sea and up the river to Quebec", or make the river step a plus. Stage: data or page.
9. **s05-R9.** The answer says "a link each way", but the step is "a link". Change: make the two agree; since E113 asks "How do Rafe and Wyn need each other?", I suggest "a link each way" for both. Stage: data.
10. **s05-R3.** The stem says "your two developments", but day 119 has three bands (market hall, rope walk, dock). It works, since the day 119 task asks which two overlapped, but the wording assumes it. Change: "Day 119 timeline, revised. Which two bands overlapped, and for which years?" Stage: data.
11. **s05-E121 and s05-E121b.** The four exit passages (cards-exits-117-119.md, Passages A to D) print no question. The child's "answer" to fix exists only through the teacher's note on d121 ("My note says I missed: ___"). It can be done, since the note names the idea and the key's sample fits Passage A, but a child has to infer the task. Change: print the group's question under each passage (for Passage A: "Which years do both lofts share?"). Stage: page.
12. **s05-M1 and the day 105 sheets.** d105.md and packet-day105.md are both student sheets for Tasks 1 to 3, and they word M1 differently ("place Colony P (1585), Q (1610) and R (1625)" against "place P, Q and R" under a line of dates). Change: one printed form; d105 should point to the packet sheet. Stage: page.
13. **Q8 to Q8d, day goal.** The day 120 goal says "from two sources not seen before", but card A9 is the 1622 Waterhouse company report (page 12), read on day 99. Card B4 is the Pamunkey history, read on day 99, and its 1646 treaty is on the day 99 board. The detail lines are new, but the sources are not. Change: reword the goal to "details not seen before", or use a different pair of sources. Stage: section plan or page.
14. **Ledger and page disagree for day 120.** The ledger rows for u05-8 day 120 name the real cards as "alliance 1621, Seloy", but the printed A9 and B4 are Waterhouse 1622 and the Pamunkey 1646 treaty. Change: update the ledger row. Stage: data.
15. **Q5, Q5b and Q8b to Q8c, read aloud only.** The dossier cards are read aloud ("Print two pages for the teacher and a half-page strip for each child"). Q8c asks the child to write each source's name from hearing it once. This is a memory load for grade 3. Change: print the two Task 8 cards' titles on the child's sheet, or say the teacher may reread. Stage: page.

## Step 6 (full read) checks

- **Reuse (UNIT-PLAN rule 4).** I used the ledger with filters only. No check item reuses an earlier case, picture or story.
  - Names only: "Gull Point" (E96) is also a grade 2 u03 day 33 card name. "Fennick" (E116 Fennick Island) is also the grade 2 u03 day 46 "Fennick Plot Map". "Hollis" (E91 Hollis Cove) is also grade 2 "Hollis Lane" and grade 3 u02 "Hollis Greer". All are small, name-only reuse with different cases.
  - Inside the unit, first names come back on different people: Dara, Tomas, Ned, Hal, Tom, Jo. "Pike Cove" is the day 116 practice record and comes back on the day 117 repair as a "fresh" record with other features (practice, not a check item). All small.
  - "Gull Cove" (day 97 practice) is also grade 2 u03 and grade 3 u01, but it is a practice case.
- **Sources.** I opened no source page. These facts I only judged, from my own knowledge, and found no error: Cabot 1497 from England; Champlain to Quebec 1608; the Massachusetts 1641 law; Georgia ending its ban in 1751; all thirteen colonies by the 1750s; Zipporah Potter Atkins (1645 to 1705, house 1670); the 1646 treaty and the York River; Waterhouse 1622; the Compact's 41 signers; King Philip's War 1675; the 1774 petition wording; the Smith 1616 quotes; Jack and Acton at the Parker pottery in 1723. I did not check each fact against its sources.csv row. A browser check of those rows is still owed.
- **Held texts.** None were held. No day page prints a check case before its check, except the Q8 sources noted in item 13.

## My own errors and rule breaks

- I opened the job file with `cat` before I had read its rule that every file opens with the Read tool. Every later file I opened with Read or `view`.
- My first save of answers.csv held s05-E93b twice. I removed the extra row before reveal, and the final file has one row per item in the original order.
- I made no helper folder under _scratch/l87/tmp/; none was needed.
- My R4 answer was written after the exposure above.
- I did not check: the drawn art (E116 map, day 105 maps, the S3 outline map; solved from text, and the packet named no PNGs); source rows in sources.csv; the key files themselves, beyond reveal.md.
