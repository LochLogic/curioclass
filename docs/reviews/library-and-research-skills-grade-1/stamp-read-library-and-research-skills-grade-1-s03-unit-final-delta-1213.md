STATUS: PASS
RIPPLE: yes (section 3.1, u03-1.md: the assessment book is now *An Oriole's Nest Site*, the day 18 inquiry mini-books are named, the day 19 cover is read aloud to all, and the 20-minute and parallel-table timings are new; u03-1 already names *Robin Colors* / *Building a Cup*, so a delta check is enough)

Line read: delta unit:library-and-research-skills-grade-1:3

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/library-and-research-skills-grade-1/s03.md:41 | SOFT | "For full 45-second turns plan parallel staffed tables" is never defined: who needs 45-second turns (an access need?), and from where the extra adults come. The arithmetic holds: 6 x 45 + 27 = 297 s; 3 trios = 14.9 min within 17; 2 trios = 9.9 min within 13. | Optional: say it is the access path for children who need longer turns. |
| s03.md:47 | SOFT | The new prompt "Copy the book's title onto your note" drops the purpose ("so another reader can find the book") that days.csv names in its marking note. The look-fors are unchanged. | Optional: restore the purpose clause. |
| s03.md:15 | SOFT | The day 18 note goes "on a folding strip" where days.csv says a sticky note. This is a supply swap only. | None. |

The checks that found nothing wrong:
- Timings. Day 19 at 25 minutes = 3+1+17+1+3, with a trio at 3x15 + 3x10 + 27 = 102 s, and 10 trios = 17 min. That matches days.csv (about 1.7 min a group, about 17 min). At 20 minutes = 3+1+13+3, with 78 s a trio, which matches the scope-and-sequence shorter path (about 1.3 min a group, about 14 min). Day 18 is still 3+2+5+4+5+3+3 = 25.
- Facts. Oriole nests are hanging pouches with a top opening. Robins have a rusty red breast and a gray back, and build a cup of grass and twigs firmed with mud. Both are supported by the cited Audubon entry.
- The title change removes the giveaway "Hanging" from the cover, so the side-view finding is not cued.
- Error letters C and D are unchanged and still fit.

## Fixed and re-checked
None. No FIRM was found.

## For the layer above
None.

## For the layers below
- u03-1.md: the day 19 run (the cover read aloud during the directions minute, the 102-second and 78-second trio budgets) and the day 18 "open the new inquiry cover for the first time" should match.

## Checked / not checked
Checked:
- every changed hunk in context
- days.csv days 15 to 20
- the scope-and-sequence shorter path
- the timing sums
- the make list in field 10 against the newly named books

Not checked:
- unchanged lines
- the frame (no parent diff)
- the day files

<!-- read-kind delta -->

<!-- read-hashes {"unit:library-and-research-skills-grade-1:3": {"docs/courses/library-and-research-skills-grade-1/s03.md": "924316b5b446469b"}} -->
