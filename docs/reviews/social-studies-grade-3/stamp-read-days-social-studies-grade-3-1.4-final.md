STATUS: PASS
Line: days social-studies-grade-3 11-15

Read in full: the section plan, days 11 to 15, and all pieces in courses/social-studies-grade-3/u01-4/. Read in the parts that touch these days: the unit plan, the course's data rows, and days 10 and 16 where work is handed across. Checked: goals, codes, exits, keys, handbacks, minutes (each day sums to 40), materials, region lists (11, 12, 12, 4, 11: 50 states), sources, sensitive lines.

## Verdict

Ten FIRM found, all fixed. The three exits asked about hold up.

**Day 12, minutes.** 5, 4, 6, 14, 4 and 7 make 40. The longest lists have 12 names; seven minutes to write them is workable by estimate, not by trial, on an outline with room to write. Partners is the tightest part, but it asks for one position or gap only. The exit has no bank, while Q5 on day 23 has one; the unit plan sets that on purpose.

**Day 13, map in view.** It does not give the answer away. The map shows where each named state is, not which states are the Southwest. The child gets that from the key and must leave out two outside states, a region name and a mountain name. The goal says "use the key on another region", so the key and map are the tools being tested. It is not evidence of recall; day 12 and Q5 cover placing our region.

**Day 14, two spoken questions.** One teacher can run it. C and D are asked once each to the whole class, every child writes one or two words in a printed box with the panel in hand, and pages are collected. No child is heard one by one. The box prints only "Place C" and "Place D", and the handback rows return those answers on day 15.

| file:line | FIRM or SOFT | issue | fix applied |
|---|---|---|---|
| d011.md:24 | FIRM | Children read "marked cells on a grid sheet" that no list supplies | Teacher marks B4 and F2 on the board grid already drawn; plan matched |
| d011.md:38 | FIRM | Small group told to "sort" two invented towns that no piece describes | Line now says what the teacher tells them and what each child does; plan matched |
| d011.md:82 | FIRM | Student page said a region is states "that sit together"; Alaska and Hawaii, in our West, do not | "Our key groups the states into five regions." |
| d012.md:6, d013.md:6 | FIRM | Children work from a political map that was listed only for the class | Own day 11 map added to both materials lines |
| d012.md:41 | FIRM | "Hide labeled maps" did not name the wall map, which prints every answer to E12 and stays up on day 13 | Wall map named; plan matched |
| d013.md:37 | FIRM | Up to 24 labels in 14 minutes, with five taken by the small group | Our outline first; an unfinished second panel is not a miss; plan matched |
| d014.md:38 | FIRM | Feature Card and the same names copied again in 12 minutes, with five taken by the small group | Card first; that group may point to names; plan matched |
| cards-exits-11-15.md:10 | FIRM | Told the printer to mark real US maps "invented for practice" | Label kept for days 14 and 15; map credit for days 11 to 13 |
| cards-state-cards.md:10 | FIRM | Six real states called invented | "Real states, one name to a card." |
| opener.md:26 | FIRM | Called a river or bay a landform | "land or water feature" |
| d014.md:46 | SOFT | Labeled picture cards may still be on desks at the exit; the panel key gives the same definitions | none |
| d015.md:85 | SOFT | Asks for one sentence but prints three frames; plan puts the sentence on the Our Town Card, the day on the student page | none |
| d013.md:41 | SOFT | For a Southwest class, Idaho and Nevada are sorted just before the West exit; the key is allowed there anyway | none |

RIPPLE: the section plan's matching lines were changed with the days. No other section touched.

## For the lower layers

The cards file, state cards and opener changed; any printed or built copy needs a refresh. The s01-E11 to E14 rows in item-reads.csv may need a new read, since they record cards-exits-11-15.md and its text changed.

## Fixed and re-checked

All changed lines were re-read in the diff. chk.py on u01-4: 0 failures in every file.

## For the lead

All SOFT; nothing here holds a pass. Exact text for data and the unit plan:

- `data/plans/social-studies-grade-3/wrongs.csv` line 42, s01-E12: old shown `One touching state and stops.`, note `one state named when more touch`. New shown `Names the states touching ours and stops.`, note `some states named, short of the key's count`. (Left over from an older question.) Rebuild the key page after.
- `data/plans/social-studies-grade-3/items.csv` s01-E11b: answer `(MO in the Midwest list)` to `(Missouri in the Midwest list)`; first sample `MO is circled` to `Missouri is circled`. The child's key prints full names.
- `docs/courses/social-studies-grade-3/s01.md` line 123, E11 row: old `On a US map, find our state and name its region. Key: the right state and region.` New `On a new US map, find Missouri (Tennessee for a Midwest class) and write its region from the key. Key: the state marked; Midwest (Southeast for Tennessee).`
- `data/plans/social-studies-grade-3/materials.csv`: day 11 gives each child a US political map, but the row says `per=class`. Add a per-student row, days 11 12 13, kept in folder.
- West classes only: day 11 models Michigan (Midwest) and the exit state Missouri is also Midwest, so a child could echo the word. E11b still makes the child find Missouri in the list. Cleaner: swap Michigan for Florida as the West model in d011.md lines 18 and 28, cards-state-cards.md line 10, u01-4.md day 11 Teach, and ledger.csv line 988 (`Washington or Michigan as the model state`).
- Browser check (automated fetch refused, not worked around): the Britannica pages for sources 12A, 14A and 14C. 12B and 14E are on the same site and were not tried; 14B was not reopened. The NOAA page (14D) was opened; it supports Maryland and Virginia waters.

<!-- read-hashes {"day:social-studies-grade-3:11": {"courses/social-studies-grade-3/u01-4/d011.md": "0f546044c1055270"}, "day:social-studies-grade-3:12": {"courses/social-studies-grade-3/u01-4/d012.md": "5c908ada70562df2"}, "day:social-studies-grade-3:13": {"courses/social-studies-grade-3/u01-4/d013.md": "96673b26cae340b3"}, "day:social-studies-grade-3:14": {"courses/social-studies-grade-3/u01-4/d014.md": "2ff7691b0a4bccb3"}, "day:social-studies-grade-3:15": {"courses/social-studies-grade-3/u01-4/d015.md": "c8f7e528c88d88ae"}} -->
