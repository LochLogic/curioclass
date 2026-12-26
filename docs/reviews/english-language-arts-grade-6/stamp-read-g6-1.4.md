STATUS: PASS
RIPPLE: yes. Rebuild days 14, 15 and 16. The writer of day 17 must return the day 15 leaves with E16, and give a student who was away on day 15 time to write E16.
Nodes read: day:english-language-arts-grade-6:13, day:english-language-arts-grade-6:14, day:english-language-arts-grade-6:15, day:english-language-arts-grade-6:16, section:english-language-arts-grade-6:1.4

I read the section plan, all 13 files in u01-4, chapters 10 to 12, both held texts, the days' rows in the CSVs, voice.txt, and section 1.3's five day pages and flood pages. In s01.md and frame.md I read only the parts that speak of these days; in chapters 1 to 3, only the places the questions use. As found, the section would have failed: days 13 and 14 were sound, but the check and its return had 5 FIRM faults. All are fixed on the pages and in the section plan. Nothing here has been taught.

| file:line or item | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| d015 Other rooms; d016 Groups | FIRM | A student absent on day 15 was sent to take the check during the group talk, in the same room, while others discussed its answers. The check needs 35 minutes or more, and the page gave no times. | That student reads chapter 12 and answers Side 2 for the first 15 minutes, far from the groups. The check fills the last 35: 5 to read, 12 and 18 to write. E16 moves to the start of day 17. A line on Side 1 tells the student where to begin. A clean reading set is kept back. |
| d016 Say it better; Side 1 | FIRM | The new answer went on Side 1 and was filed. Students then needed the same sheet for Side 2 while the teacher marked the new answer. | The new part goes on the blank back of the day 15 leaf. The teacher collects the leaves before chapter 12. |
| d016 Chapter twelve | FIRM | The teacher had 20 seconds a student to fill four B2 boxes and read a new answer. The B1 boxes alone get 40. | 30 seconds a student, 15 minutes in all: about 20 students in the 11 minutes, the last ten in the 6 free minutes of the next part. |
| d015 Tomorrow | FIRM | One number went at the top of two leaves, so nobody could tell which of three answers it meant. A commonly expected result, a part left out, had no number at all. | The number goes beside the answer. Each leaf has one at most, and students start with the second leaf. 3 now also covers a missing part. |
| d015 Second leaf | FIRM | The teacher fills component boxes in class, but the page never said what goes in them. | 2, 1 and 0 are explained, in day 6's words. |
| d014 Tomorrow | SOFT | A slip that quotes well but does not say what changed got no number. | It gets a 3, which matches "Fit" on day 16. |
| d014 Together | SOFT | 1,583 words take 11.3 minutes. With two stops and a minute of writing the part runs about 14.2 of its 14. | Hearing an answer is now optional. The teaching sentence for the exit is always said. |
| s01-Q13a, s01-Q13b | SOFT | The answer to the first question is the missing event the second asks for. | None now. The rewriting is still real work. |
| s01-Q14a wrong | SOFT | "Every afternoon" is lettered B. The text contradicts it, so A fits better. | Change the letter in wrongs.csv if the lead agrees. |

Counts: 5 FIRM, 4 SOFT.

CSV changes for the lead: three notes in handbacks.csv (s01-X14, the B1 to B3 row, s01-X16), in g6-1.4-fixes.jsonl. No item changes.

**Is the check unseen?** Yes, in what students are given. I searched every unit 1 page and piece, the novella and the items for days 1 to 14 for snow, thaw, melting and frozen water. Nothing appears before day 15. The day 8 page is the cut copy, without the sentence on melting snow. Days 9 and 12 teach soaking in and runoff, from rain, which the unit plan allows. The first leaf is collected before the second is given, and nothing on either leaf answers the other. The web address printed on the day 9 page does lead to the site that holds the Snowmelt text.

**Does the marking plan work?** Yes, but tightly. Logs: 30 at 15 seconds is 7 1/2 of 10 minutes. First leaves: 30 at 40 seconds is 20 of the 23 minutes in the next two parts. Second leaves: 30 at 20 seconds is 10 minutes after class. Stapling is gone, since it did not fit in the 10. Both piles stay in seating order. If interruptions cost more than 3 minutes, a few first leaves will be left over.

Minutes: every day adds to 50. Day 13 has the most slack. On day 16 the teacher has none in the middle 26 minutes.

Marking after class: about 10 minutes each day, at the limit.

Dullest five minutes:
- Day 13: labeling the five statements.
- Day 14: the three rows of staffing notes.
- Day 15: checking citations.
- Day 16: finding a number and moving seats.

Worth arguing about: whether the lifted thumb is a yes, Terry's hours or Bea's, and the closed door on a Monday. All three have good lines on both sides.

Sensitivity: sound. The talk stays on the characters, passes are offered, and a student may pause on day 15. No people or religion is described.

For the layers above (not changed):
- s01.md's exit table still prints older scenes for E14 (a drawing and a doorway) and E16 (a survey note and a council). The section uses the shadow puppet and the library slip.
- days.csv, day 13: the codes leave out RL.6.10, which E13's reading carries, and RL.6.1, which s01-Q13o carries.
- days.csv notes give 8 and 7 conferences on days 14 and 16. The pages hear six, for E13.

Fixed and re-checked: the page and plan changes above. lesson_course.py days 13 to 16: 0 failures. kit21.py: 0 failures.

Checked / not checked: I checked every item against its text, the quotations from the novella, and the word counts. Not checked: built or printed pages, the live federal web page, days 17, 20 and 21.

## For the next writer

1. Plan the absent student's check minute by minute. Keep that student away from the talk about its answers.
2. Before a student writes on a sheet, ask who needs that sheet next. A new answer cannot be marked while its other side is in use.
3. Put a repair number beside the answer it belongs to, and have a number for "a part is missing".
4. Time every box the teacher fills, not only the reading.

<!-- read-hashes {"day:english-language-arts-grade-6:13": {"courses/english-language-arts-grade-6/u01-4/d013.md": "b10f486482e8e6c5"}, "day:english-language-arts-grade-6:14": {"courses/english-language-arts-grade-6/u01-4/d014.md": "0159e17b5a22f86f"}, "day:english-language-arts-grade-6:15": {"courses/english-language-arts-grade-6/u01-4/d015.md": "d9cb5221a532b8f2"}, "day:english-language-arts-grade-6:16": {"courses/english-language-arts-grade-6/u01-4/d016.md": "a56a39cf5bd0a988"}, "section:english-language-arts-grade-6:1.4": {"courses/english-language-arts-grade-6/u01-4/exit-13-paz.md": "8176f850e6c62baf", "courses/english-language-arts-grade-6/u01-4/exit-13-ren.md": "e0c3e6fb6317cd93", "courses/english-language-arts-grade-6/u01-4/exit-14.md": "831878e548675459", "courses/english-language-arts-grade-6/u01-4/exit-16.md": "9ad905946c490f41", "courses/english-language-arts-grade-6/u01-4/listener-card.md": "2c89a684fedddb27", "courses/english-language-arts-grade-6/u01-4/opener.md": "a0e5639c65282c2b", "courses/english-language-arts-grade-6/u01-4/snowmelt-excerpt.md": "d659afa08e44fc92", "courses/english-language-arts-grade-6/u01-4/staffing-notes.md": "d9226badd53508db", "courses/english-language-arts-grade-6/u01-4/stream-survey-map.md": "f094d6d1a9c7cbb6", "docs/courses/english-language-arts-grade-6/u01-4.md": "7fd91c70f986043f"}} -->
