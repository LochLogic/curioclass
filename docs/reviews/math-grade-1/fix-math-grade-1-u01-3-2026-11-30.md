# Fix report 3: math-grade-1 unit 1 (November 30, 2026)

- Fixed from: answer-key-math-grade-1-u01-recheck2-2026-11-30.md and its lead check. That report was not changed.
- Result: all 12 faults (18 items) are fixed. So are the smaller ideas for X4, X14a, D1 and the X15a directions.
  X15b had the same fault as fault 9, so it is fixed too. 22 item rows changed, and each version went up by one.
- No item id or wrongs.csv row changed. Exit box items are still practice. No item changed only for reused numbers.

## Items a new reader must solve (23)

s01-X4, s01-X6b, s01-X9a, s01-X9b, s01-X10b, s01-X11c, s01-X13a, s01-X13b, s01-X14a, s01-X14b, s01-X15a, s01-X15b,
s01-C1b, s01-D1, s01-D2q-total, s01-D2q-more, s01-D2q-fewer, s01-D2r-total, s01-D2r-kites, s01-D2r-puffs,
s01-D2r-spirals, s01-D2r-more, s01-D2r-fewer

- s01-X9a's row did not change. It is on the list because a box was removed from its page, exit-09.md.
- s01-X15b had a read in run 2. Its key changed, so it needs a new one.
- On exit-06, exit-13, counting-check, cloud-check and exit-15, only stems changed in what children see. By the page
  rule in keyread.py, X6a, C1a, D2a, D2q-kites, D2q-puffs and D2q-spirals keep their reads. X5a, X8, X10a, X11a, X11b
  and X15c also keep theirs, because their rows and pages did not change. I read parts of keyread.py but did not run
  it, so the lead should confirm this.
- If X11b is ever in the same run as X11c, solve X11b before opening X11c.

## What changed, and where it differs from the report

1. **X6b and C1b (faults 1 and 2):** the report's words. In the u01-4 plan, letter C now covers only counting the whole
   start from one in C1a.
2. **X10b (fault 3):** the report's rule could have credited a child who only numbered the 3 boats. The key now asks for
   a separate 3, and says the 3 that counts the boats is not that answer.
3. **X14b (fault 4):** the report's sentence. The X10b and X14b samples now include counting both groups.
4. **X13b, D2r-more and D2r-fewer (faults 5 and 6):** both methods are added. In the D2r pair, the difference must be
   given apart from the group counts, because there are also 3 spirals. Marks need no written number only when they are
   unmatched marks or steps between the two counts. Steps back by the smaller count show that count, not the
   difference. X13b did not have the no-number rule before. The old D2r samples could have credited a bare 3. The new
   ones need matches, steps or both groups counted.
5. **X13a, D2q-more and D2q-fewer (fault 7):** the report's stems. Pictures cannot show "how many," so a picture
   question about two groups counts as one unless the child's words ask something else. Words that ask only whether, or
   which, group has more or fewer are not yet seen. They are described without a letter.
6. **D2q-total (fault 8):** the stem is "Draw an altogether question about all the creatures." The report's stem could
   also fit "Which of the three has the most?" It also prints "three," which is wrong answer H. A question about only
   some groups is not yet seen. The D2r-total stem did not change.
7. **D2r-total, kites, puffs and spirals (fault 9):** a written or dictated number is enough, and so are counted marks
   without a number. The report's sample accepted only marks, but "mark your count" can also mean writing the number.
   Counted marks must be made, numbered or circled for this question. The D2a display alone is not an answer, so it
   is not scored twice.
8. **X11c (fault 10):** the report's answer, with a small wording change. The key adds that any three fish can be the
   unmatched ones. If a child draws match lines, no circled fish can have one. The empty box is gone.
9. **X9b (fault 11):** the report's words, but the stem keeps "for drum and bell." Without that, one labeled group of
   3 marks would fit the stem. The 44px box is gone, and the 100px box stays.
10. **X15a (fault 12):** the report's stem and answer, with "spiky" for "furry." Changing the picture would also change
    exit-box-15.md, so X15c would need a new read. The steps now say to mark each slip in its group, because word labels
    also count. They say the spiky creature has points all around it.
    "Spiky" clashed with the plan rule that D1 choices never share E15's kinds, because D1 animal 5 had a spiky back. I
    redrew animal 5 with two round-tipped antennae and changed the sheet's teacher note to match. Only D1 uses that
    sheet, and D1 needs a new read anyway. The sample slips use animals 1, 2 and 3, so they did not change.
11. **X15b (same fault as 9, not in the report):** a written or dictated 12, or 12 counted marks, is enough. The X15a
    display alone is not an answer.
12. **X4:** the answer adds "or count the 7 left." The steps also list that method, and say seven marked steps or dots
    need no written 7. **X14a:** the answer adds "or keep 2 or 1 and count on to 8."
13. **D1:** a choice with no slips may be left out or shown as an empty labeled group, because the stem does not ask for
    empty groups. Its page had the same two-box fault as X9b, so the 62px box is gone and the 230px box stays.
