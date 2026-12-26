STATUS: PASS

# Days read: math-grade-4, days 1 to 3 (u01-1/d001.md, d002.md, d003.md)

Cold read. All answers in the three days, the sheets, the practice key and X1 to X3 were reworked by hand: no wrong key, no wrong mathematics. All sheets and slips were printed and looked at. No FIRM. SOFT 1 to 5 should be fixed before days 4 to 8 copy the pattern. `stamp.py line` gave file hashes only, no brief text, so this read used "What a read fails on" and docs/pipeline/kit/sample-read.txt.

## FIRM

None.

## SOFT, fix before the pattern is copied

1. **Slips 2 and 3 have no proper room for the scored reasons (d002.md:92, d003.md:97).** The space exists, but it is unlined and below the credit line, so the teacher must explain it aloud.
   - Slip 2 prints a 1-inch box and one half-width line. The key scores four pairs, the tests 1 to 7 and a reason to stop.
   - Slip 3 prints one short line for 41, then "Use its factors to prove it. Tell which numbers you tested." with no space at all, then part (b). The proof goes at the bottom or on the back, after (b).
   - Slip 1 has enough room, but a stray line sits between the box and (b).
   - Fix: make three printed half-sheet pieces in u01-1, two to a page. Set `exit: master` in each day header so the automatic slip does not print too, name the piece in `print:` and `leans_on:`, and add materials.csv rows. Keep every item's words. All lines run the full width.
     - exit-01: name; stem; (a) a box 1.4 in tall; (b) two lines.
     - exit-02: name; stem; a box 1.2 in tall headed "Factor pairs"; "Numbers I tested" with one line; "Why I stopped" with two lines. No table and no started sides: that is the practice shape.
     - exit-03: name; (a) stem; "Prime or composite" with one line; "Its factors" with one line; "Numbers I tested" with one line; (b) stem; four lines.
   - Then cut the directions about where to write from d002.md:92 and d003.md:97.

2. **Exit 1 can hardly show error C, the error that picks tomorrow's group (d001.md:120; d002.md:29, 37, 78, 80).** The question says "65 is a multiple of 5", so few students will write it backward. The likely weak answers are a wrong other side, "it ends in 5", or a sketch with no reason.
   - d002.md:37: change "Some slips said that 5 is a multiple of 65, which turns the words around (error C)." to "A common mistake is to say that 21 is a factor of 7. That turns the words around (error C)." The present line may be false.
   - d001.md:120, and the sort in d001.md:87: say the group is students with a wrong other side or no "5 times" reason, plus any error C. d002.md:78 to 80: lead with the rows of 4 task that is now the fallback, and give the label task to any error C.
   - items.csv s01-X1 `steps`: add "'65 ends in 5' alone does not show 5 times a whole number: nearly."

3. **Day 1 never writes the error letter that day 2 needs (d001.md:87).** It asks only for 2, 1 or 0, so on day 2 the teacher must read all 30 slips again. Fix: add "Beside a 1 or a 0, write C if the words were turned around, or 60 if the student subtracted."

4. **The class screens show answers in place of questions (d002.md:41, d003.md:49, d003.md:58).** The builder puts the first quoted words after **Ask.** on a screen. The rendered screens say "2 eights and 5 eights make 7 eights." before the facts, "List 4, because 10 is not a multiple of 6..." before the outlier question, and "19 has only two factors, and 33 has more." with no question.
   - Fix d003.md:58: `**Ask.** "What is different about the factors of 33 and 19?" Expect that 19 has only two factors and 33 has more.`
   - Fix d003.md:49 and d002.md:41: end the Ask paragraph before the sample answer and start a new paragraph for it.
   - d002.md:64 shows only "What happens with 4?". Put the whole question in one pair of quotation marks.

5. **Day 3 warm-up gives the answer before it asks (d003.md:38 to 40).** The class tests 1 to 6 together, which finds 5 and 8 aloud, and then students are asked for the missing pair. Fix: ask first, one minute alone on boards. Then test the column together to check.

## SOFT, smaller

6. **Day 2 preparation (d002.md:28).** Matching 30 slips to 30 pages and placing them takes about 6 minutes, not 3, and Rectangle Products goes straight into a folder unused. Fix: put only the slips at places; a student at each table hands back the pages at the end of the warm-up.
7. **Student boards at the exit (d001.md:85, d002.md:92, d003.md:97).** "Erase the board" means the class board. On day 3 a student's own board can still say "1 N, 2 P". Add "Students wipe their own boards."
8. **Day 3 small group (d003.md:84).** 42 uses the same tests 1 to 6 and the same stop, 7 x 7 = 49, as the warm-up's 40 and the exit's 41. Use 50: 1 and 50, 2 and 25, 5 and 10; 3, 4, 6 and 7 do not work; stop at 8, since 64 is more than 50. Change the column to 1 to 7, and change key-practice.md, the section plan's day 3 block and handbacks.csv with it.
9. **Math folders** are used on days 2 and 3 but are in no materials line. Add "math folder" to days 1 to 3, the opener and materials.csv. Day 1 also needs the class list (d001.md:87) in `materials:`, and student names on the Unit 1 Record in Before class.
10. **Facts sample (d001.md:73).** Answers stay up for three minutes, then the teacher marks who left blanks. Add "Students check answers but do not change them."
11. **Areas 25 and 30 (d002.md:88)** are never checked by anyone. Read all five lists aloud, not three.
12. **Factor Count Sort, side 2.** "between 66 and 73. Count both ends." can be read as a counting task. Use "from 66 to 73".
13. **The day's Student page** is not in `print:` and no step shows it, so its sentence frame never reaches students. Say on each day "Write the frame on the board" at On your own, or cut the frame.

