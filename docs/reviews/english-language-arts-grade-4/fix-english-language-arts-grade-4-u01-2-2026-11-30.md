# Fix report 2: grade 4 English language arts, Unit 1

Date 2026-11-30. This job covers the 23 faults, the open point and the smaller points in
`answer-key-english-language-arts-grade-4-u01-recheck1-2026-11-30.md`. That report is unchanged. Nothing here is
cleared. A new reader must solve every item in the list near the end. All item ids start with `s01-`, left off in the
tables and bullets below.

**Read "Second pass" first. It replaces this first-pass record wherever they differ.** The gate now exits 0 with no
new failures. The day 2 to 15 hold faults are fixed in the files I may edit. Days 20 to 26 have an open planning
conflict. Parts marked "replaced" below are history.

**Files:**
- First pass: 37 item rows changed, and each version went up by 1. Five wrongs rows and one materials row also changed. All CSV
  changes went through `scripts/rows.py`. No item was added, removed or relabeled, and no item id changed.
- The matching key pages, student pages, plans u01-2 to u01-8 and s01.md changed with them. Backups of the originals are
  in `_scratch/l87/tmp/english-language-arts-grade-4-fix-u01-2/backup/`. `edit_rows.py` and `edit_pages.py` there hold
  most of the old and new wording. A few later plan and page edits are listed only here.

**Directions for the next reader:** `_scratch/keyread/directions-english-language-arts-grade-4-u01.md`. It has the
teacher's words and actions, what students have, and the ids whose saved work is judged. I searched it for each Unit 1
answer field of five or more words, using keyread.py's text matching, and found none. I also read it for answers.
I did not run keyread.py.

## The 23 faults and the open point

| Item | Before | After |
|---|---|---|
| X07 | "the advice he receives" | "Leila's help" |
| X16 | Sample listed two observations but no change. | Added: "Early: Ben notices Tansy's habits. Later: he also notices how a visitor sees a truck." |
| A09c | Scoring needed rhythm or meter, setting and dialogue. | One accurate feature from each form, compared. The rest are examples. |
| A13b-evidence | Printed on d013 as "Record 13b evidence". | Off d013's student page (replaced: the stem now prints there). Stem: "Notebook evidence, 13b: scored from your description. Write nothing here." |
| A13c-prep | "Discuss what inspires Ben. Use the entry and respond to another reader's idea." | Stem: "What inspires Ben? Use one prepared detail from The Tray or A Whole Afternoon." The teacher then says, "Respond to another reader's idea." Only the detail is scored, from either entry. |
| A17-precise | Poetry vocabulary required. | "Precise words that fit the topic. Poetry vocabulary is useful but not required." |
| A17-RF-phrasing | "question voice"; wrong about questions. | Pauses in the footsteps list and at periods. Wrong: "Observer: ignores phrase and sentence boundaries." |
| A34, A35 and A36-RF-phrasing | Same question wording. | Phrases continue across line breaks and stops come at sentence endings. Same new wrong as A17. |
| A34, A35 and A36 RF-purpose, RF-phrasing and RF-confirm (9 text references) | "first 60 words" | "first 62 words" |
| A27 and A36b reference and spelling (4) | A real check was required, and "none" had no rule. | Added: "If the student wrote none, mark this not yet seen, not wrong. Use a later real spelling check from the dated folder." The stems now allow "a later dated check". |
| A30-revise | Also needed an explanation and reading influence. | "A meaningful change responds to the day 29 written feedback; both versions are kept." Only A30-process scores the explanation. The sample shows both versions. |
| A30-audience | Printed on d030 as task 2. | Off the student page (replaced: the stem now prints there). Stem: "Reader and purpose, 30: scored from your poem. Write nothing here." |
| A34a-process | "Explain one change that makes your idea clearer." | "Explain how one change from your feedback makes your reading-to-poem connection clearer." |
| A34b-action | Location required; one prose version only. | Any explicit action from either prose version. No location. |
| A34b-form | Locations and rhythm or meter required. | One accurate feature from each form. None of those are required. |
| A36a-fact | Located fact, paragraph 2 only. | Any accurate stated fact from either paragraph. No location. |
| X18-1 | The sample and key told the scorer to qualify the inference. | "Writing may have mattered to Rossetti because she continued when illness limited her work." Other supported reasons work. Words such as "may" are not required. |
| X18-2 | "Writing mattered throughout her life." | Replaced by a new claim in the second pass. "Rossetti thought children could enjoy poetry." Sing-Song supports it. Only the two labels are scored. |
| X22-2 | The sample included a note to the scorer. | The sample is only the repaired sentence. |
| X26-2 | d026 said "the bus sentence fits". | "the garden-tools ending fits" |
| A34b-evidence, A35-range, A38c | "Record ..." lines on d034, d035 and d038. | Off the student pages (replaced: the stems now print there). The stems say what work is scored and end "Write nothing here." The teacher pages still name each row. A34b-evidence and A35-range now name the work they score and do not need locations. |

**Where my fix differs from the report:**
- **A13c-prep:** I used the report's second choice, either entry. Students have both, and s01.md's own sample uses The
  Tray.
- **A34b-action and A36a-fact:** the stems also allowed the other prose version and the other paragraph. The keys now
  accept them.

**Answers the keys left out.** I checked the other items scored on the same day or with the same text. A34b-evidence and
A35-range also asked for locations, as A34b-action did. That is now fixed. I found two more problems of this kind and
left them: A27-precise and A36b-precise (below).

**X18 risks for the lead (replaced):**
- An X18-1 answer based on Sing-Song also earns credit, and it is close to X18-2's new claim.
- X18-2's stated claim is also about poems for children.
- A search found X18-1's key wording only in the key. The page still gives the facts the answer uses, as the task needs.

## Word counts (by script)
- **December 5:** the first 62 words end a sentence at "in that weather." Word 60 is "in". I changed 60 to 62 in the
  nine rows, s01.md, the key pages, and d034 to d037. On d037 it is on both the teacher and student pages.
- **December 5 plus The Missing Line:** first-person paragraph 1 has 46 words. 62 + 46 = 108, so "under 110 words
  together" is true.
- **For the lead:** ledger.csv lines 1492, 1496 and 1501 still say "first sixty words".
- **Left:** the practice passage called "first 120 words" ends partway through a sentence (replaced: it now ends at word 119). The sentence before ends at
  word 119. It appears on several pages (d029 to d038), in one items row and in the ledger. It is not the passage for
  these checks.

## Text 01: students would see these passages early (real fault; replaced)
The plans and openers hold each passage back until its exit. These day pages print and read it before then. I did not
rewrite the day order. It affects whole reading blocks, print lists, timing and the text, and the lead owns the text.

