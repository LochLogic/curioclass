# Key read: math-kindergarten unit 8 (full read, round 1)

- Run: math-kindergarten-u08-20261213-1
- Reader: a new cold key reader (Claude). I did not write, read, review or fix any part of this unit before this run.
- Items: 45. Solved cold: 45. Exposed: 0. Unsolved: 0.
- Directions file: _scratch/keyread/directions-math-kindergarten-u08.md (packed with --directions).
- Result in short: 44 of 45 answers matched the key on the first try, and the last one also matched on the answer
  (s08-C151). I found one blocking fault, in how s08-C151 is scored, and seven small faults.

## Exposure

None. I saw no answer, key, scoring note or sample before reveal.

Project files I opened before reveal:
- /tmp/mk/key-u8.md (job file) and docs/pipeline/briefs/key-read.md (brief).
- The packet: _scratch/keyread/math-kindergarten-u08-20261213-1/packet.md, all of it, plus its answers.csv.
- Pages shown by `keyread.py view`, each linked with --for:
  - u08-3/exit-150.md (s08-X150).
  - u08-3/d151.md (only its student page was shown; s08-X151, s08-C151, s08-F1a to s08-F1d).
  - u08-2/book-tabs.md (s08-B140-tabs, s08-B141-teen).
  - u02-7/category-record.md and u02-7/shape-cards.md (s08-R-sort).
  - u02-6/matching-record-u.md and u02-6/matching-record-e.md (s08-R-compare).
  - u02-7/one-more-record.md (s08-R-one-more).
  - u06-3/numeral-115.md and u06-4/numeral-116.md (s08-R-numerals, s08-R-arrangements).
  - u06-4/counting-117.md (s08-R-arrangements).
  - u06-4/conference-116.md (s08-R-arrangements, s08-R-teens, s08-R-start).
  - u06-3/teen-compose-115.md, u06-4/teen-split-116.md and u06-3/equation-114.md (s08-R-teens).
  - u07-4/classification-130.md (s08-R-flat-solid).
  - u07-4/comparison-130.md (s08-R-features).
  - u04-4/assessment-symbols.md (s08-R-represent, s08-R-stories).
  - u04-3/assessment-stories.md and u05-3/assessment-100.md (s08-R-stories).
- I asked to view u07-4/conference-card.md for s08-R-features. The tool refused it as a teacher page, so nothing was shown.
- I tried to Read the helper folder path _scratch/l87/tmp/math-kindergarten-read-u8 to check that it was not there.
  It was not there, so I made it and put only my answers.csv save script in it.
- CLAUDE.md was loaded into my context automatically. It only points to AGENTS.md, which I opened after reveal.

## Comparison

Every answer I gave matched its key: the exits X135 to X151, the number book B140 and B141, the stories S144 and
S145, the counting and fact turns F2 and F1, A142, A143 and C151. For the eleven s08-R records, the key is the
general rule "Retain actual component judgments only", applied part by part. I filled each record from the made-up
Child 12 sample (labeled "Sample for checking keys only. Not class data."). Each component I could judge comes out
the same under that rule (shown, shown after revision, or not yet seen).

## Faults

### Blocking

