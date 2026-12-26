STATUS: FAIL

One read covered several plans and pages, with a verdict for each. This copy is filed for the ones named here: unit 7, section 7.3 and day 112, which fail.

Nodes read, and the status of each:
- unit:math-grade-4:7: FAIL (FIRM 3)
- section:math-grade-4:7.1: PASS
- section:math-grade-4:7.3: FAIL (FIRM 3)
- day:math-grade-4:109: PASS
- day:math-grade-4:110: PASS
- day:math-grade-4:111: PASS
- day:math-grade-4:112: FAIL (FIRM 1 and FIRM 2)

The script refused a delta line for days 109, 110, 111 and 112 (changed 32%, 17%, 26% and 19%, cap 15%), so I read those whole. They need full-read stamps.

## What I checked

- **Minutes.** Day 109: 10 + 45 + 5. Day 110: 7 + 9 + 13 + 15 + 8 + 8. Day 111: 5 + 50 + 5. Day 112: 10 + 8 + 12 + 16 + 6 + 8. All 60.
- **Marking, 30 students.** Day 109 in class: 30 x 33 s + 7 x 38 s = 21 min; after class 23 x 38 s = 15; first sheets only 19; nothing in class 35.5. Day 110: 15 s + 15 s = 15; nothing in class 22.5. Day 111 in class: 20 s = 10 min between minutes 22 and 34, and 22 s = 11 min after 34; after class 30 s = 15; nothing in class 36. Day 112: 22 checks x 27 s = 10, plus 5 for slips; nothing in class 25.
- **Teacher free.** Day 111 reads questions 4 and 5 aloud at minute 20 and questions 6 and 7 at minute 32. The 10 minutes of marking just fit between them.
- **Columns.** Day 109 fills every column but 3(b) and 4(b); day 110 fills those two. Day 111 fills nine columns and day 112 the other twelve, 21 in all. No column is dropped.
- **Letters and boxes.** Unit 7 letters are ready before day 110. Course check boxes are found by students on day 112 from their marks (see FIRM 1).
- **Changing an answer.** Pencils are away on days 110 and 112, and second-color work does not count.
- **Copies.** materials.csv and handbacks.csv agree with the pages (109 to 110, 110 to 111 for the pattern part, 110 to 112 for the product part, 111 to 112). Practice key and box keys recomputed and right.
- **Exits.** s07-X110: rectangle and total from new-number problem 1, the claim from "start at 6, and add 10" (day 110). sC-X112: products from the Products box and question 5, "3 times as long" from the Times or More box, kilometers to meters from question 7(a) and the Units box (day 112). Boards are erased and pages collected or cleared, so no answer is in view.

## Findings

**FIRM 1. Day 112: the board key leaves out scored parts that only students now mark in class.** courses/math-grade-4/u07-3/d112.md, "These are the short answers". The teacher no longer marks 1(a), 1(b), 4(a) and 7(b) before class. Their look-fors also need the expanded form, the words, the four products and the two headings, and none of these is on the board. A student with 304,070 = 300,000 + 40,000 + 70 puts a check, misses the Places box, and gets a false check that the teacher has about two seconds to catch.
- Old: "- **Question 1, Places:** 304,070; 60,508; 285,190 > 281,930, thousands."
- New: "- **Question 1, Places:** 304,070 = 300,000 + 4,000 + 70; 60,508, sixty thousand five hundred eight; 285,190 > 281,930, thousands."
- Old: "- **Questions 4 and 5, Products:** 30 and 21,080; 1,702."
- New: "- **Questions 4 and 5, Products:** 30, with 16,000, 4,800, 240 and 40; 21,080; 1,702."
- Old: "- **Question 7, Units:** grams, centimeters, milliliters, meters, seconds; 300, 540, 720; 240."
- New: "- **Question 7, Units:** grams, centimeters, milliliters, meters, seconds; Hours and Minutes, with 300, 540 and 720; 240."

**FIRM 2. Day 112: a student still taking the check can hear the key.** Same file, "A student who was absent on day 111". The teacher reads the short answers aloud in the first part. "Away from the board and the groups" allows the same room. Day 111 requires a place where the answers cannot be seen or heard.
- Old: "takes the check today during the first five parts, away from the board and the groups."
- New: "takes the check today during the first five parts, with an adult, in a quiet place where the answers cannot be seen or heard."

**FIRM 3. Section 7.3 and unit 7 send unit 7 repair to day 111, which is the full course check.** days.csv gives day 111 five minutes of set-up, 50 of evidence and five of closure, so there is no room for it. Day pages 110, 111 and 112, and materials.csv, all say day 112. The wording is older than this change, but it now contradicts every page. Fix the plans, not the pages.
- docs/courses/math-grade-4/u07-3.md, field 6, day 109, "An absent student".
  - Old: "The student does one repair box and the exit slip on the next school day. A student who misses day 110 gets the packet back on the first day in class, does one repair box, and takes the exit slip."
  - New: "On day 112 the student rewrites the first circled part, does one repair box and takes the exit slip, because day 111 is a course check. A student who misses day 110 gets the packet back on day 112 and does the same."
