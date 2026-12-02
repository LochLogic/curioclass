# Grade 4 English language arts, unit 1 key-read repairs

Fixed five of the seven items in the lead check of key read 5. The unit still needs the lead's changes and a recorded new read.

## Fixed and left open

- **s01-X10, version 3 to 4.** January 13 repeats Ben's chair and space connection. March 4 also states that connection. The teacher hears six children on day 10 and the remaining 24 on day 11. Day 11 Independent reading has 18 minutes for the turns and two for January 13. Release the separate January 13 sheet only after the last actual exchange, including in the home route. Keep the March 4 explanation from any child still awaiting a turn. Day 10 uses two minutes of already-taught rereading. X10 uses the teacher-held prompt, the January 9 sheet, the whole poem and the preparation slip. The child hears one prompt and provides one live exchange. The preparation slip and a partner's note preserve preparation and talk context. The teacher records actual speech.
- **s01-A13c-question, version 3 to 4, and s01-A13c-answer, s01-A13c-link and s01-A13c-review, each version 2 to 3.** The day 10 card offers a rest question and an Omar reflection choice. The day 12 card offers a window-table reply about February 10. Neither prints the claimed January 13 exchange or the waiting reflection. The cards remain available for practice. The live directions elicit a child's own question, answer, link and spoken review in response to a real partner. Keep the actual partner words with each move. Record each component separately. Leave a component pending without an eligible live attempt. The observer still checks the current assigned role separately from the child's own question.
- **s01-A13a-stated and s01-A13a-infer remain open.** The Tray line 4 has its own request for information. A Whole Afternoon lines 9 and 10 ask for permission. The original wording permits the wrong referent, and the inference key can penalize it again. The stated row command failed before a write. I stopped the two-item change because both forms and the paired scoring must change together. Both rows, keys, forms and plans still use the existing wording. The repair below is for the lead.
- The prep, turn and role items retain their own scoring. The four revised criteria use the same live exchange, so those three are dependencies for the new reader. The 89 prior marks were left in the existing records. Day 11 and 12 held sheets and student check wording were preserved. P12-7 still uses the taught rest-question option already allowed by its key. Its kitchen-space reference remains stale and is listed below.

## Lead changes

### Written pair

Update the two rows, day 13 student form and its replacement backup in `u01-1/assessment-pages.md`, teacher keys in `u01-1/assessment-key-01.md`, section plan `u01-3.md`, unit plan `s01.md` and related wrongs notes together.

| Item | Old stem | Proposed exact stem |
| --- | --- | --- |
| s01-A13a-stated (3 to 4) | Explain Ben's stated request using its entry. | What does Ben ask in A Whole Afternoon? Cite a detail from the entry. |
| s01-A13a-infer (2 to 3) | Explain what Ben's request suggests about his confidence, using both entries. | What does that request in A Whole Afternoon suggest about Ben's confidence? Use both entries. |

For the stated key, retain “N13 lines 9 to 10 ask to read aloud.” Change “explicit statement | accurate reference | feedback 13, revise 14, score 15” to “Identify Ben's request in A Whole Afternoon and support it with an accurate detail. A line number is optional. Record a misidentified request here only. | feedback 13, revise 14, score 15”. For its current wrongs note, replace “Assign only for this demonstrated fault; missing work needs evidence.” with “Use O here for a misidentified request. Charge it here once.”

For the inference key, retain the current answer and accept other supported changes. Replace “inference supported by each entry | feedback 13, revise 14, score 15” with “Judge the inference about confidence and how the child's chosen details from both entries support it. Record a misidentified request only under A13a-stated. If the inference and comparison are coherent on their own evidence, they can earn credit. | feedback 13, revise 14, score 15”. For the current wrongs note, replace “Assign only for this demonstrated fault; missing work needs evidence.” with “Use A for an unsupported inference about confidence. A request error belongs under A13a-stated.” Retain the original, dated feedback and independent day 14 revision. Use the latest eligible version for each component on day 15.

### Source metadata and records

In `courses/english-language-arts-grade-4/texts/g4-u1-01.md`, replace the following exact lines. Keep the poem itself intact.

~~~text
Old: | Part 5 | 10, with January 9 at the exit and January 13 after it | 1047 |
New: | Part 5 | 10, with January 9 at Exit exchange; January 13 only after the last X10 exchange, planned day 11 | 1047 |
Old: | January 13 | day 10, after X10 | u01-3/reading-010-later.md | 199 |
New: | January 13 | after the last actual X10 exchange, planned day 11 | u01-3/reading-010-later.md | 199 |
Old: <!-- Read after X10 on day 10; no advance practice. -->
New: <!-- Read only after every actual X10 exchange is complete, including at home. Planned for day 11. -->
~~~

The day 12 choice card's existing “Which space?” prompt is keyed to February 10 (P12-2). It does not need January 13. For P12-7, consider the following citation-only alignment with the rest-question option now assigned. This reference is outside the seven changed rows. In `items.csv` P12-7, change `text_id` from `g4-u1-04 g4-u1-01` to `g4-u1-04` and `text_ref` from `whole taught poem; January 13 kitchen-space supplied turns` to `whole taught Dream Variation; day 10 rest-question practice`. In `u01-3/choice-key-04.md` P12-7, replace “Text: g4-u1-04 g4-u1-01; whole taught poem; January 13 kitchen-space supplied turns” with “Text: g4-u1-04; whole taught Dream Variation; day 10 rest-question practice.” The task and practice key already accept that option.

The `handbacks.csv` 10-to-12 row `actual role record, written feedback and role notes` needs the failed note update. Replace “Revise preparation from dated written feedback; keep earlier actual question/answer/role evidence. No extra full performance.” with “Revise preparation from dated written feedback. Keep actual role evidence. For question, answer, link and review, retain the partner remark and the child's own live move. Leave repeated card lines with practice.”

Under `docs/courses/english-language-arts-grade-4/`, rebuild `unit-skeletons/s01.md`, `section-skeletons/u01-3.md`, `section-skeletons/u01-4.md` and day skeletons `day-skeletons/d010.md` through `d016.md`. These cover the changed items and the related release and hand-back changes. Include the written-pair repair before rebuilding day 13. Refresh the generated Day list in `s01.md` from `days.csv` using `python -X utf8 scripts/unit_skeleton.py --day-lists english-language-arts-grade-4`. The exact old and new day 10 and 11 notes are in the change log below. No source, ledger entry, picture, case or item ID was added. No ledger `note` or `rename` is requested.

## Items and records for the new reader

- Solve **s01-X10** with `u01-3/reading-010.md`, whole `texts/g4-u1-04.md`, the day 10 prompt in `u01-3/exit-cards.md` and `u01-3/discussion-preparation.md`. Use the existing Child 1 and Child 2 day 10 slip/pair records and day 11 live exchanges from `_scratch/keyread/directions-english-language-arts-grade-4-u01-work.md`. Save X10 before looking at January 13 or the March 4 explanation. Check that X11, X12 and the supplies and teaching for days 10 to 15 preserve their existing release order and provide no X10 model to a child waiting to speak.
- Solve **s01-A13c-question, s01-A13c-answer, s01-A13c-link, s01-A13c-review** with **s01-A13c-prep, s01-A13c-turn and s01-A13c-role** as the other components of the same exchange. Carry the existing marks for the three unchanged items. Use N9/N13, `u01-3/d013.md`, `u01-1/discussion-moves.md`, the blank role feedback form and the two existing Days 10, 12 and 13 role-note/exchange records, including dated feedback and revised preparation. Check the older observations and both speakers' words. Use the day 10 and day 12 cards as practice references when checking eligibility. Leave absent live evidence pending. The existing fabricated work stays as written.
- After the lead changes the written pair, solve **s01-A13a-stated and s01-A13a-infer** together, with N9 and N13 open and one version of the day 13 student page. Verify scoring using the child's own comparison when the request is wrong. Read **s01-A13b and s01-A13b-evidence** as same-sitting context for cueing and distinct scoring. There is no supplied fabricated D13 written response to apply to the pair.

## Gate and limits

- Pre-edit course gate: skipped by explicit instruction because the gate cannot start in this sandbox.
- Post-edit course gate: skipped for the same reason. The lead runs and saves the course gate.
- The static checks covered the named faults and their printing and scoring dependencies. No rendered print audit, unit-wide cold solve, source-rights verification, ledger reuse search for new cases, or classroom timing trial. The class parts still add to 90 minutes. Day 11's 18 minutes of exchanges plus two minutes of reading have no spare time. Any unfinished turn moves to an existing later Independent reading block, with the release held.
- I used the wrong key column for the first CSV update, used smart punctuation that PowerShell parsed as a delimiter in the D13 hand-back command, and used the read-only PowerShell variable `$home` during the word-count audit. The failed commands and messages are recorded below. The home and separate teacher word-count audit did not complete. I did not retry those commands. No gate, key-read script, lesson build, Git command or scratch write was run.

## Exact directions replacements for the lead

All replacements below belong to `_scratch/keyread/directions-english-language-arts-grade-4-u01.md`. No change to the held or work directions files.

### X10 entry in “Solve these first”

Old

~~~text
10. **X10, day 10:** `u01-3/reading-010.md` and the whole poem g4-u1-04. The live directions are below.
    `u01-3/reading-010-later.md` comes out during Independent reading, after the exit.
~~~

