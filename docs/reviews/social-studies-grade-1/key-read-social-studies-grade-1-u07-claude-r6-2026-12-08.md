# Key read: social-studies-grade-1, unit 7, item s07-E3 (recheck)

Run: social-studies-grade-1-u07-20261208-6. Reader: Claude (cloud), blind key reader. Items: 1 (s07-E3). Solved cold: 1. Unsolved: 0.

## Exposure

None. Before reveal I opened only: my job file (/tmp/ss-sec/g1-keyN-u7.md), the run's packet.md and answers.csv, and two pages through `keyread.py view ... --for s07-E3`: courses/social-studies-grade-1/u07-4/packet-day-79.md and courses/social-studies-grade-1/u07-4/d079.md (view showed its student page only). No helper files were made.

After reveal I opened reveal.md, AGENTS.md, courses/social-studies-grade-1/u07-4/d079.md (full file) and courses/social-studies-grade-1/u07-1/record.md.

## My answer against the key

Paper order (wagon first, motor second) and the change answer (long ago a book wagon, later a wagon with a motor) match the key. For "What stayed the same?" I gave: books on shelves on its side, a driver, and bringing books to people near their homes. The key accepts "still a wagon, still the library's, or still bringing people books". My "bringing books" matches; "shelves of books" and "a driver" are not on the key's list.

## Faults

1. **Blocking: s07-E3, the "same" step is a closed list that leaves out right answers the pictures show.** The item's two picture cards (packet-day-79.md, item 3) both show shelves of books on the wagon's side and a driver. A child who answers "it still has books on shelves" or "both have a driver" has named something that did not change, from the item's own materials. The step reads "names something Source A shows did not change: still a wagon, still the library's, or still bringing people books", and the colon makes it read as the only answers. A teacher could mark a right answer 0. Stage: data (item steps and answer). Suggested change to the step: "for the same question, names something that did not change, from Source A or the two pictures, such as: still a wagon, still the library's, still carrying books (books on shelves on its side), still has a driver." Add the same words to the answer line. This change touches only the item's key row; no printed page text changes, so nothing around it needs rewording.

2. **Small: s07-E3, the stem says the ask is "chosen by the record sheet", but nothing chooses it there.** courses/social-studies-grade-1/u07-1/record.md has no list of asks, and d079.md fixes group five to the change ask only ("What did the library use long ago, and what later?"). The packet still prints "Or: What stayed the same?". The key scores both asks, so no score changes, but the stem, packet and day page give three different accounts of which ask is used. Stage: data (stem) and page. Suggested change: make the stem read "Spoken, one ask (day 79 group five): What did the library use long ago, and what later? Day 80 retry may use: What stayed the same?", or drop "chosen by the record sheet" and let d079 name which ask is the default. Also, record.md was not in the packet's list of viewable pages, so it could not be linked to this item.

3. **Small: s07-E3, the order error has no letter.** reveal.md shows the wrong answer "Places the motor picture first" with a blank letter, and d079 groups item 3 errors only as L. Day 80 cannot group the children who reversed the order. Stage: data (wrongs.csv). Suggested change: give it a new letter and add that letter to d079's "item 3" list for day 80.

4. **Small: s07-E3, the standard and day goal do not name the skill tested.** The item tests change over time (long ago and later, what stayed the same). Its code is D2.Civ.14.K-2, and the day goal (helper, problem near and far, good community member, citizenship) does not mention change over time. This does not change a score. Stage: unit plan or section plan. Suggested change: either code the item to a history standard on change over time that the unit plan already covers, or add "tell what changed and what stayed the same in a source" to the day 79 goal, if the unit plan teaches it.

## What I did not check

This was a one-item recheck, so step 6 (rule 4 reuse, source rows, held passages) was not done. I did not open the source for Source A; the facts about 1905, Mary Titcomb, Joshua Thomas and the later motor wagon are judged only. No picture files are named for the wagon and motor cards, so I checked the cards only from their printed descriptions; a drawn version needs a look to confirm both show shelves of books and a driver, with no date. I broke no rule that I know of. I did not log the small faults with `plan.py defect` (the brief says the reader edits nothing; that is the lead's step).
