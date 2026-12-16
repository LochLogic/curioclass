# Key read: math-grade-1 unit 4 (round 1, all items)

- Run: math-grade-1-u04-20261214-1
- Reader: Claude (Opus 5.5), a cold reader who never wrote, read, reviewed or fixed any part of this unit.
- Items: 54. Solved cold: 54. Unsolved: 0. Exposed: none.
- Directions file: _scratch/keyread/directions-math-grade-1-u04.md (shown inside the packet). Open points from the lead: none.

## Exposure

None. No answer was seen before reveal.

Files opened before reveal: the job file (/tmp/m1/key2-u4.md), docs/pipeline/briefs/key-read.md, the run's packet.md,
answers.csv, and courses/math-grade-1/u04-5/packet-mental.md through `keyread.py view ... --for
s04-A89more,s04-A89less,s04-A90more,s04-A90less,s04-A91more,s04-A91less`. The packet named no PNG pictures; every
picture was text art in the packet. Helper script: _scratch/l87/tmp/math-grade-1-read-u4/save_answers.py.

Files opened after reveal: reveal.md, AGENTS.md, courses/math-grade-1/u04-4/d082.md, courses/math-grade-1/u04-4/d083.md,
courses/math-grade-1/u04-5/d088.md, and three `ledger.py show math --before math-grade-1` filters (terms "tag",
"ticket strip", "torn").

## Result of the compare

All 54 of my answers match the keys in value. Counts I made from the printed pictures and that the keys confirm:
X69 70, X70 90, X74 43, X76 82, X77 59, X78a 74, X84 groups 46, 81, 81, 69, X86 33 and 37, X88 given 72 with choices
72, 62, 27, X89 56 and 55, X91b 49, A89unit 10 loose squares. Every listed wrong answer is a real error path and
none of them can earn credit. No page was held back, and none was shown as a choice page.

## Faults

### Blocking

1. **s04-X83b (and the same wording for s04-X83a): what to ring is never said to the child in words.** The spoken
   stems are "What does the first sign say?" and "What does the next sign say?". The exit sheet prints only the two
   cards and two empty rings under each, with no words. d083 tells the teacher, in narration, that children "ring the
   side the sign calls greater", but the only line the teacher actually says aloud is, for X83b, "Ring what the sign
   says, even if the sign is wrong." For 38 < 34 the sign says "38 is less than 34"; a child who rings 38 because it is
   the number the sign talks about has done what was said, yet d083 and the key score "38 ringed" as error D. So the
   key can mark a right reading wrong (blocking bar: a right answer marked wrong, and the child cannot tell the task
   from what is printed or said).
   - Change: in d083's Exit ticket step, give the teacher a quoted line for both parts: "Ring the number the sign says
     is greater." For X83b keep "even if the sign is wrong" after it. Print the same short line on exit-83.md under
     each card ("Ring the number the sign says is greater."). Keep the key as it is.
   - Stage: day page and exit page (section plan if the Shape line there carries the same narration).
   - X83a: the same gap, but a child reading "63 is greater than 58" will almost always ring 63, so I list X83a as
     small; the one fix covers both.

2. **s04-X88: the scored exchange trace is not asked for.** The key requires "Account for the ten traded singles and
   their new ten-stick" and its steps say "require the exchange trace". The spoken and printed stem is only "Which
   picture holds just as many?". d088 says, in narration only, that "children mark one picture and ring the ten loose
   ones in the first picture"; it gives no quoted words for the teacher, and the sheet prints no such direction. A
   child who marks the right picture (72) but rings nothing could be scored short.
   - Change: either quote the instruction in d088 ("Mark the picture that holds just as many. Then ring ten loose
     ones in the first picture.") and print "Ring ten loose ones." under the given picture on exit-88.md, or drop the
     trace from the key so the marked picture alone earns full credit.
   - Stage: day page and exit page, or data (key row) if the trace is dropped.

### Small

3. **s04-X82: a "Comparison ____" line is printed on day 82, before signs and the word "comparison" are taught**
   (d082: "Words only, no signs"; d083 introduces "comparison" and < >). The key scores "52 circled or marked", which
   the child can do, so it does not block; but the line invites an answer form the child has not met and the key does
   not say how a written line is scored. Change: replace the line on exit-82.md with "Greater ____", or add to the key
   that 52 written on the line counts as marked. Stage: page.
4. **s04-X84b wrong answer A** describes one side only ("counts the eight sticks on the left as eight ones"). On the
   printed strip the middle pair is a column grid (left, 8 columns of ten and 1) and 8 rows of ten and 1 (right);
   the same error on the other side gives ">" not "<". Change: add the row "> in the middle box (counts the eight
   rows on the right as eight ones)". Stage: data.
5. **s04-A89unit:** the key asks the child to circle the 10 loose squares, draw a ten-stick and label both, but the
   stem only asks "What trade can you draw for the loose squares?" with the line "____ = ____". The line covers the
   label; circling is not asked. Change: let the key accept a drawn ten-stick with 10 = 10 (or 10 ones = 1 ten) without
   a circle, or add "Ring the ten loose squares" to the read prompt. Stage: data or page.

No other faults. The grade 1 wording, item length and day goals fit each item; each item tests its day's goal.

## Step 6 (full read)

- Rule 4 reuse: ledger filters for "ticket strip" and "torn" found only this unit's own planned rows (E73 and the
  torn seventeen record) and unrelated kindergarten cases (a torn 9 tag, an eighteen-piece record). The "tag" filter
  matched too widely to be useful. No reused case, story or picture found. Number reuse across items inside the unit
  (for example 67 in X80a and X80b by design) is not cross-course reuse.
- Sources: every item rests on whole-number arithmetic only; no outside fact needs a source row. No sources opened.
- Held cases on day pages: no page was held. In d082, d083 and d088 the practice numbers (25/32, 50, 75/71, 86/89,
  50/44, 75, 91) differ from the exit cases. I did not open the other day pages, so this check is partial.

## My own errors, what I did not check, rules

- No own errors against the keys.
- Not checked: day pages other than d082, d083 and d088; the section plans; whether each "invented" picture renders
  as its text art suggests in the printed PDF (browser check if the lead wants it).
- Rule note: I read the job file with `cat` before the reading rules took effect; every project file was opened with
  the Read tool or `keyread.py view`.