New

~~~text
10. **X10, days 10 and 11:** Give `u01-3/reading-010.md` and whole `texts/g4-u1-04.md`. The live directions are below.
    Keep `u01-3/reading-010-later.md` covered until every live exchange is complete.
~~~

### X10 live block

Old

~~~text
## X10, day 10 (live)

This is the planned order. The class reads part 5, except January 9 and January 13, and Dream Variation.
At the exit, students read January 9 for the first time, in about two minutes. The teacher reads the X10 prompt.
Students get one minute to fill in the first two lines of `u01-3/discussion-preparation.md`, alone. Pairs talk at the same time.
Six students each talk with the teacher for about 45 seconds. Others have this turn on day 11 or 15.
The teacher collects each slip and returns it at that student's turn. The student then talks and writes nothing new.
~~~

New

~~~text
## X10, days 10 and 11 (live)

The class reads the open entries from part 5 of `texts/g4-u1-01.md` and all of `texts/g4-u1-04.md`. Keep January 9 and January 13 closed.
At Exit exchange, give `u01-3/reading-010.md` and keep the whole poem open. Allow about two minutes to read January 9. Read the day 10 prompt from the teacher's copy of `u01-3/exit-cards.md`. Give `u01-3/discussion-preparation.md`. Allow one minute for the first two lines. Pairs talk at the same time. Students then complete the last two lines. Hear six students. Collect each slip.
On day 11, return each remaining student's slip at their turn. Set out `u01-3/reading-010.md` and the whole poem again. Repeat the same prompt and share your own reading idea. Allow about 45 seconds per turn. The child writes nothing new if they made a slip on day 10. If they missed day 10, give two minutes to read and one to prepare before speaking. Keep dated notes of the exchange.
Only after every live exchange is complete, give `u01-3/reading-010-later.md`. Keep January 13 closed if a turn was missed. Repeat the same live directions for a missed turn. Keep the March 4 entry from `texts/g4-u1-01.md` closed for that child until their turn. Use the same order at home.
~~~

### Discussion directions under “Day 9 and day 13”

Old

~~~text
- **A13c discussion:** Use `u01-3/d013.md` and the role feedback form with The Tray and A Whole Afternoon. The form's blank labels are printed just below, so don't open its page. Give `u01-1/discussion-moves.md`. The questioner invites a peer to ask. Everyone asks their own specific follow-up about a peer's idea, reading, writing or visual. Everyone answers, links an idea and says what listening clarified. Set out written day 10 feedback and day 12 revised notes.
  Groups of five get five minutes. Each student has one 45-second turn. The teacher says:
  "What inspires Ben? Use one prepared detail from The Tray or A Whole Afternoon."
  Then: "Respond to another reader's idea." All the A13c rows use this one talk.
~~~

New

~~~text
- **Days 10 and 12 workshops:** Use `u01-3/d010.md` or `u01-3/d012.md`, `u01-3/choice-cards.md`, `u01-3/role-feedback.md` and `u01-1/discussion-moves.md`. Set out an already-read entry from parts 1 to 4 of `texts/g4-u1-01.md` or the whole poem `texts/g4-u1-04.md`. Put away choice cards after practice. On day 12 return the day 10 note. Give time to date and revise the preparation. Take turns using the directions on day 10.
  Say: “Share one detail from a taught entry. Ask your own question about your partner's idea. Answer your partner's question with a detail. Add a comment that connects to your partner's idea. Name an idea you heard. Say what it helped you understand or confirmed.”
- **A13c discussion:** Give `u01-3/d013.md` and separate leaves from `texts/g4-u1-01.md`: The Tray lines 1 to 8 and A Whole Afternoon lines 1 to 10. Set out `u01-1/discussion-moves.md` and `u01-3/role-feedback.md` with the written day 10 feedback and day 12 revised notes. The questioner invites a peer to ask. Put away the practice cards. Groups of five get five minutes. Each student has one 45-second turn.
  Ask: “What inspires Ben? Use one prepared detail from The Tray or A Whole Afternoon.”
  Say: “Respond to another reader's idea. Ask your own question about what your partner just said. Answer your partner's question with a detail. Add a comment that connects to your partner's idea. Name an idea you heard. Say what it helped you understand or confirmed.” Keep dated notes of both speakers' words.
~~~

The role form's quoted blank labels stay as printed. When the written pair is fixed, insert the following before the existing A13b directions.

~~~text
- **A13a-stated and A13a-infer:** Give `u01-3/d013.md` Side 1 and the separate The Tray and A Whole Afternoon leaves from `texts/g4-u1-01.md`. Use `u01-1/assessment-pages.md` as a replacement only. Keep both leaves open. Give four minutes for both responses. On day 14 return the leaves, the original and its dated written feedback. Have the child revise independently. Keep both versions.
~~~
## Data changes, exact wording

### items.csv and wrongs.csv

For s01-X10, `check` changed from `exit` to `practice`, `practice` from blank to `Exit box`, `path` from `spoken` to blank, and `version` from `3` to `4`.

~~~text
Old steps: Shape: prepared source-based live exchange. | Hear children 25 to 30 on day 10, 1 to 12 on day 11, 13 to 24 on day 15. | About 45 seconds per child; record a source detail and an actual response to the partner. | Paper preparation and reflection are separate, never oral evidence.
New steps: Shape: prepared source-based live exchange. | Hear six children on day 10 and the remaining 24 on day 11. | About 45 seconds per child. Record a located detail and the actual response to the partner. | Keep January 13 covered until every actual X10 exchange is complete. Use the same rule at home. | Keep written preparation and reflection separate from oral evidence.
~~~

The X10 stem, answer, samples and the wrong response about Hughes describing the kitchen still apply. The four A13c prompts, answers and samples still apply. Their exact old and new `steps` follow, with the updated wrongs note.

~~~text
s01-A13c-question, version 3 to 4
Old steps: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier actual components, written feedback and day 12 revised notes; finalize 14 | Score how the child's own question clarifies a specific preceding contribution, regardless of role.
New steps: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier eligible observations, written feedback and day 12 revised notes; finalize 14 | Score the child's own question about a specific preceding contribution, regardless of role. Record what the partner said and the child's follow-up. Repeated card lines do not count. Leave blank without an eligible live attempt.
Old wrongs note: A specific follow-up can clarify a peer's idea, reading, writing or visual.
New wrongs note: Use AH for an observed generic page request that does not clarify the peer contribution. Card repetition alone leaves the row blank.
~~~

~~~text
s01-A13c-answer, version 2 to 3
Old steps: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier actual components, written feedback and day 12 revised notes; finalize 14
New steps: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier eligible observations, written feedback and day 12 revised notes; finalize 14 | Record the partner's actual question and the child's own answer. Look for relevant evidence in that answer. Repeated card lines do not count. Leave blank without an eligible live attempt.
Old wrongs note: Assign only for this demonstrated fault; missing work needs evidence.
New wrongs note: Use AI only when an actual specific question was asked and the child gave no relevant answer. If no question was asked, leave blank.
~~~

~~~text
s01-A13c-link, version 2 to 3
Old steps: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier actual components, written feedback and day 12 revised notes; finalize 14
New steps: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier eligible observations, written feedback and day 12 revised notes; finalize 14 | Record the partner's actual idea and the child's own comment that connects to it. Judge the connection separately from the answer to a question. Repeated card lines do not count. Leave blank without an eligible live attempt.
Old wrongs note: Assign only for this demonstrated fault; missing work needs evidence.
New wrongs note: Use L for an observed unrelated comment when the child has heard a partner idea to connect to. Leave blank without an eligible live attempt.
~~~

~~~text
s01-A13c-review, version 2 to 3
Old steps: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier actual components, written feedback and day 12 revised notes; finalize 14
New steps: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier eligible observations, written feedback and day 12 revised notes; finalize 14 | Record the partner's actual idea and the child's own spoken review of what listening changed or confirmed. Judge the review separately from the linked comment. Repeated card lines do not count. Leave blank without an eligible live attempt.
Old wrongs note: Assign only for this demonstrated fault; missing work needs evidence.
New wrongs note: Use M for an observed review that ignores the idea actually heard. Leave blank if no eligible spoken review was attempted.
~~~

### days.csv and generated Day list

~~~text
Day 10 note, old: Reads: g4-u1-01, g4-u1-04. Read verse novel 5/8 and whole chosen 1926 Hughes poem; formal discussion; act on day 9 feedback in opening. Base lesson map: G4M1U1L9. Follow the current section Day block reservation schedule, including home reading. Complete reading copies remain separate from the 350-word task sheet.
Day 10 note, new: Reads: g4-u1-01, g4-u1-04. Read part 5 except January 13 and the whole chosen 1926 Hughes poem. January 9 opens at X10. Keep January 13 closed until every actual X10 exchange is complete. Hold the day 10 oral prompt with the teacher. Act on day 9 feedback in Opening. Base lesson map: G4M1U1L9. Follow the current section Day block reservation schedule, including home reading. Complete reading copies remain separate from the 350-word task sheet.
Day 11 note, old: Reads: g4-u1-01, g4-u1-08. Read verse novel 6/8; distinguish narrator from author and reader. Week 3 word-analysis focus: Retrieve r-controlled and consonant-le; divide three syllables. Planned text vocabulary: character; setting; event; stanza; inspiration; perspective; literal; proverb. Base lesson map: G4M1U1L10. Follow the current section Day block reservation schedule, including home reading. Complete reading copies remain separate from the 350-word task sheet.
Day 11 note, new: Reads: g4-u1-01, g4-u1-08. Read verse novel 6/8; distinguish narrator from author and reader. In Independent reading hear the remaining 24 X10 exchanges at forty-five seconds each. Give January 13 in the last two minutes only after all exchanges are complete. Week 3 word-analysis focus: Retrieve r-controlled and consonant-le; divide three syllables. Planned text vocabulary: character; setting; event; stanza; inspiration; perspective; literal; proverb. Base lesson map: G4M1U1L10. Follow the current section Day block reservation schedule, including home reading. Complete reading copies remain separate from the 350-word task sheet.
~~~

