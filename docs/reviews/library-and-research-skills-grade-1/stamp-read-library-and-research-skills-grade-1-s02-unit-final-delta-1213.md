STATUS: PASS
RIPPLE: yes (section 2.1, u02-1.md: day 11 items 1, 3 and 4 were reworded and reordered, with the privacy first answer now taken before the stop cases; u02-1 line 19/30 already follows the new order, so a delta check is enough)

Line read: delta unit:library-and-research-skills-grade-1:2

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/library-and-research-skills-grade-1/s02.md:41 | SOFT | The 25-minute path captures the item 4 "first answer" twice: orally during the book work, and on the folded one-minute slip. It is unclear which one is "first" for scoring (line 49, "Score both categories from the first answer only"). | Optional: name the folded slip (or a private oral answer given in its place) as the scored first answer. |
| s02.md:41 | SOFT | Sequencing: the privacy first answer is now taken before the stop cases. days.csv lists the stop steps, "and a whisper walk on what we never type". The walk itself still comes after the cases, so this does not contradict; the reorder only stops the name pop-up from cueing the answer. | None. |
| s02.md:49 | SOFT | "Other private details may be sound advice" reads oddly next to the scoring rule. | Optional: "Other private details are good advice but do not replace either category." |

The checks that found nothing wrong:
- Timings. 25 = 3+7+2+1+4+5+3. 20 = 3+1+7+2+4+3. The walk is 30 x 10 s = 5 min, which matches days.csv (about 10 s a child, about 5 min) and the scope-and-sequence shorter path (walk during the sheet work).
- Item 1 key. "Seeds forming" 7. "Planting seeds" is a topic-match distractor (A) and "Seeds forming" with 6 is a line-tracking miss (B). Both match the error register.
- Item 2 fact (seeds inside pods). It is supported by the cited bean bulletin.
- Item 3 stop sequence. It matches days.csv ("close it, tell the adult, no blame").
- Section 7 (three-level marking). It fits days.csv.

## Fixed and re-checked
None. No FIRM was found.

## For the layer above
None.

## For the layers below
- u02-1.md: confirm that the day 11 run order and minutes follow line 41: the slip in 1 minute after the frame, the cases after the folded slips, and the 5-minute walk to confirm. Confirm too that no privacy tag shows before the slip.

## Checked / not checked
Checked:
- every changed hunk in context
- days.csv days 7 to 12
- the scope-and-sequence shorter path
- the error register letters A to F against the new items
- the timing sums

Not checked:
- unchanged lines
- the frame (no parent diff)
- the day files

<!-- read-kind delta -->

<!-- read-hashes {"unit:library-and-research-skills-grade-1:2": {"docs/courses/library-and-research-skills-grade-1/s02.md": "3983b2e2c9e697af"}} -->