14. **Directions file:** it now has the X15a naming words. No other line needed a change.

## Old and new words, item rows

The four key-exits.md pages and key-assessment.md have the same stem, answer, steps and sample changes as these rows.

### s01-X4

- answer, old: `7; count back 8, 7; or seven steps up from 2 to 9; or seven steps back from 9 to 2`
- answer, new: `7; count back 8, 7; or seven steps up from 2 to 9; or seven steps back from 9 to 2; or count the 7 left`
- steps, old: `Nine dots, two crossed out. Count back two words after 9, or record seven steps up from 2 to 9 or back from 9 to 2. Each method shows 7. Seven marked steps show what is left without a written 7.`
- steps, new: `Nine dots, two crossed out. Count back two words after 9, count the seven dots left, or record seven steps up from 2 to 9 or back from 9 to 2. Each method shows 7. Seven marked steps or seven marked dots show what is left without a written 7.`
- version: 2 to 3

### s01-X6b

- stem, old: `Mark how you count 7 - 2.`
- stem, new: `Count on or count back for 7 - 2. Mark your count.`
- steps, old: `Count back twice after 7, count five steps up from 2 to 7, or count five steps back from 7 to 2. Five marked steps show the difference without a written 5. Use B only if the child gives the stopping word, 7 or 2, as the answer.`
- steps, new: `Count back twice after 7, count five steps up from 2 to 7, or count five steps back from 7 to 2. Five marked steps show the difference without a written 5. Use B only if the child gives the stopping word, 7 or 2, as the answer. Counting the five that are left from one is neither method: describe it without a letter.`
- version: 2 to 3

### s01-C1b

- stem, old: `Mark how you count 16 - 12.`
- stem, new: `Count on or count back for 16 - 12. Mark your count.`
- steps, old: `Count up: 13, 14, 15, 16 are four steps after 12. Count back to 12: 15, 14, 13, 12 are four steps after 16. Count back twelve: twelve steps after 16 end at 4. Accept any of these three methods. Four marked steps show the difference without a written 4. Use B only if the child gives the stopping word, 16 when counting up or 12 after four steps back, as the answer. Keep original and revision together. Hear half A day 14 and half B day 15, two 30-second asks per child; no repeat interview. Revise A day 15 and B day 16; final scoring day 16.`
- steps, new: `Count up: 13, 14, 15, 16 are four steps after 12. Count back to 12: 15, 14, 13, 12 are four steps after 16. Count back twelve: twelve steps after 16 end at 4. Accept any of these three methods. Four marked steps show the difference without a written 4. Use B only if the child gives the stopping word, 16 when counting up or 12 after four steps back, as the answer. Counting the four that are left from one is neither method: describe it without a letter. Keep original and revision together. Hear half A day 14 and half B day 15, two 30-second asks per child; no repeat interview. Revise A day 15 and B day 16; final scoring day 16.`
- version: 2 to 3

### s01-X9b

- stem, old: `Make a labeled display for drum and bell.`
- stem, new: `Make a labeled display for drum and bell with one mark for each answer I read.`
- answer, old: `Drum 2, bell 1; picture labels accepted`
- answer, new: `Drum 2 marks, bell 1 mark`
- steps, old: `Just before this ask, the teacher reads drum, bell, drum again with the same pauses, so the task is organizing, not memory. Use the reread list and the three marks; exactly one category per response. No printed list is shown.`
- steps, new: `Just before this ask, the teacher reads drum, bell, drum again with the same pauses, so the task is organizing, not memory. Use the reread list and the three marks; exactly one category per response. No printed list is shown. Accept picture or word labels. A group drawn as pictures of its own item is labeled by those pictures. Numbers alone do not replace the marks: describe them without a letter.`
- version: 3 to 4

### s01-X10b

- steps, old: `Match three boats to three planes; three plane marks remain. Three steps up from 3 to 6, or three steps back from 6 to 3, also count. Three unmatched planes or three marked steps show the difference without a written 3, unless the child gives 6 as the answer. A bare 3 does not show the comparison, because there are also 3 boats.`
- steps, new: `Match three boats to three planes; three plane marks remain. Three steps up from 3 to 6, or three steps back from 6 to 3, also count. Three unmatched planes or three marked steps show the difference without a written 3, unless the child gives 6 as the answer. Both groups counted, 3 and 6, with a separate 3 given as how many more, also counts. The 3 that counts the boats is not that answer. A bare 3 does not show the comparison, because there are also 3 boats.`
- samples, old: `Shown: Three unmatched planes marked, or three steps between 3 and 6 | Not yet seen: 6, the plane count, with no matches or steps, error F`
- samples, new: `Shown: Three unmatched planes marked, three steps between 3 and 6, or 3 boats and 6 planes counted with 3 more given | Not yet seen: 6, the plane count, with no matches or steps, error F`
- version: 2 to 3

### s01-X11c