### materials.csv

In the `complete taught reading copies` note, “part 5 day 10” became “part 5 day 10 except January 13” and “January 9 for 10 and January 13 after it” became “January 9 for 10 and January 13 until every actual X10 exchange is complete, planned for day 11, including at home”. In the `discussion preparation and reflection` row, `used_days` changed from `10 11 15` to `10 11`.

~~~text
Old note: courses/english-language-arts-grade-4/u01-3/discussion-preparation.md; thirty current-day copies; exact item stems, no keys. Paper and actual speech remain separate.
New note: courses/english-language-arts-grade-4/u01-3/discussion-preparation.md; thirty copies. Keep the oral prompt with the teacher. Keep paper and actual speech separate.
~~~

### handbacks.csv

~~~text
Day 10 to 11, s01-X10 unheard oral components, minutes: 9 -> 18
Old note: Actual retained January 9 source exit turns for children 1 to 12, 45 seconds each. Replace optional missing-component conferences, never add them. Use retained preparation; record speech separately from paper and return private written feedback.
New note: Hear remaining 24 children at 45 seconds each. Use the retained January 9 sheet, Dream Variation and day 10 preparation. Record actual speech and return private written feedback. January 13 opens only after all X10 turns.

Removed obsolete hand-back: 10,15,s01-X10 unheard oral components,Independent,9,,"Actual retained January 9 source exit turns for children 13 to 24, 45 seconds each. Replace optional missing-component conferences, never add them. Use retained preparation; record speech separately from paper and return private written feedback."

Day 11 to 12, day 11 s01-X10 actual listening feedback
Old note: Private written feedback from the twelve actual turns; no extra screen.
New note: Return private written feedback from day 11 actual exchanges only. Keep any unheard turn pending.

Removed obsolete hand-back: 15,16,s01-X10 actual oral feedback for children 13 to 24,Opening,0,,Return inspected selections with existing papers; no extra repair sitting. Unjudged folder work stays with children.
~~~

## Commands that failed

- `rg -n -i 'january 13|day 10.*oral|day 1[15].*X10|supplied-turn exchanges|waiting reflection|january space reply' docs/courses/english-language-arts-grade-4/u01-{1,2,5,6,7,8}.md` reported `rg: docs/courses/english-language-arts-grade-4/u01-: IO error for operation on docs/courses/english-language-arts-grade-4/u01-: The system cannot find the file specified. (os error 2)`. The cross-section search did not complete.

- `python -X utf8 scripts/rows.py upsert english-language-arts-grade-4 items --key id id=s01-A13a-stated 'stem=What does Ben ask in A Whole Afternoon? Cite a detail from the entry.' version=4` returned `rows: not in the header of items.csv: id`. No write. The column is `item_id`.
- `python -X utf8 scripts/rows.py upsert english-language-arts-grade-4 handbacks --key from_day,to_day,what from_day=10 to_day=12 'what=actual role record, written feedback and role notes' 'note=Revise preparation from dated written feedback. Keep actual role evidence. For question, answer, link and review, retain the partner remark and the child’s own live move. Leave repeated card lines with practice.'` returned `The string is missing the terminator: '.` (`TerminatorExpectedAtEndOfString`). No write.
- `rg --files docs/courses/english-language-arts-grade-4 data/plans/english-language-arts-grade-4 courses/english-language-arts-grade-4/u01* | rg 's01|scope-and|u01|csv'` reported `rg: courses/english-language-arts-grade-4/u01*: The filename, directory name, or volume label syntax is incorrect. (os error 123)`. The wildcard inventory did not complete.
- The read-only audit below reported `Cannot overwrite variable HOME because it is read-only or constant.` (`SessionStateUnauthorizedAccessException`, `VariableNotWritable`) in the assignment to `$home`. The home counts and the teacher totals from that run are unusable.

~~~powershell
$p='courses/english-language-arts-grade-4'
foreach ($f in @('u01-2/d009.md','u01-3/d010.md','u01-3/d011.md','u01-3/d012.md','u01-3/d013.md','u01-4/d014.md','u01-4/d015.md','u01-4/d016.md')) {
$t=[IO.File]::ReadAllText((Join-Path $p $f))
function Count-Prose($s) { $s=$s -replace '\[\[[^\]]+\]\]|<[^>]+>|[#*|>`]|_{2,}|\{\w+\}',' '; @($s -split '\s+' | Where-Object {$_ -match '[A-Za-z]'}).Count }
$before=[regex]::Match($t,'(?ms)^### Before class\s+(.*?)^### The day').Groups[1].Value
$home=[regex]::Match($t,'(?ms)^### At home\s+(.*?)^### Shorter').Groups[1].Value
$teacher=[regex]::Match($t,'(?ms)^## Teacher page\s+(.*?)^## Student page').Groups[1].Value.Replace($home,'')
$parts=[regex]::Matches($teacher,'(?m)^#### (\d+) min\. (.+)$')
$homeParts=[regex]::Matches($home,'(?m)^- \*\*(\d+) min\.')
"$f before=$(Count-Prose $before) home=$(Count-Prose $home) teacher=$(Count-Prose $teacher) classMin=$(($parts | % {[int]$_.Groups[1].Value} | Measure-Object -Sum).Sum) homeMin=$(($homeParts | % {[int]$_.Groups[1].Value} | Measure-Object -Sum).Sum)"
}
~~~

## Exact course and plan changes

Compared all five changed rows against the matching teacher key fields for prompt, answer, look-fors, samples and wrongs. X10's oral card matches its stem. D13 prints the four rows through their item references. Checked the student-page bodies for days 10 to 15 against their earlier versions. Below, removed lines start with `-` and inserted lines start with `+`.

### `courses/english-language-arts-grade-4/u01-2/d009.md`

~~~diff
- Day 10 Return and repair returns day 9's assessment and notes, plus s01-X08 and inspected choices. Errors A/O need located evidence, B/C message/event distinctions, E structural features. Prioritize one component: five minutes on another taught case, five independent revision. Judgment after class day 11: thirty times ninety seconds, forty-five minutes; return day 12; actual reading feedback also returns day 12. Day 10 reads the whole Hughes poem and part 5, with January 9 held for the exit and January 13 after it.
+ Day 10 Return and repair returns day 9's assessment and notes, plus s01-X08 and inspected choices. Errors A/O need located evidence, B/C message/event distinctions, E structural features. Prioritize one component: five minutes on another taught case, five independent revision. Judgment after class day 11: thirty times ninety seconds, forty-five minutes; return day 12; actual reading feedback also returns day 12. Day 10 reads the whole Hughes poem and part 5 with two entries held. January 9 opens at Exit exchange. January 13 waits until every actual X10 exchange is complete.
~~~

### `courses/english-language-arts-grade-4/u01-3/d010.md`

~~~diff
- print: Per student: two-sided student page, current choice cards, role feedback sheet, part 5 without January 9 and 13, whole Dream Variation, covered reading-010.md and reading-010-later.md. Per class: current exit card for oral reading, teacher-only keys and record. Return day 9 papers and s01-X08. Current sheets: discussion preparation and reflection, section 1.3 word cards.
+ print: Per student: two-sided student page, current choice cards, role feedback sheet, part 5 without January 9 and 13, whole Dream Variation, and covered reading-010.md. Per class: one teacher-held oral prompt, keys and record. Return day 9 papers and s01-X08. Current sheets: discussion preparation and reflection, section 1.3 word cards.

- exit: half

- Prepare current choice cards, role feedback sheet and complete taught reading copies. Print part 5 without January 9 and 13, and whole Dream Variation. Cover reading-010.md (January 9) until Exit exchange and reading-010-later.md (January 13) until Independent reading. Cover future entries. Set out returned day 9 papers and s01-X08 with inspected day 8 choices. Open teacher-only choice-key.md, exit-key.md and day key. Hold the exit card until Exit exchange. Mark six pairs (missing components) and children 25 to 30 (exit). Teacher keys: choice-key-01.md, choice-key-02.md. Print current sheets listed above.
+ Set out the listed materials, returned day 9 papers, s01-X08 and day 8 choices. Omit January 9 and 13 from part 5. Cover reading-010.md until Exit exchange. Hold January 13 until every actual X10 exchange is complete. Keep the prompt and keys with the teacher. Mark six pairs and children 25 to 30. Teacher keys: choice-key-01.md, choice-key-02.md, exit-key.md and day key.

