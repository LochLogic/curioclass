# Key read recheck 2: math-grade-2 unit 3, items s03-D, s03-L, s03-D-story, s03-F-D

Date: 2026-12-01. Reader: a fresh Claude agent that had not written, read, reviewed or fixed any part of this unit.
Brief followed: docs/pipeline/briefs/key-read.md, Part 1 and Part 2.

- Run: math-grade-2-u03-20261201-3
- Items: 4. Solved cold: 4 (s03-D, s03-L, s03-D-story, s03-F-D). Unsolved: 0. Exposed: 0.
- Result: fail. Two items carry a blocking fault (s03-D-story, s03-F-D).

## Exposure

None. No page shown before reveal printed an answer, and the packet held back no pages.

Project files opened before reveal: CLAUDE.md (given in the session), docs/pipeline/briefs/key-read.md, the run's
packet.md and answers.csv. Pages seen through `keyread.py view`: courses/math-grade-2/u03-4/closing-center.md
(`--for s03-D,s03-L,s03-D-story,s03-F-D`), and with `--for none`: u03-4/station-directions.md, u03-4/comparison-C.md,
u03-4/join-practice.md. None of the last three is used by these items. The helper folder was not needed and was not
created.

After reveal I read: reveal.md, AGENTS.md, rows s03-D, s03-L, s03-D-length, s03-L-story, s03-D-story, s03-F-D,
s03-F-L of data/plans/math-grade-2/items.csv, the matching rows of wrongs.csv, item-reads.csv rows for the three
sibling facets, the D, L, F and "General story evidence, day 57" parts of docs/courses/math-grade-2/u03-4.md,
the day 57 rows of docs/courses/math-grade-2/s03.md and materials.csv, and the two printed pages.

## Cold answers against the keys

- **s03-D (readings).** Cold: Reading A minus Reading B in centimeters, color the long track from where the other track
  ends. The page gives no lengths (physical tracks), so my number was open. The unit plan (u03-4.md line 38, s03.md
  line 103) and the key give 29 cm and 12 cm, measured with a checked centimeter ruler (materials.csv line 219). The
  picture's bars (70% and 29% wide) match 29 to 12. With those lengths my method gives readings 29 cm and 12 cm and a
  difference of 17 cm. Match. The key lets a teacher mark right and wrong readings: 29 and 12 right, 30 and 13 (C)
  wrong.
- **s03-L (equation).** Cold: 37 + 26 = ?, total 63 cm. Key: 37 + 26 = □, an addition with the unknown at the whole.
  Match.
- **s03-D-story (colored extra part).** Cold: I could not tell from the stem what "longer wording" meant and guessed the
  Equation box, though my answer also described coloring from where the other track ends. Key: scores only that the
  child colors just the extra length. My cold reading of "what is scored" differed because of the stem's wording
  (fault 3 below), not because of the key.
- **s03-F-D (calculation).** Cold: correct subtraction of the readings in My work, 29 minus 12 with the key's lengths,
  17 cm, with a visible strategy. Key: 17 cm, accuracy and strategy scored separately. Match in value.

## Faults

### 1. Blocking: s03-F-D scores a reading error a second time

- Item: s03-F-D (with s03-D, which scores the readings).
- What is wrong: the key is a fixed "17 cm" and the steps say "Score accuracy". The number subtracted comes from the
  child's own Reading A and Reading B, which s03-D already scores. A child who reads 28 cm and 12 cm and correctly
  works 28 − 12 = 16 has a right calculation, but a teacher following the key marks it wrong. The reading error is then
  counted in s03-D and again in s03-F-D. (Error C does not trigger this, since 30 − 13 is still 17, but any other
  misreading does.)
- File and line: data/plans/math-grade-2/items.csv line 252, steps column.
- Replacement steps: "Read the calculation in the My work box on the D page. Judge accuracy against the child's own
  Reading A and Reading B: with readings of 29 cm and 12 cm the difference is 17 cm. A correct difference of the
  child's own readings earns accuracy credit even if a reading is wrong; the readings are scored only in s03-D. Score
  accuracy and visible independent strategy separately. Print no extra prompt. Record the support given. Accept a
  clear drawing or a scribed label."