- answer, old: `3 fish circled after two matches`
- answer, new: `Any 3 of the 5 fish in the row circled; match lines are not needed`
- steps, old: `Use the student-page Exit box during the exit only. Keep it covered until every child has finished X11b and turned the half slip face down, because it shows how to find the X11b answer. Children do not go back to X11b. Three unmatched fish, not all five.`
- steps, new: `Use the student-page Exit box during the exit only. Keep it covered until every child has finished X11b and turned the half slip face down, because it shows how to find the X11b answer. Children do not go back to X11b. Three unmatched fish, not all five. Any three fish in the row can be the unmatched ones. If the child draws match lines, no circled fish has one.`
- samples, old: `Shown: Two unique matches and three fish circled | Not yet seen: All five fish circled, error F`
- samples, new: `Shown: Three fish circled, with or without two matches | Not yet seen: All five fish circled, error F`
- version: 2 to 3

### s01-X13a

- stem, old: `Draw a more or fewer question for this display.`
- stem, new: `Draw a how many more or how many fewer question for this display.`
- answer, old: `Any answerable comparison of hopping 7, drawing 6, building 5`
- answer, new: `Any answerable how many more or how many fewer question about two of hopping 7, drawing 6, building 5`
- steps, old: `Child composes a picture question naming two categories; adult may scribe words without choosing the comparison.`
- steps, new: `Child composes a picture question naming two categories; adult may scribe words without choosing the comparison. Take a picture question about two groups as a how many question unless the child's words ask something else. Words that ask only whether, or which, group has more or fewer are not yet seen: describe them without a letter.`
- version: blank to 2

### s01-X13b

- steps, old: `Score against the child's question. Accept matching, steps up from the smaller count to the larger, or steps back from the larger to the smaller; reject a total in place of its comparison.`
- steps, new: `Score against the child's question. Accept matching, steps up from the smaller count to the larger, or steps back from the larger to the smaller. Steps back from the larger count by the smaller count, ending at the difference, also count. Both groups counted, with the right difference given, also counts. Unmatched marks or marked steps between the two counts show the difference without a written number. Reject a total in place of its comparison.`
- version: 2 to 3

### s01-X14a

- answer, old: `8; keep 5, mark 6, 7, 8`
- answer, new: `8; keep 5, mark 6, 7, 8; or keep 2 or 1 and count on to 8`
- version: 2 to 3

### s01-X14b

- steps, old: `Three unmatched flags, three steps up from 2 to 5, or three steps back from 5 to 2. Two steps back from 5, marked 4, 3 and ending at 3, also count. Three unmatched flags or three marked steps show the difference without a written 3. A bare 3 does not show the comparison. Use B only if the child gives the stopping word, 5 or 2, as the answer.`
- steps, new: `Three unmatched flags, three steps up from 2 to 5, or three steps back from 5 to 2. Two steps back from 5, marked 4, 3 and ending at 3, also count. Both groups counted, 2 and 5, with 3 given as how many fewer, also counts. Three unmatched flags or three marked steps show the difference without a written 3. A bare 3 does not show the comparison. Use B only if the child gives the stopping word, 5 or 2, as the answer.`
- samples, old: `Shown: Three unmatched flags, three steps between 2 and 5, or 4, 3 marked back from 5 | Not yet seen: 5 with no steps, error F`
- samples, new: `Shown: Three unmatched flags, three steps between 2 and 5, 4, 3 marked back from 5, or 2 hooks and 5 flags counted with 3 fewer given | Not yet seen: 5 with no steps, error F`
- version: 2 to 3

### s01-X15a

- stem, old: `Make a labeled display.`
- stem, new: `Make a labeled display with one mark for each animal.`
- answer, old: `Winged 8, finned 3, furry 1; picture labels`
- answer, new: `Winged 8 marks, finned 3 marks, spiky 1 mark`
- steps, old: `Count every mixed slip once under its category picture. The shaggy creature is furry; the other creatures show wings or fins. Read these labels aloud without giving counts.`
- steps, new: `Mark every mixed slip once in its group. The spiky creature has points all around it; the other creatures show wings or fins. Read these labels aloud without giving counts. Accept picture or word labels. A group drawn as pictures of its own animal is labeled by those pictures. Numbers alone do not replace the marks: describe them without a letter.`
- version: blank to 2

### s01-X15b

- steps, old: `Count all marks once; count-on method may be visible but this ask judges the total.`
- steps, new: `Count all marks once; count-on method may be visible but this ask judges the total. A written or dictated 12, or 12 counted marks without a number, is enough. Counted marks are made, numbered or circled for this question; the X15a display alone is not an answer.`
- samples, old: `Shown: 12 | Not yet seen: 11 with start counted, error A`
- samples, new: `Shown: 12, or 12 counted marks without a number | Not yet seen: 11 with start counted, error A`
- version: blank to 2

### s01-D1

