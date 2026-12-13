# Key read: math-kindergarten unit 5 (full read, round 1)

- Run: math-kindergarten-u05-20261213-1
- Reader: Claude (new cold reader; did not write, read, review or fix any part of this unit before this run)
- Items: 61. Solved cold: 61. Exposed: 0. Unsolved: 0.
- Directions file: _scratch/keyread/directions-math-kindergarten-u05.md (read inside packet.md). Open points given: none.
- Result: no blocking fault found. Small faults below.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: docs/pipeline/briefs/key-read.md, the job file, the run's packet.md, its pictures
(the PNGs for exit-87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, the album pair and an eight strip;
the other pictures were read from their SVG text in the packet), answers.csv, and through `keyread.py view`:
courses/math-kindergarten/u05-4/partner-sheet.md (linked to s05-F2-1 to 9, s05-A103-F2, s05-C101/102/103-F2),
courses/math-kindergarten/u05-3/story-record.md (linked to s05-F3-1, F3-2, A103-F3, C101/102/103-F3),
courses/math-kindergarten/u04-4/assessment-symbols.md and courses/math-kindergarten/u04-3/assessment-stories.md (both
linked to s05-A103-F3 and s05-A103-F4). I also checked that the helper folder _scratch/l87/tmp/math-kindergarten-read-u5/
did not exist before writing my save script there.

After reveal I opened reveal.md, AGENTS.md, courses/math-kindergarten/u05-1/d090.md (to settle the "different split"
difference) and ran `ledger.py show math --before math-kindergarten` for stamp, bookmark, kite, boat, peach and hat.

## Comparison

All 16 exit items (s05-X87 to s05-X102), all 20 split panels, s05-F1-equation, s05-F3-1, s05-F3-2 and all nine frames
(s05-F2-1 to 9) match the key. Frame partners as I counted them: 6, 9, 3, 7, 1, 8, 4, 2, 5, same as the key. The nine
conference items match the key on what full credit needs. The sample child (Child 3, made-up data from the directions)
was scored on the papers and day 101 turns; days 102 and 103 conferences have no sample child, so I wrote a strong
answer labeled as a sample.

Mismatches, all my own errors or points where the key is defensible:

1. s05-A103-F1 (and my reading of s05-F1-3-2 for Child 3). I left open whether a reversed pair (1 and 2, then 2 and 1)
   counts as a different split and recorded the split record as met. The key says reversing counts alone repeats the
   pair (B). Day 90 teaches exactly this ("They traded places. Both mats just say part, so this pair repeats."), so the
   key is right and my record was wrong: Child 3 has a B on the three strip. My error.
2. s05-C101-F3 and s05-A103-F3. I marked Child 3's album talk partial because the child did not notice that the second
   album pair showed only three stamps. The key says to credit an explanation of the child's own counts and not to
   charge the allocation error again. Under that rule my partial charges the paper error twice. Mostly my error; see
   small fault S3 for the unclear part.

## Faults

None blocking. Each small fault below can't mark a right answer wrong or a wrong one right, can't stop a child doing
the task, and gives nothing away.

- **S1, small. s05-F1-2-2 to s05-F1-10-2 and s05-X87 (wording).** The stems say "a different split" but the key accepts
  only a different unordered pair. Day 90 teaches that rule, so a child who was there can meet it. But at the moment of
  the check, a reversed pair in the left and right boxes looks different to a five-year-old.
  Suggested change: have the teacher read "Mark a split with different numbers" (exit-87: "Show two splits of five with
  different numbers"). Stage: section plan, then page.
- **S2, small. s05-A103-F1, wrong-answer row B.** The row reads "Calls unchanged three/five a different pair," which is
  copied from the conference items. The record's own answer and samples use B to mean "same unordered pair repeated
  for a total of at least two." Suggested change: make wrongs.csv B for s05-A103-F1 read "Same unordered pair repeated
  on a strip of two or more." Stage: data.
- **S3, small. s05-C101-F3, s05-C102-F3, s05-C103-F3 (scoring note).** "Explains how each labeled solution accounts for
  the stamps" does not say what earns credit when the child's paper does not show four, for example a child who
  correctly describes "two red and one blue" for a three-stamp drawing. Two teachers could score this differently.
  Suggested change: add "Credit naming each album's count and putting them together as the child's whole; the total of
  four is judged on the paper only." Stage: data.
- **S4, small. s05-A103-F3 and s05-A103-F4 (carried records).** s04-A83-F1, the unit 4 symbol record, is carried into
  both the Story record and the Symbol record, so one unit 4 symbol error could show up in both. s05-A103-F3's key
  already says "count each error only once." Suggested change: carry only s04-A83-F2 (the story rows) into s05-A103-F3,
  and keep s04-A83-F1 in s05-A103-F4 alone. Stage: section plan, then data.
- **S5, small. Day goals for the end checks.** s05-F1-0-1 to F1-5-2 carry the day 99 goal "Find a hidden partner that
  completes ten (K.OA.A.4)", and s05-F1-6-1 to F1-10-2 and s05-F3-1/2 carry the day 100 goal "Make ten from each
  starting number 1 to 9". But the items test splits (K.OA.A.3) and a story (K.OA.A.2). The student page goal lines on
  d099 ("I can find the hidden part of ten") and d100 sit above these panels too. These are end-of-unit checks placed
  on those days, so this is a labeling mismatch only. Suggested change: label the end checks with the unit goal, or
  print the d099 and d100 goal lines away from the assessment panels. Stage: data and page.
- **S6, small. Two printed forms.** The split panels print on both d099.md and portfolio-99.md, and on both d100.md and
  assessment-100.md. Their content matches, and the directions name portfolio-99 and assessment-100 as the sheets used.
  Suggested change: print the panels on one sheet only, and have the day page point to it. Stage: page.

## Unit checks (step 6)

- Ledger reuse: stamps, kites, hats and boats appeared in earlier units, but only as objects in different cases
  (u02 six stamps, u04 nine stamps; u01 six kites, u04 ten kites; u01 four hats and three cups). One closer match:
  u04 E69 (Rin's toy boats, one with nine arriving) and u05 E96 (Rin's paper boats, seven with one arriving) share the
  actor, the object and the joining story with different numbers. I judge this as object and story-type reuse, not a
  reused case. I'm listing it for the lead. Bookmarks and peaches/plums are new. No number-only reuse checked beyond this.
- Sources: these items are counting and arithmetic within ten, with no outside facts. The credit line on d090 names
  Illustrative Mathematics K, unit 5, CC BY 4.0. I did not open source rows.
- Held cases before their checks: the ledger rows for E92, E93, E94, E96 and E102 say "never practice". I opened only
  d090 among the day pages, so I did not check every day page for early printing of a held case.

## Not checked, errors and rules

- Not checked: day pages other than d090, practice pages, and whether each check's evidence is kept as record.md says.
- My errors: items 1 and 2 under Comparison.
- Unsolved: none. For s05-C102-F1 to F3 and s05-C103-F1 to F3 there was no sample child, so I wrote what full credit
  needs and a strong answer labeled as a sample.
- Rules broken: none that I know of.