## Timing, 30 students

My estimates, not tried in a room. Minutes needed against minutes given.

| Step | Day 1 | Day 2 | Day 3 |
| :-- | :-- | :-- | :-- |
| Warm-up | 5 of 5 | 9 of 8 | 10 of 10 |
| Teach | 9 of 9 | 6 of 6 | 6 of 6 |
| Together | 12.5 of 12 | 13 of 13 | 13 of 12 |
| On your own | 22 of 22 | 20 of 20 | 19 of 19 |
| Partners | 6 of 6 | 6 of 6 | 6 of 6 |
| Exit | 6.5 of 6 | 7 of 7 | 7 of 7 |

No step fails outright. The tight ones:
- **Day 3 Together:** three builds, five lists and five board checks. Start with tiles already counted, and let students only list for 1 and 2.
- **Day 2 warm-up:** cut 386 + 247, or drop the look at the slip to a few seconds.
- **Day 1 exit:** collecting 30 pages, slips out, four minutes of work, slips in and family notes out. Let one student at each table collect pages and hand out notes.
- **Day 3 marking:** 20 seconds a slip is short for two written reasons. Expect 15 minutes, not 10.

## Where each exit was taught

| Exit | Taught at | Verdict |
| :-- | :-- | :-- |
| X1 (a), other side of 65 | d001.md:57, a line of 3 at a time; d001.md:67, the labeled box | Finding a missing side is a transfer, kept out of practice by the plan. Add "Count by threes as each line goes on" at line 57, so counting by fives is within reach. |
| X1 (b), why a multiple | d001.md:51, 65 | Taught and practiced. |
| X2, all pairs | d002.md:51 to 56, 62, 72 | Taught and practiced. |
| X2, tests and stopping | d002.md:58, 64, 68, 88 | Taught; said aloud and on boards, never written on the sheet, by plan. |
| X3 (a), 41 | d003.md:56, 80, 89 | Taught and practiced. |
| X3 (b), 1 and 2 | d003.md:76 | Taught the same day; the claim is new. |

## Is an answer given away?

No exit answer is on the wall, the class board, a sheet or a returned slip. The wall list is turned and pages are away. The two weak spots are items 7 and 8.

## What the teacher learns and does tomorrow

- Day 1: not one clear thing yet (items 2 and 3).
- Day 2: clear. The search stopped early (A) or a turned pair was counted twice (B). Both have a day 3 repair.
- Day 3: clear. 1 is called prime (E) or 2 composite (F). Both go to the day 4 warm-up.

## Too much on the page

Teacher prose is about 1,210 to 1,235 words a day by the builder's own count. That is under the kit 21 ceiling but well over the 900 in DEFAULTS.md, and too much to hold while teaching. Cut:
- d001.md:77, the second worked fact (6 x 8, 24 + 24).
- d001.md:87, the seconds a slip and a page.
- d002.md:45, the swap of warm-up facts.
- d002.md:92 and d003.md:97, where to write on the slip (after item 1).
- d003.md:76, the two explanations of errors E and F, already in the opener.
- The repeat of the small-group rule in Tomorrow and again in Before class: keep it in Before class.

## Rules for the writer of days 4 to 8

1. Print a slip with labeled lines for every reason the key scores. Never explain the room aloud.
2. Check that the exit can show the error that forms tomorrow's group, and have the teacher write that letter while sorting.
3. In an **Ask.** paragraph, put the question in quotation marks and the expected answer in the next paragraph.
4. Ask first, then show. Never work the answer with the class before the boards go up.
5. Give each step one job and count its hand-outs, checks and wiping. If the parts add to the full minutes, cut one.

RIPPLE: yes (item 1 changes the three slips, `exit:` and `print:` lines and materials.csv; items 2 and 8 touch items.csv s01-X1, handbacks.csv, key-practice.md and the section 1.1 plan; days 4 to 8 inherit the slip pattern)


<!-- read-hashes {"day:math-grade-4:1": {"courses/math-grade-4/u01-1/d001.md": "8e64e760e1012dac"}, "day:math-grade-4:2": {"courses/math-grade-4/u01-1/d002.md": "3274424755c73fa2"}, "day:math-grade-4:3": {"courses/math-grade-4/u01-1/d003.md": "bd4653316d10d762"}} -->