- answer, old: `One mark per raw response, three labeled groups; total 15. Counts depend on retained raw list.`
- answer, new: `One mark per raw response, a labeled group for each choice on the slips; total 15. Counts depend on retained raw list.`
- steps, old: `Use exactly the group's raw list; every slip goes in exactly one category. Accept picture, word or animal-number labels. A group drawn as pictures of its own slips is labeled by those pictures. Numbers alone do not replace the marks: describe them without a letter. Feedback after class; five-minute written revision day 16; score afterward. Compare each component with the raw list, never a preset distribution.`
- steps, new: `Use exactly the group's raw list; every slip goes in exactly one category. A choice with no slips may be left out or shown as an empty labeled group; either counts. Accept picture, word or animal-number labels. A group drawn as pictures of its own slips is labeled by those pictures. Numbers alone do not replace the marks: describe them without a letter. Feedback after class; five-minute written revision day 16; score afterward. Compare each component with the raw list, never a preset distribution.`
- version: 2 to 3

### s01-D2q-total

- stem, old: `Draw an altogether question.`
- stem, new: `Draw an altogether question about all the creatures.`
- answer, old: `A question asking for all cloud-creature responses.`
- answer, new: `A question asking how many cloud creatures there are altogether.`
- steps, old: `Question frames are put away during D2, so the question is the child's own work. A clear question in familiar words counts. Picture categories plus a question mark may compose the question; an adult may scribe without choosing quantities. Record asking separately from answering.`
- steps, new: `Question frames are put away during D2, so the question is the child's own work. A clear question in familiar words counts. Picture categories plus a question mark may compose the question; an adult may scribe without choosing quantities. Record asking separately from answering. The words "How many altogether?" count, and so does a picture question with all three groups. A question about only some of the groups is not yet seen: describe it without a letter.`
- samples, old: `Shown: How many cloud creatures altogether? | Not yet seen: unrelated question.`
- samples, new: `Shown: How many cloud creatures altogether? | Not yet seen: unrelated question, or one about only some of the groups.`
- version: 2 to 3

### s01-D2q-more

- stem, old: `Draw a more question about these creatures.`
- stem, new: `Draw a how many more question about these creatures.`
- answer, old: `Any answerable more question choosing two cloud-creature categories in a valid direction`
- answer, new: `Any answerable how many more question choosing two cloud-creature categories in a valid direction`
- steps, old: `Child chooses the two categories and composes the question with pictures or dictated words. Adult may scribe without choosing the pair or comparison. Judge question composition separately from its answer.`
- steps, new: `Child chooses the two categories and composes the question with pictures or dictated words. Adult may scribe without choosing the pair or comparison. Judge question composition separately from its answer. Take a picture question about two groups as a how many more question unless the child's words ask something else. Words that ask only whether, or which, group has more are not yet seen: describe them without a letter.`
- samples, old: `Shown: a correctly directed more question with two chosen category pictures | Not yet seen: no comparison or quantities chosen by the adult`
- samples, new: `Shown: a correctly directed how many more question with two chosen category pictures | Not yet seen: no comparison or quantities chosen by the adult`
- version: blank to 2

### s01-D2r-more

- steps, old: `Judge against the child's immediately preceding comparison question. Kites 6, puffs 2, spirals 3. Accept matching with the unmatched marks counted, or counted steps up or back between the two counts. Unmatched marks or marked steps can show the difference without a written number. A wrong larger count gets F only when the chosen groups and evidence support that interpretation. For kites and spirals, a bare 3 does not show the comparison, because there are also 3 spirals.`
- steps, new: `Judge against the child's immediately preceding comparison question. Kites 6, puffs 2, spirals 3. Accept matching with the unmatched marks counted, or counted steps up or back between the two counts. Steps back from the larger count by the smaller count, ending at the difference, also count. Both groups counted, with the right difference given apart from the group counts, also counts. Unmatched marks or marked steps between the two counts can show the difference without a written number. A wrong larger count gets F only when the chosen groups and evidence support that interpretation. For kites and spirals, a bare 3 does not show the comparison, because there are also 3 spirals.`
- samples, old: `Shown: 4, 3 or 1 with the corresponding chosen comparison | Not yet seen: larger group count used as the difference, error F`
- samples, new: `Shown: 4, 3 or 1 for the chosen groups, shown by matches, steps or both groups counted | Not yet seen: larger group count used as the difference, error F`
- version: 3 to 4

### s01-D2q-fewer

- stem, old: `Draw a fewer question about these creatures.`
- stem, new: `Draw a how many fewer question about these creatures.`
- answer, old: `Any answerable fewer question choosing two cloud-creature categories in a valid direction`
- answer, new: `Any answerable how many fewer question choosing two cloud-creature categories in a valid direction`
- steps, old: `Child chooses the two categories and composes the question with pictures or dictated words. Adult may scribe without choosing the pair or comparison. Judge question composition separately from its answer.`
- steps, new: `Child chooses the two categories and composes the question with pictures or dictated words. Adult may scribe without choosing the pair or comparison. Judge question composition separately from its answer. Take a picture question about two groups as a how many fewer question unless the child's words ask something else. Words that ask only whether, or which, group has fewer are not yet seen: describe them without a letter.`
- samples, old: `Shown: a correctly directed fewer question with two chosen category pictures | Not yet seen: no comparison or quantities chosen by the adult`
- samples, new: `Shown: a correctly directed how many fewer question with two chosen category pictures | Not yet seen: no comparison or quantities chosen by the adult`
- version: blank to 2