- Replacement answer: "17 cm with readings of 29 cm and 12 cm, or the correct difference of the child's own readings."
- Stage: data (item key), from the unit plan F row (u03-4.md, F, 57), which gives only the fixed value.

### 2. Blocking: error H is assigned to an item that cannot see it

- Item: s03-D-story (also touches s03-D-length, which was not in this run).
- What is wrong: s03-D-story's answer says "error H only in s03-D", and s03-D-length's answer says the same. But H
  (brackets the full longer track) is the wrong-answer row of s03-D-story (wrongs.csv line 205), and s03-D judges only
  the two readings, where H cannot show; s03-D's own wrong row is C. A teacher following the s03-D-story key could log
  H, or dock s03-D, for a coloring error, so right readings could be marked wrong and the error tally that routes
  repairs would be split.
- File and line: data/plans/math-grade-2/items.csv line 251, answer column.
- Replacement answer: "The child marks just the extra length of the longer track. The number is scored in s03-F-D,
  and error H only here."
- Same change for items.csv line 249 (s03-D-length), answer column: "29 − 12 = □ or 12 + □ = 29: the equation puts
  the unknown at the difference. Accuracy is scored in s03-F-D, and error H only in s03-D-story."
- Stage: data (item keys).

### 3. Small: s03-D-story stem names "longer wording", but the item scores the colored part

- The stem "Scored from the longer wording on the track picture" uses the unit plan's family name ("D supplies the
  longer wording for a difference"), while the steps score only the coloring. The steps are clear, so a teacher
  following them scores correctly; the stem misleads a reader into looking for words (it misled me cold).
- File and line: data/plans/math-grade-2/items.csv line 251, stem column.
- Replacement stem: "Scored from the colored extra part on the track picture. Write nothing here."
- Stage: data.

### 4. Small: the L page does not ask for a symbol for the unknown

- s03-L scores "an addition with the unknown naming the whole" (37 + 26 = □), and the unit plan says "write an unknown
  equation". The page box says only "Equation". A child who writes 37 + 26 = 63 has written a true addition for the
  join; whether that earns credit depends on the teacher. I am not sure this changes a score, since the class has used
  □ all unit, so I list it as small.
- File and line: courses/math-grade-2/u03-4/join-L.md line 15.
- Replacement: "How long is the joined strip? Write an equation with □ for the length you do not know."
- Or, in the key, items.csv line 234 steps: add "Accept 26 + 37 = □ and 37 + 26 = □ with 63 written in the box."
- Stage: page (section plan L row does not ask the page to name the symbol).

### 5. Small: Reading A and Reading B are not tied to a track

- tracks-D.md labels the bars "Long track" and "Other track" but the boxes "Reading A" and "Reading B". The key's
  sample puts the long track in A. A child may swap them; s03-D's steps judge "the two readings", so a teacher would
  most likely still accept them.
- File and line: courses/math-grade-2/u03-4/tracks-D.md line 18, the two box labels.
- Replacement labels: "Long track reading" and "Other track reading".
- Stage: page.

## Other checks

- No page children see prints an answer; reveal held back no page.
- Each item tests its day goal and code (2.MD.A.4 readings, 2.MD.B.5 equation, 2.OA.A.1 compare, 2.NBT.B.5
  calculation). Words and length suit grade 2.
- Apart from fault 1, no two facets score the same part: readings (s03-D), equation (s03-D-length), colored part
  (s03-D-story) and calculation (s03-F-D) are separate; on L, equation (s03-L), drawing (s03-L-story) and total
  (s03-F-L) are separate.
- The physical track lengths come from the unit plan and key (29 cm, 12 cm), as the job allowed. I did not measure
  real tracks.

## Own errors, unsolved, not checked, rules

- Own error: my cold reading of what s03-D-story scores (the Equation box) was wrong, caused by the stem (fault 3).
- Unsolved: none.
- Not checked: s03-D-length, s03-L-story and s03-F-L were not in this run (they hold marks from run
  math-grade-2-u03-20261201-2); fault 2 needs a change to s03-D-length's key text as well, which would send it back to
  a reader. Not checked: ledger reuse and sources (recheck, not a full read).
- Rules broken: none. No git, no record, settle or accept, no edits outside this report and the run files.
