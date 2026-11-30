# Fix report: math-grade-2, unit 1 (2026-11-30)

Work list: `answer-key-math-grade-2-u01-2026-11-30.md` (not changed), plus the lead's decisions. I fixed X13, S3, S8,
S10a, S10b, S12, field 5 and the section plans. **F7 is not fixed:** the new wording fails the plan gate. Day 17 is
unchanged. No key value changed.

## What I changed

Unit pages are in `courses/math-grade-2/`. Plans are in `docs/courses/math-grade-2/`. I changed rows with
`scripts/rows.py`.

| Item | Old | New | Where |
|---|---|---|---|
| X13 | What two strips show where the missing extra cones belong? | The square (□) stands for how many more cones there are. How can two labeled strips from zero show both lengths and □? | Row, `u01-3/exit-13.md`, `u01-3/key-graph-report-13.md`, `u01-3.md` (2 places) |
| S3 | some paper leaves; ◊ | some paper hearts; ♡ | Row, `u01-4/assessment-stories-01.md`, `u01-4.md`, `s01.md` |
| S8 | A box has 19 shapes. There are 8 circles. The rest are triangles. What equation shows how many triangles there are? Labels Circles ◯ and Triangles △ | A box has 19 toys. There are 8 horses. The rest are phones. What equation shows how many phones there are? Labels Horses ♘ and Phones ☏ | Row, `u01-4/assessment-stories-06.md`, `u01-4.md`, `s01.md` |
| S10a, S10b | One box has 16 cards; ▯ | One box has 16 crowns; ♕. S10b's words are the same, but it uses this picture. | S10a row, `u01-4/assessment-stories-06.md`, `u01-4.md`, `s01.md` |
| S12 | Maya has 18 cards ... how many cards Sam has; ▯ | Maya has 18 snowflakes ... how many snowflakes Sam has; ❅ | Row, `u01-4/assessment-stories-12.md`, `u01-4.md`, `s01.md` |

The first three sentences of X13 did not change. Its key and wrongs rows also stay. The answer keys and wrongs rows
for the S items use the same numbers, so they needed no edits. I also updated the "Shape" and "Reserve" notes in
`u01-4.md` to match.

I changed S8 because practice P1-11 and P1-12 show circles and triangles as the counted shapes, with ○ and △. So both
the object and the picture repeated.

**`s01.md` field 5:**
- **F facts:** 8 + 7, 6 + 6, 9 + 5, 16 - 9, 15 - 7, 12 - 6 (15, 12, 14, 7, 8, 6) are now 7 + 1, 6 + 6, 9 + 5, 16 - 9,
  20 - 8, 12 - 6 (8, 12, 14, 7, 12, 6).
- **F method question:** "Ask how one answer was found. Accept making ten, doubles or a related sum." is now "Save all
  six, then ask "How did you find the third fact?" (9 + 5). Accept recall or a coherent mental method such as making
  ten." This matches F7 as it stands.
- **F samples under Teacher judgments:** "8 needs 2; split 7 into 2 and 5; 15." is now "For 9 + 5, I moved 1 from the 5
  to make 10, then added 4." "I counted all fifteen on my fingers" is now "I counted all fourteen from 1".
- **S8:** 18 shapes, 7 circles, 7 + square = 18 and wrong answer 25 are now 19 toys, 8 horses, 8 + square = 19 and wrong
  answer 27. The answer is still 11.
- **F note in `u01-4.md`:** "The first and fifth cases replace the Grade 1 related pair listed in unit field 5." is now
  "Unit field 5 lists the same facts. Day 4 teaches 8 + 7, so keep 8 + 7 and 15 - 7 out of F."

**Section plans (report item 6).** These edits match the pages and keys as they already were:

| Plan | Old | New |
|---|---|---|
| `u01-1.md` E5 | Give space to answer with a drawing of tens and ones. | The page prints “My tens and ones” above the drawing box and a Total line below it. |
| `u01-2.md` E8 | two because of a thick outline (C) | two because the diamond is circled (C) |
| `u01-2.md` E8 | On the circled graph mark or dictate the quantity it represents. | The page prints “This diamond” and a line. Children write, draw or dictate what it stands for. |
| `u01-2.md` E11 | Point to the ridged and smooth bars. | The page prints an arrow beside the ridged bar and one beside the smooth bar. Point to those two bars. |
| `u01-3.md` E12 | 10 - 10 = 0 | 10 - 10 = 0 or 0 = 10 - 10. Accept 10 + 0 = 10 or 10 = 10 + 0 when 0 is the extra part. |
| `u01-3.md` E14 | mark Paz's full shorter tape on A | Added "or the square beside it" and "No numeral is required." |
| `u01-3.md` E15 | Give blank space for the child to answer on a labeled tape. | The page prints “My tape” above a blank box for a labeled tape. |
| `u01-4.md` E17 | Children answer on the picture by circling fives or tens and labeling their total. | The page prints “Circle fives or tens.” and a Total line. Children circle groups on the picture and write their total. |
| `u01-4.md` closing records | Accept equivalent story equations that preserve the unknown. | Added: for S1 to S8, S10a, S11c and S12 to S14, an Equation line, then “□ = ____”. For S9, “Red ____” and “Blue ____.” |