### s01-D2r-fewer

- steps, old: `Judge against the child's immediately preceding comparison question. Kites 6, puffs 2, spirals 3. Accept matching with the unmatched marks counted, or counted steps up or back between the two counts. Unmatched marks or marked steps can show the difference without a written number. A wrong larger count gets F only when the chosen groups and evidence support that interpretation. For kites and spirals, a bare 3 does not show the comparison, because there are also 3 spirals.`
- steps, new: `Judge against the child's immediately preceding comparison question. Kites 6, puffs 2, spirals 3. Accept matching with the unmatched marks counted, or counted steps up or back between the two counts. Steps back from the larger count by the smaller count, ending at the difference, also count. Both groups counted, with the right difference given apart from the group counts, also counts. Unmatched marks or marked steps between the two counts can show the difference without a written number. A wrong larger count gets F only when the chosen groups and evidence support that interpretation. For kites and spirals, a bare 3 does not show the comparison, because there are also 3 spirals.`
- samples, old: `Shown: 4, 3 or 1 with the corresponding chosen comparison | Not yet seen: larger group count used as the difference, error F`
- samples, new: `Shown: 4, 3 or 1 for the chosen groups, shown by matches, steps or both groups counted | Not yet seen: larger group count used as the difference, error F`
- version: 3 to 4

### s01-D2r-total

- steps, old: `Judge the total answer separately from its immediately preceding question composition; count or match the pictured marks.`
- steps, new: `Judge the total answer separately from its immediately preceding question composition; count or match the pictured marks. A written or dictated 11, or 11 counted marks without a number, is enough. Counted marks are made, numbered or circled for this question; the D2a display alone is not an answer.`
- samples, old: `Shown: 11 with matching quantities | Not yet seen: Response does not match the asked quantities; describe unless a register sign is visible.`
- samples, new: `Shown: 11, or 11 counted marks without a number | Not yet seen: Response does not match the asked quantities; describe unless a register sign is visible.`
- version: 2 to 3

### s01-D2r-kites

- steps, old: `Judge the kites answer separately from its immediately preceding question composition; count or match the pictured marks.`
- steps, new: `Judge the kites answer separately from its immediately preceding question composition; count or match the pictured marks. A written or dictated 6, or 6 counted marks without a number, is enough. Counted marks are made, numbered or circled for this question; the D2a display alone is not an answer.`
- samples, old: `Shown: 6 with matching quantities | Not yet seen: Response does not match the asked quantities; describe unless a register sign is visible.`
- samples, new: `Shown: 6, or 6 counted marks without a number | Not yet seen: Response does not match the asked quantities; describe unless a register sign is visible.`
- version: 2 to 3

### s01-D2r-puffs

- steps, old: `Judge the puffs answer separately from its immediately preceding question composition; count or match the pictured marks.`
- steps, new: `Judge the puffs answer separately from its immediately preceding question composition; count or match the pictured marks. A written or dictated 2, or 2 counted marks without a number, is enough. Counted marks are made, numbered or circled for this question; the D2a display alone is not an answer.`
- samples, old: `Shown: 2 with matching quantities | Not yet seen: Response does not match the asked quantities; describe unless a register sign is visible.`
- samples, new: `Shown: 2, or 2 counted marks without a number | Not yet seen: Response does not match the asked quantities; describe unless a register sign is visible.`
- version: 2 to 3

### s01-D2r-spirals

- steps, old: `Judge the spirals answer separately from its immediately preceding question composition; count or match the pictured marks.`
- steps, new: `Judge the spirals answer separately from its immediately preceding question composition; count or match the pictured marks. A written or dictated 3, or 3 counted marks without a number, is enough. Counted marks are made, numbered or circled for this question; the D2a display alone is not an answer.`
- samples, old: `Shown: 3 with matching quantities | Not yet seen: Response does not match the asked quantities; describe unless a register sign is visible.`
- samples, new: `Shown: 3, or 3 counted marks without a number | Not yet seen: Response does not match the asked quantities; describe unless a register sign is visible.`
- version: 2 to 3

## Old and new words, pages, plans and directions

Each pair is the piece of text that was replaced. A line break shows as a space.

### courses/math-grade-1/u01-1/exit-06.md

- old: `>Mark how you count 7 - 2.</p>`
- new: `>Count on or count back for 7 - 2. Mark your count.</p>`

### courses/math-grade-1/u01-4/counting-check.md

- old: `>Mark how you count 16 - 12.</p>`
- new: `>Count on or count back for 16 - 12. Mark your count.</p>`