- docs/courses/math-grade-4/s07.md line 60.
  - Old: "That student does one repair box and the exit on the next school day."
  - New: "That student does one repair box and the exit on day 112, because day 111 is a course check."
- docs/courses/math-grade-4/s07.md line 62.
  - Old: "That work is marked in the evening, and the student revises on the next school day."
  - New: "That work is marked in the evening, and the student revises on day 112."

SOFT 1. docs/courses/math-grade-4/u07-3.md. Day 111 has a set-up and no warm-up, and only the pattern part is looked at then.
- Field 2. Old: "The day 110 exit goes to the day 111 warm-up." New: "The pattern part of the day 110 exit returns in the day 111 set-up, and the product part on day 112."
- Field 6, day 110, Exit ticket. Old: "It returns in the day 111 warm-up." New: "The pattern part returns in the day 111 set-up, and the product part on day 112."

SOFT 2. docs/courses/math-grade-4/s07.md line 101. 1(a) and 2(a) can give a letter but are not circled.
- Old: "The letter at the top is that of the first circled part that matches an error."
- New: "The letter at the top is that of the first part that matches an error."

SOFT 3. courses/math-grade-4/u07-3/d111.md, After class. The bullets say to circle, but only the key says to write the marks.
- Old: "- On the student's check, circle each part you read that is not shown."
- New: "- On the record, write 2 or 0 for each part you read, with the error letter beside a 0. On the student's check, circle each part that is not shown."

SOFT 4. courses/math-grade-4/u07-3/d112.md, go further. The record has a Box column, and the page never says when to fill it.
- Old: "Turn over each page and look at the Try work, about 10 seconds a student."
- New: "Turn over each page, copy the box name to the record and look at the Try work, about 10 seconds a student."

SOFT 5. courses/math-grade-4/u07-3/d110.md, absent on day 109.
- Old: "takes that assessment today, in a quiet place with an adult."
- New: "takes that assessment today with an adult, in a quiet place where the answers cannot be seen or heard."

SOFT 6. courses/math-grade-4/u07-3/d109.md, At home.
- Old: "Write one short note, and one letter at the top."
- New: "Circle each rectangle or reason that is not shown, and write one letter at the top."

## For the lower layers

Nothing beyond the findings above. Section 7.1's changes (the record line for 3(b) and 4(b), and the wording of error A on day 99) are right.

RIPPLE: yes (after the fixes: day 112, section 7.3 and unit 7 need a small-change look; days 109 to 111 only if their SOFT lines are changed)


<!-- read-hashes {"section:math-grade-4:7.3": {"courses/math-grade-4/u07-3/assessment-packet-large-b.md": "ae728fc1bbdbc5be", "courses/math-grade-4/u07-3/assessment-packet-large.md": "92732cdcd1620b3c", "courses/math-grade-4/u07-3/assessment-packet.md": "c0e637a7b0138162", "courses/math-grade-4/u07-3/check-two-b.md": "b7255efccad8c235", "courses/math-grade-4/u07-3/check-two-c.md": "3918a61f5a218e66", "courses/math-grade-4/u07-3/check-two-large-b.md": "21683a72f0b5d69d", "courses/math-grade-4/u07-3/check-two-large-c.md": "73940cc1c9dd1649", "courses/math-grade-4/u07-3/check-two-large-d.md": "84bc73318e33de7f", "courses/math-grade-4/u07-3/check-two-large-e.md": "1c5fdbfcefba47b3", "courses/math-grade-4/u07-3/check-two-large-f.md": "b2bf06d616d5864f", "courses/math-grade-4/u07-3/check-two-large.md": "14458c699ba4e970", "courses/math-grade-4/u07-3/check-two.md": "a7bd2f5f70430dad", "courses/math-grade-4/u07-3/exit-107.md": "491785a71c201d52", "courses/math-grade-4/u07-3/exit-108.md": "94a511f8196ea666", "courses/math-grade-4/u07-3/exit-110.md": "7f49d5b3cda19fa8", "courses/math-grade-4/u07-3/exit-112.md": "a481a9a26afbf746", "courses/math-grade-4/u07-3/fix-and-go-further-two.md": "6de2714baa140354", "courses/math-grade-4/u07-3/key-check-two.md": "901e0525bf92a2b8", "courses/math-grade-4/u07-3/key-practice.md": "7f92a2a85807af8c", "courses/math-grade-4/u07-3/large-product-stories.md": "24d66992760c5fa2", "courses/math-grade-4/u07-3/opener.md": "b532995bfab4ea2d", "courses/math-grade-4/u07-3/repair-and-new-numbers-b.md": "136530c00d37db86", "courses/math-grade-4/u07-3/repair-and-new-numbers.md": "9f3fd49827ea71bf", "courses/math-grade-4/u07-3/two-records-one-product.md": "b0ef788898c658a5", "docs/courses/math-grade-4/u07-3.md": "c7b21bfd5d322634"}} -->
