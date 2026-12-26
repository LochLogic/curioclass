STATUS: PASS
Line: days science-grade-7 114-119

Second read, after the fixes, on S:/CurioClass/_work/sci-read2 at ac525241a. All 3 FIRM faults and all 12 SOFT faults of the first read are settled. The fixes broke nothing. One new SOFT is open on day 114; it does not block. The first report is days-114-119-first.md.

| Day | Verdict |
| --- | --- |
| 114 | PASS |
| 115 | PASS |
| 116 | PASS |
| 117 | PASS |
| 118 | PASS |
| 119 | PASS |

Day pages are in courses/science-grade-7/u05-4/. Rows are in data/plans/science-grade-7/.

## What was read and checked

- The diff from cbef65640 for the section's pages, plan and rows. Rows of sections 5.5 and 5.6 were skipped.
- The teacher text of all six days again, from Before class to Tomorrow, and each changed item against its key, steps, samples and wrong answers.
- All 12 student sides and 6 slips were printed again and looked at (read/pv54b/). Every page is two sides and every slip fits. The new boxes on days 116 and 117 print cleanly.
- Teacher words are 828, 734, 745, 868, 824 and 863. The day check gives two notes, both that day 120 is not written yet.
- The kit 21 check gives 0 failures. The course gate and lesson.py build were not run.
- Not opened again, because the diff does not touch them: the sources, the look-back days, the opener and the base lessons.

## Findings

| file:line | FIRM or SOFT | issue | exact fix |
| --- | --- | --- | --- |
| d114.md:24, for steps 3 and 4 | SOFT | The chosen item is only on the teacher's list. A student with a star on both items cannot see which one to fix, and the first group does this without the teacher. Either repair is useful, so the step still runs. | Add after "with the item that you chose for each student.": "Write the number of that item at the top of the student's day 113 page." |

## The first read's faults

| Place | Was | Now |
| --- | --- | --- |
| d114.md:57, turns with the teacher | FIRM | Settled. Partners talk, the teacher hears two pairs, and everyone writes. |
| s05-P115-9 and d115.md:152 | FIRM | Settled. "How did the two counts change?" The steps take a count that goes up too. |
| s05-P117-3, d117.md:62 and 128 | FIRM | Settled. Two plain sentences and a 0.9 inch box. |
| d114.md:59 and 60 | SOFT | Settled, with the different wording. See below. |
| d115.md:60 | SOFT | Settled. 5, 5 and 2 minutes make 12. |
| s05-P116-2 and the boxes on d116.md | SOFT | Settled. Side 1 still ends on side 1. |
| s05-P116-6 | SOFT | Settled |
| d116.md:96 | SOFT | Settled |
| d117.md:68 | SOFT | Settled. 5, 8 and 3 minutes make 16. |
| s05-W117 | SOFT | Settled |
| d118.md:52 and d119.md:52 | SOFT | Settled on both days |
| d118.md:61 | SOFT | Settled. 5, 4 and 1 minutes make 10. |
| s05-X118 and d118.md:97 | SOFT | Settled in the stem, answer, steps, sample and piles |
| d119.md:61 | SOFT | Settled. 5, 3, 2 and 2 minutes make 12. |
| s05-P119-8 | SOFT | Settled |

## The points to judge

**Day 114, "the item that you chose for them".** This is better than my "item 2". Day 113 has the teacher choose one item for each student, and Before class now puts that choice on the list. The teacher can follow it.

**X116 in three parts.** Solved cold: (a) down, (b) predation, (c) trout eat shrimp, so more trout eat more shrimp. This matches the key. The steps, samples, wrong answers and piles all fit the three parts, and "it" in (c) can only mean the pattern. The slip fits. Plan line 28 still describes it.

## Exit table

| Exit | Where taught | Is the answer in students' hands? |
| --- | --- | --- |
| s05-X114 | s05-P114-8 (d114.md:152), day 111 items 8 and 9; s05-P114-4 for the first group | No. No pony or hay earlier. The chart is turned around. |
| s05-X115 | d115.md:52, s05-P115-8 (d115.md:146) and s05-P115-10 (d115.md:154) | No. The two names are printed on the slip as a choice. Beetles appear on earlier days in other cases. |
| s05-X116 | s05-P116-4 (d116.md, side 1) and s05-P116-6 | No. No lake with trout earlier. |
| s05-X117 | d117.md Teach steps 2 to 4, s05-P117-3 (d117.md:128) and s05-W117 | No. No bird with berries earlier. Both charts are turned around. |
| s05-X118 | s05-P118-5 (d118.md, side 2), s05-P114-5 (d114.md:140) | No. |
| s05-X119 | (a) s05-P114-8 and s05-P119-1. (b) s05-P119-7 and d119.md:61 | No. In both the practice and the exit the last step has no evidence, so a student could guess it. The chain still has to be drawn. |

## Work during the small group

The others' minutes did not change: 10, 13, 16, 9 and 10 on days 115 to 119, and a task for those who finish.

## Could a substitute teach this at 7 a.m. from this page alone?

- **Day 114: yes.** "For each item, partners first say their answers to each other, and you listen to two pairs. Then everyone writes."
- **Day 115: yes.** "Then read out years 5 to 8, and students write them in the empty cells: rats 26, 16, 14, 22, and owls 13, 10, 6, 5."
- **Day 116: yes.** "For two minutes, stop everyone and read the right answers."
- **Day 117: yes.** "Every student writes, lifts the board on your count of three, and you check every board before the next question."
- **Day 118: yes.** "The dry year gives 5 starters, 2 young and 7 in all. The new fruit eaters leave 4 starters, 2 young and 6 in all."
- **Day 119: yes.** "With A cleared, 3 starters live and have 1 young, which makes 4. With B cleared, the total is still 9."

## For the lower layers

- Day 120 must hand back s05-X119 and use the day 119 page.

## For the layer above

See sec-5.4.md.

<!-- read-hashes {"day:science-grade-7:114": {"courses/science-grade-7/u05-4/d114.md": "6476cb3920bbcb2c"}, "day:science-grade-7:115": {"courses/science-grade-7/u05-4/d115.md": "b272cee2526a84cd"}, "day:science-grade-7:116": {"courses/science-grade-7/u05-4/d116.md": "fea6f3d9ed3fb384"}, "day:science-grade-7:117": {"courses/science-grade-7/u05-4/d117.md": "4a3cb69ead5514b5"}, "day:science-grade-7:118": {"courses/science-grade-7/u05-4/d118.md": "d8a7ed7fc7965c5d"}, "day:science-grade-7:119": {"courses/science-grade-7/u05-4/d119.md": "73c1cef0c0f0dd88"}} -->