### courses/math-grade-1/u01-2/exit-09.md

- old: `>Make a labeled display for drum and bell.</p>`
- new: `>Make a labeled display for drum and bell with one mark for each answer I read.</p>`
- old: `<div style="border:2px solid black;height:44px;margin:10px 0"></div><div style="border:2px solid black;height:100px;margin:10px 0"></div>`
- new: `<div style="border:2px solid black;height:100px;margin:10px 0"></div>`

### courses/math-grade-1/u01-3/exit-13.md

- old: `>Draw a more or fewer question for this display.</p>`
- new: `>Draw a how many more or how many fewer question for this display.</p>`

### courses/math-grade-1/u01-4/exit-15.md

- old: `>Make a labeled display.</p>`
- new: `>Make a labeled display with one mark for each animal.</p>`
- old: `winged, finned and furry`
- new: `winged, finned and spiky`

### courses/math-grade-1/u01-4/cloud-check.md

- old: `>Draw an altogether question.</p>`
- new: `>Draw an altogether question about all the creatures.</p>`
- old: `>Draw a more question about these creatures.</p>`
- new: `>Draw a how many more question about these creatures.</p>`
- old: `>Draw a fewer question about these creatures.</p>`
- new: `>Draw a how many fewer question about these creatures.</p>`

### courses/math-grade-1/u01-3/exit-box-11.md

- old: `<div style="border:2px solid black;height:62px;margin:10px 0"></div>`
- new: `(removed)`

### courses/math-grade-1/u01-4/survey-record.md

- old: `<div style="border:2px solid black;height:62px;margin:10px 0"></div> <div style="border:2px solid black;height:230px;margin:10px 0"></div>`
- new: `<div style="border:2px solid black;height:230px;margin:10px 0"></div>`

### courses/math-grade-1/u01-4/survey-slips.md

- old: `no wings/fins/fur or`
- new: `no wings/fins/spikes or`
- old: `<path d="M6 16 L10 6 L15 12 L20 6 L25 12 L30 8 L30 17"/>`
- new: `<path d="M13 13 L9 5 M23 13 L27 5"/><circle cx="9" cy="4" r="4"/><circle cx="27" cy="4" r="4"/>`

### docs/courses/math-grade-1/u01-1.md

- old: `or seven steps back from 9 to 2. Wrong: "nine, eight"`
- new: `or seven steps back from 9 to 2; or the 7 left counted. Wrong: "nine, eight"`
- old: `(b) "Mark how you count 7 - 2."`
- new: `(b) "Count on or count back for 7 - 2. Mark your count."`
- old: `2 after five steps back from 7 (B). Shape`
- new: `2 after five steps back from 7 (B). Counting the five that are left from one is neither way and is described. Shape`

### docs/courses/math-grade-1/u01-2.md

- old: `(b) "Make a labeled display for drum and bell." Key: 3 marks; drums 2, bells 1, labeled.`
- new: `(b) "Make a labeled display for drum and bell with one mark for each answer I read." Key: 3 marks; drum 2 marks, bell 1 mark, with picture or word labels. Numbers alone do not replace the marks.`
- old: `three steps back from 6 to 3. A bare 3`
- new: `three steps back from 6 to 3. Both groups counted, with a separate 3 given as how many more, also counts. A bare 3`

### docs/courses/math-grade-1/u01-3.md

- old: `Key: 3 fish circled after 2 are matched.`
- new: `Key: any 3 of the 5 fish in the row circled; match lines are not needed, but a circled fish has none.`
- old: `(a) "Draw a more or fewer question for this display." Key: any question naming two of the three groups; "fewer" wording accepted.`
- new: `(a) "Draw a how many more or how many fewer question for this display." Key: any how many more or how many fewer question about two of the three groups. A picture question about two groups counts unless the child's words ask something else. Words that ask only whether, or which, group has more or fewer are described.`
- old: `drawing and building 1. Wrong: the larger count`
- new: `drawing and building 1. Matching, steps up or back between the two counts, steps back by the smaller count that end at the difference, or both groups counted with the difference given all count. Unmatched marks or steps between the two counts need no written number. Wrong: the larger count`
- old: `E13 asks one more or fewer question;`
- new: `E13 asks one how many more or how many fewer question;`

### docs/courses/math-grade-1/u01-4.md

