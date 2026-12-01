# Key read: math grade 2, unit 5 (named items), 2026-12-01

Brief: docs/pipeline/briefs/key-read.md, Parts 1 and 2. Reader: a fresh Claude agent that had never seen this unit.

- Run: math-grade-2-u05-20261201-1
- Items: 68 (named list: s05-X74 to s05-X88, s05-F, s05-M, s05-O, s05-C, s05-H, s05-W, s05-P, s05-N, s05-L sets)
- Solved cold: 65. Unsolved: 3 (s05-X80, s05-N, s05-N-name-sum). Exposed: none.
- Matches with the key: 64 of the 65 solved items. One mismatch: s05-N-end-sum (see B6).

## Exposure

None. No page I opened before reveal showed a key, a sample or a wrong answer.

Project files opened before reveal: docs/pipeline/briefs/key-read.md; the run's packet.md and answers.csv; through
`keyread.py view` only: courses/math-grade-2/u05-2/covered-digit-card.md, name-and-sum-cards.md, thousand-picture.md,
reference-lines.md; courses/math-grade-2/u05-3/oral-cue-cards.md, oral-roster.md, silent-reading-cards-n.md,
link-check-card.md, revision-sheet.md, comparison-cards.md, order-cards.md, mental-practice-arrows.md,
collection-practice-picture.md. Links made with `--for`: silent-reading-cards-n.md (s05-N-read, s05-N-read-endpoint),
oral-roster.md (the four s05-C-oral items), oral-cue-cards.md (the four s05-C-oral items, s05-N, s05-N-name-sum).
Helper files (SVG text dumps, my answer script) are in _scratch/l87/tmp/math-grade-2-read-u5-r1/. No renderer was
available, so I read every picture by counting its SVG shapes (rects, grid lines, ticks, labels).

After reveal I opened AGENTS.md, the file names in courses/math-grade-2/u05-2/ and u05-3/, the `teacher_note`
lines of the unit 5 check and exit pages, and single rows of data/plans/math-grade-2/items.csv and wrongs.csv.

## Unsolved items and why

- s05-X80: the exit card prints only "First digit", "Tens", "Last digit"; the clue is spoken. It sits in the
  `teacher_note` of courses/math-grade-2/u05-2/exit-80.md line 7, which the packet does not show. With that clue the
  key (404) is right.
- s05-N, s05-N-name-sum: the card says "Name read aloud"; the name (eight hundred fifty-two) is only in the
  `teacher_note` of courses/math-grade-2/u05-3/number-forms-check-n.md line 7. With it the keys (852; 800 + 50 + 2) are right.

These items are not key faults. The packet leaves out the page front matter, so a lead re-running them needs a
`--directions` file that gives these spoken cues.

## Blocking faults

**B1. s05-O-place, s05-O-b-place, s05-O-c-place, s05-O-d-place, s05-O-d: errors coded twice, or coded on work nobody asked for** (data stage, wrongs.csv).
The place facets code sign errors, and a sign error shows only in the sign box of the paired sign facet. That puts one
error into two facets. s05-O-d codes an "explaining" error, but its panel asks only for a sign.
- data/plans/math-grade-2/wrongs.csv line 322 (s05-O-place, E): replace with
  `s05-O-place,Marks the tens as deciding because 9 tens exceed 0 tens.,,,E,Compares tens before unequal hundreds.`
- line 323 (s05-O-place, F): delete. Sign reversal belongs only to s05-O.
- line 325 (s05-O-b-place, F): replace with
  `s05-O-b-place,Marks the ones as deciding because 4 ones exceed 1 one.,,,E,Compares a lower place before the first differing place.`
- line 327 (s05-O-c-place, F): replace with
  `s05-O-c-place,Marks the tens as deciding.,,,E,Marks a tied place instead of the first differing place.`
- line 328 (s05-O-d, B): delete. The sign panel asks for no explanation.
- line 329 (s05-O-d-place): change the shown text to `Marks only the hundreds as matching.` and keep it only if
  wrongs.csv has a fitting letter. Otherwise delete it.
The samples column in items.csv lines 362, 364, 366, 368 repeats these sign errors as wrong samples. Change them to
match.

**B2. s05-X84: the task does not say which number gets the ten** (page stage).
In courses/math-grade-2/u05-3/exit-84.md line 25, the card `+10 → □` stands alone. A child who adds the ten to 902 gets
895 < 912, which is a fair reading, and the key would mark it wrong. Replace the two cards `895` and `+10 → □` with the
single card `895 +10 → □`, as exit-86 does.