## What I left and why

**F7 (still open).** "How did you find 9 + 5?" fails the plan gate: `s01-F3 and s01-F7 use the same numbers: 5, 9`. The
number check in `scripts/plan.py` (about lines 895 to 912) compares exit and end stems in a unit. F3 is "What is 9 + 5?".
Writing the numbers as words would only get around the check. I put the old wording back in the row, `key-facts.md` and
`u01-4.md`. Options:
1. Let the gate accept a follow-up that names its own earlier item, then use your wording. This changes `scripts/`.
2. Show 9 + 5 while the question is asked. F would no longer be spoken only, so the plan and page would change too.
3. Keep the old wording and its known fault.

If you use your wording, change it in those three files and in the F row of `s01.md`.

**X6c (no net change).** It is the third E6 answer, in the student page Exit box, not on the half slip. I first set its
row to `check=exit`, `n=3`. After your new decision, I set it back to `check=practice`, `n=1`. I never edited the
`days.csv` exit cell, which reads `half (E6)`, or the plan wording for X6c, so there was nothing else to undo. X6c still
needs its first cold read.

**X17 and day 17 (unchanged).** Day 17 does teach sums through 50 (22 + 16 = 38, and the move cards). X17 does not need
a sum: a child can circle groups, count and write 39. The plans call this practice: `s01.md` says "Counting collections
is practice only", and `u01-4.md` says "E17 records grouping in practice." Options:
1. Add `~2.NBT.B.5` for day 17's teaching only, and say X17 is not evidence for it.
2. Change X17 and its plan so it needs a sum.
3. Give X17 a code and part for grouping and counting, after checking the standard and day goal.
4. Keep X17 as grouping practice, not evidence for 2.NBT.B.5.

If you change `days.csv`, regenerate the Day list. Days 5 and 6 list the skill `m2-fluency-within-100`. Day 17 does not.

**Objects I left.** Each shares only an object name or a shape with the teaching I found:
- **Clips (S5, S14):** day 7 uses clips on graph cells as a wrong example. I found no taught page with the ∽ clip
  picture. S5 and S14 share their object and picture with each other, but both are checks.
- **Tiles (S6, S7, S9, S13):** I found no taught tile scene, but that search had limits (see "What I did not check").
  ▧ also marks E1's cover, which is an exit. S6 and S13 share tiles and ▧ with each other.
- **G drawing marks:** they share shapes with P1-11 and P1-12, but G is a live class vote.
- **S11 paper shapes (◇):** day 8 uses ◇ as a graph mark, not as a paper shape.
- **S4 counters (●):** children practice with counters, and the hook and P1-07 print ● as "dots". I found no taught page
  that prints ● as counters.

**Number pairs.** I did not change F2 and F6 or S3 and S11 for their numbers. They wait for the owner.

**New object checks.** Whole-word or plural searches of the ledger output (`--before math-grade-2`) found no heart,
crown, snowflake, phone or horse. That output can include grade 2 rows, and with no match it printed "(the math ledger
is empty so far)". A made-up word printed the same line. Before the edits, a course-wide whole-word search found no
grade 2 use of heart, crown, snowflake, horse or phone. After the edits, the five new symbols appear only on the three
changed story pages. "Toy" does appear elsewhere: kindergarten E53 and E69, and later grade 2 checks u03-4 S1 (toy train) and u04-3
Q6 (toy dancers). Those are different cases. I did not use towers, a tens model, or umbrella, cloud, moon, bell or
ribbon, which earlier ledger lines use.

## G1 to G5: what a reader would need

I did not change these items. Their keys depend on a live class vote, so a reader also needs:
- The blank graph forms.
- One made-up tally for all four categories, 16 votes or fewer. Label it "Sample for checking keys only. Not class
  results."
- Enough data to test the graph drawing rules, circles plus triangles, all votes except circles, and the triangle and
  star difference. Ties and zero votes may need a second tally.

The sample must reach the reader without the keys. `s01.md` has sample counts (6, 3, 5, 2), but their answers (11, 10,
3) are printed beside them, so that would not be a cold read.

The sample could be a readers-only file kept with the key-read tools, outside `courses/` and every student or class
print list. You would choose its home and add it to the reader packet. I did not create one. For students, the real
class vote is still the only source for the key.

## For the lead

1. Choose an option for F7.
2. Choose an option for X17 and day 17, and decide how G1 to G5 will be read. The number pairs wait for the owner.
3. Update these lines in `data/plans/math-grade-2/ledger.csv`:
   - Line 220, S3: "leaves starting group" should name paper hearts.
   - Line 225, S8: "circle and triangle box" should name a toy box. Its note needs 19 toys, 8 horses and 11 phones.
   - Line 227, S10: "card boxes" should be crown boxes.
   - Line 229, S12: "Maya and Sam cards" should be snowflakes.
   - Lines 282 and 364 mention the old S8 as history. You decide whether to change them. Line 215 (F) already matches.