- Whole class follows part 5 except January 9 and 13, 639 words, and Dream Variation, 77 words. Read aloud with tracking, about six minutes for 716 words. January 9 waits for Exit exchange. January 13 follows it in Independent reading. Content includes Ben's Black self-identification, room to move/rest and respecting a declined invitation. No identity acting or private disclosure. Review stanza: a group of lines in a poem, from day 5. Pairs try [[s01-P10-4]], two thirty-second turns concurrently. Hear two volunteers briefly; public talk may be passed.
+ Whole class follows part 5 except January 9 and 13, 639 words, and Dream Variation, 77 words. Read aloud with tracking, about six minutes for 716 words. January 9 waits for Exit exchange. January 13 waits until every X10 exchange is complete. Content includes Ben's Black self-identification, room to move/rest and respecting a declined invitation. No identity acting or private disclosure. Review stanza: a group of lines in a poem, from day 5. Pairs try [[s01-P10-4]], two thirty-second turns concurrently. Hear two volunteers briefly; public talk may be passed.

- Children complete current choice cards independently, then [[s01-P10-9]] in notebooks, unjudged. Teacher hears six pairs with missing components, two minutes a pair, twelve minutes total. Use the supplied rest question, January space reply and waiting reflection from the cards. Partners perform their assigned roles and take both turns. Record actual preparation, role, question, answer, link and listening evidence, leaving unheard components blank. Give each a written component target on the role feedback sheet. Remaining five minutes hold transitions and written feedback, no extra teacher group.
+ Children complete current choice cards independently, then [[s01-P10-9]] in notebooks, unjudged. Put the practice cards away before hearing six pairs for two minutes each. Use open entries from parts 1 to 4 or Dream Variation. Discuss the detail itself. Keep reserved entries and their answer models out. Partners perform their assigned roles and take both turns. For question, answer, link and review, record the partner's words and the child's own spoken move. Leave each component blank without an eligible live attempt. Give each a written target on role-feedback.md. Five minutes hold transitions and feedback.

+ Say, "Share one detail from a taught entry. Ask your own question about your partner's idea. Answer your partner's question with a detail. Add a comment that connects to your partner's idea. Name an idea you heard. Say what it helped you understand or confirmed."
+ 

- Hand out reading-010.md (January 9, 209 words) and the discussion preparation slip. Allow two minutes to read January 9 for the first time. Keep Dream Variation open. Read [[s01-X10]] exactly. Allow one minute to fill in the slip's first two lines. Pairs speak concurrently, then fill in the last two; six due children exchange with the teacher, forty-five seconds each, 4.5 minutes total. The last half minute files papers. Keep reading-010.md in folders for the later turns. Record actual speech only, with support. Collect every slip for its owner's later turn; paper cannot prove speech. Children may use a private live exchange. Children 1 to 12 receive this oral turn day 11; 13 to 24, day 15.
+ Hand out reading-010.md (January 9, 209 words) and the discussion preparation slip. Allow two minutes to read January 9 for the first time. Keep Dream Variation open. Read [[s01-X10]] exactly. Allow one minute to fill in the slip's first two lines. Pairs speak concurrently, then fill in the last two; six due children exchange with the teacher, forty-five seconds each, 4.5 minutes total. The last half minute files papers. Keep reading-010.md in folders for the later turns. Record actual speech only, with support. Collect every slip for its owner's later turn; paper cannot prove speech. Children may use a private live exchange. Hear the remaining 24 children on day 11.

- First hand out reading-010-later.md, January 13, 199 words, about two minutes, finishing part 5. Then use [[s01-P10-10]], review of the reading log: date, title, my purpose, one detail. Read taught copies only. Dated reactions and logs stay in folders, unjudged. Teacher adds written role feedback from actual observations without another listening screen.
+ Use [[s01-P10-10]] and review the reading log: date, title, my purpose, one detail. For the first two minutes, reread a familiar entry from parts 1 to 4. Use taught copies only, with no reserved entries or answer models. Keep January 13 covered. Dated reactions and logs stay in folders, unjudged. Teacher adds written role feedback from actual observations without another listening screen.

- - **8 min. Choose.** Try [[s01-P10-1]] and [[s01-P10-2]].
-   **Say.** Which question links to rest? Expect: Which words show rest? Which reflection follows the peer? Expect: Now I notice waiting.
+ - **8 min. Choose.** Try [[s01-P10-1]] and [[s01-P10-2]]. Keep these choices for practice.

- - **5 min. Exit ticket.** Uncover reading-010.md and read January 9. Read [[s01-X10]] aloud for the first time. Allow one minute for notes, then converse. Expect a prepared detail about what inspires Ben, such as Hughes's rest or movement, and a reply to your idea. Keep a dated note of actual speech, separate from paper preparation. Then read reading-010-later.md.
+ - **5 min. Exit ticket.** Uncover reading-010.md. Read the day 10 teacher-held prompt in exit-cards.md. Allow one minute for notes, then converse. Keep dated notes of actual speech.
+   **Say.** Use the whole prompt. Expect a located detail and a reply to your idea. Keep reading-010-later.md closed until the live exchange. Read it during day 11 Read.
~~~

### `courses/english-language-arts-grade-4/u01-3/d011.md`

~~~diff
- print: Per student: two-sided student page, part 6 without February 6 and 21, covered reading-011.md, taught story and scene, source-label cards, current choices, half-sheet X11. Per class: teacher-only keys, retained reading-010.md for X10 and record. Current sheets: discussion preparation and reflection, section 1.3 word cards.
+ print: Per student: two-sided student page, part 6 without February 6 and 21, covered reading-011.md, taught story and scene, source-label cards, current choices, half-sheet X11. Retain reading-010.md, Dream Variation and day 10 preparation slips. Keep reading-010-later.md covered. Per class: teacher-only keys and record. Current sheets: discussion preparation and reflection, section 1.3 word cards.

- leans_on: docs/courses/english-language-arts-grade-4/s01.md; docs/courses/english-language-arts-grade-4/u01-3.md; courses/english-language-arts-grade-4/u01-3/opener.md; courses/english-language-arts-grade-4/u01-1/record.md; courses/english-language-arts-grade-4/u01-1/reading-log.md; courses/english-language-arts-grade-4/u01-1/sound-spelling-wall.md; courses/english-language-arts-grade-4/u01-3/choice-cards.md; courses/english-language-arts-grade-4/u01-3/choice-key.md; courses/english-language-arts-grade-4/u01-3/exit-cards.md; courses/english-language-arts-grade-4/u01-3/exit-key.md; courses/english-language-arts-grade-4/u01-3/source-labels.md; courses/english-language-arts-grade-4/u01-3/role-feedback.md; courses/english-language-arts-grade-4/u01-1/story-map.md; courses/english-language-arts-grade-4/u01-1/discussion-moves.md; courses/english-language-arts-grade-4/texts/g4-u1-01.md; courses/english-language-arts-grade-4/texts/g4-u1-08.md; courses/english-language-arts-grade-4/texts/g4-u1-09.md; courses/english-language-arts-grade-4/u01-3/choice-key-01.md; courses/english-language-arts-grade-4/u01-3/choice-key-02.md; courses/english-language-arts-grade-4/u01-3/choice-key-03.md; courses/english-language-arts-grade-4/u01-3/choice-key-04.md; courses/english-language-arts-grade-4/u01-3/discussion-preparation.md; courses/english-language-arts-grade-4/u01-3/word-cards.md; courses/english-language-arts-grade-4/u01-3/reading-010.md; courses/english-language-arts-grade-4/u01-3/reading-011.md
+ leans_on: docs/courses/english-language-arts-grade-4/s01.md; docs/courses/english-language-arts-grade-4/u01-3.md; courses/english-language-arts-grade-4/u01-3/opener.md; courses/english-language-arts-grade-4/u01-1/record.md; courses/english-language-arts-grade-4/u01-1/reading-log.md; courses/english-language-arts-grade-4/u01-1/sound-spelling-wall.md; courses/english-language-arts-grade-4/u01-3/choice-cards.md; courses/english-language-arts-grade-4/u01-3/choice-key.md; courses/english-language-arts-grade-4/u01-3/exit-cards.md; courses/english-language-arts-grade-4/u01-3/exit-key.md; courses/english-language-arts-grade-4/u01-3/source-labels.md; courses/english-language-arts-grade-4/u01-3/role-feedback.md; courses/english-language-arts-grade-4/u01-1/story-map.md; courses/english-language-arts-grade-4/u01-1/discussion-moves.md; courses/english-language-arts-grade-4/texts/g4-u1-01.md; courses/english-language-arts-grade-4/texts/g4-u1-08.md; courses/english-language-arts-grade-4/texts/g4-u1-09.md; courses/english-language-arts-grade-4/u01-3/choice-key-01.md; courses/english-language-arts-grade-4/u01-3/choice-key-02.md; courses/english-language-arts-grade-4/u01-3/choice-key-03.md; courses/english-language-arts-grade-4/u01-3/choice-key-04.md; courses/english-language-arts-grade-4/u01-3/discussion-preparation.md; courses/english-language-arts-grade-4/u01-3/word-cards.md; courses/english-language-arts-grade-4/u01-3/reading-010.md; courses/english-language-arts-grade-4/u01-3/reading-011.md; courses/english-language-arts-grade-4/u01-3/reading-010-later.md; courses/english-language-arts-grade-4/texts/g4-u1-04.md