**B3. s05-X86: the row has five boxes for three cards** (page stage).
In courses/math-grade-2/u05-3/exit-86.md line 25, the table has the headers Smallest, three blanks and Largest, with 5 □
per row, but there are only 3 numbers. That can confuse a child. Change the header to
`<th scope="col">Smallest</th><th scope="col">Middle</th><th scope="col">Largest</th>` and use 3 □ per row.

**B4. s05-X85: the key scores marks that the child is never asked to make** (page stage).
The key (items.csv line 345) needs "six hundreds and the 5 in 589 marked" and "visible evidence of the first different
place". The printed cue and the note (exit-85.md line 7, "Read the cue aloud.") never ask for it. Change line 7 to:
`teacher_note: Read Mark the place that decides the sign, then the printed cue. Each child makes their own paper marks.`

**B5. s05-H: the key needs a grouping that the child is not asked for and that is already printed** (data stage).
The answer at items.csv line 381 says "enclose both shelves together", and its steps say "Look for one group spanning
both shelves". The picture already brackets both shelves into one tag, and the cue asks only how the child knows the
name. Change the answer to `Ten tens make one hundred: 4 strips and 6 strips are ten strips of ten.` Change the steps to
`Look for a unit explanation (each strip is ten; ten tens make one hundred) in marks, labels or dictation.`

**B6. s05-N-end-sum: a second right answer would be marked wrong** (data stage).
The cue "What sum goes on the end tag?" gets the key "1000; accept 1000 + 0 + 0 + 0" (items.csv line 391). I answered
900 + 100, a true sum that the 0 to 1000 line invites, and the key would mark it wrong. Also, "1000" alone is not a sum.
Either change the cue on number-forms-check-n.md to `What place-value sum goes on the end tag?`, or change the answer
to `1000 + 0 + 0 + 0 or 1000; also accept 900 + 100 or ten hundreds as a correct sum.`

## Small faults

- S1. s05-M with s05-M-units, s05-M-b with s05-M-b-units (code G), and s05-M-c and s05-M-d with their -units items
  (code H) code the same misconception. The evidence is separate (the first answer, then an explanation given after
  the panel is reopened), so this does not count one piece of work twice. At wrongs.csv lines 316 to 319 the shown text
  repeats the note word for word. Suggest the shown text `Explains 397 + 10 as 3 hundreds 0 tens 7 ones.` (and the
  same for the others), and add to each -units steps: `Code from the explanation only, not from the first answer.`
- S2. 904 is used in s05-N-silent-name, s05-N-silent-sum, s05-N-match and s05-N-read. s05-N-match and
  s05-N-silent-name both score the number name of 904, and each codes C. These are separate pieces of work, and
  name-match is given only after the others are saved, so nothing is given away. It still measures the same thing
  twice. Suggest a different numeral with an empty tens place in name-match-n.md (after a ledger check).
- S3. The words "invented for practice" are printed on student pages exit-80.md, exit-82.md, exit-88.md and on the
  end check counting-check-c.md. Move them to the front matter.
- S4. The packet lists no "printed on" page for s05-O and s05-O-d-place, though both print on comparison-check-o.md.
  The page link is missing from the item data, so a later page change would not send these back.
- S5. On comparison-check-o.md the boxes "Left places" and "Right places" do not say what to write. The teacher note
  covers it. Suggest the single box `Place that decides`.
- S6. My answer to s05-X84 assumed that 895 gets the ten. It matches the key, but only by assumption (see B2).

## Checked and sound

The keys match my cold answers for s05-X74 to s05-X79-sum, X81 to X83, X86 to X88 (amounts and order), all four
s05-F, all eight s05-M, all s05-O signs, places and line positions, all s05-C items, s05-W, s05-P, s05-P-draw,
s05-N-silent-name, s05-N-silent-sum, s05-N-end, s05-N-end-name, s05-N-sum-numeral, s05-N-sum-name, s05-N-match,
s05-N-read, s05-N-read-endpoint and the three s05-L items. The s05-X83 circle is told in its teacher note. The
listed wrong answers are wrong, and the samples agree with the keys. No page that reveal says was withheld exists
(none).

## Not checked, rules

- This is a named-item read, not a full read, so the step 6 checks were not run (ledger reuse, source rows, held
  passages).
- I did not open the day plans, the openers or the key pages. Teacher notes were enough to settle each difference.
- I did not render the pictures. I read them from the SVG source.
- No rule broken. I ran no git, no record, settle or accept, and edited nothing outside my helper folder, the run
  files and this report.
