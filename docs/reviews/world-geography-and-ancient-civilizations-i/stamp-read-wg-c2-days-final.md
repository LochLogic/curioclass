STATUS: PASS

# Final read, days 114 to 117, World Geography I, course check 2 and its two repair days

Read fresh on 2026-12-22. I solved the changed questions from the printed packet before opening the key. No FIRM findings. F1 to F3 and S1 to S10 are fixed in the copies that hold them. Six SOFT findings on the first pass. S1, S2, S3 and S6 are now fixed, and S4 and S5 were left on purpose (see "Second look" at the end).

## SOFT

**S1. The record sheet is not one page a student (d114.md, print line and Before class; materials.csv, Course check 2 record).** The day says "One Course check 2 record page a student." Rendered alone, check-record-2 prints 9 landscape sides:

| Side | What fills it |
|---|---|
| 1 | Title, name line and one line of directions. The rest is empty, because the record style starts every table on a new page. |
| 2 | The student's whole score table, all 27 rows, then the first five generated look-fors. Those five belong to course check 1. |
| 3 to 5 | More generated look-fors, for both course checks. "End 1" to "End 11" name up to four different questions. |
| 6 to 9 | Four generated class grids for both course checks, with End numbers that repeat. |

A class of 30 needs sides 1 and 2 for each student: 60 sides, or 30 sheets printed back to back. Printing the whole file for each student makes 270 sides. A teacher who prints one page gets either a name with no scores or scores with no name. So the line is not true.
I hold it SOFT. The score table is right and whole, the day sends the teacher to the answer key and never to the look-fors, and no class minute or score depends on sides 3 to 9. It costs paper and patience. Fix it before anyone teaches from it.
- Fix now, d114.md, print line: "Sides 1 and 2 of the Course check 2 record for each student, back to back, for the teacher."
- Fix now, d114.md, Before class: "Print only sides 1 and 2 of the Course check 2 record for each student, back to back."
- Fix now, materials.csv: "One sheet for each student, sides 1 and 2 only. Keep private."
- Better fix, for the lead, in scripts/lesson.py: when a record piece already holds its own score table, leave out the generated look-fors and grids and do not start that table on a new page. The sheet then fits one side and the line is true as it stands. Course check 1 (check-record.md, day 71) uses the same builder, format and line, so check it too.

**S2. Day 117, Return and repair, last sentence.** "Students may read your note on yesterday's exit slip while they wait." Nobody waits now, because each student starts as soon as the set arrives. Fix: "Students who finish early may read your note on yesterday's exit slip."

**S3. Day 116, Side 2, AD now asks the same thing as AB.** Both answers are the distance from Nemm to Quill, about 600 kilometers. A student who does AB and then AD writes one answer twice, and AD no longer shows that a student can choose a useful fact. The guide row for AD also points to what a finger can find, which suits degrees better. It still runs and the key is right. Fix: "Add a sentence with its degrees and its distance from Nemm." Key: "Quill is at 10° S, 22° W, about 600 kilometers from Nemm. Accept 550 to 700. Score 1 for one of the two."

**S4. Day 115, 2.3 is close to a line on the card.** Card 3 says, "A writer could look at the tablet to copy the letters." A student who copies that line has half of the answer. The key gives 1 for a detail with no way to learn, but copying the letters is a way to learn. Add to the key and items.csv: "Score 1 for the Use line copied with no word about who learns the letters."

**S5. Letter AK, day 117.** The check now asks how an object can teach letters. The Side 2 question asks what shared marks suggest about two towns. Both repair "each people makes up its own," so the retry is fair, but it is one step away from 2.3. No change required.

**S6. errors.csv, row C, AK, still has the old example and remedy.** It says "Each people makes up its own letters alone" and "Set two alike alphabets side by side and ask how the two peoples met," which fit the old 2.3. Teacher data only, and not wrong. Fix the example to "It could not help. Each people makes up its own letters." and the remedy to "Ask who could copy these letters, and whom that person could teach."

## The fixes, one by one
- **F1.** Key, `answer`, `steps` and `samples` accept A, C, B, D for 1.1 and A then C for 1.2. The wrong answer A, D, B, C stays wrong, as it should.
- **F2.** Row W serves 1.1 and 1.5. See below.
- **F3.** Card 1, key 1.6, items.csv and sources.csv agree.
- **S1 of the cold read.** Clean-up, both student pages, both teacher pages and all 23 record rows use question numbers, and each number matches the packet.
- **S2.** Question 2.3, key, items, wrongs and guide row agree. Only errors.csv is behind (S6 above). **S3, S5.** Leading dots and 1080 BCE are on the card, and sources.csv says why. **S4.** Key 2.5 now rests on words that the card prints. **S6 to S10.** Done in every copy. I found no other old wording in the section or its data rows.