- Prepare part 6 without February 6, February 21 and A Whole Afternoon. Cover reading-011.md (February 6) until the exit. Print taught The Missing Line tellings and scene, no reserved companions. Lay out story map with a message box and current source-label cards. Keep half-sheet X11 covered. Open teacher-only choice-key.md, exit-key.md and day key. Set out returned day 10 choices, role feedback sheet and oral notes. Set out X10 slips for children 1 to 12. Teacher keys: choice-key-01.md, choice-key-02.md, choice-key-03.md, choice-key-04.md. Print current sheets listed above.
+ Set out listed materials, story maps and day 10 feedback. Omit February 6, February 21 and A Whole Afternoon from part 6. Cover X11 and reading-011.md until Exit. Retain reading-010.md, Dream Variation and the preparation slips for X10. Hold reading-010-later.md until the last X10 exchange. Teacher keys: choice-key-01.md to choice-key-04.md, exit-key.md and day key.

- Use [[s01-P11-8]] with familiar copies. Review reading log: date, title, my purpose, one detail. Teacher hears children 1 to 12 on retained s01-X10, forty-five seconds each, nine minutes. Repeat its exact source and ask; return each child's day 10 preparation slip and ask for no new writing. Record actual speech and private feedback. This replaces optional conferences. Unheard children 13 to 24 are due day 15. Other children read and log quietly.
+ Use [[s01-P11-8]] with familiar copies. Review reading log: date, title, my purpose, one detail. Hear the 24 remaining children on [[s01-X10]], forty-five seconds each, eighteen minutes. Use reading-010.md and Dream Variation. Return each child's day 10 slip, repeat the prompt and ask for no new writing. Offer your own reading idea so the child can respond. Record actual speech and private feedback. Other children read and log quietly. If every X10 exchange is complete, give reading-010-later.md for the last two minutes. Otherwise hold it and hear missed turns in the next Independent reading blocks. For children who missed day 10, allow two minutes to read and one to prepare before speaking.

- - **12 min. Read.** Share February 3, 10 and 14, then all three taught tellings. Keep reading-011.md covered.
+ - **12 min. Read.** Share February 3, 10 and 14, then all three taught tellings. Read reading-010-later.md only after the live X10 exchange. Keep reading-011.md covered.
~~~

### `courses/english-language-arts-grade-4/u01-3/d012.md`

~~~diff
- Use [[s01-P12-2]], then [[s01-P12-7]]. Review day 1's discussion moves chart: mark a detail, listen, ask for detail, link, explain what became clearer. Each child dates one revision of earlier written role feedback. Teacher hears six pairs with missing components in two-minute supplied-turn exchanges, twelve minutes total. Use the rest question from day 10 and today's kitchen-space reply; children perform their assigned role and ask their own specific follow-up. Record actual question, answer, role and link separately, then give a written target. Do not rehearse an inspiration discussion.
+ Use [[s01-P12-2]], then [[s01-P12-7]]. For P12-7 practice, use the rest question from the day 10 choice card. Review day 1's discussion moves chart. Each child dates one revision of earlier written role feedback. Put choice cards away before hearing six pairs for two minutes each. Partners perform their roles and discuss a detail from taught parts 1 to 4 or Dream Variation. Use day 10's live directions. Keep the partner's words and each original spoken move for question, answer, link and review. Leave those components blank without an eligible live attempt. Record roles separately. Give a written target.

- Use [[s01-P12-8]] with familiar copies. Review reading log: date, title, my purpose, one detail. Keep logs and drafts in folders. After class, inspect thirty choice sheets at twenty seconds each, ten minutes, and twelve role notes at thirty seconds each, six minutes. Return choices day 14; role targets return day 13 Launch. Retain actual observations, written feedback and revised preparation together.
+ Use [[s01-P12-8]] with familiar copies. Review reading log: date, title, my purpose, one detail. Keep logs and drafts in folders. If X10 is still pending, hear missed turns in this block. Use day 11's retained sheets and prompt. Keep January 13 closed until every exchange is complete. After class, inspect thirty choice sheets at twenty seconds each, ten minutes, and twelve role notes at thirty seconds each, six minutes. Return choices day 14; role targets return day 13 Launch. Retain actual observations, written feedback and revised preparation together.
~~~

### `courses/english-language-arts-grade-4/u01-3/d013.md`

~~~diff
- Print N9 (The Tray, eight lines) and N13 (A Whole Afternoon, ten lines) once each. Cover N13 until Launch. Withdraw filled maps. Gather actual role observations, written feedback and day 12 revised notes. Set up six groups of five, record columns and private speaking. Teacher-only keys: day key, assessment-key.md, assessment-key-01.md, assessment-key-02.md, choice-key-04.md.
+ Print N9 and N13 once each. Cover N13 until Launch. Withdraw filled maps. Gather role observations, written feedback and revised notes. Set six groups of five. Teacher keys: day key, assessment-key-01.md, assessment-key-02.md and choice-key-04.md.

- Return day 12 role targets. Uncover N13 for independent reading. Children mark one detail. Keep familiar N9 and fresh N13 open. No X12 repair or interpretation.
+ Return day 12 role targets. Children read N13 independently and mark one detail. Keep both entries open. No X12 repair.

- At each group's turn, ask “What inspires Ben? Use one prepared detail from The Tray or A Whole Afternoon.” Then say, "Respond to another reader's idea." Use the three roles on discussion-moves.md. Each child also asks a specific follow-up. Score only the prepared detail for s01-A13c-prep. Accept either entry. Hear six groups in turn, five minutes each: five forty-five-second turns, then missing linked exchanges and notes. Others read taught entries. No rehearsal.
+ Ask each group, “What inspires Ben? Use one prepared detail from The Tray or A Whole Afternoon.” Use discussion-moves.md. Judge only that detail in s01-A13c-prep. Each group gets five minutes: five forty-five-second turns, then missing live moves and notes. Others read taught entries.

- Record all seven s01-A13c columns. Record the role action separately from the child's own follow-up. Reuse matching actual observations from the preceding ten days with written feedback and revised preparation. Role evidence must show the current assigned action. Unheard components stay blank; paper cannot prove speech. Private live exchange replaces a public turn within its allocation.
+ Say, "Respond to another reader's idea. Ask your own question about what your partner just said. Answer your partner's question with a detail. Add a comment that connects to your partner's idea. Name an idea you heard. Say what it helped you understand or confirmed."

+ Record all seven components separately. Reuse eligible observations from the preceding ten days with written feedback and revised preparation. Role evidence must show the current assigned action. For question, answer, link and review, retain the partner's words and the child's own spoken move. Leave ineligible or unheard components blank. Keep card practice, paper notes and X10 separate. Offer private live turns.
+ 

- Scan thirty written responses at twenty seconds each, ten minutes. Give private component notes with dates and supports, no answers or scored revision. Children use [[s01-P13-1]] for five minutes. Keep discussion notes. Use shown, shown with help, not yet seen.
+ Scan thirty responses at twenty seconds each. Give dated private feedback without answers. Retain talk notes and supports. Use shown, shown with help, not yet seen. Children use [[s01-P13-1]] for five minutes.

- Use [[s01-P13-2]] silently, review of days 10 and 11 patterns/reference spelling. Work stays in folders, unjudged. No new check-word practice.
+ Use [[s01-P13-2]] silently. File unjudged work. No new check-word practice.

- Use [[s01-P13-3]] with taught copies, review reading log: date, title, my purpose, one detail. No additional teacher screen. Logs stay in folders.
+ Use [[s01-P13-3]] and taught copies. File reading logs. Hear pending X10 turns using day 11's sheets and prompt. Keep January 13 closed until all X10 turns are complete.

- - **30 min. Assessment.** Uncover N13. Your child reads and marks a detail independently for five minutes. Allow four minutes for [[s01-A13a-stated]] and [[s01-A13a-infer]], then six for [[s01-A13b]]. The evidence component uses that same description. Sources stay open. Finish with fifteen minutes for the oral discussion card, s01-A13c-prep. Ask “What inspires Ben? Use one prepared detail from The Tray or A Whole Afternoon.” Then say “Respond to another reader's idea.” Use discussion-moves.md. The adult can take a role. Take linked turns and each ask a specific follow-up. Retain earlier actual components, feedback and revised notes.
-   **Say.** What inspires Ben? Use one prepared detail from The Tray or A Whole Afternoon. Respond to another reader's idea. Expect a fitting detail from either entry. Record actual speech.
- - **15 min. Feedback.** Give a component note and use [[s01-P13-1]]. Keep the original unchanged. Bring work to day 14 repair; do not teach its answers now.
+ - **30 min. Assessment.** Uncover N13. Allow five minutes to read and mark a detail. Allow four minutes for D13a and six for D13b, with sources open. Use the remaining fifteen minutes for a live exchange. Use the Discussion window's exact spoken directions and the three roles on discussion-moves.md. Set practice cards aside. Take turns responding to each other's own words. Keep dated notes of what each person said.
+   **Say.** What inspires Ben? Use one prepared detail from The Tray or A Whole Afternoon. Expect a located detail. Use the remaining Discussion window directions.
+ - **15 min. Feedback.** Give a component note and use [[s01-P13-1]]. Save the original for day 14.

