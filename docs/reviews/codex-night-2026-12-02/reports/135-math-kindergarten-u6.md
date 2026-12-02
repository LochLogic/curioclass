STATUS: EXPOSED
Run: math-kindergarten-u06-20261201-3
Course: math-kindergarten  Unit: 6

The blind packet showed the private record stem for each item. In `_scratch/keyread/math-kindergarten-u06-20261201-3/packet.md`, lines 11 (s06-A119-F2), 17 (s06-A119-F3), and 23 (s06-A119-F4) each said “Scored from the work you handed in. Write nothing here.” After reveal, `courses/math-kindergarten/u06-4/d119.md` lines 7 and 27 confirmed that the teacher reviews these records privately. The exposure identified how the work would be scored. It disclosed no counts, equations, or scoring criteria.

## Opened before reveal

I ran `python -X utf8 scripts/keyread.py pack math-kindergarten 6 --ids s06-A119-F2,s06-A119-F3,s06-A119-F4` and opened the following in order. Paths starting with `u06-` are under `courses/math-kindergarten/`. Each course page was opened with `python -X utf8 scripts/keyread.py view math-kindergarten-u06-20261201-3 <page> --for s06-A119-F2,s06-A119-F3,s06-A119-F4`.

1. `_scratch/keyread/math-kindergarten-u06-20261201-3/packet.md`
2. `u06-4/conference-116.md`
3. `u06-4/conference-117.md`
4. `u06-4/conference-118.md`
5. `u06-4/d119.md` (student page)
6. `u06-4/numeral-116.md`
7. `u06-4/counting-117.md`
8. `u06-3/equation-114.md`
9. `u06-3/teen-compose-115.md`
10. `u06-4/teen-split-116.md`
11. `u06-3/numeral-115.md`
12. `u06-3/conference-115.md`
13. `u06-4/d118.md` (student page)
14. `u06-4/practice-118.md`
15. `u06-4/exit-118.md`
16. `u06-4/practice-117.md`
17. `u06-4/exit-117.md`
18. `_scratch/keyread/math-kindergarten-u06-20261201-3/answers.csv` (read the blank rows, filled all three, then reread to verify)

## Item results

The blind stems left the mapping from F2, F3, and F4 to the sheets unspecified. The table groups the answers I recorded before reveal by the component each sheet actually measures.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s06-A119-F2 | Line 17, array 16, circle 20, scatter 10. In conference I counted 18 around the flag and selected 11 squares from 20, leaving 9. | 17, 16, 20, 10. Count 18 once each and select 11, leaving 9. | FAIL | Every count matches. A child can count each object once and correctly write all four totals without knowing the teacher also needs a mark for each visit. |
| s06-A119-F3 | For panels A through I, I added 6, 1, 8, 3, 9, 2, 7, 4, 5 dots to ten. On the split sheet I grouped ten and found 4, 9, 2, 6, 1, 8, 5, 7, 3 more. The conference card shows nineteen. The ribbon equation is 10 + 6 = 16. | Compose and split each number from 11 through 19, name nineteen, and give 16 = 10 + 6 or 10 + 6 = 16 for the ribbons. | FAIL | The math matches. The equation key lists only forms with 10 first. The sample also gives the teacher conflicting instructions for a missing equation. |
| s06-A119-F4 | Seven, eight, nine, ten, eleven, twelve. | Seven through twelve, starting at seven. | PASS | The child hears the start and stop numbers and supplies the count independently. The six spoken numbers match in order. |

## Blocking faults

1. **F3, missing work can receive a performance judgment.** `data/plans/math-kindergarten/items.csv` line 1124, `samples`, and `courses/math-kindergarten/u06-4/teacher-key.md` line 518 say to mark a missing equation “not yet seen.” The same key, line 520, says missing evidence stays pending. Keep the shown example. Replace the rest of the sample with “Not yet seen: The child says one object replaces ten visible ones (F). If the revised equation is missing, keep the equation component pending. Record any observed drawing or decomposition separately.”
2. **F3, a correct equation falls outside the two listed forms.** `courses/math-kindergarten/u06-3/equation-114.md` line 14 asks for an equation for the pictured parts. A child who writes `6 + 10 = 16` has correctly represented both groups. In `data/plans/math-kindergarten/items.csv` line 1124, `answer`, and `courses/math-kindergarten/u06-4/teacher-key.md` line 514, replace the sentence beginning “Retained day 114” with “Use the revised day 114 ribbon equation as independent evidence. Accept an equation that correctly relates the pictured groups of 10 and 6 to the total of 16. Either addend may come first, and the total may appear on either side of the equals sign.” Use the same acceptance rule for the source equation in `courses/math-kindergarten/u06-3/teacher-key.md` line 806.
3. **F2, the paper prompt omits the tracking instruction.** `courses/math-kindergarten/u06-4/d117.md` line 34 tells the teacher to read the shared stem once. Line 38 requires children to mark visits and record quantities. The child hears only “Show how many in this panel.” In `courses/math-kindergarten/u06-4/counting-117.md` line 13, replace the shared stem with “Put a mark on each thing as you count it. Then write or tell how many there are.” This gives the teacher the required evidence and leaves the child free to choose a counting route.

## Small faults

`courses/math-kindergarten/u06-4/teen-split-116.md` uses “further ones.” “Show ten ones and how many more ones” is easier to say to a kindergartner and preserves the task.

## Refused by keyread

None.

## Held back

None. The reveal listed no held-back pages.

## Not checked

No completed child papers, revision history, or oral observations were supplied. I checked the expected responses and teacher directions. No individual child's performance was scored. Items outside the three assigned records were not audited.
