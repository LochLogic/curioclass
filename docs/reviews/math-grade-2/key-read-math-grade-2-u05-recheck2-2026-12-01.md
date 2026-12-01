# Key read recheck 2: math grade 2, unit 5 (2026-12-01)

- Run: math-grade-2-u05-20261201-3
- Items: 11 (s05-X80, s05-X82, s05-N, s05-N-name-sum, s05-N-silent-name, s05-N-silent-sum, s05-N-end, s05-N-end-name, s05-N-end-sum, s05-N-sum-numeral, s05-N-sum-name)
- Solved cold: 11 of 11. All 11 answers match the key.
- Reader: a new reader who had not written, read, reviewed or fixed any part of this unit.

## Exposure

Two items were exposed by student pages I viewed before reveal. In both cases I had already worked the answer out from the check page before I opened the sheet, but the answer was not yet saved, so I list them.

- s05-N-end: courses/math-grade-2/u05-3/silent-reading-cards-n.md, line 15, prints a "1000" card. I had already found 1000 from the number line (0 and 900 labeled, ten equal spaces).
- s05-N-silent-name: courses/math-grade-2/u05-3/name-match-n.md, line 15, offers "nine hundred four" as one of two choices. I had already named 904 cold.

This is not a fault in the unit: after reveal, the section plan (docs/courses/math-grade-2/u05-3.md, line 173) shows both sheets come after the written labels are saved (the oral read and the final name match), so children do not hold them while writing.

Files I opened before reveal: docs/pipeline/briefs/key-read.md; _scratch/keyread/directions-math-grade-2-u05.md; the run's packet.md, answers.csv and run.json (run.json holds only hashes, the item list and the directions); and through `view`: silent-reading-cards-n.md (linked to s05-N-silent-name, s05-N-silent-sum, s05-N-end, s05-N-end-name, s05-N-end-sum) and name-match-n.md (linked to s05-N-silent-name). After reveal those sheets turned out to be used by other items (s05-N-read, s05-N-read-endpoint, s05-N-match), so these links are extra but harmless. I wrote my save script in my session scratchpad; the helper folder was not needed.

## Answers compared

| Item | My answer | Key | Result |
|---|---|---|---|
| s05-X80 | 404 | 404 | match |
| s05-X82 | 896, 901, 906 | 896, 901, 906 | match |
| s05-N | 852 | 852 | match |
| s05-N-name-sum | 800 + 50 + 2 | 800 + 50 + 2 | match |
| s05-N-silent-name | nine hundred four | Nine hundred four | match |
| s05-N-silent-sum | 900 + 4 (also 900 + 0 + 4) | 900 + 4 or 900 + 0 + 4 | match |
| s05-N-end | 1000 | 1000 | match |
| s05-N-end-name | one thousand | One thousand | match |
| s05-N-end-sum | 1000 (or 900 + 100, or 1000 + 0 + 0 + 0) | 1000; accepts 1000 + 0 + 0 + 0 or 900 + 100 | match; my doubt about the form is settled by the key |
| s05-N-sum-numeral | 769 | 769 | match |
| s05-N-sum-name | seven hundred sixty-nine | Seven hundred sixty-nine | match |

## Faults

### Blocking

1. **s05-N-end-name: one end-tag misread is scored twice.** The end-name panel's cue is the "End tag" card, so the child names their own end-tag numeral. s05-N-end-sum already says to score against the child's own end-tag numeral "since s05-N-end scores the numeral", but s05-N-end-name has no such rule, and its wrong answer B "One hundred" is the same misread that s05-N-end codes as C "100". A child who writes 100 on the tag and correctly names it "one hundred" loses both facets for one error, and a teacher following the key marks the name wrong. Stage: data (and the key page built from it).
   - data/plans/math-grade-2/items.csv line 390, answer field: replace "One thousand." with "One thousand. If the child misread the end tag, score the name against the child's own end-tag numeral, since s05-N-end scores the numeral."
   - same row, steps field: replace "Read the cue aloud; leave any target numeral or expanded input silent. Accept" with "Read the cue aloud; leave any target numeral or expanded input silent. Score the name as the true name of the child's own end-tag numeral. Accept".
   - data/plans/math-grade-2/wrongs.csv line 350: replace "One hundred,,,B,Calls the thousand one hundred." with a name-only error, for example "One hundred thousand,,,B,Says a place word for each zero instead of reading the number." and change the second sample in items.csv line 390 from "One hundred" to "One hundred thousand".
   - courses/math-grade-2/u05-3/key-assessment.md line 234 then rebuilds to match (do not hand-edit if it is generated).

### Small

2. **Same misconception coded in two facets of one card.** Each pair below scores different parts (so this is by design for scoring), but the same misconception code is logged twice when one child makes one error across both boxes, which doubles it in any error tally. Small because no right answer is marked wrong. Lines in data/plans/math-grade-2/wrongs.csv:
   - 352 and 353: s05-N-sum-numeral "22" (D) and s05-N-sum-name "Twenty-two" (D). A child who adds face values and then names their own numeral is counted twice. Suggest adding to the s05-N-sum-name note: "Adds only the face values. Do not log D again if s05-N-sum-numeral already shows 22."
   - 347 and 348: s05-N-silent-name "Ninety-four" (C) and s05-N-silent-sum "90 + 4" (C). Suggest the same "do not log again" note on line 348.
   - 345 and 346: s05-N "15" (D) and s05-N-name-sum "8 + 5 + 2" (D). Both come from the spoken name, not from each other, so this is the least concern; same note optional.
   Stage: data. I am not sure the project counts misconceptions per child or per item, which is why this is small.
3. **Unclear scoring words in every N item.** data/plans/math-grade-2/items.csv rows for s05-N through s05-N-sum-name (steps field; key-assessment.md lines 204 to 252): "Accept recognizable spelling, and in names, and explicit zero addends in sums." reads as a broken list. Replace with: "Accept recognizable spelling, the word \"and\" in names, and explicit zero addends in sums." Stage: data.
4. **s05-X80 sample does not match the page.** data/plans/math-grade-2/items.csv line 340, samples field: "Fills the covered label with 404." The page has First digit, Tens and Last digit cards and a Number box, no covered label. Replace with "Writes 404 in the Number box." Stage: data.

## Checks per set

- s05-X80: the read-aloud clue fixes 404 uniquely; the printed boxes ask for each digit and the number; only the number is scored. Fits 2.NBT.A.1 and the day goal.
- s05-X82: three equal jumps labeled 5 from 891 crossing 900; three flag boxes; one answer. Wrong answers are real and cannot earn credit. Fits 2.NBT.A.2.
- Check N: four input forms, each facet scores one output form. The spoken name and the printed sum keep targets silent. The end-sum key already avoids double scoring; end-name does not (fault 1). Every scoring step rests on a written box that is kept. Words and length suit grade 2. The sheets shown to children during writing do not print a target.

## What I did not check, my errors, rules

- Not checked: the oral items s05-N-read, s05-N-read-endpoint and s05-N-match (not in this run); unit-plan rule 4 and source rows (recheck, not a full read); page build output in a browser.
- Own errors: none in answers. I opened run.json in the run folder before reveal; it held no answers.
- Unsolved: none. Rules broken: none that I know of.