- Day 14 Opening returns X12 and day 12 choices. Return and repair returns D13: five minutes teaching on different taught fragments, five independent correction. Error A needs evidence. Error D needs connected details. Finalize oral records from actual observations after feedback, never presumed speech. Judge written revisions after class day 15, thirty times ninety seconds, forty-five minutes. Return day 16. Read part 7 and gather inspiration evidence. Keep March 11 covered until the exit.
+ Day 14 returns X12 and day 12 choices. Give five minutes of D13 repair on taught fragments, then five for independent revision. Error A needs evidence; D needs connected details. Finalize the oral record from actual evidence. Judge written revisions after class day 15, ninety seconds each, and return on day 16. Keep March 11 covered until Exit.
~~~

### `courses/english-language-arts-grade-4/u01-4/d014.md`

~~~diff
- Copy only part 7 without March 11, preserving verse lines and rights. Keep reading-014.md, which holds March 11, covered until the exit. Gather day 12 choices, X12, day 13 first attempts and actual oral observations. Separate teacher-only choice-key.md, exit-key.md, pattern-key.md and day answer key. Use choice-cards.md to prepare student-page prompts; print no duplicate set. Print the sign text only. Select five due word readers and five due rereaders from the record. Cover future companions. Teacher keys: choice-key-01.md, choice-key-02.md. Print current sheets listed above.
+ Print part 7 without March 11, preserving verse and rights. Keep March 4 closed for children with pending X10 turns. Cover reading-014.md until Exit. Gather X12, day 12 choices, day 13 attempts and oral observations. Print each listed student sheet once. Select five word readers and five rereaders. Keep choice-key-01.md, choice-key-02.md, exit-key.md, pattern-key.md and day key with the teacher.

- - **12 min. Read.** Share part 7 without March 11. Keep reading-014.md covered. Preview illness without requesting personal stories.
+ - **12 min. Read.** If X10 is pending, keep March 4 closed until the live exchange. Share the open part 7 entries. Keep reading-014.md covered. Preview illness without requesting personal stories.
~~~

### `courses/english-language-arts-grade-4/u01-4/d015.md`

~~~diff
- materials: Per student: pencil, dated folder, notebook, reading log, complete taught reading copies, student page, section 1.4 choice cards, fictional sign inspection model, pattern probe and feedback card, writing feedback sheet, section 1.4 independent exit cards. Per class: board, dictionaries, teacher record (unit 1 component record), teacher-only answer keys. Additional current sheets: discussion preparation and reflection, section 1.4 word cards.
- print: Per student: two-sided student page, part 8 reading copy without June 16, covered reading-015.md, current choice prompts on the student page, sign text only once, probe card, half-sheet exit ticket. Per class: day answer key, choice-key.md, exit-key.md, pattern-key.md, record. Current sheets: discussion preparation and reflection, section 1.4 word cards.
+ materials: Per student: pencil, dated folder, notebook, reading log, complete taught reading copies, student page, section 1.4 choice cards, fictional sign inspection model, pattern probe and feedback card, writing feedback sheet, section 1.4 independent exit cards. Per class: board, dictionaries, teacher record (unit 1 component record), teacher-only answer keys. Additional current sheets: section 1.4 word cards.
+ print: Per student: two-sided student page, part 8 reading copy without June 16, covered reading-015.md, current choice prompts on the student page, sign text only once, probe card, half-sheet exit ticket. Per class: day answer key, choice-key.md, exit-key.md, pattern-key.md, record. Current sheets: section 1.4 word cards.

- leans_on: docs/courses/english-language-arts-grade-4/s01.md; docs/courses/english-language-arts-grade-4/u01-4.md; courses/english-language-arts-grade-4/u01-4/opener.md; courses/english-language-arts-grade-4/u01-4/choice-cards.md; courses/english-language-arts-grade-4/u01-4/choice-key.md; courses/english-language-arts-grade-4/u01-4/sign-inspection.md; courses/english-language-arts-grade-4/u01-4/pattern-probe.md; courses/english-language-arts-grade-4/u01-4/pattern-key.md; courses/english-language-arts-grade-4/u01-4/writing-feedback.md; courses/english-language-arts-grade-4/u01-4/exit-cards.md; courses/english-language-arts-grade-4/u01-4/exit-key.md; courses/english-language-arts-grade-4/u01-1/record.md; courses/english-language-arts-grade-4/u01-1/reading-log.md; courses/english-language-arts-grade-4/texts/g4-u1-01.md; courses/english-language-arts-grade-4/u01-3/exit-cards.md; courses/english-language-arts-grade-4/u01-3/exit-key.md; courses/english-language-arts-grade-4/u01-3/discussion-preparation.md; courses/english-language-arts-grade-4/u01-4/choice-key-01.md; courses/english-language-arts-grade-4/u01-4/choice-key-02.md; courses/english-language-arts-grade-4/u01-4/choice-key-03.md; courses/english-language-arts-grade-4/u01-4/word-cards.md; courses/english-language-arts-grade-4/u01-4/reading-015.md; courses/english-language-arts-grade-4/u01-3/reading-010.md
+ leans_on: docs/courses/english-language-arts-grade-4/s01.md; docs/courses/english-language-arts-grade-4/u01-4.md; courses/english-language-arts-grade-4/u01-4/opener.md; courses/english-language-arts-grade-4/u01-4/choice-cards.md; courses/english-language-arts-grade-4/u01-4/choice-key.md; courses/english-language-arts-grade-4/u01-4/sign-inspection.md; courses/english-language-arts-grade-4/u01-4/pattern-probe.md; courses/english-language-arts-grade-4/u01-4/pattern-key.md; courses/english-language-arts-grade-4/u01-4/writing-feedback.md; courses/english-language-arts-grade-4/u01-4/exit-cards.md; courses/english-language-arts-grade-4/u01-4/exit-key.md; courses/english-language-arts-grade-4/u01-1/record.md; courses/english-language-arts-grade-4/u01-1/reading-log.md; courses/english-language-arts-grade-4/texts/g4-u1-01.md; courses/english-language-arts-grade-4/u01-4/choice-key-01.md; courses/english-language-arts-grade-4/u01-4/choice-key-02.md; courses/english-language-arts-grade-4/u01-4/choice-key-03.md; courses/english-language-arts-grade-4/u01-4/word-cards.md; courses/english-language-arts-grade-4/u01-4/reading-015.md

- Copy only part 8, May 6 through June 9, with its rights line. Keep reading-015.md, which holds June 16, covered until the exit. Set out dated probe feedback and D13 corrections. Use choice-cards.md for the student-page prompts; print no duplicate cards. Keep teacher-only pattern-key.md, choice-key.md, exit-key.md and day answer key separate. Retain day 10's reading-010.md and preparation for children 13 to 24; the earlier section's exit-key.md stays private. Cover today's exit until response time. Teacher keys: choice-key-01.md, choice-key-02.md, choice-key-03.md. Print current sheets listed above.
+ Copy only part 8, May 6 through June 9, with its rights line. Keep reading-015.md, which holds June 16, covered until the exit. Set out dated probe feedback and D13 corrections. Use choice-cards.md for the student-page prompts; print no duplicate cards. Keep teacher-only pattern-key.md, choice-key.md, exit-key.md and day answer key separate. Cover today's exit until response time. Teacher keys: choice-key-01.md, choice-key-02.md, choice-key-03.md. Print current sheets listed above.

- Hear children 13 to 24 on retained s01-X10, forty-five seconds each, nine minutes within twenty. Reopen reading-010.md and read the exact ask aloud at each child's own turn. Return each child's day 10 preparation slip; do not request new writing. Judge actual prepared contribution only. This replaces optional conferences. Children 25 to 30 were due day 10 and children 1 to 12 day 11; retain actual evidence, never presumed completion. Write private oral feedback for day 16.
- 

- **Skip.** The class oral rotation; retain any already given oral feedback.
- 

- Shorter: reduce workshop reporting, keeping the assigned reading and the oral window. Longer: inspect another sign noun's precision, not a new paragraph.
+ Shorter: reduce workshop reporting, keeping the assigned reading. Longer: inspect another sign noun's precision, not a new paragraph.

- Day 16 Opening returns X15, inspected choices, finalized day 13 writing and actual day 10 oral feedback. If many invent an event, repair error O using another taught case. Unrelated summaries need error C repair. Only one repair fits Opening. Day 16 retrieves information writing and the folder process, then plans independently. Only the staged December 5 entry remains. The class finishes it after X32 on day 32.
+ Day 16 Opening returns X15, inspected choices and finalized day 13 writing. If many invent an event, repair error O using another taught case. Unrelated summaries need error C repair. Only one repair fits Opening. Day 16 retrieves information writing and the folder process, then plans independently. The staged December 5 entry stays closed apart from its scheduled releases. The class finishes it after X32 on day 32.
~~~

### `courses/english-language-arts-grade-4/u01-4/d016.md`

~~~diff
- Return day 15's tickets and inspected choices, finalized day 13 written assessment and actual day 10 oral feedback. If many X15 tickets invented an event, repair error O using [[s01-P16-3]] on the taught rehearsal. If many gave unrelated summaries, target error C with that same relevant-detail selection. Repair one earliest need only. No second D13 correction sitting.
+ Return day 15's tickets and inspected choices and the finalized day 13 written assessment. If many X15 tickets invented an event, repair error O using [[s01-P16-3]] on the taught rehearsal. If many gave unrelated summaries, target error C with that same relevant-detail selection. Repair one earliest need only. No second D13 correction sitting.
~~~

### `courses/english-language-arts-grade-4/u01-3/opener.md`