| Day | What students see first | Items affected |
|---|---|---|
| 3 | All of part 2: October 9, and October 5 with its commentary ("The door sounded angry", and later lines about "stubborn"). | X03, X03b, then X04 and P4-X1 |
| 4 | October 5 is reread in the Notebook block before the exit. d004 says the poem is only on the ticket, but the exit card prints only the prompt. P4-X1 comes out with X04. | X04, P4-X1 |
| 5 | All of part 3: November 3 (X05's passage), and November 12 with "The pocket made it seem close". | X05, X06, X06c |
| 6 | All of November 12 before X06. X06, X06b and X06c come out together. d006 also expects a closeness label for P6-5. Its current row compares windows and asks about openness. | X06, X06b, X06c |
| 10 | All of part 5, with January 9. The plan and opener hold January 9 for the exit and January 13 until after it. | X10 |
| 11 | All of part 6, with February 6. The plan and opener hold it for the exit. | X11 |

- d003 and d006 also still describe an old painter poem and bench poem. d005 still mentions "its short poem".
- Day 7 correctly holds back December 13 and The Tray. Day 11 also prints February 21, which the plan holds for day 12.
  I did not check the day 12 exit further.
- The commentary shows the answer ideas for X04 and X06. I found no commentary that answers X10 or X11. There, students
  get an early look at the passage they should read cold.

**What a student may see, by the plan:**
- **X04, then P4-X1:** only the October 5 opening, from "The door tries" to "with both hands." P4-X1 comes after X04.
- **X06:** the earlier November 12 lines, then only from "Then I tried a pocket." to "full of things we had nearly
  lost."
- **X06b:** before the pocket passage, as the plan says.
- **X06c:** the rest of November 12, after X06 is collected.
- **X03 and X03b:** all of October 9, first seen at the exit. X03b follows X03.
- **X05:** hold back its November 3 passage until the exit, as the plan says. I did not check X05 further.
- **X10:** January 9, first seen at the exit. Hold back January 13 until after it.
- **X11:** February 6, first seen at the exit.

**Fix for the lead:**
1. Print the passages above on separate sheets given out at each exit. Give out the October 5 and November 12
   commentary only after that exit's items are collected.
2. Change d003 to d006, d010 and d011 to match the plan's reading limits, order and times. Remove the old poem wording
   and fix P6-5's expected answer on d006.
3. Decide how the cold reader gets these passages. Text 01 has one `reading-text` block (lines 41 to 2091) with all the
   entries. `keyread.py` shows every marked block, reserved ones too, so **adding `reserved-text` markers inside text
   01 will not hide the commentary**. Use separate text files, or have the reader follow the directions file, which
   gives these passages. The packet still links text 01, and the directions cannot lock it, so run X04, P4-X1 and X06
   separately if possible.

The directions follow the planned order for these items. Today's day pages do not, until step 2 is done.

## One place to answer
- **Days 9, 13 and 34 to 36:** the day page is the answer form. The matching section of assessment-pages.md and sheets
  034 to 036 now say, "Backup sheet. Use it only in place of today's student page." I took the separate response pages
  off the d009 and d013 materials lists. In materials.csv, that row now covers day 17 only. Its note explains the
  backups. Longer revisions still go on folder pages.
- **Day 13:** the backup sheet's four note lines repeated the role notes. It now says, "Use your revised role notes for
  the discussion."
- **Day 34:** A34a-process is now task 8 and replaces the "Revision note" line. The teacher page splits the existing 25
  minutes into 20 and 5.
- **X03b, P4-X1, X06c, X18-1, X22-2 and X26-2:** the Exit box is the answer place. The extra-records sheets are backups.
  The d003, d004 and d006 print lines now agree. Their materials lists still name the sheets, and I left those.
- Days 27 and 30 still list assessment pages, but their print lines say not to print duplicates. I left them.

## Smaller points
**Fixed:**
- **A09-RF-purpose:** the wrong answer is now "He runs away from the spill." Its error code went from A to O because the
  text never says this.
- **X06c:** explaining "close" is optional. Full-credit sample: "Near is like close. Distant is the opposite of close."
- **X11:** saying that Mina's concern is learned by asking is optional.
- **A36a-infer:** "Make and support an inference..."
- **A27-topic:** the key scores only the introduction. Other rows score the rest. The stem is unchanged.
- **d026:** "Use the explanation in this box for both answers."
- **d022:** the old quiet-room wording now describes the second stanza's quick commands.
- **Day 38:** d038 never asked the discussion question, so I added the one from u01-8.md: "How did reading help the
  writing? Build on another person's idea." The At home page still asked a different question (replaced: it now matches).
- **d030:** the source location is now "for filing only; it is not scored".
- **s01.md, u01-3.md, u01-6.md, u01-7.md, u01-8.md and d036:** these now match the rows on prompts, locations, "none"
  answers, the day 13 key and who scores the day 30 explanation.

**Left, and why** (replaced, except for the sample and text-use points):
- **Samples that do not show a student's answer:** the A34 to A36 RF rows, the A13c and A38b observer rows, A17-groups,
  A17-links and A17-audience, and the A27 and A36b slip rows. I changed only the phrasing samples. A teacher must check
  these (L170).
- **A27-RF-phrasing:** it also says "question voice", but its passages have no question. The reader did not mark it,
  and no other fix needs it, so I left it under FIX.md.
- **A27-precise and A36b-precise:** both still require poetry vocabulary, as A17-precise did. s01.md and u01-6.md do
  too. The lead should decide. I left them for the same reason.
- **A34a:** the key needs a source and poem connection, but the stem asks only for revision from feedback. Its sample
  also says the writer "explained the connection", which is close to A34a-process. The reader did not mark it. The lead
  should decide.
- **C25-reference:** convention-key.md now has the full "none" rule. The row's own key does not, and I did not change
  the row.
- **A07-meaning:** s01.md says Hope lines 1 to 4, but the row says lines 1 to 8. I left both.
- **Text use:** still 75% against the 80% rule. I did not add or relabel any questions to change it.

## Gate and checks (first pass; replaced)
- **Before the first edit:** the gate stored its baseline at commit d64ca17fa: 192 failing lines. The gate warns that
  lines committed after its baseline count as new.
- **After the last course edit:** exit code 1. The lesson check rose from 73 to 77 failing lines. The plan check had no
  new failing lines. Output is in `gate-before.out`, `gate-mid.out` and `gate-after.out` in the helper folder. The
  output also has new note lines, which are not failures.
- **The four new failures:** an `end` item "is not on the student page":
  - d013, A13b-evidence
  - d030, A30-audience
  - d035, A35-range
  - d038, A38c
- **Why they remain:** FIX.md says to fix new failures I cause. The lead's decision takes these four lines off the
  student pages, and the gate wants them printed. I followed the lead's decision. Under FIX.md rule 6, I did not use
  hidden comments or change the items' path to pass the gate. Day 34 is an Application day, so this check does not cover
  A34b-evidence there.
- **Choices for the lead:**
  1. Have the gate skip `end` rows that are scored only from saved work.
  2. Accept these four lines in the baseline.
  3. Print the new "Write nothing here." stems again.

  I suggest choice 1.
- `rows.py check`: 12 files, 0 problems. Against the backup, exactly the 37 planned item rows changed. Each version rose
  by 1, and the items are in the same order. A search found no new em dashes in the Unit 1 pages, the unit plans, s01.md
  or the directions file.

## Other changes for the lead (first pass; replaced)
1. Fix text 01's reading order and the six day pages (above).
2. Choose what to do about the four gate failures.
3. Update the three ledger lines.
4. Regenerate the section skeletons. They still have the old materials days. u01-5.md line 92 and u01-7.md line 85 have
   old prompts. Check the day skeletons too.
5. `keyread.py view` refuses any file with "feedback" in its name, so it will not open `u01-2/meaning-feedback.md`. I
   read this in the code and did not run it. **So A07-meaning cannot be linked to its sheet.** The directions give
   the sheet's wording, but that will not track later changes. The sheet has no answers. Give it a new name and update
   its references, or add a narrow exception in the script.
6. Decide on A27-RF-phrasing, A27-precise, A36b-precise, A34a, A07-meaning and the 120-word passage.

No files need to be deleted.

## Solve again (first-pass list; use the second-pass list)
Full ids.

**Changed rows (37):** s01-X07, s01-X16, s01-A09c, s01-A13b-evidence, s01-A13c-prep, s01-A17-precise,
s01-A17-RF-phrasing, s01-A34-RF-purpose, s01-A34-RF-phrasing, s01-A34-RF-confirm, s01-A35-RF-purpose,
s01-A35-RF-phrasing, s01-A35-RF-confirm, s01-A36-RF-purpose, s01-A36-RF-phrasing, s01-A36-RF-confirm,
s01-A27-reference, s01-A27-spelling, s01-A36b-reference, s01-A36b-spelling, s01-A27-topic, s01-A30-revise,
s01-A30-audience, s01-A34a-process, s01-A34b-action, s01-A34b-form, s01-A34b-evidence, s01-A35-range, s01-A36a-fact,
s01-A36a-infer, s01-A38c, s01-X18-1, s01-X18-2, s01-X22-2, s01-A09-RF-purpose, s01-X06c, s01-X11

**Named by the lead, rows unchanged (8):** s01-X10, s01-A07-meaning, s01-X03b, s01-P4-X1, s01-X04, s01-X06,
s01-A34b-oral, s01-A34b-stage

**Rows unchanged, but their page, backup sheet or teacher directions changed (40):**
- Day 9: s01-A09a-action, s01-A09a-infer, s01-A09b-theme, s01-A09b-summary, s01-A09d
- Day 13: s01-A13a-stated, s01-A13a-infer, s01-A13b, s01-A13c-turn, s01-A13c-role, s01-A13c-question,
  s01-A13c-answer, s01-A13c-link, s01-A13c-review
- Days 26 and 30: s01-X26-1, s01-X26-2, s01-A30-process
- Day 34: s01-A34a, s01-A34b-infer, s01-A34b-narrate
- Day 35: s01-A35-theme, s01-A35-summary, s01-A35-depth, s01-A35-napkin, s01-A35-table, s01-A35-help, s01-A35-many,
  s01-A35-safe, s01-A35-opposite, s01-A35-degree
- Day 36: s01-A36a-sentence
- Exit cards that share X07's sheet: s01-X05, s01-X08
- Day 38: s01-A38b-prep, s01-A38b-turn, s01-A38b-role, s01-A38b-question, s01-A38b-answer, s01-A38b-link,
  s01-A38b-review

The reader should solve X04, P4-X1 and X06 first, before opening text 01. If the packet or run shows text 01 first, use
a separate run for those three.

**Practice and example items on the changed student pages:** their own prompts did not change, and the keyread pack does
not include them. W34 and K34 are now tasks 9 and 10, and d037's reading passage count changed. Other items share pages
that changed elsewhere: P13-1 to P13-3, R26, P26-listen, P26-1, W26-1, W26-2, W30-1, W35, d037's items, P38-1 and W38.

## Not checked (first pass)
- built PDFs and printed pages
- live talk, reading and performance, and the students' real folders
- how long the tasks take with students
- a blind read: I have seen the keys, so I cannot clear any item
- whether full-credit samples match real student work; a teacher must check this (L170)
- the rest of Unit 1 for passages shown early: I compared day pages with the plans only on days 3 to 7, 10 and 11

**Rules (first pass):** I did not follow FIX.md rule 7 on the four failures above, because of the lead's decision. I know of no other
rule broken. I also listed the file names in `_scratch/keyread/`, which include other courses' names, and opened no
other course's files there. I read keyread.py to check points 3 and 5. I did not run git or keyread.py, or start an
agent. I edited only this course's files, my helper folder, the directions file and this report. The gate also wrote
its usual files under `build/gates/`.

## Second pass

Date 2026-11-30. This follows the lead's second-pass decisions. Nothing is cleared. All item ids start with `s01-`.

**Open for the lead:**
1. **Days 20 to 26:** the profile choice can show held exit passages early. I left this because it needs a planning
   choice (below).
2. Texts 08 and 09 still say that whole versions are read on day 8. Their hold marks and reading notes are the lead's.
3. Ledger, skeleton and ids-registry changes (below).
4. Unit text use is still 75% against 80%. I did not add or relabel any questions.

### Gate
- **Last gate, after the last course edit: exit code 0, 192 failing lines, 0 new failures** (`gate-pass2.out`). It
  lists 89 new note lines, which are not failures. The plan check has no new failures. `rows.py check`: 12 files,
  0 problems.
- **Two earlier runs exited 1:** one had 11 failures and the next had 3 (`gate-pass2-mid.out`, `gate-pass2-mid2.out`).
  They were mainly "Before class" word limits, plus d003 printing to three sides and the d027 teacher page. I shortened
  repeated setup wording on those pages. No task, hold or minute was removed.
- **Two wording cuts to check:**
  - d008 no longer says "Print current sheets listed above." Its print list still covers this.
  - d027 now says "Teacher-only records, not student tasks" instead of "Teacher-only component records, not extra
    student tasks".
- I did not use `--baseline`, hide any text, or change any item's path or scripts/.

### 1. Stems printed
These stems now print on their own, with no answer space and no "Record" wording:
- **d013, A13b-evidence:** after A13b's work space
- **d030, A30-audience:** as task 2, after A30-process
- **d035, A35-range:** after A35-degree
- **d038, A38c:** under "Folder."
- **d034, A34b-evidence:** after A34b-stage. You did not list this one, and the gate does not check day 34. I added it
  because you said each end item has to print.

In these five rows, the step "omit from student response pages" was no longer true. It now says, "Component record
scored from saved work; students write nothing."

### 2. Held passages
I compared every unit 1 exit and end item that uses a text with the plan's holds. I found more early readings on days
2, 8, 12, 14 and 15. Day 7's student copies were already right, but a line about Omar's letter gave away X07. I removed
it.

**Sixteen new student sheets.** A script checked that each one matches its source line by line and that the sheets on
disk match that output:

| Day | Sheet | Words | Comes out |
|---|---|---|---|
| 2 | u01-1/reading-002.md | 208 | X02 |
| 3 | u01-1/reading-003.md | 213 | X03, then X03b |
| 4 | u01-1/reading-004.md | 30 | X04, then P4-X1 |
| 4 | u01-1/reading-004-later.md | 165 | after P4-X1 is collected |
| 5 | u01-2/reading-005.md | 214 | X05 |
| 5 | u01-2/reading-005-later.md | 201 | after X05 |
| 6 | u01-2/reading-006.md | 18 | X06 |
| 6 | u01-2/reading-006-later.md | 89 | after X06 and X06b, for X06c |
| 7 | u01-2/reading-007.md | 206 | X07 |
| 8 | u01-2/reading-008.md | 124 | X08 |
| 10 | u01-3/reading-010.md | 209 | X10, kept in folders for the day 11 and 15 turns |
| 10 | u01-3/reading-010-later.md | 199 | after the exit |
| 11 | u01-3/reading-011.md | 210 | X11, kept for P12-3 |
| 12 | u01-3/reading-012.md | 195 | X12 |
| 14 | u01-4/reading-014.md | 197 | X14 |
| 15 | u01-4/reading-015.md | 191 | X15 |

- **N9, P9 and S9 (day 9) and N13 (day 13)** did not need new sheets. Their pages already print them on separate covered
  copies.
- **Now matching:** day pages, print lists, At home steps, the plans and openers for sections 1.1 to 1.4, and
  materials.csv. The materials lists did not need new rows because the exit-cards rows now name the sheets.
- **s01.md:** its day list is generated from days.csv, and its notes send readers to the section plan's reservation
  schedule. Its other reading lines did not need changes for the holds.

**Reading in the main block.** The first-read blocks are shorter than a whole part (about 1,000 words, nine minutes).
I did not add work to fill the time. No block's total minutes changed.

| Day | Words | About | Note |
|---|---|---|---|
| 2 | 824 | 7 min | |
| 3 | 618 | 5 min | short |
| 4 | 205 | 2 min | October 2, in the Notebook block |
| 5 | 635 | 5.5 min | includes Frost; short |
| 6 | not counted | 2 min | leaves 8 for glosses |
| 7 | 898 | 8 min | includes Hope; 7 for tracking and glosses |
| 8 | 317 | 3 min | leaves 7 for labels |
| 10 | 716 | 6 min | includes Dream Variation |
| 11 | 597 | 5 min | short |
| 12 | 267 | 2 min | in a 10-minute slot; short |
| 14 | 808 | 7 min | |
| 15 | 834 | 7 min | |

- **Exits with full entries:** at 120 words a minute, 191 to 214 words take about 1.6 to 1.8 of the four response
  minutes. **This is tight and has not been tried with students.**
- **Day 4 Independent reading:** P4-X1 takes two minutes, then the commentary takes about 1.5.
- **Day 8 Independent reading:** after collection, the first-person and scene endings (78 words) are performed. This
  uses 1.5 of the 2.5 minutes set aside for notes and transitions, leaving one. Marking stays at 17.5.
- **Day 10 exit (8 minutes):** 2 reading, 1 preparing, 4.5 listening, 0.5 filing. January 13 takes about two minutes
  later.
- **Marking:** X03b and P4-X1 are marked after class. The pages give no minutes for that.
- **Day 6:** X06b is now a separate practice choice before the pocket passage. P6-5 expects openness, as its row says.

**Old wording:** the old painter, bench, cloth, "short poem", shell, Raj and Sima, puppet and Frost-birthplace wording is
gone from the day pages. Final searches found only fair uses, such as Grandma's bench. u01-1.md and u01-4.md still tell
the data owner to retire the old cards. Days 20 and 21 now use the Williams claims in K20-1 and K21-1. P14-1's page now
matches its row.

**Text 01:** I changed only the reading notes, the part table and a new table of held passages, and added 14 comments
like N9's. A script confirmed that **no book words changed**. The comments sit between stanzas, and the gate and sheet
checks pass. One comment covers both the pocket passage and the rest of November 12. A second would have split a stanza.

**Daily differences I found and left for the lead:**
- **Day 8 note in days.csv:** it still says "Read both whole retellings and the whole scene." The note feeds a generated
  list in s01.md, so I left it. Suggested: "Read the earlier parts of both retellings and the scene; the endings follow
  at the exit."
- **Children heard in discussion roles:**
  - Day 4: the page says children 7 to 12. The section plan and opener say 13 to 24.
  - Day 8: the page says 13 to 18. The section plan and the section 1.1 opener say 25 to 30.
- **X10:** the plan says to collect preparation slips, but d010 has students prepare in their heads.
- **Order notes from the gate (not failures):** d006 prints P6-10 before X06c, as before. d038 prints W38 before A38c.

### 3. Renamed sheet
- `u01-2/meaning-record.md` replaces `meaning-feedback.md`. It adds only "Use the whole poem."
- I checked the backup copy, then moved the old file to
  `S:/CurioClass-archive/english-language-arts-grade-4-renamed-meaning-sheet-2026-11-30/`. It matches the backup.
  Nothing was deleted.
- I updated d007 to d009, opener 1.2, materials.csv, sources.csv and the directions.
- The source id `u1-meaning-feedback` did not change. The material name "poem meaning feedback sheet" also stays. It is
  the row's key, so changing it would mean deleting and adding a row.
- **For the lead:** ids-registry.csv line 29580 still has `piece:english-language-arts-grade-4:u01-2/meaning-feedback.md`
  and its path. Use `meaning-record.md` in both places. Line 39574 is the source id and stays.

### 4. Your decisions
- **A27-RF-phrasing:** fixed as A17 was. A09-RF-phrasing still says "question voice".
- **A27-precise and A36b-precise:** nothing asked for a poetry word before. The A27-topic stem, d026, d027 and
  folder-pages.md now do. d027 also says, "A poetry word names something about poems." Any fair poetry word counts. A27-topic still
  scores only the introduction. A17-precise did not change.
- **A34a:** the stem now asks for the source and poem connection. Only A34a-process scores the explanation. The sample
  no longer explains the change.
- **A07-meaning:** the whole poem is open. The row, key, sheet, s01.md and u01-2.md agree. Qualities of hope from any
  part of the poem earn credit.
- **119 words:** these end at "stayed." I changed the passage on d029, d031 to d033, d035, d036 and d038, in u01-7.md
  and in F37-meaning. The day 29 total is now 188 words. General wording such as "120 words a minute" stays. I found no
  separate key section for F37-meaning. Its answer is in the row.
- **C25-reference:** its row now has the full "none" rule. **C25-spelling** has it too, because its stem lets a student
  who wrote "none" leave it blank. convention-key.md matches both rows.
- **Day 38 At home:** it now asks the discussion question. I found no reason for a different one.
- **X18-1 and X18-2:** the old X18-2 claim did give away an X18-1 answer. The new one is **"Rossetti was an adult when
  Sing-Song came out."**
  - It is an inference: the sentences say she wrote "while young" and that Sing-Song was "a later book". They never say
    "adult".
  - It gives no reason for her to keep writing, so it does not answer X18-1. The full profile agrees with it.
  - I rejected claims about many years of writing, practice, illness and children as readers. They were close to being
    stated or could be used to answer X18-1. X18-1 did not change. Both X18-2 wrongs still fit.
  - **Risk:** "later" could mean still young, so the inference relies on "later book" meaning she had grown up. Ask the
    next reader to test whether a student could fairly label it another way.

### 5. Rows, keys and set checks
35 item rows changed, each up one version (a blank counts as 1). One wrongs row, six materials rows and one sources row
also changed. Other rows in those tables, and all of days.csv and ledger.csv, match the second-pass backup. Key pages
were updated from the rows. X18-2 and the C25 keys were edited by hand.

I checked each changed item with its stem, page, sheet, text, key, samples and wrongs, plus the items scored with it. I
wrote these fixes, so this is not a blind read.

**Version only (16):** s01-X02, s01-X03, s01-X03b, s01-P4-X1, s01-X04, s01-X05, s01-X06, s01-X06b, s01-X06c, s01-X07, s01-X08, s01-X10, s01-X11, s01-X12, s01-X14, s01-X15. Their text references already named the held passages. Most of these passages now
appear for the first time at the exit, so the items are harder than their old pages made them. X06b is now done before
X06, apart from the exit. X07's passage was already held, but its page gave the answer away.

**Other changed rows:**

**s01-A13b-evidence** (version 3 to 4)
- steps, old: `same D13b response | no added sitting | feedback 13, revise 14, score 15 | Teacher-only component record; omit from student response pages.`
- steps, new: `same D13b response | no added sitting | feedback 13, revise 14, score 15 | Component record scored from saved work; students write nothing.`

**s01-A30-audience** (version 3 to 4)
- steps, old: `same eligible revision, no added sitting, score 31 | Teacher-only component record; omit from student response pages.`
- steps, new: `same eligible revision, no added sitting, score 31 | Component record scored from saved work; students write nothing.`

**s01-A34b-evidence** (version 3 to 4)
- steps, old: `same responses | no new sitting | Teacher-only component record; omit from student response pages.`
- steps, new: `same responses | no new sitting | Component record scored from saved work; students write nothing.`

**s01-A35-range** (version 3 to 4)
- steps, old: `dated N9, D34b prose and scene, and Dust of Snow responses; accurate understanding of each form, with support recorded; locations not required | no new sitting | Teacher-only component record; omit from student response pages.`
- steps, new: `dated N9, D34b prose and scene, and Dust of Snow responses; accurate understanding of each form, with support recorded; locations not required | no new sitting | Component record scored from saved work; students write nothing.`

**s01-A38c** (version 3 to 4)
- steps, old: `dates, varied tasks/purposes/audiences, extended process | no new sitting | Teacher-only component record; omit from student response pages.`
- steps, new: `dates, varied tasks/purposes/audiences, extended process | no new sitting | Component record scored from saved work; students write nothing.`

**s01-A27-RF-phrasing** (version blank to 2)
- samples, old: `Observer: accurate successive readings; question voice and phrasing preserve sense. | Observer: ignores question and sentence boundaries.`
- samples, new: `Observer: accurate successive readings; phrasing continues across short lines and stops come at sentence endings. | Observer: ignores phrase and sentence boundaries.`

**s01-A27-topic** (version 2 to 3)
- stem, old: `Revise your essay using the written feedback from day 26.`
- stem, new: `Revise your essay with precise words and a poetry word, using day 26's written feedback.`

**s01-A27-precise** (version blank to 2)
- answer, old: `uses precise nouns and poetry vocabulary. Other grounded responses work.`
- answer, new: `Uses precise nouns and at least one poetry word. Any fair poetry word counts, such as line, image or stanza. Other grounded responses work.`
- steps, old: `uses precise nouns and poetry vocabulary | Written feedback 26, independent revision 27, score 36. Shared 40 minutes: 8 topic/groups, 10 development, 6 links, 5 precision, 6 close, 5 process. No extra sitting for records.`
- steps, new: `Uses precise nouns and at least one poetry word. Any fair poetry word counts, such as line, image or stanza. | Written feedback 26, independent revision 27, score 36. Shared 40 minutes: 8 topic/groups, 10 development, 6 links, 5 precision, 6 close, 5 process. No extra sitting for records.`

**s01-A36b-precise** (version blank to 2)
- answer, old: `uses precise nouns and poetry vocabulary. Other grounded responses work.`
- answer, new: `Uses precise nouns and at least one poetry word. Any fair poetry word counts, such as line, image or stanza. Other grounded responses work.`
- steps, old: `uses precise nouns and poetry vocabulary | Written feedback 26, independent revision 27, score 36. Outside-class audit of retained work; no new sitting on day 36.`
- steps, new: `Uses precise nouns and at least one poetry word. Any fair poetry word counts, such as line, image or stanza. | Written feedback 26, independent revision 27, score 36. Outside-class audit of retained work; no new sitting on day 36.`

**s01-A34a** (version 2 to 3)
- stem, old: `Revise your presentation using day 33's written feedback.`
- stem, new: `Revise how your presentation connects a source to your poem, using day 33's written feedback.`
- answer, old: `A meaningful source/poem connection responds to actual earlier written feedback.`
- answer, new: `The revised presentation makes a meaningful source and poem connection that responds to day 33's written feedback. A34a-process alone scores the explanation of the change.`
- steps, old: `Meaningful source/poem connection responds to actual earlier written feedback. | Product uses 20 of shared 25 minutes; process uses five. | Shape: independent presentation revision.`
- steps, new: `Meaningful source and poem connection responds to day 33's written feedback; the explanation of the change is scored only in A34a-process. | Product uses 20 of shared 25 minutes; process uses five. | Shape: independent presentation revision.`
- samples, old: `I put source words beside my changed line and explained the connection. | I changed the border but kept the unexplained claim.`
- samples, new: `My revised presentation puts the source words beside the poem line they changed. | I changed the border but kept the unexplained claim.`

**s01-A07-meaning** (version 2 to 3)
- answer, old: `Hope is imagined as a persistent singing bird, suggesting encouragement through difficulty.`
- answer, new: `Hope is imagined as a persistent singing bird, suggesting encouragement through difficulty. Other qualities of hope from anywhere in the poem also work, such as staying, warming or asking for nothing.`
- steps, old: `figurative referent hope | persistence through trouble | feedback 7, revise 8, finalize 9`
- steps, new: `figurative referent hope | a quality the poem gives hope, such as persistence, comfort or asking for nothing | feedback 7, revise 8, finalize 9`
- text_ref, old: `lines 1 to 8`
- text_ref, new: `whole poem`

**s01-F37-meaning** (version blank to 2)
- text_ref, old: `Taught December 5 span, first 120 words.`
- text_ref, new: `Taught December 5 span, first 119 words.`

**s01-C25-reference** (version 2 to 3)
- answer, old: `Actual entry and reference identified for a genuinely doubtful spelling; no prescribed word.`
- answer, new: `Actual entry and reference identified for a genuinely doubtful spelling; no prescribed word. If the student wrote none, mark this not yet seen, not wrong. Use a later real spelling check from the dated folder.`
- steps, old: `Retain initial independent slip. | Give dated feedback 26 without corrected answer. | Independently revise 27. | Audit convention component 36.`
- steps, new: `If the student wrote none, mark this not yet seen, not wrong. Use a later real spelling check from the dated folder. | Retain initial independent slip. | Give dated feedback 26 without corrected answer. | Independently revise 27. | Audit convention component 36.`

**s01-C25-spelling** (version 2 to 3)
- answer, old: `The final word matches every letter in the consulted entry.`
- answer, new: `The final word matches every letter in the consulted entry. If the student wrote none, mark this not yet seen, not wrong. Use a later real spelling check from the dated folder.`
- steps, old: `Retain initial independent slip. | Give dated feedback 26 without corrected answer. | Independently revise 27. | Audit convention component 36.`
- steps, new: `If the student wrote none, mark this not yet seen, not wrong. Use a later real spelling check from the dated folder. | Retain initial independent slip. | Give dated feedback 26 without corrected answer. | Independently revise 27. | Audit convention component 36.`

**s01-X18-2** (version 4 to 5)
- stem, old: `Claims: / Rossetti's later book contained poems for children. / Rossetti thought children could enjoy poetry. /  / Label each supplied claim as stated or inferred.`
- stem, new: `Claims: / Rossetti's later book contained poems for children. / Rossetti was an adult when Sing-Song came out. /  / Label each supplied claim as stated or inferred.`
- answer, old: `First claim: stated. Second claim: inferred. Sing-Song, her book of poems for children, supports the inference. Full credit needs only the two labels.`
- answer, new: `First claim: stated. Second claim: inferred. She wrote poems while young, and Sing-Song was a later book. These details support the inference. Full credit needs only the two labels.`
- steps, old: `Shape: Classify two supplied claims using the reserved Rossetti sentences. | First claim: stated. Second claim: inferred. Sing-Song, her book of poems for children, supports the inference. Full credit needs only the two labels. | One scale: shown; shown with help; not yet seen.`
- steps, new: `Shape: Classify two supplied claims using the reserved Rossetti sentences. | First claim: stated. Second claim: inferred. She wrote poems while young, and Sing-Song was a later book. These details support the inference. Full credit needs only the two labels. | One scale: shown; shown with help; not yet seen.`

**s01-P15-5** (version blank to 2)
- text_ref, old: `whole part 8; component labels, not a full resolution explanation`
- text_ref, new: `June 2 and June 9 only; June 16 remains reserved until X15; component labels, not a full resolution explanation`

**s01-P16-3** (version blank to 2)
- text_ref, old: `taught rehearsal case; X15 repair without held puppet case`
- text_ref, new: `February 3, taught rehearsal entry; X15 repair without June 16`

**s01-P11-7** (version 2 to 3)
- text_ref, old: `part 6 only; excludes N13`
- text_ref, new: `February 3, 10 and 14; February 6 and 21 remain reserved; excludes N13`

**s01-P11-8** (version 2 to 3)
- text_ref, old: `parts 1 to 6; no future companions`
- text_ref, new: `parts 1 to 6; February 6 open only after X11; February 21 reserved until X12; no future companions`

**The wrongs row (A27-RF-phrasing)**, shown, old: `Observer: ignores question and sentence boundaries.` New: `Observer:
ignores phrase and sentence boundaries.`

**materials.csv, family note**
- made_day, old: `81`
- made_day, new: `1`

**materials.csv, family note**
- used_days, old: `81`
- used_days, new: `1`

**materials.csv, family note**
- kept_in, old: `send home`
- kept_in, new: `unit 1 folder`

**materials.csv, family note**
- note, old: `family.md; English and Spanish.`
- note, new: `courses/english-language-arts-grade-4/u01-1/family.md; English and Spanish; one note each.`

**materials.csv, section 1.1 independent exit cards**
- note, old: `courses/english-language-arts-grade-4/u01-1/exit-cards.md; half-sheet tickets, only current case. Day 3 summary, day 4 rhythm and day 6 relationships use separate timed Exit boxes. Keep key separate.`
- note, new: `courses/english-language-arts-grade-4/u01-1/exit-cards.md; half-sheet tickets, only current case. Day 3 summary, day 4 rhythm and day 6 relationships use separate timed Exit boxes. Keep key separate. Reading sheets: courses/english-language-arts-grade-4/u01-1/reading-002.md; courses/english-language-arts-grade-4/u01-1/reading-003.md; courses/english-language-arts-grade-4/u01-1/reading-004.md; courses/english-language-arts-grade-4/u01-1/reading-004-later.md. Keep each sheet covered until its named exit. Keep each later sheet covered until that exit is collected.`

**materials.csv, section 1.2 independent exit cards**
- note, old: `courses/english-language-arts-grade-4/u01-2/exit-cards.md; half-sheet tickets, only current case. Day 3 summary, day 4 rhythm and day 6 relationships use separate timed Exit boxes. Keep key separate.`
- note, new: `courses/english-language-arts-grade-4/u01-2/exit-cards.md; half-sheet tickets, only current case. Day 3 summary, day 4 rhythm and day 6 relationships use separate timed Exit boxes. Keep key separate. Reading sheets: courses/english-language-arts-grade-4/u01-2/reading-005.md; courses/english-language-arts-grade-4/u01-2/reading-005-later.md; courses/english-language-arts-grade-4/u01-2/reading-006.md; courses/english-language-arts-grade-4/u01-2/reading-006-later.md; courses/english-language-arts-grade-4/u01-2/reading-007.md; courses/english-language-arts-grade-4/u01-2/reading-008.md. Keep each sheet covered until its named exit. Keep each later sheet covered until that exit is collected.`

**materials.csv, section 1.3 independent exit cards**
- note, old: `courses/english-language-arts-grade-4/u01-3/exit-cards.md; half-sheet tickets, only current case. Day 3 summary, day 4 rhythm and day 6 relationships use separate timed Exit boxes. Keep key separate.`
- note, new: `courses/english-language-arts-grade-4/u01-3/exit-cards.md; half-sheet tickets, only current case. Day 3 summary, day 4 rhythm and day 6 relationships use separate timed Exit boxes. Keep key separate. Reading sheets: courses/english-language-arts-grade-4/u01-3/reading-010.md; courses/english-language-arts-grade-4/u01-3/reading-010-later.md; courses/english-language-arts-grade-4/u01-3/reading-011.md; courses/english-language-arts-grade-4/u01-3/reading-012.md. Keep each sheet covered until its named exit. Keep each later sheet covered until that exit is collected.`

**materials.csv, section 1.4 independent exit cards**
- note, old: `courses/english-language-arts-grade-4/u01-4/exit-cards.md; half-sheet tickets, only current case. Day 3 summary, day 4 rhythm and day 6 relationships use separate timed Exit boxes. Keep key separate.`
- note, new: `courses/english-language-arts-grade-4/u01-4/exit-cards.md; half-sheet tickets, only current case. Day 3 summary, day 4 rhythm and day 6 relationships use separate timed Exit boxes. Keep key separate. Reading sheets: courses/english-language-arts-grade-4/u01-4/reading-014.md; courses/english-language-arts-grade-4/u01-4/reading-015.md. Keep each sheet covered until its named exit.`

**materials.csv, complete taught reading copies**
- note, old: `Read only named whole texts/parts; about nine minutes per 1,050 words. Part 1 day 2, part 2 day 3, part 3 day 5, part 4 day 7, part 5 day 10, part 6 day 11, part 7 day 14, part 8 day 15. N9 first 9, N13 first 13. Keep all other reserved companions off teaching copies. Reserve September 20 for 2, October 9 for 3, October 5 opening for 4, November 3 for 5, pocket passage for 6, December 13 for 7, story endings for 8, January 9 for 10, February 6 for 11, February 21 for 12, March 11 for 14 and June 16 for 15. Later commentary waits until collection.`
- note, new: `Read only the named texts and entries. Held passages print on their own reading sheets, never on these copies. Part 1 day 2, part 2 day 3, part 3 day 5, part 4 day 7, part 5 day 10, part 6 day 11, part 7 day 14, part 8 day 15. N9 first 9, N13 first 13. Keep all other reserved companions off teaching copies. Reserve September 20 for 2, October 9 for 3, all of October 5 for 4, opening first and commentary after P4-X1, November 3 for 5 and November 1 after it, pocket passage for 6 and the remaining November 12 commentary after X06 and X06b, December 13 for 7, story endings for 8, January 9 for 10 and January 13 after it, February 6 for 11, February 21 for 12, March 11 for 14 and June 16 for 15. Later commentary waits until collection.`

**materials.csv, poem meaning feedback sheet**
- note, old: `courses/english-language-arts-grade-4/u01-2/meaning-feedback.md; response 7, written feedback, revision 8, final record 9.`
- note, new: `courses/english-language-arts-grade-4/u01-2/meaning-record.md; response 7, written feedback, revision 8, final record 9.`

**materials.csv, authorized reading leaves**
- made_day, old: `102`
- made_day, new: `18`

**materials.csv, authorized reading leaves**
- used_days, old: `102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119`
- used_days, new: `18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38`

**materials.csv, authorized reading leaves**
- kept_in, old: `dated folder`
- kept_in, new: `folder`

**materials.csv, authorized reading leaves**
- note, old: `Use only the registered texts and passage limits in days.csv. Print exit passages and assessment text packets separately.`
- note, new: `Use existing supplies. Print assigned leaves, preserving lines and paragraph numbers; exclude future companions.`

**materials.csv, authorized reading leaves**
- made_day, old: `102`
- made_day, new: `81`

**materials.csv, authorized reading leaves**
- used_days, old: `102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119`
- used_days, new: `81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101`

**materials.csv, authorized reading leaves**
- kept_in, old: `dated folder`
- kept_in, new: `separate teacher-held envelopes`

**materials.csv, authorized reading leaves**
- note, old: `Use only the registered texts and passage limits in days.csv. Print exit passages and assessment text packets separately.`
- note, new: `Slice the named registered readings at the release boundaries. Project one released selection if copies are unavailable.`

**materials.csv, individual rereading record**
- made_day, old: `122`
- made_day, new: `82`

**materials.csv, individual rereading record**
- used_days, old: `122 124 127 129 132 134 137 139 142 144 147 149 152 154`
- used_days, new: `82 84 87 89 92 94 97 99`

**materials.csv, individual rereading record**
- per, old: `group`
- per, new: `room`

**materials.csv, individual rereading record**
- note, old: `courses/english-language-arts-grade-4/u04-1/rereading-record.md`
- note, new: `rereading-record.md; use actual retained records only.`

**materials.csv, individual rereading record**
- made_day, old: `122`
- made_day, new: `102`

**materials.csv, individual rereading record**
- used_days, old: `122 124 127 129 132 134 137 139 142 144 147 149 152 154`
- used_days, new: `102 104 107 109 112 114 117 119`

**materials.csv, individual rereading record**
- note, old: `courses/english-language-arts-grade-4/u04-1/rereading-record.md`
- note, new: `courses/english-language-arts-grade-4/u03-1/rereading-record.md; use actual records, including poetry only when observed.`

**materials.csv, unit record sheet**
- made_day, old: `120`
- made_day, new: `102`

**materials.csv, unit record sheet**
- used_days, old: `120 121 122 123 124 125 126 127 128 129 130 131 132 133 134 135 136 137 138 139 140 141`
- used_days, new: `102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119`

**materials.csv, unit record sheet**
- note, old: `courses/english-language-arts-grade-4/u04-1/record.md`
- note, new: `courses/english-language-arts-grade-4/u03-1/record.md`

**materials.csv, discussion note**
- made_day, old: `143`
- made_day, new: `128`

**materials.csv, discussion note**
- used_days, old: `143 145 147`
- used_days, new: `128 134 140`

**materials.csv, discussion note**
- kept_in, old: `research folder`
- kept_in, new: `reading folder`

**materials.csv, discussion note**
- note, old: `courses/english-language-arts-grade-4/u04-5/discussion-note.md`
- note, new: `courses/english-language-arts-grade-4/u04-2/discussion-note.md`

**sources.csv, u1-meaning-feedback**
- citation, old: `courses/english-language-arts-grade-4/u01-2/meaning-feedback.md`
- citation, new: `courses/english-language-arts-grade-4/u01-2/meaning-record.md`

**sources.csv, u1-meaning-feedback**
- status, old: `written: courses/english-language-arts-grade-4/u01-2/meaning-feedback.md`
- status, new: `written: courses/english-language-arts-grade-4/u01-2/meaning-record.md`

### Days 20 to 26: planning conflict, not changed (FIX.md rule 6)
The u01-5 plan has everyone read the whole Rossetti profile on day 20. But d020, the day 20 note in days.csv and P20-2
let each child read any whole profile except Williams's. Some choices show exit passages early:
- **Frost or Dickinson:** X20's passage.
- **Frost:** also X21's sentences and X26-1's paragraph 3.
- **Hughes:** X22-1's paragraph 4.

Choices:
1. Everyone reads Rossetti, with limits on essay subjects.
2. Keep the choice, but leave the held paragraphs off profile copies until their exits.
3. Choose new exit passages.
4. Drop the hold claims and call these exits familiar-text transfer.

A page edit alone cannot settle this. The choice affects essay subjects, whole-profile reading and exit passages.

### For the lead
- **Texts 08 and 09:** mark the endings as held until X08. Text 08's note (line 22) says days 8 and 11 read the whole
  tellings. Text 09's note (line 22) says days 8 and 11 stage the whole scene. On day 8, both should stop before the
  endings until after X08 is collected. Day 11 can stay whole.
- **Section skeletons to rebuild:** all eight for unit 1, u01-1 to u01-8, because their rows, materials or s01.md lines
  changed. Known old lines:
  - u01-2.md: 96 and 113 (A07-meaning), and 393, 416 and 437 (old sheet path)
  - u01-5.md: 92 (the old day 36 prompt) and 108 (X18-2)
  - u01-6.md: 87 and 119 (A27)
  - u01-7.md: 85 (A34a)
  - the old materials days from the first pass
- **Day skeletons:** rebuild any that exist for changed days or rows. I did not check these.
- **Samples:** generic and observer samples still need a teacher's check (L170).
- **No files need to be deleted.**

### Ledger changes (47 rows)
I did not edit ledger.csv. Line numbers are from the current file, counting the header as line 1. Check the old text
before you edit, because line numbers can move.
- **Three "first sixty words" rows:** 1492, 1496 and 1501.
- **Four 120-word rows:** 1451, 1470, 1487 and 1515.
- **Old exit-card rows:** for 387 to 404, 469 to 472, 1299, 1389 and 1390, I suggest only a note that the old card was
  replaced. They describe cards that the current exits no longer use.
- The rest cover the holds, X18-2, P4-X1 and day 20.

**Line 369**
- Entry, unchanged: `A Notebook of Small Things, parts 3 and 4`
- Note, old: `g4-u1-01; separate The Tray first read day 9; Part 3 read day 5; complete part 4 through December 19 read today; The Tray excluded`
- Note, new: `g4-u1-01; separate The Tray first read day 9; Part 3 read day 5, with November 3 at the exit, November 1 after it, and the end of November 12 at the day 6 exit; part 4 through December 19 read today, with December 13 at the exit; The Tray excluded`

**Line 370**
- Entry, unchanged: `A Notebook of Small Things, parts 5 and 6`
- Note, old: `g4-u1-01; A Whole Afternoon first read day 13; Part 5 complete day 10; part 6 complete day 11; N13 held until day 13.`
- Note, new: `g4-u1-01; A Whole Afternoon first read day 13; Part 5 read day 10, with January 9 at the exit and January 13 after it; part 6 read day 11, with February 6 at the exit and February 21 at the day 12 exit; N13 held until day 13.`

**Line 377**
- Entry, unchanged: `The Missing Line and The Missing Line: A Scene`
- Note, old: `g4-u1-08 and g4-u1-09; whole taught versions; reserved companions excluded; g4-u1-08/g4-u1-09 whole taught versions; N9/P9/S9 excluded`
- Note, new: `g4-u1-08 and g4-u1-09; whole taught versions; reserved companions excluded; g4-u1-08/g4-u1-09 whole taught versions; N9/P9/S9 excluded; endings on reading-008.md, first read at the day 8 exit and performed after X08 is collected`

**Line 387**
- Entry, unchanged: `s01-X03: fallen tower and wider base`
- Note, old: `Corrected case: the unseen painter runs out of paint and uses striped cloth. The old tower label is stale; only the items.csv painter stimulus is administered.`
- Note, new: `Corrected case: the unseen painter runs out of paint and uses striped cloth. The old tower label is stale; only the items.csv painter stimulus is administered; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 388**
- Entry, unchanged: `s01-X03 original short assessment companion: fallen tower and wider base`
- Note, old: `Corrected text: the unseen paint-and-cloth poem printed in s01-X03. Shared g4-u1-x03 registration remains missing outside this job scope. Never taught before response time.`
- Note, new: `Corrected text: the unseen paint-and-cloth poem printed in s01-X03. Shared g4-u1-x03 registration remains missing outside this job scope. Never taught before response time; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 389**
- Entry, unchanged: `s01-X04: lid and gutter sound poem`
- Note, old: `reserved exit only, never a teaching example; administered only; never practiced`
- Note, new: `reserved exit only, never a teaching example; administered only; never practiced; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 390**
- Entry, unchanged: `s01-X04 original short assessment companion: lid and gutter sound poem`
- Note, old: `text owner must register and place on file before day writing; stimulus fixed in section plan; administered only; fixed in section plan, now items.csv; shared text registration still needed`
- Note, new: `text owner must register and place on file before day writing; stimulus fixed in section plan; administered only; fixed in section plan, now items.csv; shared text registration still needed; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 391**
- Entry, unchanged: `s01-X05: sock poem and breathing-curtain response`
- Note, old: `reserved exit only, never a teaching example; administered only; never practiced; shared text registration still needed`
- Note, new: `reserved exit only, never a teaching example; administered only; never practiced; shared text registration still needed; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 392**
- Entry, unchanged: `s01-X05 original short assessment companion: sock poem and breathing-curtain response`
- Note, old: `text owner must register and place on file before day writing; stimulus fixed in section plan; administered only; never practiced; shared text registration still needed`
- Note, new: `text owner must register and place on file before day writing; stimulus fixed in section plan; administered only; never practiced; shared text registration still needed; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 393**
- Entry, unchanged: `s01-X06: bench-island and coat-sails poem`
- Note, old: `reserved exit only, never a teaching example; administered only; never practiced; shared text registration still needed`
- Note, new: `reserved exit only, never a teaching example; administered only; never practiced; shared text registration still needed; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 394**
- Entry, unchanged: `s01-X06 original short assessment companion: bench-island and coat-sails poem`
- Note, old: `text owner must register and place on file before day writing; stimulus fixed in section plan; administered only; never practiced; shared text registration still needed`
- Note, new: `text owner must register and place on file before day writing; stimulus fixed in section plan; administered only; never practiced; shared text registration still needed; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 395**
- Entry, unchanged: `s01-X07: paper bridge and call it a day`
- Note, old: `reserved exit only, never a teaching example; Administered only, never practiced; shared text registration still needed`
- Note, new: `reserved exit only, never a teaching example; Administered only, never practiced; shared text registration still needed; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 396**
- Entry, unchanged: `s01-X07 original short assessment companion: paper bridge and call it a day`
- Note, old: `text owner must register and place on file before day writing; stimulus fixed in section plan; Exact existing stimulus, administered only; shared text registration still needed`
- Note, new: `text owner must register and place on file before day writing; stimulus fixed in section plan; Exact existing stimulus, administered only; shared text registration still needed; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 397**
- Entry, unchanged: `s01-X08: Iris and Theo missing the bell`
- Note, old: `reserved exit only, never a teaching example; Administered only; never practiced; shared text registration still needed`
- Note, new: `reserved exit only, never a teaching example; Administered only; never practiced; shared text registration still needed; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 398**
- Entry, unchanged: `s01-X08 original short assessment companion: Iris and Theo missing the bell`
- Note, old: `text owner must register and place on file before day writing; stimulus fixed in section plan; Exact existing assessment stimulus only; shared text registration still needed`
- Note, new: `text owner must register and place on file before day writing; stimulus fixed in section plan; Exact existing assessment stimulus only; shared text registration still needed; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 399**
- Entry, unchanged: `s01-X10: shell grooves and hand-followed paths`
- Note, old: `reserved exit only, never a teaching example; Reserved oral exit, first encountered at response time; no writing; later due turns 11 and 15.`
- Note, new: `reserved exit only, never a teaching example; Reserved oral exit, first encountered at response time; no writing; later due turns 11 and 15; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 400**
- Entry, unchanged: `s01-X10 original short assessment companion: shell grooves and hand-followed paths`
- Note, old: `text owner must register and place on file before day writing; stimulus fixed in section plan; Exact source on file in exit-cards.md and items.csv; shared text catalog row still missing.`
- Note, new: `text owner must register and place on file before day writing; stimulus fixed in section plan; Exact source on file in exit-cards.md and items.csv; shared text catalog row still missing; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 401**
- Entry, unchanged: `s01-X11: Raj and Sima map tellings`
- Note, old: `reserved exit only, never a teaching example; Reserved exit only; first encountered on independent half slip.`
- Note, new: `reserved exit only, never a teaching example; Reserved exit only; first encountered on independent half slip; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 402**
- Entry, unchanged: `s01-X11 original short assessment companion: Raj and Sima map tellings`
- Note, old: `text owner must register and place on file before day writing; stimulus fixed in section plan; Exact on-file stimulus; shared text catalog registration missing.`
- Note, new: `text owner must register and place on file before day writing; stimulus fixed in section plan; Exact on-file stimulus; shared text catalog registration missing; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 403**
- Entry, unchanged: `s01-X12: Nia turns and taps a cardboard tube`
- Note, old: `reserved exit only, never a teaching example; Reserved independent half-slip exit only; no prior practice.`
- Note, new: `reserved exit only, never a teaching example; Reserved independent half-slip exit only; no prior practice; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 404**
- Entry, unchanged: `s01-X12 original short assessment companion: Nia turns and taps a cardboard tube`
- Note, old: `text owner must register and place on file before day writing; stimulus fixed in section plan; Exact on-file stimulus; shared text catalog registration missing.`
- Note, new: `text owner must register and place on file before day writing; stimulus fixed in section plan; Exact on-file stimulus; shared text catalog registration missing; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 469**
- Entry, unchanged: `s01-X18: Len persists after rejected verses`
- Note, old: `Independent first-seen exit, not a practice case.`
- Note, new: `Independent first-seen exit, not a practice case; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 470**
- Entry, unchanged: `s01-X19: Iva taps the beat before revising words`
- Note, old: `Independent first-seen exit, not a practice case.`
- Note, new: `Independent first-seen exit, not a practice case; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 471**
- Entry, unchanged: `s01-X20: Nell sound poems versus Soren color poems`
- Note, old: `Independent first-seen exit, not a practice case.`
- Note, new: `Independent first-seen exit, not a practice case; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 472**
- Entry, unchanged: `s01-X21: Etta collected language and repeated wording`
- Note, old: `Independent first-seen exit, not a practice case.`
- Note, new: `Independent first-seen exit, not a practice case; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 1264**
- Entry, old: `A Notebook of Small Things: complete part 1`
- Entry, new: `A Notebook of Small Things: part 1 except September 20`
- Note, old: `g4-u1-01; first whole reading`
- Note, new: `g4-u1-01; first whole reading; September 20 on reading-002.md at the exit`

**Line 1269**
- Entry, old: `A Notebook of Small Things: complete part 2`
- Entry, new: `A Notebook of Small Things: part 2 except October 5 and October 9`
- Note, old: `g4-u1-01; first whole reading`
- Note, new: `g4-u1-01; first whole reading; October 9 on reading-003.md at the exit; October 5 on day 4`

**Line 1277**
- Entry, unchanged: `explain one line-ending effect in a separate paper Exit box`
- Note, old: `Same unseen s01-X04 poem, printed once; judged paper s01-P4-X1, returned day 5; no model of a full response.`
- Note, new: `Same s01-X04 lines on reading-004.md, after X04 and before the commentary; judged paper s01-P4-X1, returned day 5; no model of a full response.`

**Line 1278**
- Entry, unchanged: `A Notebook of Small Things, part 3`
- Note, old: `g4-u1-01 whole November part; reserved companions excluded`
- Note, new: `g4-u1-01 November part; reserved companions excluded; November 3 at the exit, November 1 after it, and the end of November 12 at the day 6 exit`

**Line 1299**
- Entry, unchanged: `s01-X03 painter: paint runs out, cloth provides a new material`
- Note, old: `Unseen independent response only; never practiced.`
- Note, new: `Unseen independent response only; never practiced; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 1308**
- Entry, unchanged: `A Notebook of Small Things, part 4`
- Note, old: `g4-u1-01, through December 19 only; complete teaching part`
- Note, new: `g4-u1-01, through December 19 only; December 13 on reading-007.md at the exit`

**Line 1341**
- Entry, unchanged: `A Notebook of Small Things, part 5`
- Note, old: `Complete January part, g4-u1-01; no future companions.`
- Note, new: `g4-u1-01; January 9 on reading-010.md at the exit; January 13 on reading-010-later.md after it; no future companions.`

**Line 1346**
- Entry, unchanged: `A Notebook of Small Things, part 6`
- Note, old: `Complete February teaching part; N13 excluded.`
- Note, new: `February 6 on reading-011.md at the exit; February 21 on reading-012.md at the day 12 exit; N13 excluded.`

**Line 1366**
- Entry, unchanged: `A Notebook of Small Things, whole part 7: March 4 through April 18`
- Note, old: `g4-u1-01; complete 1005-word part, no future companions.`
- Note, new: `g4-u1-01; 1005-word part, with March 11 on reading-014.md at the exit; no future companions.`

**Line 1373**
- Entry, unchanged: `A Notebook of Small Things, whole part 8: May 6 through June 16`
- Note, old: `g4-u1-01; whole novel completed, no forced personal loss writing.`
- Note, new: `g4-u1-01; June 16 on reading-015.md at the exit completes the novel; no forced personal loss writing.`

**Line 1389**
- Entry, unchanged: `Chalk traces independent inspiration note`
- Note, old: `s01-X14; first seen at response time, no advance practice.`
- Note, new: `s01-X14; first seen at response time, no advance practice; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 1390**
- Entry, unchanged: `Mara torn-screen independent resolution case`
- Note, old: `s01-X15; first seen at response time; show finishes but screen still needs mending.`
- Note, new: `s01-X15; first seen at response time; show finishes but screen still needs mending; superseded by kit 14 registered-text exit in the current section plan; do not release this earlier draft case`

**Line 1401**
- Entry, old: `Frost birthplace claim versus actual paragraph 1`
- Entry, new: `Claim that Williams stopped writing versus profile paragraph 1`
- Note, unchanged: `Supplied-fault inspection; no competing-poet selection practice.`

**Line 1451**
- Entry, old: `Hope and December 5: A bird that stays, first 120 words`
- Entry, new: `Hope and December 5: A bird that stays, first 119 words`
- Note, old: `review of english-language-arts-grade-4 u01-2 day 7; taught complete December part`
- Note, new: `review of english-language-arts-grade-4 u01-2 day 7; taught whole December 5 entry`

**Line 1470**
- Entry, old: `December 5: A bird that stays, first 120 words`
- Entry, new: `December 5: A bird that stays, first 119 words`
- Note, unchanged: `review of english-language-arts-grade-4 u01-7 day 29`

**Line 1487**
- Entry, old: `December 5 first 120 words and Williams profile paragraph 2`
- Entry, new: `December 5 first 119 words and Williams profile paragraph 2`
- Note, unchanged: `review of english-language-arts-grade-4 u01-7 day 32`

**Line 1492**
- Entry, old: `December 5 first sixty words and The Missing Line first-person paragraph 1`
- Entry, new: `December 5 first 62 words and The Missing Line first-person paragraph 1`
- Note, unchanged: `review of english-language-arts-grade-4 u01-7 day 29; review of english-language-arts-grade-4 u01-2 day 8`

**Line 1496**
- Entry, old: `December 5 first sixty words and The Missing Line first-person paragraph 1`
- Entry, new: `December 5 first 62 words and The Missing Line first-person paragraph 1`
- Note, unchanged: `review of english-language-arts-grade-4 u01-8 day 34`

**Line 1501**
- Entry, old: `December 5 first sixty words and The Missing Line first-person paragraph 1`
- Entry, new: `December 5 first 62 words and The Missing Line first-person paragraph 1`
- Note, unchanged: `review of english-language-arts-grade-4 u01-8 day 34`

**Line 1515**
- Entry, old: `December 5 first 120 words and Williams profile paragraph 2`
- Entry, new: `December 5 first 119 words and Williams profile paragraph 2`
- Note, unchanged: `review of english-language-arts-grade-4 u01-7 day 32`

**Line 1523**
- Entry, unchanged: `October 5 door and wedge opening poem, reserved X04`
- Note, old: `g4-u1-01, withheld on day 3; opening poem first read at day 4 exit; explanatory commentary follows collection Job 021 planned correction supersedes earlier output wording: X04 is image meaning only; R04-rhythm is separate in day 4 Independent reading.`
- Note, new: `g4-u1-01, withheld on day 3; opening poem first read at day 4 exit; explanatory commentary on reading-004-later.md follows collection of X04 and s01-P4-X1. Job 021 planned correction supersedes earlier output wording: X04 is image meaning only; s01-P4-X1 is separate in day 4 Independent reading.`

**Line 1557**
- Entry, old: `s01-X18 kit 14: Rossetti early writing, children's book and continued writing despite illness`
- Entry, new: `s01-X18 kit 14: Rossetti early writing, children's book and the inferred claim that she was an adult when it came out`
- Note, old: `g4-u1-07 paragraphs 1 and 2 selected short sentences; first current biographical fact/inference task, no Len card; both parts one paper exit Job 021 planned correction supersedes earlier output wording: X18 classifies supplied stated/inferred claims; R19-inference is separate in day 19 Partner rereading.`
- Note, new: `g4-u1-07 paragraphs 1 and 2 selected short sentences; first current biographical fact/inference task, no Len card; Job 021 planned correction supersedes earlier output wording: s01-X18-2 classifies two supplied claims, and its second claim is "Rossetti was an adult when Sing-Song came out."; s01-X18-1, on why she kept writing, is separate in day 19 Partner rereading.`

### 6. Directions file
`_scratch/keyread/directions-english-language-arts-grade-4-u01.md` names every sheet by path and lists what each
first-read item needs. These items come first, in day order: X02, X03, X03b, X04, P4-X1, X05, X06b, P6-5, X06, X06c, X07,
X08, X10, X11, X12, X14 and X15. The file also gives the November 12 lines before the pocket passage, so the reader does
not have to open text 01.

I removed the lines about what full credit needs and what each spelling row judges. A script looked for every Unit 1
answer, step, sample and value of four or more words and found none. All the sheet paths exist. I also read the file for
answers.

**Viewing text 01 shows the whole book, including the held passages and comments.** The directions cannot block it. If
the packet opens it first, run those items separately. X08 can be solved from its sheet. Texts 08 and 09 also contain the
day 9 passages, so the directions say to stop before "Reserved day 9".

### Solve again: full list (119 ids)
This list replaces the first-pass list. It has all 85 of those ids and 34 new ones. A script found every id in
items.csv. The ids are in day order, but **follow the directions file's order for held passages**. I added the other
A27 and A36b essay rows because they are scored from the revised A27-topic task.

s01-X02, s01-X03, s01-X03b, s01-X04, s01-P4-X1, s01-X05, s01-X06, s01-X06b, s01-X06c, s01-P6-5, s01-X07, s01-A07-meaning, s01-X08, s01-A09a-action, s01-A09a-infer, s01-A09b-theme, s01-A09b-summary, s01-A09c, s01-A09d, s01-A09-RF-purpose, s01-X10, s01-X11, s01-P11-7, s01-P11-8, s01-X12, s01-P12-3, s01-A13a-stated, s01-A13a-infer, s01-A13b, s01-A13b-evidence, s01-A13c-prep, s01-A13c-turn, s01-A13c-role, s01-A13c-question, s01-A13c-answer, s01-A13c-link, s01-A13c-review, s01-X14, s01-P14-1, s01-X15, s01-P15-5, s01-X16, s01-P16-3, s01-A17-RF-phrasing, s01-A17-precise, s01-X18-2, s01-X18-1, s01-K20-1, s01-K21-1, s01-X22-2, s01-C25-reference, s01-C25-spelling, s01-X26-1, s01-X26-2, s01-A27-RF-phrasing, s01-A27-topic, s01-A27-groups, s01-A27-develop, s01-A27-links, s01-A27-precise, s01-A27-close, s01-A27-audience, s01-A27-process, s01-A27-reference, s01-A27-spelling, s01-A30-revise, s01-A30-audience, s01-A30-process, s01-A34-RF-purpose, s01-A34-RF-phrasing, s01-A34-RF-confirm, s01-A34a, s01-A34b-action, s01-A34b-infer, s01-A34b-form, s01-A34b-narrate, s01-A34b-oral, s01-A34b-stage, s01-A34b-evidence, s01-A34a-process, s01-A35-RF-purpose, s01-A35-RF-phrasing, s01-A35-RF-confirm, s01-A35-theme, s01-A35-summary, s01-A35-depth, s01-A35-napkin, s01-A35-table, s01-A35-help, s01-A35-many, s01-A35-safe, s01-A35-opposite, s01-A35-degree, s01-A35-range, s01-A36-RF-purpose, s01-A36-RF-phrasing, s01-A36-RF-confirm, s01-A36b-topic, s01-A36b-groups, s01-A36b-develop, s01-A36b-links, s01-A36b-precise, s01-A36b-close, s01-A36b-audience, s01-A36b-process, s01-A36b-reference, s01-A36b-spelling, s01-A36a-fact, s01-A36a-infer, s01-A36a-sentence, s01-F37-meaning, s01-A38b-prep, s01-A38b-turn, s01-A38b-role, s01-A38b-question, s01-A38b-answer, s01-A38b-link, s01-A38b-review, s01-A38c

- The first-pass note about practice and example items on changed pages still applies. On days 1 to 16, 20, 21, 26, 27,
  29 to 36 and 38, the list leaves out practice and example items whose own words and passage did not change.
- **The keyread pack may not include some listed practice and example items:** P6-5, P11-7, P11-8, P12-3, P14-1, P15-5,
  P16-3, K20-1, K21-1 and F37-meaning. Check those by hand if so.

### Not checked (second pass)
- built PDFs, or how the new sheets print. The gate estimates one or two sides for each of the 16 sheets, with no failures.
- timing, live talk, reading or performance with students
- a blind read: I have seen the keys, so I cannot clear any item
- whether full-credit samples match real student work (L170)
- every practice item on days 1 to 38 for early passages. I checked exit and end items, plus the practice items listed
  here.

**Rules:** I know of no rule broken in the second pass. I did not run git or keyread.py, start an agent or use
`--baseline`. I did not change the report under repair. I edited only this course's files, my helper folder, the
directions file and this report, and made the approved archive move. The gate wrote its usual files under
`build/gates/`. No command was denied. One report script did not start because of a shell quoting error. It changed
nothing, and I then wrote the script as a file. Backups from the start of this pass are in the helper folder's `backup2/`.

### Page and plan edits, old and new words

These are all the logged page, plan and opener edits, in order. A later edit to the same words replaces an earlier
one. The log leaves out `leans_on` additions. Text 01, synced keys and CSV changes are covered above.

**courses/english-language-arts-grade-4/u01-1/d002.md**
- `print: Per student: student page, half-sheet exit ticket, reading copies.` -> `print: Per student: student page, half-sheet exit ticket, reading copies without September 20, covered reading-002.md.`
- `Print complete taught reading copies: part 1 and the complete Williams biography.` -> `Print taught reading copies: part 1 without September 20, and the complete Williams biography. Print September 20 only on reading-002.md and keep it covered.`
- `Cover the exit stimulus and prepare the log sample.` -> `Prepare the log sample.`
- `Whole class reads complete part 1 of A Notebook of Small Things, 1,032 words, about nine minutes, tracking the print.` -> `Whole class reads part 1 of A Notebook of Small Things except September 20, tracking the print. That is 824 words, about seven minutes. September 20 waits for the exit. Use any time left for rereading.`
- `Release the journal line now for the first time. Allow four minutes for reading and writing, one for collection.` -> `Hand out reading-002.md now. September 20, 208 words, is first seen here. Allow four minutes for reading and writing, one for collection.`
- `Share complete part 1. Try [[s01-R3]]` -> `Share part 1 except September 20. Try [[s01-R3]]`
- `Uncover [[s01-X02]]. Your child responds alone. Keep it dated.` -> `Uncover reading-002.md and [[s01-X02]]. Your child reads and responds alone. Keep it dated.`
- `preserving the complete readings, choices` -> `preserving the assigned readings, choices`
- `Read the exit stimulus aloud only` -> `Read the exit reading aloud only`
- `Day 3 reads complete part 2, reviews` -> `Day 3 reads part 2 except October 5 and 9, reviews`
- `Use the separate complete reading copies.` -> `Use the separate reading copies.`

**courses/english-language-arts-grade-4/u01-1/d003.md**
- `print: Per student: student page, half-sheet exit ticket, reading copies.` -> `print: Per student: student page, half-sheet exit ticket, reading copies without October 5 and 9, covered reading-003.md.`
- `Print part 2 as complete taught reading copies.` -> `Print part 2 without October 5 and October 9. Print October 9 only on reading-003.md and keep it covered. October 5 waits for day 4.`
- `Whole class reads complete part 2, 1,026 words, about nine minutes with tracking.` -> `Whole class reads part 2 except October 5 and October 9, with tracking. That is 618 words, about five minutes. Use any time left for rereading and the map.`
- `it is neither a modeled summary nor a judged inference.` -> `it is neither a modeled summary nor a judged inference. October 9 stays covered.`
- `Release [[s01-X03]] alone on paper, exactly as printed, preserving its lines. This new poem is first seen now. Use one tall response space on the half-sheet ticket. Uncover [[s01-X03b]] in the student page Exit box, referring to the poem printed only on the ticket. Four minutes for reading and both responses, one for collection. Marking takes 30 children times 20 seconds, ten minutes during independent Skills below. Use shown, shown with help, not yet seen for feeling, supporting detail, and summary separately. Use the day answer key. Accept a brief summary of the problem and cloth solution; do not require every action. No theme demand is added.` -> `Hand out reading-003.md and [[s01-X03]] on its half slip. October 9, 213 words, is first seen now. Use one tall response space. Keep the student page Exit box covered. Allow four minutes for reading and the response, one for collecting the slip. Children keep reading-003.md for Skills. Marking X03 takes 30 children times 20 seconds, ten minutes during independent Skills below. Use shown, shown with help, not yet seen for feeling and supporting detail separately. Use the day answer key.`
- `Mark exits for ten minutes while all continue independently; two minutes remain for transitions. No second fall screen or simultaneous teacher-led activity.` -> `Mark X03 slips for ten minutes while all continue independently; two minutes remain for transitions. For the final three minutes, children uncover [[s01-X03b]] in the Exit box. They answer alone with reading-003.md open. These minutes overlap the marking, so the eighteen listening minutes stay intact. Collect student pages at the end. Mark the summary after class as its own component; no class minutes are set for it. No theme demand is added. No second fall screen or simultaneous teacher-led activity.`
- `Share complete part 2. Try [[s01-R4]]` -> `Share part 2 except October 5 and October 9. Try [[s01-R4]]`
- `Uncover [[s01-X03]] and [[s01-X03b]]. Your child responds alone. Keep both dated.` -> `Uncover reading-003.md and [[s01-X03]]. Your child reads and responds alone. Collect the slip, then uncover [[s01-X03b]]. Keep both dated.`
- `preserving complete reading, choice tasks` -> `preserving the assigned reading, choice tasks`
- `Use the separate complete part 2 reading copy.` -> `Use the separate part 2 reading copy.`
- `Keep covered until the painter poem is released.` -> `Keep covered until the last three minutes of Skills.`
- `Hand in this page with the ticket. Keep your dated map` -> `Use your October 9 sheet. Hand in this page after the box. Keep your dated map`

**courses/english-language-arts-grade-4/u01-1/d004.md**
- `print: Per student: student page, half-sheet exit ticket, reading copies.` -> `print: Per student: student page, half-sheet exit ticket, reading copies, covered reading-004.md and reading-004-later.md.`
- `Print complete taught reading copies: the whole Williams poem and taught biography paragraph.` -> `Print taught reading copies: the whole Williams poem, the taught biography paragraph and October 2. Print October 5 only on reading-004.md and reading-004-later.md. Keep both covered and separate.`
- `Return to the already-read October 2 and 5 entries, about three reading minutes, then` -> `Return to the already-read October 2 entry only, 205 words, about two reading minutes. October 5 stays covered. Then use`
- `Release [[s01-X04]] for the first time, alone on paper. Print the exact stem with its line breaks and one response box on the half-sheet ticket. Allow four minutes to read and respond, one to collect. Also answer [[s01-P4-X1]] in the student page Exit box, using the poem printed only on the ticket. Three brief component responses fit the four writing minutes. Marking both pieces takes 30 children times 25 seconds, 12.5 minutes in Partner rereading below. Use the same shown, shown with help, not yet seen scale, with separate image, rhythm, and line-ending columns.` -> `Hand out reading-004.md and [[s01-X04]] on its half slip. October 5's opening poem, 30 words, is first seen now. Use one response box. Keep the student page Exit box and reading-004-later.md covered. Allow four minutes to read and respond, one to collect the slip. Children keep reading-004.md for the later record. Marking X04 takes 30 children times 25 seconds, 12.5 minutes in Partner rereading below. Use the same shown, shown with help, not yet seen scale. Record X04's image and P4-X1's line break separately.`
- `Teacher marks the ticket and Exit box for 12.5 minutes` -> `Teacher marks the X04 slips for 12.5 minutes`
- `Alone, [[s01-P4-10]]. Choose` -> `Post the log task on the board. For the first two minutes, children uncover [[s01-P4-X1]] in the Exit box. They answer alone with reading-004.md open. Collect student pages. Mark this record after class; no class minutes are set for it. Only then hand out reading-004-later.md. Children read it silently, 165 words, about one and a half minutes. This completes part 2. About one and a half minutes remain for the log. /  / Alone, [[s01-P4-10]]. Choose`
- `Revisit October 2 and 5. Try [[s01-P4-6]].` -> `Revisit October 2. Try [[s01-P4-6]].`
- `Uncover [[s01-X04]] and [[s01-P4-X1]]. Your child responds alone. Keep both pieces dated.` -> `Uncover reading-004.md and [[s01-X04]]. Your child responds alone. Collect the slip, then uncover [[s01-P4-X1]]. Collect that too. Then read reading-004-later.md. Keep both pieces dated.`
- `Day 5 reads the complete Frost poem and novel part 3, then matches separate features.` -> `Day 5 reads the complete Frost poem. It also reads novel part 3 without its covered passages, then matches separate features.`
- `Keep covered until the exit poem is released.` -> `Keep covered until Independent reading. Use your October 5 sheet.`
- `Hand in this page with the ticket. / Keep your map` -> `Hand in this page after the box. / Keep your map`

**courses/english-language-arts-grade-4/u01-2/d005.md**
- `separate current reading copies, half-sheet exit ticket.` -> `separate current reading copies, half-sheet exit ticket, covered reading-005.md and reading-005-later.md.`
- `Print whole Frost, notebook part 3, the taught Williams poem, current feature and intensity labels, and cited choice cards only.` -> `Print whole Frost, the taught Williams poem, current feature and intensity labels, and cited choice cards only. Print part 3 without November 1 and 3. End November 12 before "Then I tried a pocket." Print November 3 only on reading-005.md and November 1 only on reading-005-later.md. Keep both covered.`
- `108 words, then all notebook part 3, about 1,050 words. About ten reading minutes leaves five for glosses and noticing.` -> `108 words, then notebook part 3 without its covered passages, 527 words. Skip November 1 and 3. Stop November 12 before "Then I tried a pocket." These 635 words take about five and a half minutes. The rest holds glosses, rereading and noticing.`
- `Release [[s01-X05]] for the first time. Children read and respond alone on paper: four minutes, then one to collect. Its short poem and response print once, exactly as items.csv gives them. Use one roomy` -> `Hand out reading-005.md and [[s01-X05]] on its half slip. November 3, 214 words, is first seen now. Keep whole Frost open. Children read and respond alone on paper: four minutes, then one to collect. Keep November 1 covered until every slip is in. Use one roomy`
- `#### 20 min. Independent reading /  / Use [[s01-P5-8]].` -> `#### 20 min. Independent reading /  / X05 is collected, so hand out reading-005-later.md now. Children read November 1 silently first, 201 words, about two minutes. Then use [[s01-P5-8]].`
- `Read whole Frost and part 3 together, sharing the reading load.` -> `Read whole Frost and the uncovered part 3 entries together, sharing the reading load.`
- `Uncover [[s01-X05]]. Your child responds alone. Keep it for tomorrow's feedback.` -> `Uncover reading-005.md and [[s01-X05]]. Keep Frost open. Your child reads and responds alone. Collect it, then share reading-005-later.md. Keep the slip for tomorrow's feedback.`
- `keep full readings, feature teaching` -> `keep the assigned readings, feature teaching`
- `Day 6 reads whole A Birthday, revisits November 12, and` -> `Day 6 reads whole A Birthday, revisits November 12 before the pocket passage, and`
- `Use separate whole reading copies.` -> `Use separate reading copies.`

**courses/english-language-arts-grade-4/u01-2/d006.md**
- `separate current reading copies, half-sheet exit ticket.` -> `separate current reading copies, half-sheet exit ticket, covered reading-006.md and reading-006-later.md.`
- `Print whole A Birthday, November 12, current choices` -> `Print whole A Birthday, November 12 before "Then I tried a pocket," current choices`
- `Print the exact bench poem once with s01-X06 on a half slip.` -> `Print s01-X06 on a half slip. Print the pocket passage only on reading-006.md and the rest of November 12 only on reading-006-later.md. Keep both covered and separate.`
- `This locates one feature of a different taught case, without revisiting the sock case.` -> `This locates one feature of a different taught case, without revisiting November 3.`
- `107 words, then revisit November 12, about 210 words. Three reading minutes leave seven` -> `107 words, then revisit November 12 before the pocket passage, 99 words. Keep the pocket passage and later commentary covered. About two reading minutes leave eight`
- `Expect the closeness label, from the nearby cards and nearly lost details.` -> `Expect openness: a visitor could look through words at something from the room. Then children answer [[s01-X06b]] alone, as a separate label choice. It is not an exit.`
- `Turn to the covered Exit box, then return to Word review afterward. Release [[s01-X06]] alone on the half slip. Uncover [[s01-X06b]] and [[s01-X06c]] in the student-page Exit box simultaneously. The poem prints only on the half slip; the other prompts point to it. Three brief responses take four minutes; one minute collects both pieces. Print stems exactly. The half slip holds the bench response. Give each Exit box response its own two-line space. Use shown, shown with help, not yet seen by component on one record.` -> `Hand out reading-006.md and [[s01-X06]] on its half slip. The pocket passage, 18 words, is first seen now. Keep the student page Exit box and reading-006-later.md covered. Keep the earlier November 12 lines open. Allow four minutes to read and respond, one to collect the slip. Use shown, shown with help, not yet seen by component on one record.`
- `#### 20 min. Independent reading /  / Use [[s01-P6-10]], accessible taught copies only.` -> `#### 20 min. Independent reading /  / Post the log task on the board. X06 is collected, so hand out reading-006-later.md now. Children read it silently, 89 words, about one minute. Then they uncover [[s01-X06c]] in the Exit box. They answer alone for two minutes, with the sheets open. Collect student pages. /  / Use [[s01-P6-10]], accessible taught copies only.`
- `thirty for the three exit responses and five for the simile selection, seventeen and a half minutes.` -> `thirty for X06, X06b and X06c and five for the simile selection, seventeen and a half minutes. Start with the X06 slips while children read and answer X06c.`
- `Read whole A Birthday and November 12. Try` -> `Read whole A Birthday and November 12 before the pocket passage. Try`
- `Try [[s01-K6-1]] before its steps, then [[s01-P6-2]] and [[s01-P6-7]].` -> `Try [[s01-K6-1]] before its steps, then [[s01-X06b]], [[s01-P6-2]] and [[s01-P6-7]].`
- `Uncover [[s01-X06]], [[s01-X06b]] and [[s01-X06c]]. Your child answers alone. Keep both pieces dated.` -> `Uncover reading-006.md and [[s01-X06]]. Your child answers alone. Collect the slip, then read reading-006-later.md. Uncover [[s01-X06c]] last. Keep both pieces dated.`
- `4. [[s01-P6-5]] /  / {work} /  / **Word relationships.** /  / 5. [[s01-P6-2]] /  / 6. [[s01-P6-7]]` -> `4. [[s01-P6-5]] /  / {small} /  / 5. [[s01-X06b]] /  / {small} /  / **Word relationships.** /  / 6. [[s01-P6-2]] /  / 7. [[s01-P6-7]]`
- `7. [[s01-P6-6]] /  / 8. [[s01-P6-3]] /  / **Private notebook.** /  / 9. [[s01-P6-11]] /  / 10. [[s01-P6-8]]` -> `8. [[s01-P6-6]] /  / 9. [[s01-P6-3]] /  / **Private notebook.** /  / 10. [[s01-P6-11]] /  / 11. [[s01-P6-8]]`
- `11. [[s01-P6-9]]` -> `12. [[s01-P6-9]]`
- `12. [[s01-P6-10]]` -> `13. [[s01-P6-10]]`
- `Keep covered until the bench poem is released. /  / 13. [[s01-X06b]] /  / {small} /  / 14. [[s01-X06c]]` -> `Keep covered until Independent reading. Use your November 12 sheets. /  / 14. [[s01-X06c]]`
- `Hand in this page with the half-sheet ticket.` -> `Hand in this page after the box.`

**courses/english-language-arts-grade-4/u01-2/d007.md**
- `half-sheet exit ticket, whole current reading copies, current feature` -> `half-sheet exit ticket, covered reading-007.md, whole Hope and the permitted part 4 entries, current feature`
- `Print whole Hope and the permitted part 4 entries. Keep December 13 and The Tray covered.` -> `Print whole Hope and the permitted part 4 entries. Keep reading-007.md, which holds December 13, and The Tray covered.`
- `Read whole Hope, 69 words, and notebook part 4 except December 13 and The Tray. Release December 13 only for the exit; the day completes part 4 through December 19. Ten reading minutes leave five for tracking and glosses.` -> `Read whole Hope, 69 words, and notebook part 4 except December 13 and The Tray, 829 words. The 898 words take about eight minutes and leave seven for tracking and glosses. December 13 waits on reading-007.md until the exit, which completes part 4 through December 19.`
- ` The lighter circle improves Omar's letter; practice does not guarantee a perfect result. Do not introduce today's exit expression.` -> ` Do not introduce today's exit expression.`
- `Release [[s01-X07]] alone on paper for the first time. Print its exact stem on the half slip, with one roomy response box. Four minutes respond, one collects.` -> `Release [[s01-X07]] alone on paper with reading-007.md, December 13, 206 words, for the first time. Print the exact stem on the half slip, with one roomy response box. Four minutes read and respond, one collects. Both pages stay open together.`
- `Read whole Hope and part 4 together. Keep December 13 covered until the exit. Stop before The Tray.` -> `Read whole Hope and part 4 together, without December 13. Keep reading-007.md covered until the exit. Stop before The Tray.`
- `Read December 13 now, then uncover [[s01-X07]].` -> `Uncover reading-007.md and read December 13. Then uncover [[s01-X07]].`
- `preserve whole readings, independent meaning response` -> `preserve the assigned readings, independent meaning response`
- `Use separate whole reading copies.` -> `Use separate reading copies. Read December 13 only at the exit.`
- `Day 8 reads and performs The Missing Line's complete taught versions, keeping checkpoint companions covered.` -> `Day 8 reads and performs the earlier parts of The Missing Line. Its endings follow the exit. Keep checkpoint companions covered.`

**courses/english-language-arts-grade-4/u01-2/d008.md**
- `half-sheet exit ticket, whole taught versions and scene, current feature` -> `half-sheet exit ticket, covered reading-008.md, earlier parts of the three versions and scene, current feature`
- `Print The Missing Line's three whole tellings and whole scene only, excluding reserved companions.` -> `Print The Missing Line only up to its held endings. Print paragraphs 1 and 2 of each prose telling. Print the verse before "I turn my page." Print the scene before "[Ben lifts the poem". Keep reading-008.md, which holds the endings, covered. Exclude reserved companions.`
- `each rereads the cited lines and responds` -> `each rereads the whole poem and responds`
- `Read The Missing Line's three whole tellings, 291 words, and whole scene, 150 words. Four reading minutes leave six for labels.` -> `Read only the earlier parts of The Missing Line's three tellings, 209 words, and scene, 108 words with its cast and setting. The 317 words take about three minutes and leave seven for labels. The endings wait for the exit.`
- `Read the complete first-person prose aloud exactly, softly on the hope in paragraph 1, pausing after each sound in paragraph 2.` -> `Read first-person prose paragraphs 1 and 2 aloud exactly, softly on the hope in paragraph 1, pausing after each sound in paragraph 2. Stop there.`
- `Stage the whole scene exactly: paper face down, Mina points without taking it, shuffle, pause, heavy steps, then Ben writes and lifts; Mina smiles.` -> `Stage the earlier scene exactly: paper face down, Mina points without taking it, shuffle, pause, heavy steps, then Mina waits while Ben writes. Stop after Ben's line about the hallway.`
- `Everyone has the printed text; repeat` -> `Everyone has the printed earlier text; repeat`
- `Release [[s01-X08]] for the first time, alone on paper. Print its exact prose, verse and scene once on the half slip, preserving breaks. Four minutes respond, one collects.` -> `Release [[s01-X08]] on its half slip with reading-008.md, the endings, 124 words, for the first time. The earlier parts stay open. Four minutes read and respond, one collects the slips. Perform the endings later, in Independent reading.`
- `Choose accessible taught notebook entries or tellings. Teacher marks` -> `Choose accessible taught notebook entries or tellings. First, with reading-008.md open, read the first-person prose ending aloud and stage the scene ending. The 78 words take about one and a half minutes. Then teacher marks`
- `Leave 2.5 for notes and transitions; no additional conference.` -> `The last minute holds notes and transitions; no additional conference.`
- `Read all three taught tellings and the whole scene. Try` -> `Read the earlier parts of the three tellings and scene. Keep reading-008.md covered. Try`
- `Read and stage the printed versions exactly. Try` -> `Read first-person paragraphs 1 and 2 aloud. Stage only the earlier scene. Try`
- `Uncover [[s01-X08]]. Your child responds alone. Keep it for day 10.` -> `Uncover reading-008.md and [[s01-X08]]. Your child reads the endings and responds alone. Keep the slip for day 10. Then read and stage the endings.`
- `keep all readings, actual performance` -> `keep the assigned readings, actual performance`
- `Share current whole copies with tracking` -> `Share current reading copies with tracking`
- `Share whole copies.` -> `Share the printed parts.`
- `Use separate whole reading copies.` -> `Use separate reading copies. Read the endings only at the exit.`

**courses/english-language-arts-grade-4/u01-3/d010.md**
- `role feedback sheet, complete part 5 and Dream Variation. Per class: current exit card for oral reading,` -> `role feedback sheet, part 5 without January 9 and 13, whole Dream Variation, covered reading-010.md and reading-010-later.md. Per class: current exit card for oral reading,`
- `Print January part 5 only, plus the whole Dream Variation. Keep future entries covered.` -> `Print part 5 without January 9 and 13, plus the whole Dream Variation. Keep reading-010.md, which holds January 9, covered until Exit exchange. Keep reading-010-later.md, which holds January 13, covered until Independent reading. Keep future entries covered.`
- `Whole class follows the complete January part, 1,047 words, and Dream Variation, 77 words. Read aloud with tracking, about ten minutes.` -> `Whole class follows part 5 except January 9 and 13, 639 words, and Dream Variation, 77 words. Read aloud with tracking, about six minutes for 716 words. January 9 waits for Exit exchange. January 13 follows it in Independent reading.`
- `Read [[s01-X10]] exactly now, including its fresh source. Allow one minute of mental preparation. No writing for this spoken item. Pairs speak concurrently; six due children exchange with the teacher, forty-five seconds each, 4.5 minutes total. Reserve the remaining time for directions and transitions.` -> `Hand out reading-010.md, January 9, 209 words. Allow two minutes to read it for the first time. Keep Dream Variation open. Read [[s01-X10]] exactly. Allow one minute of mental preparation. No writing for this spoken item. Pairs speak concurrently; six due children exchange with the teacher, forty-five seconds each, 4.5 minutes total. The last half minute files papers. Keep reading-010.md in folders for the later turns.`
- `Use [[s01-P10-10]], review of the reading log` -> `First hand out reading-010-later.md, January 13, 199 words, about two minutes, finishing part 5. Then use [[s01-P10-10]], review of the reading log`
- `Complete texts are separate reading copies;` -> `Texts are separate reading copies;`
- `copy current choices and read complete texts aloud together.` -> `copy current choices and read the assigned texts aloud together.`
- `Share complete part 5 and Dream Variation.` -> `Share Dream Variation and part 5, without January 9 and 13.`
- `Read [[s01-X10]] aloud for the first time. Allow silent preparation, then converse. Expect a link between touching grooves and imagined paths. Keep a dated note of actual speech, separate from paper preparation.` -> `Uncover reading-010.md and read January 9. Read [[s01-X10]] aloud for the first time. Allow silent preparation, then converse. Expect a prepared detail about what inspires Ben, such as Hughes's rest or movement, and a reply to your idea. Keep a dated note of actual speech, separate from paper preparation. Then read reading-010-later.md.`
- `preserving repair, complete readings and exit turns` -> `preserving repair, the assigned readings and exit turns`
- `Day 11 reads part 6 and compares narrator access.` -> `Day 11 reads part 6, without February 6 and 21, and compares narrator access. February 6 waits for its exit.`
- `Use complete reading copies. Keep future pages covered.` -> `Use separate reading copies. Keep covered pages closed until your teacher says.`
- `Listen to the new exit source at response time. Answer aloud without writing.` -> `Read the new exit source at response time. Answer aloud without writing.`

**courses/english-language-arts-grade-4/u01-3/d011.md**
- `two-sided student page, complete part 6, taught story and scene` -> `two-sided student page, part 6 without February 6 and 21, covered reading-011.md, taught story and scene`
- `retained X10 oral source and record` -> `retained reading-010.md for X10 and record`
- `Prepare complete February part 6, excluding A Whole Afternoon.` -> `Prepare part 6 without February 6, February 21 and A Whole Afternoon. Keep reading-011.md, which holds February 6, covered until the exit. February 21 waits for day 12's exit.`
- `Never model the shell response.` -> `Never model a January 9 response.`
- `Whole class reads complete part 6, 1,005 words, about nine minutes with tracking.` -> `Whole class reads February 3, 10 and 14, 597 words, about five minutes with tracking. February 6 waits for today's exit and February 21 for day 12's.`
- `Uncover [[s01-X11]] now. Children answer alone on the half slip, with its new tellings open.` -> `Uncover [[s01-X11]] and hand out reading-011.md, February 6, 210 words, now. Children read and answer alone on the half slip, with its new tellings open. Keep reading-011.md in folders.`
- `Hand-copy current choices and exact source text without a printer. Two paper figures` -> `Hand-copy current choices and exact source text without a printer. Keep February 6 covered until the exit. Two paper figures`
- `Complete reading copies remain separate` -> `Reading copies remain separate`
- `Share complete part 6, then all three taught tellings.` -> `Share February 3, 10 and 14, then all three taught tellings. Keep reading-011.md covered.`
- `Uncover [[s01-X11]] for an independent paper comparison. After collection, expect both keep then share; the first gives relief, the third gives Sima's reason.` -> `Uncover reading-011.md and [[s01-X11]] for an independent paper comparison. After collection, expect Ben's own telling to reveal his worry. The other telling reports outward actions.`
- `preserve accurate performance, complete reading and exit` -> `preserve accurate performance, the assigned reading and exit`
- `with the taught hope label, never Raj's map.` -> `with the taught hope label, never February 6's rehearsal case.`
- `Use separate complete reading copies. Keep future entries covered.` -> `Use separate reading copies. Keep covered pages closed until your teacher says.`

**courses/english-language-arts-grade-4/u01-3/d012.md**
- `whole February 6 and 10 entries, whole Dream Variation,` -> `whole February 10 entry, retained reading-011.md, covered reading-012.md, whole Dream Variation,`
- `Prepare whole February 6 and February 10 entries and Dream Variation.` -> `Prepare February 10 and whole Dream Variation. Retain reading-011.md for [[s01-P12-3]]. Keep reading-012.md, which holds February 21, covered until the exit.`
- `on the taught story, never Raj's map.` -> `on the taught story, never February 6's rehearsal case.`
- `Read complete February 6 and 10 entries and whole Dream Variation, about 500 words total, roughly five minutes.` -> `Read whole February 10, 190 words, and whole Dream Variation, 77 words. The 267 words take about two minutes. February 21 stays covered.`
- `Children try [[s01-P12-1]] and [[s01-P12-3]].` -> `Children try [[s01-P12-1]], then [[s01-P12-3]] with reading-011.md open.`
- `Uncover [[s01-X12]] now. Children read its new case and prepare notes alone` -> `Uncover [[s01-X12]] and hand out reading-012.md, February 21, 195 words, now. Children read it and prepare notes alone`
- `Read complete taught texts together. Separate reading copies preserve whole texts without crowding the task sheet.` -> `Read taught texts together. Keep February 21 covered until the exit. Separate reading copies keep the task sheet clear.`
- `Share complete February 6 and 10 entries and Dream Variation.` -> `Share whole February 10 and Dream Variation. Keep reading-012.md covered.`
- `Try [[s01-P12-1]] and [[s01-P12-3]].` -> `Try [[s01-P12-1]]. Reopen reading-011.md for [[s01-P12-3]].`
- `Uncover [[s01-X12]]. Your child writes independently. After collection, expect repeated trying, hall/music-table setting and the low note changing frown to grin.` -> `Uncover reading-012.md and [[s01-X12]]. Your child reads and writes independently. After collection, expect Ben first wants a big count. Mina's question helps him sort cards by place and change the sign.`
- `Use complete taught reading copies. Keep future entries covered.` -> `Use taught reading copies. Keep covered pages closed until your teacher says.`

**courses/english-language-arts-grade-4/u01-4/d014.md**
- `two-sided student page, whole part 7 reading copy,` -> `two-sided student page, part 7 reading copy without March 11, covered reading-014.md,`
- `Copy only part 7, March 4 through April 18, preserving verse lines and rights.` -> `Copy only part 7 without March 11, preserving verse lines and rights. Keep reading-014.md, which holds March 11, covered until the exit.`
- `Read all part 7, 1,005 words, about nine minutes with tracking.` -> `Read part 7 except March 11, 808 words, about seven minutes with tracking. March 11 waits for the exit, which completes the part.`
- `Use [[s01-P14-1]] with April 18 open. Delete the publication claim; do not infer every private note is a finished poem.` -> `Use [[s01-P14-1]] with March 4 open. Expect deleting every draft is destroyed; Ben keeps earlier versions.`
- `Uncover [[s01-X14]] only now. Children answer alone on half-sheet tickets, with the exact printed stem.` -> `Uncover [[s01-X14]] and hand out reading-014.md, March 11, 197 words, only now. Children read and answer alone on half-sheet tickets, with the exact printed stem.`
- `Error O invents a rhyme demand;` -> `Error O invents an event, such as a publisher's order;`
- `Share all part 7. Preview illness` -> `Share part 7 without March 11. Keep reading-014.md covered. Preview illness`
- `Expect: publishing every poem is unsupported.` -> `Expect: every draft is destroyed. Ben keeps earlier versions.`
- `Uncover [[s01-X14]]. Your child answers alone.` -> `Uncover reading-014.md and [[s01-X14]]. Your child reads and answers alone.`
- `preserving complete reading, repairs and exit` -> `preserving the assigned reading, repairs and exit`
- `Tomorrow finishes part 8 and inspects related endings.` -> `Tomorrow reads part 8, with June 16 held for the exit, and inspects related endings.`
- `Use your separate reading copies and today's cards.` -> `Use your separate reading copies and today's cards. Read March 11 only at the exit.`

**courses/english-language-arts-grade-4/u01-4/d015.md**
- `two-sided student page, whole part 8 reading copy,` -> `two-sided student page, part 8 reading copy without June 16, covered reading-015.md,`
- `Copy only whole part 8, May 6 through June 16, with its rights line.` -> `Copy only part 8, May 6 through June 9, with its rights line. Keep reading-015.md, which holds June 16, covered until the exit.`
- `Retain the day 10 shell card and preparation for children 13 to 24;` -> `Retain day 10's reading-010.md and preparation for children 13 to 24;`
- `Read all part 8, 1,025 words, about nine minutes, tracking print.` -> `Read part 8 except June 16, 834 words, about seven minutes, tracking print. June 16 waits for the exit, which completes the novel.`
- `The booklet is complete, his notebook has a title and blank pages, and he still misses Tansy. Sharing` -> `He still misses Tansy. Sharing`
- `Do not demonstrate the held puppet case or a complete ending explanation.` -> `Do not preview June 16 or model a complete ending explanation.`
- `Uncover [[s01-X15]] only now. Each child reads the new case and answers alone` -> `Uncover [[s01-X15]] and hand out reading-015.md, June 16, 191 words, only now. Each child reads it and answers alone`
- `Look for an effective response and actual result, not an invented repair.` -> `Look for how his writing problem changes and an actual detail, not an invented event.`
- `Give the exact shell card orally only at each child's own turn.` -> `Reopen reading-010.md and read the exact ask aloud at each child's own turn.`
- `Read complete part 8 together when` -> `Read the assigned part 8 entries together when`
- `Read the complete part together.` -> `Read the assigned entries together.`
- `Share all part 8. Offer quiet` -> `Share part 8 without June 16. Keep reading-015.md covered. Offer quiet`
- `Uncover [[s01-X15]]; your child answers alone.` -> `Uncover reading-015.md and [[s01-X15]]; your child reads and answers alone.`
- `keeping complete reading and the oral window` -> `keeping the assigned reading and the oral window`
- `If many invent cancellation or a fixed screen, repair error O` -> `If many invent an event, repair error O`
- `Use the complete part 8 reading copy. Personal stories are optional.` -> `Use the part 8 reading copy. Read June 16 only at the exit. Personal stories are optional.`

**courses/english-language-arts-grade-4/u01-1/d001.md**
- `Day 2 reads complete part 1, locates` -> `Day 2 reads part 1 except September 20, which waits for the exit. It locates`

**courses/english-language-arts-grade-4/u01-2/d009.md**
- `Day 10 reads part 5 and the whole Hughes poem.` -> `Day 10 reads the whole Hughes poem and part 5, with January 9 held for the exit and January 13 after it.`

**courses/english-language-arts-grade-4/u01-3/d013.md**
- `Day 14 reads part 7 and gathers` -> `Day 14 reads part 7, with March 11 held for the exit, and gathers`

**courses/english-language-arts-grade-4/u01-4/d016.md**
- `If many X15 tickets invented cancellation or a fixed screen, repair` -> `If many X15 tickets invented an event, repair`

**courses/english-language-arts-grade-4/u01-5/d020.md**
- ` A later setting cannot replace the documented birthplace.` -> ` The paragraph says he cared for patients and wrote, so the claim fails.`
- `Review the earlier Frost fault if` -> `Review the Williams claim if`
- `inspect the Frost birthplace fault against its sentence` -> `inspect the Williams degree claim against its sentence`

**courses/english-language-arts-grade-4/u01-5/d021.md**
- `inspect the familiar Frost birthplace claim, [[s01-K21-1]], against paragraph 1. Contrast the printed birthplace with the later setting.` -> `inspect the Williams degree claim, [[s01-K21-1]], against his first paragraph. Contrast the printed degree with the claimed one.`

**docs/courses/english-language-arts-grade-4/u01-1.md**
- `The whole part totals 1,032 words, about nine reading minutes including the exit.` -> `The other entries total 824 words, about seven reading minutes. The whole part totals 1,032.`
- `Read the new September 20 entry and answer s01-X02 on paper.` -> `Read the new September 20 entry on reading-002.md and answer s01-X02 on paper.`
- `The full part totals 1,026 words; the withheld readings fit their later slots.` -> `The other entries total 618 words, about five reading minutes; the withheld readings fit their later slots. The whole part totals 1,026.`
- `s01-X03, with the new October 9 reading:` -> `s01-X03, with the new October 9 reading on reading-003.md:`
- `Read October 5's opening poem and answer s01-X04 on paper. Then read its commentary, completing part 2.` -> `Read October 5's opening poem on reading-004.md and answer s01-X04 on paper. The commentary waits for Independent reading.`
- `Use two minutes for separate R04-rhythm, after the image exit.` -> `Use the first two minutes for separate P4-X1, after the image exit, with the commentary still covered. After collection, read the commentary on reading-004-later.md, completing part 2.`
- `Read the commentary only after collection.` -> `Read the commentary only after X04 and P4-X1 are both collected.`
- `for R04-rhythm after X04.` -> `for P4-X1 after X04, before the commentary.`

**docs/courses/english-language-arts-grade-4/u01-2.md**
- `Full part 3 totals 1,049 words, about nine reading minutes across both days.` -> `Frost and the open part 3 entries total 635 words, about five and a half reading minutes. Full part 3 totals 1,049 words across both days.`
- `Read November 3 and answer s01-X05. Then quietly finish November 1 in the remaining Independent reading time.` -> `Read November 3 on reading-005.md and answer s01-X05. November 1, on reading-005-later.md, follows in Independent reading.`
- `Read the new pocket passage; answer X06 alone; X06c has a separate Independent reading collection. Read the remaining November 12 commentary during Independent reading.` -> `Read the new pocket passage on reading-006.md; answer X06 alone; X06c has a separate Independent reading collection. Read the remaining November 12 commentary, on reading-006-later.md, during Independent reading.`
- `Full part 4 totals 1,035 words, about nine reading minutes including that exit.` -> `Hope and the open part 4 entries total 898 words, about eight reading minutes. Full part 4 totals 1,035 words.`
- `Read December 13, then answer s01-X07:` -> `Read December 13 on reading-007.md, then answer s01-X07:`
- `Whole-set reading is about 441 words, four minutes across this part and Exit.` -> `The earlier parts total 317 words, about three minutes. The endings add 124 words at Exit.`
- `Read the new endings and answer s01-X08. Then perform those endings, completing the whole texts.` -> `Read the new endings on reading-008.md and answer s01-X08. Perform them after collection, at the start of Independent reading, completing the whole texts.`

**docs/courses/english-language-arts-grade-4/u01-3.md**
- `The full set is about ten reading minutes across Read and Exit.` -> `This reading totals 716 words, about six minutes. January 9 adds two minutes at Exit.`
- `Read January 9 first. s01-X10:` -> `Read January 9 on reading-010.md first. s01-X10:`
- `Read January 13 now, finishing part 5,` -> `Read January 13 on reading-010-later.md now, finishing part 5,`
- `The whole part is about 1,000 words, nine reading minutes across these slots.` -> `The open entries total 597 words, about five reading minutes. The whole part totals 1,002.`
- `Read February 6 and answer s01-X11:` -> `Read February 6 on reading-011.md and answer s01-X11:`
- `Reread February 10 and whole Hughes.` -> `Reread February 10 and whole Hughes, 267 words, about two minutes.`
- `Show how details deepen description without a completed portrait.` -> `Use the retained reading-011.md for one February 6 label. Show how details deepen description without a completed portrait.`
- `Read February 21 and answer s01-X12:` -> `Read February 21 on reading-012.md and answer s01-X12:`

**docs/courses/english-language-arts-grade-4/u01-4.md**
- `The full part is 1,005 words, about nine reading minutes including Exit.` -> `The open entries total 808 words, about seven reading minutes. The full part is 1,005.`
- `Read March 11 and answer s01-X14:` -> `Read March 11 on reading-014.md and answer s01-X14:`
- `The full part is 1,025 words, about nine reading minutes including Exit.` -> `The open entries total 834 words, about seven reading minutes. The full part is 1,025.`
- `Read June 16 and answer s01-X15:` -> `Read June 16 on reading-015.md and answer s01-X15:`

**courses/english-language-arts-grade-4/u01-1/opener.md**
- `Day 2 keeps September 20 for its exit. Day 3 keeps October 9 for its exit / and October 5 for day 4. Day 4 releases October 5's opening poem for X04; / its commentary follows collection. The separate rhythm response uses two Independent reading minutes.` -> `Day 2 keeps September 20, on reading-002.md, for its exit. Day 3 keeps October 9, / on reading-003.md, for its exit, and October 5 for day 4. Day 4 releases October 5's / opening poem, on reading-004.md, for X04. The separate rhythm response, P4-X1, uses the first / two Independent reading minutes. The commentary, on reading-004-later.md, follows its collection.`

**courses/english-language-arts-grade-4/u01-2/opener.md**
- `Keep November 3 and November 1 for day 5's collection sequence.` -> `Keep November 3 (reading-005.md) for day 5's exit and November 1 (reading-005-later.md) after it.`
- `Keep November 12's pocket passage and all later commentary covered until day 6's exit. / After X06, finish the commentary and collect the separate relationship response.` -> `Keep November 12's pocket passage (reading-006.md) covered until day 6's exit. / After X06 is collected, read the commentary (reading-006-later.md). / Then collect the separate relationship response.`
- `Keep December 13 for day 7's exit;` -> `Keep December 13 (reading-007.md) for day 7's exit;`
- `the last verse stanza and the scene's ending.` -> `the last verse stanza and the scene's ending. / Those endings are on reading-008.md. Perform them after X08 is collected.`

**courses/english-language-arts-grade-4/u01-3/opener.md**
- `January 9 first appears at day 10 Exit exchange. January 13 follows during Independent reading. / February 6 first appears at day 11's exit. February 21 waits until day 12's exit.` -> `January 9 (reading-010.md) first appears at day 10 Exit exchange. / January 13 (reading-010-later.md) follows during Independent reading. / February 6 (reading-011.md) first appears at day 11's exit. / February 21 (reading-012.md) waits until day 12's exit.`

**courses/english-language-arts-grade-4/u01-4/opener.md**
- `March 11 waits until day 14's exit. June 16 waits until day 15's exit.` -> `March 11 (reading-014.md) waits until day 14's exit. June 16 (reading-015.md) waits until day 15's exit.`

**courses/english-language-arts-grade-4/u01-3/d013.md**
- `{work} /  / Hand in your first attempt.` -> `{work} /  / [[s01-A13b-evidence]] /  / Hand in your first attempt.`

**courses/english-language-arts-grade-4/u01-7/d030.md**
- `### Side 2 /  / **Word work.** Use your own written feedback` -> `2. [[s01-A30-audience]] /  / ### Side 2 /  / **Word work.** Use your own written feedback`

**courses/english-language-arts-grade-4/u01-8/d034.md**
- `**Presentation revision.**` -> `[[s01-A34b-evidence]] /  / **Presentation revision.**`

**courses/english-language-arts-grade-4/u01-8/d035.md**
- `{small} /  / **Conference waiting work.**` -> `{small} /  / [[s01-A35-range]] /  / **Conference waiting work.**`
- `December 5 span, first 120 words` -> `December 5 span, first 119 words`

**courses/english-language-arts-grade-4/u01-8/d038.md**
- `Keep a paper version for another reader.` -> `**Folder.** /  / [[s01-A38c]] /  / Keep a paper version for another reader.`
- `Review December 5's first 120 words` -> `Review December 5's first 119 words`
- `Ask about one actual source detail. Keep what became clearer.` -> `Ask the question below. Build on each other's ideas. Keep what became clearer.`
- `**Say.** "Which reading detail shaped this choice?" Expect: an actual source detail connected to a specific own-poem choice.` -> `**Say.** "How did reading help the writing? Build on another person's idea." Expect: an actual reading detail that helped the writing, and a response to the other person's idea.`

**courses/english-language-arts-grade-4/u01-7/d029.md**
- `first 120 words` -> `first 119 words`
- `189 words total` -> `188 words total`

**courses/english-language-arts-grade-4/u01-7/d031.md**
- `first 120 words` -> `first 119 words`

**courses/english-language-arts-grade-4/u01-7/d032.md**
- `first 120 words` -> `first 119 words`

**courses/english-language-arts-grade-4/u01-8/d033.md**
- `first 120 words` -> `first 119 words`

**courses/english-language-arts-grade-4/u01-8/d036.md**
- `first 120 words` -> `first 119 words`

**docs/courses/english-language-arts-grade-4/u01-7.md**
- `a taught Ben entry up to 120 words` -> `the taught December 5 entry's first 119 words`

**courses/english-language-arts-grade-4/u01-6/assessment-pages.md**
- `Revise your essay using the written feedback from day 26.` -> `Revise your essay with precise words and a poetry word, using day 26's written feedback.`

**docs/courses/english-language-arts-grade-4/u01-6.md**
- `Revise your essay using the written feedback from day 26.` -> `Revise your essay with precise words and a poetry word, using day 26's written feedback.`
- `; accurate poetry words;` -> `; precise words and at least one fair poetry word;`

**docs/courses/english-language-arts-grade-4/s01.md**
- `Replace vague words with precise poetry vocabulary. Unexplained 'things' is Q.` -> `The task asks for precise words and a poetry word. Any fair poetry word counts. Unexplained 'things' is Q.`
- `Check precise words suited to the poet and writing topic.` -> `Check precise words and at least one fair poetry word, as the day 27 task asks.`
- `"Short verse lines divide the names of ordinary objects." |` -> `"Short verse lines divide the names of ordinary objects." Any fair poetry word counts. |`
- `"Revise your presentation using day 33's written feedback." Retain both versions` -> `"Revise how your presentation connects a source to your poem, using day 33's written feedback." Retain both versions`
- `Hope is imagined as a persistent singing bird, suggesting encouragement through difficulty. A literal bird is Y.` -> `Use the whole poem. Hope is imagined as a persistent singing bird, suggesting encouragement through difficulty. Another quality the poem gives hope also works. A literal bird is Y.`
- `Hope, lines 1 to 4: "What does` -> `Hope, whole poem: "What does`
- `its continuing song suggests encouragement that persists." Keep` -> `its continuing song suggests encouragement that persists." Another quality from any part of the poem also works. Keep`

**courses/english-language-arts-grade-4/u01-6/d026.md**
- `Tomorrow, revise independently from those notes.` -> `Tomorrow, revise independently from those notes. /  / Include precise words and a poetry word.`

**courses/english-language-arts-grade-4/u01-6/folder-pages.md**
- `Plan or draft:` -> `In your essay, include precise words and a poetry word. /  / Plan or draft:`

**courses/english-language-arts-grade-4/u01-6/d027.md**
- `Children independently revise from existing feedback.` -> `Children independently revise from existing feedback. The revision needs precise words and at least one poetry word. Any fair poetry word counts. Do not supply one.`
- `using day 26's written notes. Keep the plan` -> `using day 26's written notes. The essay includes precise words and a poetry word. Keep the plan`
- `Use the lined folder pages for your revised essay.` -> `A poetry word names something about poems. /  / Use the lined folder pages for your revised essay.`

**courses/english-language-arts-grade-4/u01-8/assessment-034.md**
- `Revise your presentation using day 33's written feedback.` -> `Revise how your presentation connects a source to your poem, using day 33's written feedback.`

**docs/courses/english-language-arts-grade-4/u01-8.md**
- `Revise your presentation using day 33's written feedback.` -> `Revise how your presentation connects a source to your poem, using day 33's written feedback.`
- `Look for a meaningful response, retained versions and source connection.` -> `For the product, look for a meaningful source and poem connection that responds to the feedback. Only the process record scores the explanation of the change.`
- `Meeting: source words and changed poem line are placed together and linked.` -> `Meeting: the revised presentation puts the source words beside the poem line they changed.`

**docs/courses/english-language-arts-grade-4/u01-2.md**
- `Key: hope imagined as a persistent singing bird. Meets:` -> `Any part of the poem may be used. Key: hope imagined as a persistent singing bird. Other qualities the poem gives hope also work, such as staying, warming or asking for nothing. Meets:`

**courses/english-language-arts-grade-4/u01-5/exit-018.md**
- `Rossetti thought children could enjoy poetry.` -> `Rossetti was an adult when Sing-Song came out.`

**courses/english-language-arts-grade-4/u01-5/exit-key.md**
- `Sing-Song, her book of poems for children, supports the inference.` -> `She wrote poems while young, and Sing-Song was a later book. These details support the inference.`

**docs/courses/english-language-arts-grade-4/u01-5.md**
- `Rossetti thought children could enjoy poetry.` -> `Rossetti was an adult when Sing-Song came out.`
- `the second is inferred from Sing-Song, her book of poems for children.` -> `the second is inferred. She wrote poems while young, and Sing-Song was a later book.`

**courses/english-language-arts-grade-4/u01-6/convention-key.md**
- `## s01-C25-spelling /  / The final word matches every letter in the consulted entry.` -> `## s01-C25-spelling /  / The final word matches every letter in the consulted entry. If the student wrote none, mark this not yet seen, not wrong. Use a later real spelling check from the dated folder.`

**courses/english-language-arts-grade-4/u01-2/d007.md**
- `meaning-feedback.md` -> `meaning-record.md`

**courses/english-language-arts-grade-4/u01-2/d008.md**
- `meaning-feedback.md` -> `meaning-record.md`

**courses/english-language-arts-grade-4/u01-2/d009.md**
- `meaning-feedback.md` -> `meaning-record.md`

**courses/english-language-arts-grade-4/u01-2/opener.md**
- `meaning-feedback.md` -> `meaning-record.md`

**courses/english-language-arts-grade-4/u01-1/d003.md**
- `Print October 9 only on reading-003.md and keep it covered. October 5 waits for day 4.` -> `Keep reading-003.md, October 9, covered.`
- `no personal disclosure is requested.` -> `request no personal disclosure.`
- `Cover the summary Exit box.` -> `Cover the Exit box.`
- `Use your October 9 sheet. Hand in this page after the box. Keep your dated map, log, and notebook.` -> `Use your October 9 sheet. Hand in this page. Keep your map, log, and notebook.`

**courses/english-language-arts-grade-4/u01-1/d004.md**
- `Print October 5 only on reading-004.md and reading-004-later.md. Keep both covered and separate.` -> `Keep reading-004.md and reading-004-later.md, October 5, covered and separate.`
- `Print taught reading copies: the whole Williams poem, the taught biography paragraph and October 2.` -> `Print whole Williams, the taught biography paragraph and October 2.`

**courses/english-language-arts-grade-4/u01-2/d005.md**
- `Print November 3 only on reading-005.md and November 1 only on reading-005-later.md. Keep both covered.` -> `Keep reading-005.md (November 3) and reading-005-later.md (November 1) covered.`
- `Keep future manuscript companions out.` -> `Exclude future companions.`
- `Print s01-X05 exactly on one half slip; keep it covered.` -> `Print s01-X05 on a covered half slip.`
- `Teacher-only answers: day answer key, choice-key.md` -> `Teacher-only: day answer key, choice-key.md`
- `role notes, retained story map` -> `role notes, story map`
- `Print whole Frost, the taught Williams poem, current feature and intensity labels, and cited choice cards only.` -> `Print whole Frost, taught Williams, current feature and intensity labels, and cited choice cards.`

**courses/english-language-arts-grade-4/u01-2/d006.md**
- `Print the pocket passage only on reading-006.md and the rest of November 12 only on reading-006-later.md. Keep both covered and separate.` -> `Keep reading-006.md (pocket passage) and reading-006-later.md (the rest of November 12) covered and separate.`
- `Teacher-only answers: choice-key.md, exit-key.md and day answer key.` -> `Teacher-only: choice-key.md, exit-key.md and day key.`
- `Keep later companions out.` -> `Exclude later companions.`
- `Cover the page's Exit box.` -> `Cover the Exit box.`

**courses/english-language-arts-grade-4/u01-2/d008.md**
- `Print The Missing Line only up to its held endings. Print paragraphs 1 and 2 of each prose telling. Print the verse before "I turn my page." Print the scene before "[Ben lifts the poem". Keep reading-008.md, which holds the endings, covered. Exclude reserved companions.` -> `From The Missing Line, print only prose paragraphs 1 and 2, the verse before "I turn my page," and the scene before "[Ben lifts the poem". Keep reading-008.md, the endings, covered.`
- `Arrange a willing reader or perform both voices yourself; acting is optional.` -> `Perform both voices or invite a reader; acting is optional.`
- `Gather Hope's first responses with written feedback` -> `Gather Hope responses with feedback`
- `assessment-key.md and day answer key.` -> `assessment-key.md and day key.`
- `choice-key-05.md. Print current sheets listed above.` -> `choice-key-05.md.`

**courses/english-language-arts-grade-4/u01-3/d010.md**
- `plus the whole Dream Variation. Keep reading-010.md, which holds January 9, covered until Exit exchange. Keep reading-010-later.md, which holds January 13, covered until Independent reading. Keep future entries covered.` -> `and whole Dream Variation. Cover reading-010.md (January 9) until Exit exchange and reading-010-later.md (January 13) until Independent reading. Cover future entries.`
- `exit-key.md and the day answer key. Keep the exit card teacher-held until Exit exchange.` -> `exit-key.md and day key. Hold the exit card until Exit exchange.`

**courses/english-language-arts-grade-4/u01-3/d011.md**
- `Keep reading-011.md, which holds February 6, covered until the exit. February 21 waits for day 12's exit.` -> `Cover reading-011.md (February 6) until the exit.`
- `tellings and its whole taught scene;` -> `tellings and scene;`

**courses/english-language-arts-grade-4/u01-3/d012.md**
- `Keep reading-012.md, which holds February 21, covered until the exit. Set out finalized day 9 written/reading feedback` -> `Cover reading-012.md (February 21) until the exit. Set out finalized day 9 feedback`
- `exit-key.md and the day answer key. Mark children` -> `exit-key.md and day key. Mark children`

**courses/english-language-arts-grade-4/u01-6/d027.md**
- `from existing feedback. The revision needs precise words and at least one poetry word. Any fair poetry word counts. Do not supply one.` -> `from existing feedback, including precise words and any fair poetry word; supply none.`
- ` The essay includes precise words and a poetry word. Keep the plan` -> ` Keep the plan`

**courses/english-language-arts-grade-4/u01-2/d005.md**
- `Print whole Frost, taught Williams,` -> `Print whole Frost, Williams,`
- `Teacher-only: day answer key,` -> `Teacher-only: day key,`

**courses/english-language-arts-grade-4/u01-3/d011.md**
- `exit-key.md and the day answer key. Set out` -> `exit-key.md and day key. Set out`

**courses/english-language-arts-grade-4/u01-6/d027.md**
- `including precise words and any fair poetry word; supply none.` -> `with precise words and any fair poetry word.`
- `Teacher-only component records, not extra student tasks:` -> `Teacher-only records, not student tasks:`

## Lead check (2026-11-30)

**How it was checked.** The lead read this whole report, with its longest lines cut short. The lead compared the page
changes with the old pages for days 1 to 4 and part of day 5. For later pages and the plans, the lead used this
report's edit list, not every changed line. All changed CSV rows were reviewed. This check does not pass the unit. A
new reader must solve its items, and no such read has started.

**The lead agrees with** the 16 held sheets, the printed stems for work scored from saved pages, the poetry words,
A34a, A34a-process, A07-meaning, the 119 words of December 5, C25 and day 38. X18-2 now says Rossetti was an adult
when Sing-Song came out. The next reader must check that a child can work that out.

**The lead also changed:**
- **Role listening:** the day pages now follow the plan and record.md. Children 1 to 12 are heard on day 1, 13 to 24
  on day 4 and 25 to 30 on day 8. Days 10 and 12 hear six pairs each, for parts not heard yet. Most of these notes
  are now written after class. No real class has tested the times.
- **X10:** each child takes one minute to write on discussion-preparation.md, then talks. The teacher keeps every slip
  for that child's turn on day 10, 11 or 15. Only the talk is scored. X10's stem and key did not change again.
- **Day 20:** children choose Hughes or Rossetti for a whole profile and their essay. The Frost and Dickinson profiles
  wait until after day 26's exit, so their exit passages stay new. X20 now says "for another essay" (version 3). Some
  children will have read X22-1's Hughes sentences on day 20, so nobody discusses those sentences before day 22's exit.
- **Texts 07, 08 and 09 and the day 8 plan note:** day 8 reads the earlier parts. The endings wait until X08 is
  collected, and day 11 reads them whole.
- **Ledger:** this report's 47 rows and two day 20 rows. Day lists, skeletons and the id registry were rebuilt. The id
  check found no problems.
- **Directions file:** X10 now describes the slip. The lead removed lines about what X10 and the A13c rows score, and
  found no answers in the rest.

**Gate:** the lead's first run found "Before class" on days 10 and 12 a few words over the 80-word limit. Day 11
went over after the slips were added. All three notes were shortened, with their steps kept. The final result is in the
commit message. The 192 known failing lines in the baseline are **not fixed**. Text use is still 75%, below the 80% rule.

**What the next reader needs:**
- 130 check items are unread. Use this report's 119-item list plus these 24, which keyread.py also finds: A09-RF-confirm, A09-RF-phrasing,
  A17-RF-confirm, A17-RF-purpose, A17-audience, A17-close, A17-develop, A17-evidence, A17-groups, A17-links,
  A17-topic, A38a-clear, A38a-pace, A38a-report, A38a-visual, X20, X23, X24, X25, X28, X29, X31, X32 and X33.
- Add X22-1, because day 20 changed who has seen its passage. keyread.py cannot see that.
- A packet shows every reserved text at once. Items whose passage appears early in text 01, 08 or 09 need separate
  runs, each with a different new reader. The lead has not planned those runs yet.

**Not checked:** PDFs, real folders and class timing. Eight rebuilt unit 1 day skeletons have STOPs. The ones the lead
looked at wrongly treat ordinary supplies as scored work.