4. Regenerate the section skeletons. `section-skeletons/u01-3.md` still has old F, S3, S8, S10 and S12 text. My last
   search of the skeletons used only some of the old phrases, so check the others too.
5. Decide whether to change how the story pictures are drawn (see "Render check"). Other symbols I did not change have
   the same problem.
6. For information only: unit 2's S6 (ledger line 362) also uses paper leaves, in a story where 17 are removed and 35
   are left. It is outside this unit.
7. Nothing needs deleting.

## Items a new reader must solve

- **Changed in this job:** X13, S3, S8, S10a, S10b (its picture changed) and S12.
- **First cold read:** X6c, which you said keyread will include.
- **Still due from the earlier report:** X5, X8, X11a, X11b, X15, X17, S1, S2, S4, S5, S6, S7, S9, S11a, S11b, S11c,
  S11d, S13 and S14. That report also lists S3, S8, S10a, S10b and S12, which are in the first group.
- **After a decision:** F7, which is still bad and not passed, and G1 to G5, which are not solved.

X12b and X14 had key-only changes in the earlier read. This job changed only their plan text.

## Gate

I ran `python -X utf8 scripts/gate.py --course math-grade-2` four times, never with `--baseline`.

| Run | Exit | Result |
|---|---|---|
| Before any edit | 0 | 435 failing lines. The gate stored its own baseline. |
| After the main edits | 1 | 436 failing lines, 2 failing findings: the F7 line, and `plan-math-grade-2` exiting non-zero because of it. |
| After restoring F7 | 0 | 435 failing lines, 0 failing findings, 3 new notes. |
| After setting X6c back (last content edit) | 0 | Same as the run above. |

The 435 lines are the same counts as at the start: 434 `index-reports: orphans` and 1
`unitplan-math-grade-2: (ids only)`. `plan-links` exited non-zero in every run. The last 8 lines of its final output
name missing or out-of-date plan links in other courses, and I saw only those lines. In the second run, `ids-check`
also exited non-zero because of a math-kindergarten piece
(`courses/math-kindergarten/u02-6/numeral-comparison-record.md`). It did not in the two later runs. I did nothing about
it.

The 3 new notes:
- `exit-13.md`: 54 words, 1 side, 0 failures.
- `key-graph-report-13.md`: 43 words, 0 failures.
- `s01.md`: 6579 words of prose outside the generated tables.

These runs came before this report, so they do not cover it.

## Render check

I used headless Chrome on test pages I made: the X13 page text, the four changed pictures, and the old, new and some
unchanged picture symbols. All five new symbols show. In these pages:
- The right edges of the boxes do not line up for ♡ (slightly), or for ♘, ☏, ♕ and ❅ (more).
- The old ◯, △ and ▯ were also out of line. The shifts for ♘, ☏, ♕ and ❅ look about the same size as theirs.
- **S3 is slightly worse:** its old ◊ lined up, and ♡ does not.
- ▧, ∽ and ◇, which other items use, are also out of line.

I did not redraw any pictures. The symbol test named Consolas, and the pages use plain `monospace`, so printed results
may differ. ♘ and ♕ are chess pieces. The Horses label is printed, but the crown boxes have no object label.

## What I did not check

- The full course pages as built or printed, or how their lines wrap. I also did not check timing or have a child try
  an item.
- A cold solve of any changed item.
- Every ledger entry, every later-unit case, or any outside source.
- Some files and search results in full, because the output was cut short.
- Every tile use. My search covered the unit's pages, plans and four CSVs. It left out lines naming S items and was cut
  short.

## Rules broken

The F7 edit caused a gate failure, which I removed by restoring the old wording. I know of no other broken rule. My
helper files are in `_scratch/l87/tmp/math-grade-2-fix-u1/`. Do not rerun `edit.py`, `rows.sh` or `revert_f7.py`.
`edit.py` and `rows.sh` contain the F7 wording I undid, and `rows.sh` also contains the old X6c change. That folder
also holds the Chrome profile from the render check.

## Lead check (November 30, 2026)

- **F7:** now "Listen to the third fact again. How did you find it?" The teacher rereads fact 3 between the two
  sentences. The item, key and plans match.
- **X17:** unchanged. I tried adding 2.NBT.B.5 to day 17 as practice, but the gate requires an observed item for every
  code on an observe day, so I took it out. The section plan now says E17 is not evidence of adding. X17 itself is
  still coded 2.NBT.B.5, add-through-50, so its code stays open for the next reader.
- Added the `version` column and raised the versions of X13, S3, S8, S10a, S10b, S12 and F7. Applied the four ledger renames.
- Viewed the changed pictures in a browser. They are clear, but some box sides do not line up. Most already did not.
- Live-data items G1 to G5 have not been read. The course gate exits 0 with no new failures. This unit has not passed.