1. **s08-C151: the key marks a right answer wrong.**
   - What is wrong: the child hears only "Link this taking-away picture to its subtraction." The key says "Look for
     correspondence of removed/retained parts; a choice alone is insufficient." So a child who draws one line from
     the picture to 4 - 1 = 3 is not shown, even though that is exactly what was asked. In this course "link" means
     one line from a picture to an equation: the unit 4 item said "Link this picture to every equation that fits." The
     page title "Connect the story parts" hints at parts, but the teacher is told to read only the exact stem.
   - Suggested change, either one of these:
     - Key change: accept a link to 4 - 1 = 3 as shown. Keep matching the 1 to the moved striped bell and the 3 to the
       three that stay as a look-for that is recorded, not required.
     - Teacher-words change: keep the scoring, and add one sentence to the read context so the child is asked for it,
       for example "Show which bells the 1 and the 3 are." That makes a second ask, so write the stem as one task.
   - Stage: section plan and data (the item's steps and samples).

### Small

2. **s08-X138: the wording is hard for kindergarten, and one right form may not be credited.** "Show why the next count
   fits this collection" is abstract for a five-year-old. The read context ("Eleven counters are here and one joins")
   carries the task. The key asks for "retain all eleven original marks and visibly add the arriving one". A child who
   writes 11 + 1 = 12, or says "eleven and one more is twelve", has a right explanation that the key does not name.
   - Suggested change: say "Show how many now, and how you know." Add "or 11 + 1 = 12 / spoken eleven-then-twelve with
     the arriving one named" to the shown answers.
   - Stage: section plan or data. Small because the context sentence makes the task doable and the main way to show it
     is credited.
3. **s08-R-stories and s08-R-represent may score one error twice.** s08-R-stories scores s05-A103-F3. Its evidence
   includes the carried s04-A83-F1, which is exactly what s08-R-represent scores. For example, the sample child's
   9-4=4 link could count against both records. s08-R-arrangements (s06-A119-F2) also draws on the F1 numeral sheets
   that s08-R-numerals scores, so the 115-E and 115-K numeral misses could count twice.
   - Suggested change: in s08-R-stories steps, name the story components only: s04-F2a, s04-F2b, s05-F3-1, s05-F3-2
     and the F3 conference turn, and add "not s04-A83-F1". In s08-R-arrangements, add "counting evidence only; numeral
     writing is judged in s08-R-numerals".
   - Stage: data. Small because each record's steps already name the component it judges.
4. **s08-X140: the key's object name does not match the picture.** The key says "Twelve crayons ... crayons have wide
   tips". The picture and the directions call them pencils. The count (12) is the same.
   - Suggested change: use the same name in the key, the teacher words and the picture.
   - Stage: data.
5. **s08-X143: the key's container name does not match the picture.** The key says "cups" where the printed picture
   and the directions show boxes. The answer (all nine pencils, no containers) is the same.
   - Suggested change: same as fault 4.
   - Stage: data.
6. **s08-X151: the demonstration and the slip use different objects.** The teacher shows five real squares, but the
   slip prints two circles beside the cover. The count (3 under the cover) is the same.
   - Suggested change: draw squares on the slip, or use circles in the demonstration.
   - Stage: page.
7. **The eleven s08-R records show day 151's goal, not their own.** Each one lists "Find hidden parts of five and
   connect addition to subtraction", but each scores an earlier skill (K.MD.B.3, K.CC.C.6 and so on).
   - Suggested change: give each record its own skill's goal, or mark it as a unit record with no day goal.
   - Stage: data. Small because it is a label only.
8. **Two ledger reuses.**
   - Unit 2 day 31 has a four-bell count case (P31). s08-C151 reuses four bells. The task is different (taking away,
     not counting), so this is a reused object with the same number, not a whole case.
   - No other reuse turned up for the terms "flags" and "domino".
   - Stage: unit plan. Small, logged for the lead.

## Full-read checks (step 6)

- Ledger: I ran `ledger.py show math --before math-kindergarten` for "bells", "flags" and "domino".
  - "bells": see fault 8.
  - "flags": earlier flags appear only as distractors in the unit 2 day 27 case, so that is not reuse.
  - "domino": only unit 8's own rows. They confirm the exit-148 one/four domino is reserved and that practice uses
    other dominoes.
  - I did not search "tabs", "tokens", "squares" or "pencils". Tabs and pencils appear all through the course, so a
    term search would be very wide.
- Sources: these items rest on counting and arithmetic within twenty, with no outside facts. I opened no sources. The
  standards codes I only judged as fitting.
- Held cases: d151's student page (practice: hidden 1, hidden 5, hidden 0) does not show the exit case of two
  visible and three hidden. The d140 to d143 student pages in the packet use other numbers (6, 18, 17, 3 + 3). I did
  not open the practice-NNN.md pages or the other day pages. What I know of when the exit-148 domino is hidden comes
  from the directions and the ledger.

## My own errors, unsolved items, what I did not check, rules

- My errors: none against the keys.
- Unsolved: none.
- Spoken turns: s08-F2-ones and s08-F2-tens score a child's spoken count, and the directions gave no sample for them.
  As the job file said, I wrote what full credit needs and a made-up sample labeled "Sample for checking keys only. Not
  class data."
- Not checked:
  - u07-4/conference-card.md (refused as a teacher page) and u05-3/story-record.md (not viewed).
  - The unit 6 conference sheets for days other than 116.
  - The unit 8 teacher day pages and practice pages.
  - Whether all three S144/S145 roster swaps work in their minutes.
  - Whether the R-record minutes fit after class.
- Rules: I know of none I broke. I ran only keyread.py commands, the ledger.py show filter, and one python script to
  save answers.csv. I never ran git. I edited nothing in courses/, data/ or scripts/.
