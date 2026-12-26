STATUS: PASS
RIPPLE: none
Nodes read: day:english-language-arts-grade-4:124, day:english-language-arts-grade-4:146, unit:english-language-arts-grade-4:4

Second fresh read of the day 142 marking trial, as the pages stand in the worktree after commit a456ee50a. No FIRM faults. Three SOFT points were found and all three are now in. Days 142 to 145 and section 4.5 are in fullread-B2.md. The subject node is left out and will be filed later. Nothing was edited by me. For unit 4 I checked the changed wording in s04.md for this trial only (day 142 rows, day 146 row, marking after class, response routing). The other changed lines there (days 140, 149, 151, 155) belong to days still being edited and were not judged.

## The six conditions

1. **Letters only help find the parts: MET.** Said in the s04-E1-message steps, the day 142 teacher page, the opener, the 4.5 plan and the child's strip ("They are not scored"). Nothing contradicts it.
2. **Real minutes, strip out of sight, no change to scored writing: MET.** Share is 7 (hand out, letter, collect) + 8 = 15, and the day is 5 + 40 + 15 + 10 + 5 + 15 = 90. The strip is cut off and held until every summary is in. Pencils and passages are away, the letters are in another color, and screen essays are copied first. On day 143 the class is now told in the warm-up to write nothing on the essay (S1, closed).
3. **No early use of the other nine marks: MET.** I searched days 143 to 160, the unit record and other blanks, plans 4.5 to 4.7, s04.md and handbacks.csv. The only return of the nine is day 146. The day 143 contrasts are marked class review only. Days 149 to 159 are moving, so that part is as of this read.
4. **The plan is plain and the minutes are free: MET.** The opener and day 142 name the marks, papers and days. Day 143: 12 of 20 minutes. Day 144: 8 of 10. Day 145: 14 of 19. No group, reader or handout needs the teacher in those stretches.
5. **Estimates named only in plan notes: MET.** Only 4.5 plan field 4 says so.
6. **Nothing else changed, all marks made, table equals keys: MET.** Comparing items.csv with the version before the trial, the only 4.5 change is the letter sentence in the s04-E1-message steps. The message is marked for 30, the other nine for 10 + 10 + 10. The table is checked row by row in fullread-B2.md.

## Also asked

- **"No cue word" on day 143: true.** Day 142 gives a cue whenever the message is only a topic, is unsupported or misses a moment, so no cue means exactly what the class is told. The class also hears that the other parts are not marked yet.
- **"No new cue word" on day 146: true.** The opener gives a cue if any of the nine needs work.
- **Evening totals: right.** 142: 30 x 35 s = 17.5, about 18. 143: 20 + 4 x 2 = 28. 144: 20 + 6 x 2 = 32. 145: 20 + 3 x 2 = 26. 146: 30 x 240 s = 120. s04.md (18, then 26 to 32) agrees.
- **Day 124:** the changed sentence agrees with the after-class check (first answer filed with its passage and kind of text) and with the s04-B1-range key.

## Fixes, all taken and rechecked in commit a456ee50a

| Place | Level | What is wrong | Exact fix |
|---|---|---|---|
| S1 d143.md, warm-up | SOFT, worth doing | Essays go out in the warm-up. "Never on the essay" is first said about 25 minutes later, before nine marks are made on that writing. | Old "Tell the class that no cue word on the essay means the message is clear and all three moments support it." New "Tell the class to write nothing on the essay. No cue word on it means the message is clear and all three moments support it." |
| S2 d144.md, warm-up | SOFT | The "Message?" group spends the day 143 five minutes on the garden retry, so some have no fix to finish. | Old "Give two minutes to finish the day 143 message fix in the notebook" New "Give two minutes to make or finish the day 143 message fix in the notebook" |
| S3 docs u04-5.md, Day 146, Share | SOFT | The page and hand-back say one fix or one strong part. The plan says only a fix. | Old "return the other E1 marks for one fix in the notebook." New "return the other E1 marks. Each child notes one fix or one strong part in the notebook." |

Counts: 0 FIRM, 3 SOFT, all closed. CSV changes for the lead: none.

## First report (markread-B1.md), read last

F1 closed: strip cut off, held until summaries are in, screen essays copied. F2 closed: the reader mark now needs background and a clear order, and grouping is judged on the whole essay. S1 to S7 are all in the pages, plan, s04.md and handbacks.csv.

Checked: the diff, whole pages 142 to 147, 124 teacher page, opener, blanks, plan 4.5, E1 and other 4.5 item rows, hand-backs, materials, day notes.
Not checked: printed layout; whether 35 and 120 seconds hold with real papers; lesson_course.py was not run.

<!-- read-kind delta -->
<!-- read-hashes {"day:english-language-arts-grade-4:124": {"courses/english-language-arts-grade-4/u04-1/d124.md": "2d7e5f2efc289e19"}, "day:english-language-arts-grade-4:146": {"courses/english-language-arts-grade-4/u04-5/d146.md": "a8265b208944cc0a"}, "unit:english-language-arts-grade-4:4": {"docs/courses/english-language-arts-grade-4/s04.md": "cafbdb6615ff94af"}} -->