- old: `(b) "Mark how you count 16 - 12."`
- new: `(b) "Count on or count back for 16 - 12. Mark your count."`
- old: `steps back (B); counting from one (C).`
- new: `steps back (B); in (a), counting the whole start from one (C). In (b), counting the four that are left from one is neither way and is described.`
- old: `numbers alone do not replace the marks. Wrong: a slip in two groups (D); one left out (E); no labels (G). Written`
- new: `numbers alone do not replace the marks. A choice with no slips may be left out or shown as an empty labeled group. Wrong: a slip in two groups (D); one left out (E); no labels (G). Written`
- old: `(b) ask and answer a total question (11);`
- new: `(b) "Draw an altogether question about all the creatures.", then its answer (11);`
- old: `(f) a more question and (g) a fewer question. The child`
- new: `(f) "Draw a how many more question about these creatures." and (g) "Draw a how many fewer question about these creatures.", each with its answer. The child`
- old: `Asking and answering are recorded separately. Wrong: total 3`
- new: `A question about only some of the groups is not yet seen for (b). For (f) and (g), a picture question about two groups counts unless the child's words ask something else. Words that ask only whether, or which, group has more or fewer are described. Asking and answering are recorded separately. For (b) to (e), the number is enough, and so are marks made, numbered or circled to count for that question. For (f) and (g), matching, steps up or back between the two counts, steps back by the smaller count that end at the difference, or both groups counted with the difference given apart from the counts all count. Wrong: total 3`
- old: `Key: 8 (keep 5, "six, seven, eight"). Wrong: 7`
- new: `Key: 8 (keep 5, "six, seven, eight"; or keep 2 or 1 and count on to 8). Wrong: 7`
- old: `"four, three"; or 3 unmatched). A bare`
- new: `"four, three"; 3 unmatched; or both groups counted with 3 fewer given). A bare`
- old: `8 winged, 3 finned, 1 furry. (a) "Make a labeled display." Key: 8, 3, 1, labeled.`
- new: `8 winged, 3 finned, 1 spiky. The teacher names the three kinds while pointing to one of each, without giving counts. (a) "Make a labeled display with one mark for each animal." Key: 8, 3, 1 marks, with picture or word labels. Numbers alone do not replace the marks.`
- old: `Key: 12 (keep 8, "nine, ten, eleven, twelve"). Wrong`
- new: `Key: 12 (keep 8, "nine, ten, eleven, twelve"), or 12 counted marks with no number. Wrong`
- old: `never winged, finned or furry;`
- new: `never winged, finned or spiky;`

### docs/courses/math-grade-1/s01.md

- old: `then counts 16 - 12, explaining`
- new: `then counts on or back for 16 - 12, explaining`
- old: `Recounting the whole for addition is C. One minute`
- new: `Recounting the whole for addition is C. For 16 - 12, counting the four that are left from one is neither way and is described. One minute`
- old: `numbers alone do not replace the marks. Retain the raw list`
- new: `numbers alone do not replace the marks. A choice with no slips may be left out or shown as an empty labeled group. Retain the raw list`
- old: `a question about the total, one about each category, one more question and one fewer question."`
- new: `an altogether question about all the creatures, one about each category, one how many more question and one how many fewer question."`
- old: `each-category, more and fewer questions using the display.`
- new: `each-category, how many more and how many fewer questions using the display.`
- old: `Asks and answers one more or fewer question about`
- new: `Asks and answers one how many more or how many fewer question about`
- old: `7, shown by two backward steps or seven steps up from 2 to 9 or back from 9 to 2.`
- new: `7, shown by two backward steps, seven steps up from 2 to 9 or back from 9 to 2, or counting the seven left.`
- old: `then mark how you count 7 - 2.`
- new: `then count on or count back for 7 - 2 and mark your count.`
- old: `or 2 after five steps back, is B. |`
- new: `or 2 after five steps back, is B. Counting the five left from one is neither way and is described. |`
- old: `then children make a labeled display. |`
- new: `then children make a labeled display for drum and bell with one mark for each answer. |`
- old: `display drums 2, bells 1. One choice`
- new: `display drum 2 marks, bell 1 mark, with picture or word labels. One choice`
- old: `difference 3, shown by matches or steps. Recounting`
- new: `difference 3, shown by matches, steps, or both groups counted with a separate 3 given as how many more. Recounting`
- old: `3 more fish; three fish circled. Total`
- new: `3 more fish; any three fish circled, match lines not needed. Total`
- old: `Draw one more or fewer question, then mark`
- new: `Draw one how many more or how many fewer question, then mark`
- old: `with reversed fewer wording accepted. Giving`
- new: `with reversed fewer wording accepted. Matches, steps, or both groups counted with the difference given all count. Giving`
- old: `Total 8, by counting on from 5; three fewer hooks, shown by matches or steps.`
- new: `Total 8, by counting on from 5, 2 or 1; three fewer hooks, shown by matches, steps, or both groups counted with 3 fewer given.`
- old: `and furry creatures 1. Make a labeled display and mark`
- new: `and spiky creatures 1. Make a labeled display with one mark for each animal, and mark`
- old: `Groups 8, 3, 1; total 12 and`
- new: `Groups 8, 3, 1 marks with picture or word labels; total 12, or 12 counted marks, and`

### _scratch/keyread/directions-math-grade-1-u01.md

- old: `- **s01-D1.**`
- new: `- **s01-X15a and s01-X15b.** Before the first question, the teacher says "winged," "finned" and "spiky" aloud, pointing to one picture of each kind. The teacher gives no counts. - **s01-D1.**`

## Changes for the lead

