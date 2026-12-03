<!-- Added 2026-12-03 by the lead. Codex blind key re-read (keyread.py pack --ids, view and reveal on the owner's PC, worktree of lead/sg2-reread; run science-grade-2-u02-20261202-1). The reader's report follows the lead's calls unchanged. -->

# Science grade 2, unit 2: Codex blind key re-read

## Lead calls

**To record with `keyread.py accept` (1):** X26e.

**Real, fixed (stem), to re-read:** X18 (the spoken line narrated the water through the gaps, which step 2 scores; the picture now carries it alone), E7, E8, E10 (the stems read out the bar values the items score; the child now reads the bars).

Small faults are left for the next edit.

## Reader's report

STATUS: DONE
Run: science-grade-2-u02-20261202-1
Course: science-grade-2  Unit: 2

## Opened before reveal

The pack command created the run and showed zero course pages. In order, I opened:

1. `_scratch/keyread/science-grade-2-u02-20261202-1/packet.md`
2. `python -X utf8 scripts/keyread.py view science-grade-2-u02-20261202-1 courses/science-grade-2/u02-2/cards-exits-16-20.md --for s02-X18`
3. `python -X utf8 scripts/keyread.py view science-grade-2-u02-20261202-1 courses/science-grade-2/u02-3/retry-packet-day26.md --for s02-X26e`
4. `python -X utf8 scripts/keyread.py view science-grade-2-u02-20261202-1 courses/science-grade-2/u02-3/packet-day25.md --for s02-E7,s02-E8,s02-E10`
5. `_scratch/keyread/science-grade-2-u02-20261202-1/answers.csv`, read blank and filled with all five answers and methods before reveal.

| item | my answer | key | PASS or FAIL | why |
| --- | --- | --- | --- | --- |
| s02-X18 | Plug the bottom gaps with more sticks. I point to the water arrows going through those gaps. | Close the bottom gaps and identify the water running through them. | FAIL | The child still proposes a change, but the spoken stem names the exact picture detail earned by the second scoring step. See `cards-exits-16-20.md` line 35 and `items.csv` line 53. |
| s02-X26e | Y let more soil blow away the first time. Y lost 5 cm and X lost 2 cm. | Y loses more than X in the first run, 5 against 2. | PASS | The child selects the first value from each pair and decides what those values mean. Both barriers meet the 6 cm limit on that run, so Y's weakness is relative to X. |
| s02-E7 | P kept more soil in place the first time. It lost 1 cm and Q lost 4 cm. | P lost only 1 cm on the first run, less than Q. | FAIL | The spoken stem supplies P's 1 cm loss. A child can say "P lost only 1" and satisfy the scoring step without reading either bar. See `items.csv` line 70. |
| s02-E8 | P lost 7 cm on its second run, 2 cm over the 5 cm limit. | P's second-run loss of 7 cm exceeds the limit of 5 cm. | FAIL | A child can repeat the two facts in the spoken stem word for word in substance and match the accepted sample, "In the second run P lost 7 and the limit is 5." See `items.csv` line 71. |
| s02-E10 | Q kept less soil in place the first time. Q lost 4 cm and P lost 1 cm. | Q lost more than P on the first run, 4 cm against 1 cm, a difference of 3 cm. | FAIL | The stem gives both first-run losses in the same order as the accepted sample. Adding "only" before P's number reproduces that sample. The numbers also cue E7 if both prompts are heard together. See `items.csv` line 73. |

## Blocking faults

All four keys agree with the records. The faults below occur in wording the child hears.

1. **s02-X18.** In `data/plans/science-grade-2/items.csv` line 53, replace the stem with "Look at the brush pile on the record card. What is one change you would make to keep more sand on the path? Point to what gave you that idea." Use the same words for the spoken script in `courses/science-grade-2/u02-2/cards-exits-16-20.md` line 35. The picture at line 33 supplies the evidence the child needs.
2. **s02-E7.** In `data/plans/science-grade-2/items.csv` line 70, replace the stem with "Look at the first-run bars for screens P and Q. What did P do well that time? Use a number from the bars to explain." Remove the spoken pair of values from E10 as specified below.
3. **s02-E8.** In `data/plans/science-grade-2/items.csv` line 71, replace the stem with "Look at P's second run and the limit in your packet. What did P do poorly that time? Use the two numbers to explain." Replace the correct sample with "P lost 7 centimeters. That is more than the 5 centimeters allowed." This sample demonstrates the comparison required by the scoring step.
4. **s02-E10.** In `data/plans/science-grade-2/items.csv` line 73, replace the stem with "Look at both first-run bars. What did Q do poorly compared with P that time? Use the numbers on the bars to explain."

## Small faults

- `courses/science-grade-2/u02-2/cards-exits-16-20.md` line 31 calls the day 18 design wood chips. Lines 33 and 35 both use a brush pile. Replace the heading with "## Day 18 exit card: brush pile".
- `courses/science-grade-2/u02-3/retry-packet-day26.md` line 28 says only "Wind bars". The water heading at line 20 identifies the unit and the order of the two runs. Use "## Wind bars (soil lost in centimeters, first run and second run)" so the wind section can be read on its own.

## Adult text seen (no answer)

Line numbers for course pages refer to the source files. The views omitted the file headers.

- Run `packet.md` lines 1 and 3 give reader directions. Lines 9-10, 12, 16-17, 19, 23-24, 26, 30-31, 33, 37-38 and 40 identify the day, check and spoken response path. Lines 11, 18, 25, 32 and 39 are the questions the child hears.
- `courses/science-grade-2/u02-2/cards-exits-16-20.md` lines 11 and 13 give printing, drawing, release and administration directions. Lines 15, 25, 31, 37 and 43 label the cards. Lines 17, 21, 27, 33, 39 and 45 describe the pictures. Lines 19, 23, 29, 35, 41, 47 and 49 give the words children hear or the choices they receive. The cue at line 35 is part of the child's spoken prompt.
- `courses/science-grade-2/u02-3/retry-packet-day26.md` line 11 gives retry, printing and administration directions. Lines 13 and 15-18 describe the four records children receive. Lines 20, 22-24, 26, 28, 30-31 and 33 give the bar headings, values and limits.
- `courses/science-grade-2/u02-3/packet-day25.md` line 11 gives reservation, printing and reading directions. Lines 13, 15, 17, 19-20, 22 and 24-29 give the child's problem, bar values and tasks.

## Refused by keyread

None. All three views opened.

## Held back

None. The reveal listed no held-back pages.

## Not checked

Other items, other unit pages and the physical printed cards. The three views supplied card descriptions, values and spoken directions.