## My answers against the key
- **1.1** C, B, D, A, and A, C, B, D also works from line 5 of the card. **1.2** C then B. **1.6** No. The card tells only about families who sold cloth. All agree.
- **Day 114, 2.5** No, roads bend, and the map shows no roads. **Item 1.12 of the brief, printed as 2.6** 30° N, 53° E, about 350 kilometers south of Isfahan. Agree.
- **Day 115, 2.3** Someone could copy the letters and then teach them to other people. Agrees. Answerable from Card 3 and fair for grade 6. **2.5** The prince, because he could make Wenamun bring goods first. Agrees.
- **Side 2, O** No, the box names only the fishers who use the nets. **AD** About 600 kilometers. Agree.
- **sC-X117** The people of Marra could watch the traders play in winter, join in and learn. Agrees. Fresh: no drum game appears in any earlier day. The name Tarn is used in two older made-up cases (days 73 and 93), which give nothing away.
- **Given away?** No. Day 81 and the letters pack tell that Etruscans borrowed letters, but nothing before day 115 tells how a tablet could spread them. No other card, guide or practice prints an answer before it is needed. The guides come out after the check, and they ask and do not tell.

## Letters acted out
- **W, 1.1.** The guide shows "A, D, B, C." The steps have no dates, so the student numbers them and asks what had to come first. Side 2 W, record row 1.1. One place.
- **W, 1.5.** The student writes 1900 and 1835 BCE and sees that the bigger number is earlier. Side 2 W, record row 1.5. One place.
- **AK, 2.3.** Ideas table, day 117, lines Use and Neighbors, both on Card 3. Side 2 AK, record row 2.3. One place.
- **O, 1.6.** Chain table, day 116, Card 1. Side 2 O, the ferry, record row 1.6. **O, 2.4.** Ideas table, day 117, Card 3. Side 2 O, the wall, record row 2.4. One place each, and the question number now separates them on the record.

## Card 1, enslaved people
True to the source. I opened Bouscaren's article through a page reader: it names enslaved people in the households beside the women who wove, and male relatives who sold the cloth in Kanesh. The line is plain, puts people first and is right for grade 6. It adds no detail of harm and claims no more than the source.

## Day 117, "Answer only your letter's question."
Clear. It stands above the lettered questions, the letter is on the front of the check and on Side 1, and the teacher says it too.

## Prints
I rendered and looked at the four student pages, both Evidence sheets, both guides, both exit slips and the record. Student pages and Evidence are two sides, guides one side, slips two to a sheet. Nothing is clipped. The only print problem is S1.

## Not checked
A real class, a real copier, marking real papers and the large-print pages. I did not reopen Breasted, Livius, Michel or Fattori, which the cold read opened. The full gate was not run. quick.py with --no-lesson: 0 failing.

## Second look, after the small fixes (commit f6fde41b7)

Read in place, with the whole Before class, print and scoring lines. All right. No new finding.

- **S1, closed.** Both records are plain sheets now. Rendered alone, each is one sheet on two sides, portrait. Record 2 has all 27 rows (17 and 10) and record 1 all 32 (17 and 15), with the heads repeated on side 2 and the name line on side 1. No look-fors and no grids. A class of 30 needs 30 sheets. Days 114 and 71 (print line and Before class) and both materials rows say one sheet on two sides.
- **Nothing leaned on the removed parts.** On days 71 to 75 and 114 to 117 the teacher scores with the answer key and writes on the student's own rows. Day 75 and day 118 use only the open rows.
- **Preparation time.** Eight minutes is still honest on days 114 and 71. The record is one more short two-sided print job, and there is nothing to pick out of a longer file.
- **S2, closed.** Day 117 says "Students who finish early may read your note."
- **S3, closed.** Side 2 AD asks for degrees and the distance from Nemm. I solved it: 10 degrees south, 22 degrees west, about 600 kilometers. The key agrees and scores one of the two as 1. It fits the guide row and no longer repeats AB. Day 116 still prints on two sides.
- **S6, closed.** The errors.csv row for AK has the new example and remedy.
- **S4 and S5, left as they are.** Both were optional, and leaving them is sound.

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-i:114": {"courses/world-geography-and-ancient-civilizations-i/u08-3/d114.md": "24ab56ced5d67fa5"}, "day:world-geography-and-ancient-civilizations-i:115": {"courses/world-geography-and-ancient-civilizations-i/u08-3/d115.md": "5e41e964c3ed5f06"}, "day:world-geography-and-ancient-civilizations-i:116": {"courses/world-geography-and-ancient-civilizations-i/u08-3/d116.md": "14f12728a035028b"}, "day:world-geography-and-ancient-civilizations-i:117": {"courses/world-geography-and-ancient-civilizations-i/u08-3/d117.md": "e4933452379da493"}} -->

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-i:114": {"courses/world-geography-and-ancient-civilizations-i/u08-3/d114.md": "24ab56ced5d67fa5"}, "day:world-geography-and-ancient-civilizations-i:115": {"courses/world-geography-and-ancient-civilizations-i/u08-3/d115.md": "5e41e964c3ed5f06"}, "day:world-geography-and-ancient-civilizations-i:116": {"courses/world-geography-and-ancient-civilizations-i/u08-3/d116.md": "14f12728a035028b"}, "day:world-geography-and-ancient-civilizations-i:117": {"courses/world-geography-and-ancient-civilizations-i/u08-3/d117.md": "e4933452379da493"}} -->
