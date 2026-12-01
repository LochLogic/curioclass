# Key read recheck: math grade 2, unit 3 (2026-12-01)

Run: math-grade-2-u03-20261201-2. Brief: docs/pipeline/briefs/key-read.md, Parts 1 and 2 (recheck, so step 6 was not done).
Items: 7 (s03-D, s03-L, s03-D-length, s03-L-story, s03-D-story, s03-F-D, s03-F-L).

Solved cold: 7. The three L items were solved in full (37 + 26 = 63 cm). The four D items were solved as a method
(measure both tracks, Reading A minus Reading B), because tracks-D.md gives no lengths: the child measures real
cardboard tracks. After reveal I used the lengths the key states (29 cm and 12 cm, also in docs/courses/math-grade-2/s03.md
day 57: "Prepare 29-centimeter and 12-centimeter tracks"). With those, my method gives 29 - 12 = 17 cm, which matches
the key. A teacher who prepares the tracks as the plan says can mark the number right or wrong from the key. The page
picture (bars 70% and 29% wide) is in proportion to 29 and 12 and shows no numbers.

Unsolved: none.

## Exposure

None. Project files opened before reveal: docs/pipeline/briefs/key-read.md, the run's packet.md and answers.csv, and
through `keyread.py view`: u03-4/closing-center.md, station-directions.md, join-practice.md, comparison-C.md, exit-54.md
(all `--for none`), tracks-D.md (`--for s03-D,s03-D-length,s03-D-story,s03-F-D`) and join-L.md
(`--for s03-L,s03-L-story,s03-F-L`). None of them printed an answer to these items. No helper folder was used.

After reveal I opened reveal.md, AGENTS.md, the front matter of tracks-D.md and join-L.md, grep lines of
key-closing.md, the s03-D and day 57 lines of docs/courses/math-grade-2/u03-4.md and s03.md, and the matching rows of
data/plans/math-grade-2/items.csv and wrongs.csv.

## Blocking faults

### 1. s03-D-story (and the excess step of s03-D): the child is never asked to mark the extra length
- What is wrong: s03-D-story is judged "only that the D drawing marks just the extra length of the longer track", and
  s03-D's steps say "mark the labeled excess". tracks-D.md asks only "How much longer is this track than the other?"
  and gives boxes for Reading A, Reading B, Equation and My work. Nothing on the page or in its teacher_note tells the
  child to mark anything on the picture, and the key says "Print no extra prompt". A child who measures 29 and 12,
  writes 29 - 12 = 17 and stops has answered the question fully and would lose s03-D-story. The stem "Scored from the
  longer wording on the track picture" also names wording, not a mark, so a teacher may look for a sentence (I did).
- Stage: page (and section plan u03-4.md line 38, which says children "mark the excess on the picture" with no cue).
- Change: courses/math-grade-2/u03-4/tracks-D.md line 15, replace "How much longer is this track than the other?"
  with "How much longer is the long track than the other track? Color the extra part on the long track." and in
  items.csv row s03-D-story (line 251) replace the stem with "Scored from the extra part marked on the track picture.
  Write nothing here." If the lead wants no printed prompt, instead add to the tracks-D.md teacher_note (line 7):
  "Say: Show the extra part on the long track picture."

### 2. Error H and the excess mark are scored in two or three D items
- What is wrong: bracketing the whole longer track and reporting 29 is scored as H in s03-D (wrongs.csv line 187), as H
  in s03-D-story (wrongs.csv line 206), and as the wrong sample "Reports 29 without using the other length" in s03-F-D
  (items.csv line 252). s03-D-length and s03-D-story both say "error H only in s03-D", which the other rows contradict.
  The excess mark is also judged in both s03-D ("mark the labeled excess") and s03-D-story. One error can cost a
  child three marks.
- Stage: data (items.csv and wrongs.csv).
- Change: items.csv line 233 (s03-D) steps, replace "Measure both tracks, mark the labeled excess and place the square
  in an equivalent missing-length equation." with "Judge the two readings, 29 cm and 12 cm, and that the answer names
  the difference in centimeters. The mark is scored in s03-D-story, the equation in s03-D-length and the calculation in
  s03-F-D." Delete wrongs.csv line 206 (s03-D-story, H) or recode it so H is logged on s03-D only. In items.csv line
  252 (s03-F-D) replace the sample "Reports 29 without using the other length." with "Takes away only the 2 ones and
  writes 27."

### 3. s03-L and s03-F-L both score the total; s03-L and s03-L-story both score the drawing
- What is wrong: s03-L has value 63 and steps "Show the joined total across both nonoverlapping parts", while s03-F-L
  scores 63 cm with error M (53 cm) and s03-L-story judges "only the L drawing: both parts placed end to end". A child
  who writes 53 loses s03-L and s03-F-L; a child who draws the parts side by side loses s03-L and s03-L-story.
- Stage: data (items.csv line 234; key-closing.md line 16 is generated from it).
- Change: items.csv line 234 (s03-L) steps, replace "Show the joined total across both nonoverlapping parts and use an
  equivalent equation with the unknown naming the whole." with "Judge only the equation: an equivalent equation with
  the unknown naming the whole, in centimeters. The drawing is scored in s03-L-story and the total in s03-F-L." Same
  for s03-D-length's pattern, which already does this correctly.

## Small faults
- tracks-D.md line 15: "this track" depends on the teacher pointing, which only the section plan says (u03-4.md line
  38). Small because the picture labels "Long track". Change covered by fault 1, or add "Point to the long track." to
  the teacher_note.
- tracks-D.md: boxes "Reading A" and "Reading B" are not tied to a track. Change to "Long track reading" and "Other
  track reading".
- join-L.md: the "Joined picture" box is 38px tall, little room for a labeled drawing. Make it about 70px.
- s03-L-story asks for "the unknown marked at the whole"; a child who labels the whole 63 cm should also get credit.
  Change the steps to "with the whole marked by an unknown or its length".

## My own errors
- s03-D-length: I would have scored the difference and unit; the key scores only where the unknown sits. The key is
  right; my answer over-scored.
- s03-D-story: I expected a sentence from the stem "longer wording"; the key judges a mark (see fault 1).

## Not checked
Step 6 checks (ledger reuse, source rows, held passages) are for full reads and were not done. I did not check the
day 57 day page beyond the plan lines above, or s03-SD and the cable cue that shares the D sheet's time.