~~~diff
- Complete notebook parts 5 and 6 on days 10 and 11 and read the whole Hughes poem.
+ Read notebook parts 5 and 6 on days 10 to 12 and read the whole Hughes poem. Keep January 13 for after the full X10 rotation.

- children at forty-five seconds each in the exit. Paper accounts never prove unheard speech. Hear the same January 9 source turns
- for children 1 to 12 on day 11 and 13 to 24 on day 15.
- Each window replaces optional conferences in nine Independent reading minutes.
+ children at forty-five seconds each in the exit. Paper accounts never prove unheard speech.
+ Hear the remaining 24 on the same January 9 source on day 11.
+ Allow 18 minutes in Independent reading, with two minutes for the later sheet after all exchanges.

- January 13 (reading-010-later.md) follows during Independent reading.
+ January 13 (reading-010-later.md) waits until every actual X10 exchange is complete. Plan for day 11 Independent reading, with the same release condition at home.
~~~

### `courses/english-language-arts-grade-4/u01-3/reading-010-later.md`

~~~diff
- teacher_note: Release only after the day 10 exit is collected. Print in 14-point type, at most two sides. Preserve source punctuation and verse line breaks. Source g4-u1-01, whole January 13.
+ teacher_note: Release only after every actual X10 exchange is complete, in class or at home. The planned release is day 11. Print in 14-point type, at most two sides. Preserve source punctuation and verse line breaks. Source g4-u1-01, whole January 13.

- # Day 10 later reading
+ # Later reading
~~~

### `courses/english-language-arts-grade-4/u01-3/discussion-preparation.md`

~~~diff
- teacher_note: Day 10: reserve January 9 until Exit exchange. Paper notes support preparation only. Observe actual speech for X10; remaining children are heard on days 11 and 15.
+ teacher_note: Reserve January 9 until day 10 Exit exchange. Save these notes for the live turn. Hear the remaining children on day 11.
~~~

### `courses/english-language-arts-grade-4/u01-3/exit-cards.md`

~~~diff
- teacher_note: Print only the current day as a half slip. Use separate reading copies, with reserved passages released only at collection.
+ teacher_note: Day 10 is a teacher-held oral prompt. Print only day 11 or 12 as a student half slip. Use separate reading copies, with reserved passages released only at response time.
~~~

### `courses/english-language-arts-grade-4/u01-3/exit-key.md`

~~~diff
- Look for: Shape: prepared source-based live exchange. | Hear children 25 to 30 on day 10, 1 to 12 on day 11, 13 to 24 on day 15. | About 45 seconds per child; record a source detail and an actual response to the partner. | Paper preparation and reflection are separate, never oral evidence.
+ Look for: Shape: prepared source-based live exchange. | Hear six children on day 10 and the remaining 24 on day 11. | About 45 seconds per child. Record a located detail and the actual response to the partner. | Keep January 13 covered until every actual X10 exchange is complete. Use the same rule at home. | Keep written preparation and reflection separate from oral evidence.
~~~

### `courses/english-language-arts-grade-4/u01-3/role-feedback.md`

~~~diff
+ teacher_note: Keep this form for preparation, written feedback and revision. In u01-1/record.md, save what the partner said and the child's own live question, answer, link or review. Leave any component blank without an eligible live attempt. Save card choices as practice.
~~~

### `courses/english-language-arts-grade-4/u01-1/record.md`

~~~diff
- Hear children 1 to 12 on day 11 and 13 to 24 on day 15.
- Each window uses nine Independent reading minutes, replacing optional conferences.
- Use the actual retained January 9 source and notes, then give private written feedback.
+ Hear the remaining 24 on day 11, using 18 Independent reading minutes.
+ Use the retained January 9 source, Dream Variation and the children's day 10 notes.
+ Give private written feedback and keep January 13 closed until every X10 exchange is complete.

+ For D13c question, answer, link and review, record the partner's actual words and the child's own move.
+ Keep those four records separate from one another and from X10. Repeated card lines stay in practice.
+ Leave the component blank until an eligible live attempt occurs.
~~~

### `courses/english-language-arts-grade-4/u01-1/assessment-guide.md`

~~~diff
+ For question, answer, link and review, keep the actual partner remark or question with the child's own spoken move. Card choices are practice. Leave a component blank without an eligible live attempt.
+
~~~

### `courses/english-language-arts-grade-4/u01-1/assessment-key-02.md`

~~~diff
- Look for: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier actual components, written feedback and day 12 revised notes; finalize 14 | Score how the child's own question clarifies a specific preceding contribution, regardless of role.
+ Look for: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier eligible observations, written feedback and day 12 revised notes; finalize 14 | Score the child's own question about a specific preceding contribution, regardless of role. Record what the partner said and the child's follow-up. Repeated card lines do not count. Leave blank without an eligible live attempt.

- Look for: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier actual components, written feedback and day 12 revised notes; finalize 14
+ Look for: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier eligible observations, written feedback and day 12 revised notes; finalize 14 | Record the partner's actual question and the child's own answer. Look for relevant evidence in that answer. Repeated card lines do not count. Leave blank without an eligible live attempt.

- Look for: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier actual components, written feedback and day 12 revised notes; finalize 14
+ Look for: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier eligible observations, written feedback and day 12 revised notes; finalize 14 | Record the partner's actual idea and the child's own comment that connects to it. Judge the connection separately from the answer to a question. Repeated card lines do not count. Leave blank without an eligible live attempt.

- Look for: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier actual components, written feedback and day 12 revised notes; finalize 14
+ Look for: one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier eligible observations, written feedback and day 12 revised notes; finalize 14 | Record the partner's actual idea and the child's own spoken review of what listening changed or confirmed. Judge the review separately from the linked comment. Repeated card lines do not count. Leave blank without an eligible live attempt.
~~~

### `docs/courses/english-language-arts-grade-4/u01-3.md`

~~~diff
- Shape: prepared source-based live discussion. Avoid full inspiration discussions or model exchanges beforehand; inspect isolated role/turn fragments. Collect everyone's located preparation and reflection; hear six live now, then the remaining 24 in the already-budgeted day 11/15 slots. Paper proves preparation, never speech.
+ Shape: prepared source-based live discussion. Avoid full inspiration discussions or model exchanges beforehand; inspect isolated role/turn fragments. Collect everyone's located preparation and reflection. Hear six live on day 10 and the remaining 24 on day 11. Keep January 13 closed until every actual exchange is complete, including at home. Paper proves preparation, never speech.

+ For the question component, record what a partner actually said and the child's own follow-up. Leave it blank when no eligible live attempt occurs. Repeated card lines stay in practice.
+ For the answer component, retain the partner's actual question and the child's own evidence-based reply. Leave it blank until an eligible live attempt occurs.
+ For the link component, keep the partner's actual idea and the child's connected comment. Judge the link separately from the answer to a question.
+ For review, keep the partner's actual idea and the child's spoken account of what it changed or confirmed. Keep written reflection with preparation. Leave link and review blank without an eligible live attempt.
+ 

- - **15 min. Read and listen.** Read part 5 except January 9, reserved for Exit, and January 13, which follows collection during Independent reading, and whole Dream Variation, 77 words. This reading totals 716 words, about six minutes. January 9 adds two minutes at Exit. Inspect separate dancing/resting pace labels; no racial acting.
+ - **15 min. Read and listen.** Read part 5 except January 9 and 13, plus whole Dream Variation, 77 words. This reading totals 716 words, about six minutes. January 9 adds two minutes at Exit exchange. January 13 waits until every X10 exchange is complete. Inspect separate dancing/resting pace labels; no racial acting.

- - **17 min. Choice workshop.** Unjudged notebook reaction and separate feature choices. Teacher hears six pairs selected from missing components, two minutes a pair, twelve minutes; give written feedback for day 12 preparation.
- - **8 min. Exit exchange.** Read January 9 on reading-010.md first. s01-X10: one minute of individual notes on discussion-preparation.md, then parallel pair turns/follow-ups. Children fill in its last two lines after their pair talk. Allow two minutes for the new reading and half a minute for filing. Teacher hears children 25 to 30 at 45 seconds each, 4.5 minutes. Collect all preparation/reflection slips and return each at that child's day 11 or 15 turn; paper is not oral evidence.
+ - **17 min. Choice workshop.** Unjudged notebook reaction and separate feature choices. Put away practice cards for the live exchanges. Hear six pairs at two minutes each, twelve minutes. Use taught entries from parts 1 to 4 or Dream Variation. Keep the actual partner remark and the child's own move for each observed question, answer, link and review. Give written feedback for day 12 preparation.
+ - **8 min. Exit exchange.** Read January 9 on reading-010.md first. Read s01-X10 from the teacher-held prompt. Allow one minute of individual notes, then parallel pair turns and follow-ups. Children fill in the slip's last two lines after their pair talk. Allow two minutes for the new reading and half a minute for filing. Hear children 25 to 30 at 45 seconds each, 4.5 minutes. Collect all slips and return each at that child's day 11 turn. Paper records preparation and reflection.

- - **20 min. Independent reading.** Read January 13 on reading-010-later.md now, finishing part 5, then use taught copies and dated folder work; no additional screen.
+ - **20 min. Independent reading.** Use the first two minutes for a taught entry from parts 1 to 4. Use taught copies and dated folder work for the rest. Keep January 13 covered.

