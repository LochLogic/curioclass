# Key read recheck 1: math grade 2, unit 5 (2026-12-01)

Reader: a new Claude agent that had not seen this unit before. Brief: docs/pipeline/briefs/key-read.md, Parts 1 and 2.

- Run: math-grade-2-u05-20261201-2
- Items: 13 (s05-X80, s05-X84, s05-X85, s05-X86, s05-O-place, s05-O-b-place, s05-O-c-place, s05-O-d, s05-O-d-place, s05-H, s05-N, s05-N-name-sum, s05-N-end-sum)
- Solved cold: 12. Unsolved: 1 (s05-X80). Exposed: 0.
- Every solved answer matched its key in substance (s05-X84's "Trade" box read differently; see small fault 3).

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: docs/pipeline/briefs/key-read.md; the run's packet.md and answers.csv; the directions file _scratch/keyread/directions-math-grade-2-u05.md (inside the packet); and through `keyread.py view`: courses/math-grade-2/u05-2/covered-digit-card.md, unit-jump-review.md, exit-79.md, exit-81.md, counting-lines.md (all `--for none`, only to see whether exit 80 used them; none did), and courses/math-grade-2/u05-2/thousand-picture.md and name-and-sum-cards.md (`--for s05-N-end-sum,s05-N-name-sum,s05-N`, to see the unit's name and sum forms). The helper folder was not used.

After reveal: reveal.md, AGENTS.md, the front matter and panels of the seven printed pages, and the rows for these items in data/plans/math-grade-2/items.csv, wrongs.csv and materials.csv (searched by id only).

## Unsolved

**s05-X80.** The directions file gave the read-aloud cue as "Mika takes three jumps of five." That cue has no start or end number and does not fit the First digit / Tens / Last digit boxes, so the item could not be solved. After reveal, the page's own teacher_note (courses/math-grade-2/u05-2/exit-80.md line 7) reads a different clue: "Mika hid a three-digit number. The first and last digits match. The last is four ones. There are no tens." With that clue the answer is 404, which matches the key. The fault is in the job's directions file, not the item. **X80 needs another read with the right cue in its directions file.**

## Faults

### Blocking

1. **s05-N-end-sum: an end-tag misread is scored twice** (data stage, items.csv line 391, `steps`). The sum facet accepts only sums equal to 1000, so a child who reads the end tag wrong loses both the end-tag numeral item and this sum item. That scores the same part (reading the line) twice. The risk is real: on the line (courses/math-grade-2/u05-3/number-forms-check-n.md line 25), 0 and 900 get long endpoint-style ticks and 900 is labeled, but the true end at 1000 gets only a short, unlabeled tick, so a child can take 900 for the end.
   - Replace `steps` with: "Read the cue aloud; leave any target numeral or expanded input silent. Score the sum against the child's own end-tag numeral: credit any true sum of place values equal to it. Accept recognizable spelling, and in names, and explicit zero addends in sums."
   - Page (small, same line 25): give the end tick at x="586.0" the long form (`y1="48" y2="66"`) like the 0 tick, so the line's end is plain.

2. **s05-X80: stray words on the student page** (page stage, courses/math-grade-2/u05-2/exit-80.md line 25). `<p>invented for practice</p>` prints under the question. It means nothing to a child and could confuse one. Replace `<p>What number did Mika hide?</p><p>invented for practice</p>` with `<p>What number did Mika hide?</p>`. X80 is listed under `--unsolved`, not `--bad`, as the brief requires, but this fault needs fixing before X80's next read.

### Small

3. **s05-X84 and s05-X86: the "Trade" box is open to two readings** (page stage, courses/math-grade-2/u05-3/exit-84.md and exit-86.md, the `Trade` box in the panel). The question asks about *order*, so I took "Trade" to mean the cards trading places. The key wants the exchange of ten tens for a hundred. The unit uses "trade" for exchanges, so most children will likely read it the key's way, but a child who writes "they trade places" earns nothing for it. Suggested change: replace `>Trade</div>` with `>What did you trade?</div>` in both pages. My cold answer showed the regrouping in the method but put the order swap in the Trade box.
4. **s05-X86: wrong answer F asks for signs the page does not ask for** (data stage, wrongs.csv line 303). The table has Smallest / Middle / Largest boxes and no sign boxes, so "Writes 802 > 806 > 814" can only happen if a child adds signs nobody asked for. Suggested change: drop the row, or reword `shown` to "Writes 814, 806, 802 in the Smallest, Middle, Largest boxes." with note "Orders from largest to smallest."
5. **s05-O-b-place, s05-O-c-place, s05-O-d, s05-O-d-place: wrong answers with no error letter** (data stage, wrongs.csv lines 324, 326, 327, 328: the `error` column is empty). s05-O-place (line 322) codes the same kind of slip as E. Suggested change: set `error` to E on lines 324 and 326, and on lines 327 and 328 use the letter the course uses for a missed tie (the lead should choose it; I did not open the error list). These are separate tasks, not facets of one task, so sharing E is not double coding.
6. **s05-O-d-place: the packet showed no "printed on" page** (data or tool). Its stem prints at courses/math-grade-2/u05-3/comparison-check-o.md line 30, the same as its siblings, and its items.csv row (line 368) has the same shape as theirs. If the page link is missing, a later change to that page will not send this item back. The lead should check how the page link is found.
7. **comparison-check-o.md: the "Left places" / "Right places" boxes have no student-facing instruction** (page stage, lines 24, 26, 28, 30). The teacher_note (line 7) says to mark the place values in the printed numbers, so it is not clear what goes in the boxes. The key ("Mark the hundreds on both sides") works whichever way a child does it, so scoring is not at risk. Suggested change: below each such panel's question, add `<p>Mark the place in each number.</p>`.
8. **exit-85.md: the trays have no Hundreds / Tens / Ones labels**, unlike name-and-sum-cards.md. The pieces themselves show their value, so I solved it without them. I am noting this only for consistency; no change is needed.

## Matches checked as sets

- s05-O-place, s05-O-b-place, s05-O-c-place, s05-O-d-place (place marks) and s05-O-d (sign): each scores a different part. s05-O-d's steps score the sign on its own, apart from the place mark. No part is scored twice.
- s05-N and s05-N-name-sum: both come from the one spoken name "eight hundred fifty-two" (numeral 852, sum 800 + 50 + 2). They score different forms, and the wrong answers (15; 8 + 5 + 2) code different slips.
- s05-H: the steps score the unit explanation only (ten tens make one hundred). This matched my answer.

## Not checked, and rules

- Step 6 (reuse, sources, held passages) does not apply: this is a recheck, not a full read.
- Items scored together with these but not in the run (for example the end-tag numeral and name items, and s05-O, s05-O-b, s05-O-c) were not solved. I checked them only as far as faults 1 and 5 needed.
- Rule note: the brief says a fault you are unsure of is blocking, while this job said to list it as small with a reason. I followed the job. Faults 3 and 7 are small for that reason.
- No rule broken. No course, data or script file was edited. Git was not run.
