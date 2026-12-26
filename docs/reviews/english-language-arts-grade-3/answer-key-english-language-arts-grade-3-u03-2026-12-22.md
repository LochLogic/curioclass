# Cold key read: grade 3 English language arts, unit 3 (2026-12-22)

- **Run:** english-language-arts-grade-3-u03-20261222-4. Items: 131. Solved cold: 131. Unsolved: none.
- **Result:** 18 items hold a blocking fault. The rest score a fair answer fairly, with the small faults below.
- **Who read:** a new reader who wrote, read or fixed no part of this unit. Nothing in the course was changed.

## Exposure

None. No page shown before reveal printed an expected answer.

Project files opened before reveal: the job file; docs/pipeline/briefs/key-read.md; the directions file; packet.md; answers.csv; and, through `view`: texts g3-u3-01, -02, -03, -04, -p85, -p92, -c12, -p99, -p107, -p114, -p114t, -f117, -f118, -rev; u03-4/recount-sheet.md; u03-4/two-book-map.md; u03-6/plan-page.md; u03-7/prepared-claim-card.md; u03-7/word-check-sheet-105.md; u03-8/scene-plan-card.md; u03-8/g110-sheet.md; u03-9/oral-record-sheet.md; u03-9/report-record-sheet.md; u03-9/script-to-delivery-sheet.md; u03-9/presentation-cards.md.

## What decided most of the blocking faults

scripts/plan.py (lines 840 to 844) fixes the order of a samples cell: **meets | partly | not**. So the second sample tells the teacher to mark that work as partly shown. In 11 items (12 with A1, where a missing ask causes it) that sample is a full, right answer to the printed question, so the key marks a right answer down. Unless a line says otherwise, the stage that made the fault is **data** (items.csv), and the words stand nowhere else in the unit's pages or plans.

## Blocking faults

### A right answer listed as partly or not shown (samples cell)

- **s03-X81v2.** The stem says "Copy the words that tell why Ada followed Ben." The partly sample "she could not stand to wait" is those words. New partly sample: `because she could not stand`
- **s03-X98.** The partly sample "because Dev asks for help" recommends, uses because, and gives an event that fits the reader's wish. It meets every step. New: `I recommend The Moss Path because Dev loses his trail map.` (an event that does not fit the wish)
- **s03-X101.** "The Rain Boot Gang is a good series." names the series and gives an opinion in one sentence, which is all the stem asks. New: `I think it is a good series.` (no name)
- **s03-X103.** "So." is partly in the samples, but the answer and the steps accept So. New: `And.` (joins, shows no result)
- **s03-X108.** "It pauses and the bracket stays unsaid." gives both parts. New: `The voice pauses.`
- **s03-X108b.** Two faults. (1) "At the table, Sana asked Rafe for help." has the place, both children and the action. New: `In the workshop, Sana asked for help.` (2) The step "names both children and the first action" scores an action. The stem asks only who is where, so "Sana and Rafe were in the workshop." loses credit. New step: `names both children`
- **s03-X109.** "Sat on the porch step." tells where Pia is. New: `The step.`
- **s03-X109b.** "He says Er before he asks." is one of the two signs the first step names. New: `He does not want to ask.` (names the doubt, not what he says or does)
- **s03-X111.** "Orin bit his lip." is a full answer listed as partly. "Orin rubbed his sleeve." is listed as not shown, though the model answer uses it and d111.md calls it Shown. New second and third samples: `Orin stood by the door. | Orin feels very worried.`
- **s03-X112.** "The class folded the tables, then Sana swept the floor." uses "then", which the first step accepts. New: `After the class folded the tables, Sana.` (right time word, sentence not finished)

### A scored step the question never asks for

- **s03-A1.** The step "the answer comes from the words of P85", the first sample and both wrong rows score a written answer. The stem asks only for a question. So a child who writes "What did Ben do?", which P85 answers, is marked partly. The s03.md line for day 85, RL.3.1, does plan the answer: "Write one question about P85 that its words can answer, then answer it with the sentence that proves it." The stem lost it.
  - New stem: `Read P85. Write one question and the words from P85 that answer it.` This is one product, a question with its answer. Leaving the answer out would make the item test less than RL.3.1 and the plan line.
  - New answer: `Why does Ada hide the plan? She feared its arrow was wrong.` The samples can stay: "What did Ben do?" then is truly partly.
  - Same words also on: u03-1/item-sheets-day-85.md, item 1. d085.md prints it by id.