- - **20 min. Independent reading.** Short taught selections. Hear children 1 to 12 on the retained January 9 source and each child's returned day 10 preparation slip, 45 seconds each, nine minutes. This replaces optional missing-component conferences; collect actual speech and return private feedback.
+ - **20 min. Independent reading.** Use taught selections for reading logs. Hear the remaining 24 X10 turns, 45 seconds each, 18 minutes. Return January 9, Dream Variation and each child's day 10 slip. Record actual speech and give private feedback. Release January 13 for the last two minutes once every exchange is complete. Otherwise hold it and hear missing turns in the next Independent reading blocks.

- - **20 min. Choice workshop.** Revise earlier written role feedback. Teacher hears six pairs with missing components in two-minute supplied-turn exchanges, twelve minutes, then one five-minute repair group. Record question, answer, role and linked response; feedback in writing. No full inspiration rehearsal.
+ - **20 min. Choice workshop.** Revise earlier written role feedback. Keep the supplied turns for practice. Put away the cards for six two-minute live exchanges, twelve minutes, then hold one five-minute repair group. Record role separately. For question, answer, link and review, keep the partner's actual words and the child's own spoken move. Give written feedback.

- - **30 min. Discussion window.** Six sequential groups of five minutes. Each child has one 45-second evidence contribution, 3.75 minutes per group. Remaining 75 seconds covers missing linked exchanges and teacher notes. Reuse earlier actual question/answer/role samples; do not demand seven new performances per child. Others independently inspect taught texts/role cards.
+ - **30 min. Discussion window.** Six sequential groups of five minutes. Each child has one 45-second evidence contribution, 3.75 minutes per group. Remaining 75 seconds covers missing live components and teacher notes. Reuse earlier eligible observations with their feedback and revised notes. Keep the four spoken moves separate from one another and X10. Others independently inspect taught texts or role cards.

- Plan points for the data owner: align X10/X11/X12 with January 9, February 6 and February 21; move the January 13 practice reference until after day 10 Exit; retire the unregistered shell/map/tube cards. The three-role set continues from section 1.1. January 9 and the two February entries must stay off earlier teaching copies. Lower-grade narrator wording is reviewed as a historical example; it cannot define all narrators as outside the story. The live replay is available without equipment. No tool is spec only. Error predictions and timings are from memory, ours, untested.
+ Plan points for the data owner: align X10/X11/X12 with January 9, February 6 and February 21; retire the unregistered shell/map/tube cards. The three-role set continues from section 1.1. January 9 and the two February entries must stay off earlier teaching copies. January 13 stays off teaching copies until every X10 exchange is complete. Lower-grade narrator wording is reviewed as a historical example; it cannot define all narrators as outside the story. The live replay is available without equipment. No tool is spec only. Error predictions and timings are from memory, ours, untested.
~~~

### `docs/courses/english-language-arts-grade-4/u01-4.md`

~~~diff
- - **20 min. Independent reading.** Taught texts/private log. Hear children 13 to 24 on the retained January 9 source, 45 seconds each, nine minutes. This replaces optional missing-component samples; return actual oral feedback privately. With day 10 children 25 to 30 and day 11 children 1 to 12, everyone is reached.
+ - **20 min. Independent reading.** Taught texts and private log.
~~~

### `docs/courses/english-language-arts-grade-4/s01.md`

~~~diff
+ For X10, open January 9 at day 10 Exit exchange with Dream Variation. Hear six children then and the remaining 24 in day 11 Independent reading. Open January 13 only after every actual X10 exchange is complete. Use that rule at home. If a turn is pending, also withhold the March 4 explanation from that child until the live exchange.

- | 13 | SL.4.1c | Pose and respond to specific questions to clarify or follow up on information, and make comments that contribute to the discussion and link to the remarks of others. | 0 additional minutes in D13c. Ask one specific follow-up about a peer's idea, reading, writing or visual. Answer a specific question and link a comment to a peer's contribution. Record all three separately. A generic page request is AH; no response is AI; an unrelated comment is L. | section 1.3 |
- | 13 | SL.4.1d | Review the key ideas expressed and explain their own ideas and understanding in light of the discussion. | 0 additional minutes in D13c. Close by naming a shared idea and explaining how the discussion confirmed or changed your interpretation. Merely repeating the opening claim is M. | section 1.3 |
+ | 13 | SL.4.1c | Pose and respond to specific questions to clarify or follow up on information, and make comments that contribute to the discussion and link to the remarks of others. | 0 additional minutes in D13c. Ask one specific follow-up about a peer's idea, reading, writing or visual. Answer a specific question and link a comment to a peer's contribution. Record all three separately, with the partner's actual words. Keep repeated card lines in practice. A generic page request is AH; an observed non-answer is AI; an unrelated comment is L. Leave a component blank without an eligible live attempt. | section 1.3 |
+ | 13 | SL.4.1d | Review the key ideas expressed and explain their own ideas and understanding in light of the discussion. | 0 additional minutes in D13c. Close by naming a shared idea. Say how listening confirmed or changed your understanding. Save the partner's actual words and the child's spoken review. An observed review that ignores the heard idea is M. Leave blank without an eligible live attempt. | section 1.3 |

- | D13c, posing, SL.4.1c | "Which words show that Mina's response mattered to him?" This specific question follows a peer's claim. | Observer: "Poses no question." AH. |
- | D13c, responding, SL.4.1c | "Lines 6 to 8 show he crosses out nothing and records things he noticed after her comment." Answers the preceding question. | Observer: "Gives no response to the question." AI. |
- | D13c, linked comment, SL.4.1c | "Your point about his new subjects fits his request to read aloud in lines 9 to 10: he now wants to share them." | "My favorite lunch is soup." Unrelated, L. |
- | D13c, review, SL.4.1d | "We connected Mina's response and his changed subjects. I first thought he only wanted help cleaning, but now I think feedback also helps him write." | "I still like poems," with no discussion idea considered, M. |
+ | D13c, posing, SL.4.1c | "Which words show that Mina's response mattered to him?" Record the partner's claim and the child's own follow-up. | Observer: "Poses no question" in a live opportunity, AH. A repeated card line leaves the component blank. |
+ | D13c, responding, SL.4.1c | "Lines 6 to 8 show he crosses out nothing and records things he noticed after her comment." Retain the actual question and the child's own answer. | Observer: "Gives no response to the question." AI if a specific live question was asked. |
+ | D13c, linked comment, SL.4.1c | "Your point about his new subjects fits his request to read aloud in lines 9 to 10: he now wants to share them." Keep the partner's idea with the child's comment. | "My favorite lunch is soup." L for an unrelated comment in a live opportunity. |
+ | D13c, review, SL.4.1d | "We connected Mina's response and his changed subjects. I first thought he only wanted help cleaning, but now I think feedback also helps him write." Keep the actual partner idea and the child's spoken review. | "I still like poems," with no discussion idea considered, M for an observed review. |
~~~

## Lead check (2026-12-01)

This section describes the files as committed. Where it differs from the sections above, this one is right.

- **What I read:** the fixer's report up to its exact course and plan changes, including every failed command. None of those was a denied command. Instead of its exact changes, I read the real page and plan differences, with very long lines cut. I skipped the `leans_on` lines. I looked over the first part of the row differences and didn't compare every changed row with its printed copies.
- **A13a pair:** I made these changes, because the fixer's first row command failed. The rows, key, backup form, section plan and unit plan now use the two proposed questions. A wrong request is recorded only under A13a-stated. A13a-stated is version 4 and A13a-infer is version 3.
- **X10:** the fix had changed its row from an exit to practice. I put back `check=exit` and the spoken path, and `exit: half` on day 10. The day 10 to 11 schedule and the rule about keeping January 13 closed are the fixer's.
- **Four gate failures from this fix, now fixed:** day 10's At home exit names X10's token, and day 11 names X10 without one. Day 13 says "Work stays in folders, unjudged." again. Day 15's At home has a Skip line.
- **Other lead edits:** the day 10 to 12 hand-back note and the release notes in `g4-u1-01.md`. I also replaced section 1.4's old day 15 turns in its opener with the rule for a pending X10 turn.
- **Directions (ignored file):** I added the X10 rules for days 10 and 11, the spoken A13c directions and the A13a materials and time. I left out the proposed day 10 and 12 workshop entry. `keyread.py view` refuses the role form's page, so the directions quote its blank labels and tell readers not to open it. I haven't changed the fabricated student work.
- **Left as it was:** P12-7's old January 13 citation, and A07-meaning.
- **Skeletons:** I rebuilt the day skeletons after the last edits. They are ignored working files.
- **Not checked:** the printed half slips, notices, held sheets and other changed pages.
- **Still unread:** X10, A13a-stated, A13a-infer, A13c-question, A13c-answer, A13c-link and A13c-review. A13c-prep, A13c-turn and A13c-role go in the same read because they score the same talk. A13b and A13b-evidence are context. X10 has to be saved before anyone opens January 13 or March 4. The reader must be new to the unit, and neither the fixer nor I can be that reader.
- **Gate:** I ran `gate.py --course english-language-arts-grade-4 --verbose` on these course and plan files before this commit. Compared with the run before this fix, there are no new content failures. Only the "no baseline" line differs, because it lists uncommitted files. After that run I changed only this report and the ignored directions file.
