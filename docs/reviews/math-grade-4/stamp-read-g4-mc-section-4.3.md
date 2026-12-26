STATUS: FAIL

Math grade 4. Nodes: day:math-grade-4:57 (full); day:math-grade-4:76 (full); section:math-grade-4:4.3; section:math-grade-4:5.1; section:math-grade-4:5.4 (small change).

## FIRM

### FIRM 1. Day 57 and its key fill the cell of an untried question two ways (day 57)
- `courses/math-grade-4/u04-3/key-check-one.md`: "Leave a blank only when the student did not have time to try."
- `courses/math-grade-4/u04-3/d057.md`, After class, has no such exception: "write 2 if there is no circle and 0 if there is one", and "Write 2 for a check and 0 for an x." On day 56 an untried reason gets a circle, so the page gives 0 and the key gives a blank.
- Fix, in `d057.md` only.
  - Old: "The colored pencil does not count, because the key was on the board."
  - New: "The colored pencil does not count, because the key was on the board. If the student had no time to try a question, leave its cell blank, even if it has a circle."
- Room: 18 words more. The page has 1,398 of 1,440.

### FIRM 2. A circled label on 4(a) or 4(b) can be scored two ways (day 76, section 5.4, section 5.1)
- Day 75 now circles the label of 4(a) or 4(b) when there is only an answer. `d076.md` has the student write the work beside it, and then says "A circle on 4(a) or 4(b) is 0."
- The record, the opener and the section plan say that a circled label can earn a new mark. So the same cell is 0 by the page and 2 by the other three. Before this commit only a blank reason had its label circled, so the words did not clash.
- The page's 0 is the right rule, because the sums were on the board. Fix the other three:
  - `courses/math-grade-4/u05-1/record.md`. Old: "A circled reason or label can earn a new mark from the day 76 rewrite." New: "A circled reason, or the circled label of a blank reason, can earn a new mark from the day 76 rewrite. A circle on 4(a) or 4(b) stays 0."
  - `courses/math-grade-4/u05-4/opener.md` (553 of 1,200 words). Old: "Only a circled reason or label can earn a new mark." New: "Only a circled reason, or the circled label of a blank reason, can earn a new mark. A circle on 4(a) or 4(b) stays 0."
  - `docs/courses/math-grade-4/u05-4.md`, day 76, Preparation. Old: "Only a circled reason or label can earn a new mark, and it is recorded as "shown after feedback"." New: "Only a circled reason, or the circled label of a blank reason, can earn a new mark, and it is recorded as "shown after feedback". A circle on 4(a) or 4(b) stays 0."
- `docs/courses/math-grade-4/s05.md`, Scoring, has the same loose words. See the SOFT list.

### FIRM 3. The section 4.3 plan still describes the old two-sided part B (section 4.3)
- `docs/courses/math-grade-4/u04-3.md`, field 3, Packet parts, disagrees with its own day 54 block, the day page, the opener and materials.csv. Printed on two sides, the item 2 sheet cannot be collected at 33 minutes while item 3 is being done.
- Old: "Part B is item 2 on side 1 and all of item 3 on side 2."
- New: "Part B is two sheets, one side each: item 2 on the first sheet, and all of item 3 on the second."

### FIRM 4, outside my nodes. Day 77 asks for a note that no longer exists (day 77)
- `courses/math-grade-4/u06-1/d077.md` line 95. Unit 5 packets now have circles and one letter, and no note.
- Old: "Hand back the packet with your note and letter. The student rewrites the reason that has a note, does the repair box for the letter,"
- New: "Hand back the packet with your circles and letter. The student rewrites the first reason that has a circle, does the repair box for the letter,"
- Room: about 1 word more. The page has 1,313 of 1,440.

## SOFT
- `u05-4/d076.md`, exit, Front: the 7 minutes hold 6 minutes of teacher marking (3 + 3). That leaves 1 minute to clear desks, erase the board, turn the wall list, pass out slips and read aloud. Days 55 and 57 leave 2. The overrun is about 1 minute, and the page has a fallback, so it is not a hard fault. Old: "Then write the unit 5 marks of about six students, in 3 minutes," New: "Then write the unit 5 marks of about four students, in 2 minutes,". Then the last ten packets take 5 minutes after class. Old: "**After class, 19 minutes.** Write the marks from the last eight packets" New: "**After class, 20 minutes.** Write the marks from the last ten packets". Also change mark_min to 20, mark_why ("The last ten unit 5 records take 5 minutes."), the plan's day 76 Preparation (20, 5 minutes, ten, 13 quiet minutes, 20 records) and s05 Marking (16 in class, 20 after). The page has 4 words of room, and this adds none.
- A student absent on day 55 or on day 76: short answers now get their marks from the student's own checks, and neither day says who checks them for this student. The day 76 line also gives no rewrite. Neither day page has room, so use the openers. Add to `u04-3/opener.md`, Marking: "A student who is absent on day 55 checks the short answers with an adult on the first day back, rewrites the first circled reason, does one repair box and takes the slip." Add the same line to `u05-4/opener.md` with day 76.
- `u05-1/record.md`: "give each column 2 or 0 only" sits beside the day 76 rule to leave a wholly blank part blank. Add: "Leave a wholly blank part blank."
- `docs/courses/math-grade-4/s05.md`, Scoring. Old: "only a circled reason or label can earn a new mark" New: "only a circled reason, or the circled label of a blank reason, can earn a new mark". It is best done with FIRM 2.
- `docs/courses/math-grade-4/u04-3.md`, day 55: the list of short answers leaves out "no" for item 3, part (b), which the page shows.

RIPPLE: yes (day 77 line 95 needs the new words; s05 Scoring has the same loose words as FIRM 2)

<!-- read-kind delta -->
<!-- read-hashes {"section:math-grade-4:4.3": {"courses/math-grade-4/u04-3/assessment-packet-b.md": "e43d1c94ab52b564", "courses/math-grade-4/u04-3/assessment-packet-large-b.md": "9133e4d1afeea5a2", "courses/math-grade-4/u04-3/assessment-packet-large-c.md": "9ebddf36f891ef07", "courses/math-grade-4/u04-3/assessment-packet-large.md": "b127d74fa87f08d3", "courses/math-grade-4/u04-3/assessment-packet.md": "45cfee515d6e17b9", "courses/math-grade-4/u04-3/check-one-b.md": "c636c277abbeb579", "courses/math-grade-4/u04-3/check-one-large-b.md": "37719c09772b384c", "courses/math-grade-4/u04-3/check-one-large-c.md": "1477d8c1f1073222", "courses/math-grade-4/u04-3/check-one-large-d.md": "f474c9c074d0f17e", "courses/math-grade-4/u04-3/check-one-large.md": "3a8a0297b24d11e3", "courses/math-grade-4/u04-3/check-one.md": "3b2a9d80b275e4e9", "courses/math-grade-4/u04-3/exit-55.md": "6437c5eb7165b35f", "courses/math-grade-4/u04-3/exit-57.md": "7ef7276145f73bfb", "courses/math-grade-4/u04-3/fix-and-go-further.md": "d55e84f83a999e17", "courses/math-grade-4/u04-3/key-check-one.md": "f7b891c0da2af75f", "courses/math-grade-4/u04-3/key-practice.md": "120f8b305b8b4ae8", "courses/math-grade-4/u04-3/opener.md": "7cc0b23ce7785a70", "courses/math-grade-4/u04-3/repair-and-new-numbers.md": "1fe4dff1d0573732", "docs/courses/math-grade-4/u04-3.md": "ee6acac654f59f3f"}} -->