1. **Ledger:** in data/plans/math-grade-1/ledger.csv, line 176 (u01-4, case), change only the entry.
   - Old: `E15 winged 8, finned 3, furry 1 slips`
   - New: `E15 winged 8, finned 3, spiky 1 slips`
   - The note stays: `Reserved exit, day 15; key 8, 3, 1 labeled, 12 and 5.`
2. **Section skeletons:** regenerate u01-1 to u01-4. I saw old words in u01-3 and u01-4. I did not check u01-1 or u01-2.
   I did not edit days.csv, so this job does not change the Day list.
3. There are no files to delete, and I have no new question for Cory.

## Left alone, or seen but not fixed

- **X5a and X6b boxes:** nothing changed for X5a. It is on exit-05 and X6b is on exit-06, so the lead allowed a change to
  the X6b boxes. X6a is also on exit-06 and has a read, which a box change would end. The report did not count the
  boxes as a fault, so I left them.
- **X7a:** there is an empty box under "Draw loops," but the loops go on the picture. This is like the X11c box. It asks
  for nothing and is not scored. Removing it would end the reads of X7a and X7b, so I left it.
- **D2 answers, X13a and X13b:** one slip could cost credit twice. If a child's altogether question covers only kites
  and puffs, the right answer to it is 8, but the D2r-total key says 11. Other pairs can have similar cases. The report
  said the D2r-total stem can stay. One option is to credit a right answer to the child's own question and record the
  slip only with the question.
- **X15b:** a child who leaves out a slip in X15a and counts their own 11 marks could also lose credit twice.
- **s01-P13-total-q (practice, not a check item):** "Draw a question about how many altogether" can also mean two groups.
- **Reused numbers:** left for the owner. Other points from earlier reports are unchanged.

## Checks

- **Gate before the first edit:** exit 0, 580 failing lines. This run stored the baseline itself, at commit 3ce2751fb.
- **Gate after the item, page and plan edits, before this report:** exit 0, 580 failing lines with the same count for
  each rule. There were 0 new failing findings and 12 new notes. The gate noted that HEAD had moved to 79f8d28d3. I made
  no commits.
- **Gate after this report was written:** exit 0, 580 failing lines, 0 new failing findings and 12 new notes. The output
  matches the run above exactly. I then replaced a placeholder here with this result and ran the gate again, with the
  output in gate-last.txt.
- **rows.py check math-grade-1:** 11 files, 0 problems.
- **My comparison script:** the ids and their order are the same, and only the 22 rows changed. Stems, answers, steps
  and samples match the key pages for the unit 1 exit and end items, plus X11c and X15c. It did not compare wrongs rows.
  I compared wrongs.csv with its copy from before the edits, and nothing had changed.
- **Search for the main old words:** in the unit 1 pages, course plans and data, only the ledger row needs a change. The
  other matches were unrelated uses of "matching quantities." This search did not cover
  docs/courses/math-grade-1/section-skeletons/.
- **ledger.py show math:** "spiky" and "spike" each gave "(the math ledger is empty so far)." "Furry" gave only this
  course's E15 row. A separate search for "spik" in the math ledger.csv files found nothing.
- **Pictures:** I viewed the changed student pages in Chrome at 640 pixels wide, without the site's styles. The picture
  cut off the bottom of counting-check, so I did not see C1b's new stem. On the other eight pages, the stems fit. The
  three removed boxes are gone. Animal 5 looks different from the other animals and has no points.

## Not checked

- C1b's new stem as a picture, finished half-sheet prints, live teaching or read-aloud time, and sources
- number reuse, and other units beyond the course-wide word searches
- I did not solve the items cold. I looked for the same faults in the other check items by reading their rows, not by
  doing a full recheck. I did not run keyread.py.

## Rules

- A few Bash commands began with a `cd` to courses/math-grade-1 or to the session's saved-output folder, not
  `cd /s/CurioClass`. The two PowerShell commands that made the pictures also did not start with it.
- I know of no other rule I broke. I did not use git or `--baseline`, start an agent, or open another worker's helper
  folder. I opened the earlier fix report (fix-math-grade-1-u01-2-2026-11-30.md), and parts of item-reads.csv and
  scripts/keyread.py.

## Lead check (November 30, 2026)

The changes match this report. keyread.py's list of unread items is the same 23 items as the list above, so the kept
reads stand.

- **Scored twice (a lead fix, after this job):** the possible double scoring listed above was a real fault, so it is
  fixed now. In s01-X15b and all six s01-D2r items, a right count of the child's own display counts when the display
  has an error. That error is scored only in s01-X15a or s01-D2a. In s01-D2r-total, a right answer to a question about
  only some groups also counts, and that slip is scored only in s01-D2q-total. The rows and key pages changed together.
  These items were already on the list, so their versions did not go up again.
- **s01-P13-total-q** stays as it is. It is practice, and its question can be about any groups the child names.
- The ledger row is renamed, and the unit 1 section and day skeletons are rebuilt.
