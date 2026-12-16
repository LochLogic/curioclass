# Key read, context delta: math-grade-1 unit 3, 2026-12-14

Reader: Claude (fresh reader; did not write or read this unit before this job).

- Command: `python -X utf8 scripts/keyread.py ctx list math-grade-1 3` listed one page.
- Diff: none given. The tool printed "read at: not found: read the whole page", so I read the whole page as it
  stands now. To know what the blind read saw, I used that read's own packet and directions
  (_scratch/keyread/math-grade-1-u03-20261214-1/packet.md, lines 419 to 446, and the run's day 67 block), which give the
  stems as they were read. I compared them with the page today. I ran no git.
- Verdicts: (a) prints or says the answer or a giveaway before the child answers; (b) changes what the child is shown
  or told for that item; (c) leaves the item exactly as read. Only (c) settles.

## courses/math-grade-1/u03-6/three-group-story.md

Context items: s03-S67, s03-P67-removal. Edited items: none.

### What changed since the read

| Ask | As read (packet) | Now (page line) |
|---|---|---|
| 1, S67 | "How many tiles in all? Draw the groups, then write the number in 5 + 6 + 5 = □." | Same (line 14) |
| 2, S67-story | "Tell a new story with five, six and five things and a question." | "Tell a new story with a question. One person puts five, six and five things together." (line 15) |
| 3, P67 | "Ring two groups that make ten." (no write line) | "Ring two groups that make ten. Then write ten plus the group that is left." (line 19), with a new write line (line 20) |
| 4, P67-removal | "Six square tiles go back in the box. How many tiles are left? Write the number." | Same (lines 21 to 22) |

The teacher's spoken intro (frontmatter line 7: five round, six square, five triangle tiles) and the order of the asks
are as read.

### s03-S67: verdict (c)

Item row: stem as above, answer "16, with all three groups drawn", read first, on its own, four minutes. Its stem,
equation and box (lines 13 to 14) are as read, and it is still asked first. Nothing new on the page prints or says 16:
the new words in ask 2 repeat only 5, 6 and 5 (line 15), and the new words in ask 3 (line 19, "Then write ten plus the
group that is left") give no number. The make-ten hint printed further down the sheet ("Ring two groups that make
ten") was already there when the item was read, so the child is shown nothing new that bears on 16.

### s03-P67-removal: verdict (b)

Item row: stem "Six square tiles go back in the box. How many tiles are left? Write the number.", answer "10, since
10 + 6 = 16", read last, after P67. Its own text is as read, but what the child is told just before it has changed. As
read, ask 3 asked only that the two fives be ringed. Now line 19 tells the child to "write ten plus the group that is
left", on a new write line (line 20), so the child writes "10 + 6" moments before being asked to take the six squares
away. The answer, 10, then sits on the child's own sheet as the part that is not the six. The page does not print the
answer itself, so this is not (a), but the item is no longer answered in the context that was blind-read: the new ask
3 sets up the removal much more closely. It needs a blind reread.

### Page result

Not settled: s03-P67-removal is (b). s03-S67 is (c) but cannot be settled alone, since the page settles as a whole.
Suggested next step: reopen s03-P67-removal (and with it s03-S67 if the lead prefers to clear the page in one go) for a
blind reread with the page as it now stands.

## Commands run

- `keyread.py ctx list math-grade-1 3` (read only).
- No `ctx settle` was run: no page had all of its context items at (c).