- **s03-A5.** "What Ada's action shows" does not say which action. P85 gives hiding, sighing and unfolding. "Ada hid the plan, which shows she feared a mistake" is a fair answer, but the step credits only unfolding. The plan line (day 85, RL.3.6) wants Ada's view **of Ben**, which the stem never says. The stem also holds three asks.
  - New stem: `Read P85. Write what the narrator, Ada and you each think of Ben, with your reason.` (15 words in the longer sentence)
  - New second step: `gives Ada's view of Ben as shown by what she does, such as she accepts his help, since she unfolds the page`
  - All three views and the reason stay, so it tests no less. Same words also on: u03-1/item-sheets-day-85.md, item 5. d085.md prints it by id.
- **s03-A17.** The steps score a change "from the feedback" and "says the change helps a reader". The stem says only "Write one change that helps a reader." A child who writes just that change gets the partly sample, "A small change with no reason." The model answer also never says how a reader is helped.
  - New stem: `Compare your draft and revision. How does one change from your feedback help a reader?`
  - New answer: `My partner asked why checking matters. I added how it changes the outcome, so a reader can follow my reason.`
  - Same words also on: u03-7/review-audit-card.md, row 5 (stem); docs/courses/english-language-arts-grade-3/s03.md, day 106, W.3.5, "Meets" (old answer). d106.md prints it by id.
- **s03-X110b.** The step "takes it from the strip" is not in the stem, which says "Write one action or thought that shows Rafe's response." A child who writes a new one, "Rafe picked up the tape measure.", does what is asked and loses the step. My own cold answer did. Also, the partly sample "He wondered if the space was too small." is a full answer.
  - New first step: `writes an action, such as he tapped the shelf, or a thought, such as he wondered if the space was too small`
  - New second step: `fits the strip: Rafe is unsure the space is big enough`
  - New partly sample: `He stood by the shelf.` (an action that shows no response)
  - The stem and answer stay, so u03-8/cards-exits-108-113.md and u03-8.md need no change.
- **s03-A48 and s03-A52.** The stem asks "How can you tell which word is right?" A child may fairly say "The letters spell covered." The step takes only "gives the meaning that fits", so that child is marked partly.
  - New last sentence for both: `How does the meaning of the sentence show which word is right?` It asks for what RF.3.4c and the plan line test.
  - Only in items.csv; d117.md and d118.md print by id.

### A wrong listed as right, or a right listed as wrong

- **s03-P111-33.** The full-credit sample splits nodding as "nod-d-ing". The chunk "d" cannot be blended, and the step asks for a split that blends. X118 marks "te-rr-ible" wrong for the same reason. New: `nod-ding`
- **s03-X117.** wrongs.csv lists "en-orm-ous" as a split that cannot be blended (AI). Each of its chunks has a vowel and it blends to enormous, so a right answer is marked wrong. New `shown` value in **wrongs.csv**: `en-or-m-ous` (the "m" has no vowel). Same words also in docs/courses/english-language-arts-grade-3/u03-9.md, line E117. Stage: section plan. This one is not in the JSON lines file, which holds items.csv cells only.

## Small faults

Data (items.csv). The first six are in the JSON lines file:

- **s03-A16.** Asks who might like the books, but no step scores it. Add the step `names a reader who might like the books`.
- **s03-A19.** The step "listens with care" is never asked and cannot be seen. Remove it.
- **s03-A28.** The first sample wants "Both books are introduced", which is not asked. Start it `The reasons are grouped`.
- **s03-A31.** Asks what each time word orders, but no step scores it. Add the step `says what a time word orders`.
- **s03-A40.** The step says the child copies the phrase, but the model answer rewords it. New answer: `Why keep a setting? "That lets readers notice smaller changes."` The old words also stand in s03.md, day 114, RI.3.1.
- **s03-A47 and s03-A51.** "We need another place" is a statement, so "phrases the speech as a request" does not fit. New step: `phrases the speech as a speaker would say it`
- **s03-A49, A53, X117, X118.** RF.3.3c word reading tagged e3-speaking-reports. Most RF.3.3c rows in this course use `e3-long-words`. Also in the JSON lines file. No effect on a score.
- **s03-X89v2.** The stem tells the child their view differs from the narrator's. A child who honestly agrees has no path. Small: the task is clear and the exit is unscored. No new words offered, because dropping "differs" would lose the day's goal, "discuss how the reader's view differs from the narrator's".
- **s03-A5, wrong row "Ada says Ben was wasting time".** Right for P85, but in chapter 5, read the same day, Ada does say "That's wasting time." The stem's "Read P85" covers it. Tell the marker to go by P85.
- **s03-A7.** Asks how Ada's response changes, but P92 shows no earlier response. The key accepts the new action alone, so no answer is hurt.
- **s03-A6.** The step names chapters 10 and 11, or 11 and 12. A child could fairly use 10 and 12.
- **s03-A27.** "Two or more" pieces meets the first step, while "Only some of the pieces" is partly. The marker needs to know which.
- **s03-A35 and A44.** "Write each class's job" does not say word class. Taught on days 86 and 110, so a child can do it. The words also stand on u03-8/scene-audit-card.md, row 7 (A35), and u03-8/g112-sheet.md (A44).
- **s03-A25 and A26.** Both score y to i in happiness. The A24 card shows said, a word A25 dictates.
- **s03-A56.** The question tells the child that Pause is not said aloud, which gives part of the spoken step.
- **s03-P102-33 and P105-33.** Both dictate table and both list tabel as the error.

Pages:

- **u03-9/item-sheets-day-114.md, item 3** joins A40 and A41 on one line, while d114.md prints them apart with other words, so there are two printed forms. New text: `3. Read the P114 panel. Write a question it answers, then copy the answering phrase.` and `4. Read P114. Write what the author thinks about settings, then your own view.`, each with its own line. Renumber the old item 4 to 5, and change "Item 4 uses the child's two-book map" at the top to `Item 5 uses the child's two-book map`.
- **docs/courses/english-language-arts-grade-3/u03-9.md, lines E117b and E118b** give a different strip from items.csv ("[Orin speaks softly.] Orin: 'I found the note.'" against "[speaks softly] I found the note"), though the plan says they match.

## Full-read checks

- **No reused case (rule 4).** I searched the ledger before this course for tape measure, lid, map, leaf, tomato, boot, flashlight, sled, twins, doorway, hiker, drawer, garden, jam, bus, swap, storm and fable. Shared objects only (a glue lid, a boots card, a snowstorm story, a class bus). No story, whole case or number set is reused.
- **Sources.** The items rest on Curio Class's own passages and invented strips, not outside facts. I opened no source row. Word meanings, spellings and syllable splits I judged myself.
- **Held passages.** I matched sentences of P85, P92, P99, P107, P114, P114t, F117 and F118 against the day pages and sheets of all four units. Each appears only on its own check day. P85 is also inside chapter 5, which is first read on day 85, the day of the check.
- **Withheld pages.** Reveal lists none. The four pages it lists as showing a choice (review-audit-card.md, cards-exits-108-113.md, g112-sheet.md, cards-exits-114-119.md) are its own flags; on the audit card, the one I opened, nothing marks the answer.

## My errors, limits and slips

- No cold answer was wrong. One, X110b, missed a step the stem does not ask for.
- Not checked: the wider day pages beyond those named here, real class work, how sheets look in print, and whether each new sample reads well to a teacher in class.
- Items that score a child's own review, scene, talk or reading were solved with made-up samples. Sample for checking keys only. Not class data.
- Slips against the brief: I opened the brief and directions with cat, not the Read tool; ran some `view` calls in one batch and two in one command; and asked `view` for one path that does not exist. After reveal I used scripts and grep, not only the Read tool, to find where words stand. None showed an answer before reveal. No command was denied.

A changed task, answer, steps or samples cell also needs its `version` raised by one.
