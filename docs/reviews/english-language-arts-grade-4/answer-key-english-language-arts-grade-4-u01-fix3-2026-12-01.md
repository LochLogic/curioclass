# Grade 4 English language arts, unit 1, third key-read fix

## Status

The repair is incomplete. I updated 21 item rows and 19 wrong-answer rows, then read back every changed field. The course pages, printed keys, hand-written plans and both directions files still need their matching edits. Windows refused to start the command that would prepare the page edits. The refused command wrote neither of its intended files. I stopped the dependent work as directed.

The exact PowerShell command, including its complete payload, is in [refused-command.txt](../../../_scratch/l87/tmp/english-language-arts-grade-4-fix-u1-3/refused-command.txt). It attempted to write `updates.json` and `update-pages.py` under `_scratch/l87/tmp/english-language-arts-grade-4-fix-u1-3/`. The runner returned:

```text
exec_command failed: CreateProcess { message: "Rejected(\"Failed to create unified exec process: runner failed during SpawnChild: CreateProcessAsUserW failed: 206 (The filename or extension is too long.) … (Windows error 206)\")" }
```

The ellipsis replaces the runner's display of the invocation, which it truncated. The linked log records the exact submitted command. It was never retried. The `rows.py --help` call printed help and exited 1. All row writes exited 0.

## Findings and decisions

| Read and finding | Applied to rows | Page, key or plan work for the lead |
|---|---|---|
| 2.1, X07 | The existing stem already asks for meaning using both Omar's attempts and Leila's help. The key now records meaning, what happened as he kept trying, and what changed when he tried Leila's method. One sentence can supply the evidence. | Match the exit key and day 7 teacher directions. Keep the half slip and reading leaf separate. |
| 2.2, A34b-infer | The passages confirm the smile appears only in the third-person prose. Both prose paragraphs are now eligible, with a detail distinct from the student's action evidence. | Match the source reference in the assessment key and plans. Keep the two-prose release and save all Side 1 answers before verse, scene or performance. |
| 2.3, day 7 | The poem-meaning item and its answer are unchanged. The exposure fault is in administration. | Allow a check using only answers to choices saved already. The same full-key wording occurs on days 5, 6 and 8. The similar language on days 27, 28, 29, 31, 34, 35, 36, 37 and 38 has exact practice-only replacements below. Keep later passages covered on their existing schedule. |
| 3.1, A29-word | The row now schedules day 38 retries for children 26 to 30, retains the actual hearing and makes word-part observations diagnostic. The card asks for whole-word reading, so an explanation of the parts cannot be required for full credit. The student-facing row is a saved-work notice. | Return the card and day 37 note for one minute per child in the first five minutes of day 38 Word work. Keep the reserved card private. Use the remaining five minutes for the existing review. The six day 38 parts still total 90 minutes. |
| 3.2 and 3.3, A13c and A38b | The questioner invites a peer to ask. Every child may clarify an idea, reading, writing or visual. A generic page request falls short. Score the role action and the child's own question separately. | Align the three-role chart, teacher pages and keys. The facilitator still invites the next speaker, and the evidence-finder locates requested words. Answering and listening review are shared moves. Preserve actual observations and check a reused role record for the current duty. |
| 3.4, A35-depth | The new 11-word stem asks how two details help locate the speaker. Score the connection using the child's account. Summary alone scores the event and effect. | Update the backup and keys. Keep the six-minute depth allocation and the existing day 35 goal. |
| 3.5, A34b-evidence | Keep an explanation with the form answer it uses, including when only one part was revised. Use an eligible independently revised explanation in the matching pair. If a match is unavailable, leave evidence pending. Accuracy belongs to A34b-form. | Retain dated pairs on days 34 and 37. Save the prose, form and performance groups in their existing order. |
| 3.6 and 3.7, A27/A36b | Audience concerns source context needed by an unfamiliar reader. The introduction scores naming the subject, groups score order, and development scores factual substance. Precision accepts a fitting precise word of any part of speech and a correctly used poetry term. The shared A27-topic prompt explicitly asks for the reader's context. | Match both essay keys, the backup prompt and the unit and section plans. Keep the same retained essay for the single day 36 judgment. |
| 3.8 and 3.9, A27/A36b, C24-opening and C25-spelling | Judge spelling of the intended word in the child's draft sentence. A correct first spelling may be confirmed. Entry selection and documentation stay with the reference item. Score the opening capital on the supplied sentence. Substitution fails to show this repair. | Retain the draft sentence with the spelling slip. Use the supplied sentence on the existing capitals slip. Match both convention keys and audit copies. |
| 3.10, X22-1 | The opening gives a focus for the notes in context. Hughes's name is optional. Accept any coherent partition of all four notes, shown clearly. | Match the exit key and both plans. Keep X22-2 as the separate teacher-judged practice Exit box. |
| 3.11, Williams first pass | Line 658 of the main directions already ends the first pass at word 78. | No alteration is needed. Preserve the existing record. |

A35-range remains unchanged. The missing eight input responses belonged to the other reader. The next range reader needs the five N9 items and the three Last Token prose items before the later sheets. No goal, code, assessment day, day label, held passage, case, number or item ID was changed. For the proposed changes to task wording and the day 38 schedule, the existing scope and sequence still supports the same goals.

## Lead changes and checks

1. Apply the matching page, key, plan and directions edits below before another reader starts. The old text for every proposed prose replacement was found once in its named file. I compared all 18 structured key blocks with their previous rows. They still contain the previous field values. The other three key entries are in the section exit/convention keys. The populated row-to-print comparison remains open.
2. Day 38 currently prints only A38c as an end item on its student page. Add the remaining presentation/discussion notices from the row markers shown below. Add the generic A29-word saved-work notice to day 29 without printing the reserved probe on the day page. Keep the probe sheet private at the live turn. For each item, use its primary form or its backup in place of the primary form. Keep all held readings on their separate leaves.
3. Generated Day list, day 38. Keep `10 min. Word work; 20 min. Independent reading.` as the part labels and times. If the rotation is recorded in the Day list, replace `No family-loss disclosure.` in the day 38 `days.csv` note with `No family-loss disclosure. In the first five minutes of Word work, return day 37 feedback and the retained word card to children 26 to 30. Hear one private independent retry per minute and record actual readings. Leave missing hearings pending.` Regenerate the list from the row.
4. Ledger, `note` only. Exact entry: `s01-A29-word reserved independent oral word sample`. Old note: `Five actual readers at one minute each; feedback before day 30, other hearings pending`. New note: `Five actual readers at one minute each; feedback before day 30. Children 26 to 30 first read on day 37. Return written feedback and the same card for five private one-minute retries in day 38 Word work. Leave missing hearings pending.` No rename and no new case, object or story.
5. Rebuild affected section skeletons 1.1, 1.2, 1.3, 1.5, 1.6, 1.7 and 1.8. Rebuild day skeletons 1, 5 to 8, 10, 12, 13, 20, 22, 24, 25, 27 to 29, 31 and 33 to 38 after the matching edits. Refresh day 7 and 22 half slips and all named teacher/backup sheets that use changed rows. Preserve other settings.

### Printed keys to align

Replace the corresponding old field below with the exact new field, using `Prompt`, `Answer`, `Look for`, `Samples` and `Text` as applicable. In `Text`, preserve the text ID and change only the reference. Where `shown` changed, update `Wrong` with the new wording and retain the error letter.

| Key under the course | Items |
|---|---|
| `u01-2/exit-key.md` | X07 |
| `u01-1/assessment-key-02.md` | A13c-role, A13c-question |
| `u01-1/assessment-key-03.md` | A38b-role, A38b-question |
| `u01-1/assessment-key-07.md` | A27-topic, A27-precise, A27-audience |
| `u01-1/assessment-key-08.md` | A27-opening |
| `u01-1/assessment-key-09.md` | A27-spelling, A36b-precise, A36b-audience |
| `u01-1/assessment-key-10.md` | A36b-opening |
| `u01-1/assessment-key-11.md` | A36b-spelling, A34b-infer |
| `u01-1/assessment-key-12.md` | A34b-evidence, A35-depth |
| `u01-1/assessment-key-13.md` | A29-word |
| `u01-5/exit-key.md` | X22-1, exact replacement below |
| `u01-6/convention-key.md` | C24-opening, C25-spelling, exact replacements below |

### New reader's items and supporting records

All IDs below take the `s01-` prefix. In addition to the rows actually changed, include the listed items whose page or administration would change in the handoff.

| Items to solve | Sheets or records to include |
|---|---|
| X05, X06b, X06, X06c, X07, A07-meaning, X08 | Separate exit and later reading leaves on their existing schedules, saved choices, day 7 meaning sheet with feedback and day 8 revision. Include P7-1 through P7-10 and the day 5, 6 and 8 attempted practice entries for the exposure check. |
| A13a-stated, A13a-infer, A13b, A13b-evidence, A13c-prep, A13c-turn, A13c-role, A13c-question, A13c-answer, A13c-link, A13c-review | N9 and N13, chart, actual discussion evidence, day 10 written feedback and day 12 revised role note. Include X10 when the same role exchange is used. |
| X22-1, X22-2 | Separate X22-1 half slip and mixed-note leaf, plus the separately collected folded Exit box for X22-2. |
| C24-name, C24-opening, C24-speech, C24-text, C25-sentence, C25-fragment, C25-runon, C25-reference, C25-spelling; all A27-* and A36b-* | Use the complete essay and convention sets. For A27, include topic, groups, develop, links, precise, close, audience, process, sentence, fragment, runon, name, opening, speech-comma, speech-marks, quote-comma, quote-marks, reference and spelling, plus RF-purpose, RF-phrasing and RF-confirm with their oral records. The corresponding 19 essay and convention suffixes apply to A36b. Include day 24 and 25 slips, draft sentence, sought and consulted entry, dated source tags, days 23 to 26 draft/feedback, day 27 independent versions and the single day 36 audit. Include X23, X24 and X25 only if their work was actually used in that folder. |
| A29-word, and P29-1, P29-2, P29-folder, W29-1, K29-1 from the day 29 student page | Keep the original probe card, the actual dated oral evidence in each setting, notes and independent retries. Keep the companion practice separate from the private card. |
| All A34b-*, A34a and A34a-process | A34b-action, infer, narrate, form, evidence, oral and stage, with all dated leaves, original or eligible later responses, form/evidence pairing and observation/support records. A34a uses the day 33 original, day 33 note, day 34 independent version and visual. |
| A35-theme, A35-summary, A35-depth, A35-range; A35-napkin, A35-table, A35-help, A35-many, A35-safe, A35-opposite, A35-degree | Separate day 35 leaves and the same collection; review day 35 feedback, day 37 revisions and actual support. For A35-range, also solve A09a-action, A09a-infer, A09b-theme, A09b-summary, A09d; A34b-action, A34b-infer, A34b-narrate, A34b-form, A34b-oral and A34b-stage. Keep the A34b-evidence pair alongside that record. Lock the held inputs before opening later sheets. |
| A38a-report, A38a-pace, A38a-clear, A38a-visual, A38b-prep, A38b-turn, A38b-role, A38b-question, A38b-answer, A38b-link, A38b-review, A38c, P38-1 and W38 | Prepared day 33/37 versions, chart, source tags, notes, visual, actual dated discussion and presentation observations and support. Include A17-topic with its scored paragraph work, the A27 revision, A30-revise and A30-process, and A34a with its process and feedback for the retained A38c folder. |

### Made-up records for the lead

These lines from `_scratch/keyread/directions-english-language-arts-grade-4-u01.md` were left as written. For any replacement records, supply the actual prompt as part of the sample and keep the exact read-only transcriptions until the lead edits them.

- **A13c-role, child 1, lines 316, 318 and 322.** The preparation and transcript demonstrate the old questioner assignment. The specific title/line-two question remains eligible for A13c-question. A sample for the new role needs an independently heard invitation for a peer to ask, with preparation, feedback and a dated observation. The A13 facilitator and A38 facilitator/evidence-finder records can still be used for those roles. If the reader needs an A38b-questioner example, supply a dated example of the invitation separately from the child's follow-up.
- **A35-depth, child 1 line 492, child 2 lines 748 and 752.** Both original answers address the old task. Supply a new independent answer for each that responds to the two-detail/position prompt, with corresponding feedback and an independent revision if scoring is expected.
- **A34b-evidence, child 1 lines 459, 460 and 466.** The copied explanation matches the old feature, so the day 37 record cannot stand as a matched eligible revision of evidence. For a revised-evidence sample, identify its matching form version with dates. Child 2 line 716 remains a diagnostic explanation for its original form response.
- **C24-opening, child 1 line 353, child 2 line 617.** The supplied stem is “the page rests beside a lamp.” The records use different transcriptions. Child 2's substitution supplies no evidence of the requested opening repair. If the lead supplies a replacement check sample, retain the exact supplied sentence with the child's response and day 26 note.
- **A29-word, lines 404 through 426 and 666 through 674.** The existing records exercise the earlier day 29 cohort. A new day 38 schedule sample would need the private day 37 turn, its written feedback, the independent day 38 reading in each setting, actual words heard, date and support.
- **A27/A36b spelling, lines 364 and 628.** Retain the exact source sentence with any replacement spelling sample, including the intended word and consulted entry. Both existing samples can still show an observed incorrect spelling if the intended word is established. For A27/A36b audience and precision, use the complete revision and the new audience direction if replacement samples are supplied.

## Verification and limits

- Before gate: skipped on the user's instruction. No exit code or output.
- After gate: skipped on the user's instruction. No exit code or output. The lead runs it.
- Verified the CSV changes, the old printed key fields, the day 38 schedule arithmetic, the supplied marked passages and the existing word 78 endpoint. No actual class timing, rendered print from the fixed rows, post-edit print/key alignment, outside-source or whole-unit reuse audit was completed. No new case was introduced, so no earlier-course ledger search was needed.
- The interrupted row-to-page update leaves a mismatch between data and print. No course text, generated table, ledger, sample record, earlier report or read record was edited. No command for a cold read, build, gate or Git was run. Only a different reader's recorded result can pass the unit.

## Exact applied row changes

A blank version was treated as 1. Each changed item advanced by one. Quoted fields below use JSON string notation, so \r\n and \n represent the field's literal line breaks.

### `items.csv`

#### `s01-X07`

- `answer` from "Changing to a light circle improves his O. Repetition alone did not help when he pressed harder; the saying offers guidance rather than guaranteeing perfection." to "Practice can help you improve. Omar's O got worse as he kept pressing harder. Leila showed him how to start with a light circle, and his next O was rounder."
- `steps` from "Changing to a light circle improves his O. Repetition alone did not help when he pressed harder; the saying offers guidance rather than guaranteeing perfection. | Accept other supported responses. | Shape: one saying explained through context" to "Record the conventional meaning, what happened as Omar kept trying, and how Leila's help changed his next attempt. Accept any supported response with all three, including a single sentence. | Shape: one saying explained through context"
- `samples` from "Changing to a light circle improves his O. Repetition alone did not help when he pressed harder; the saying offers guidance rather than guaranteeing perfection. | Each attempt must already be perfect." to "Practice can help you improve. Omar's O got worse as he kept pressing harder. Leila showed him how to start with a light circle, and his next O was rounder. | Each attempt must already be perfect."
- `version` from "4" to "5"

#### `s01-A34b-infer`

- `answer` from "Reluctance/conflict fits gripping her last token and wanting another turn; other grounded feelings work." to "Accept a plausible feeling supported by a different detail from the one used in A34b-action. Either prose version may supply the detail."
- `steps` from "plausible feeling and actual distinct detail | same four-minute pair | save with both prose versions only, before other versions or performance" to "plausible feeling and distinct actual detail from either prose version | same four-minute pair | save with both prose versions only, before other versions or performance"
- `text_ref` from "first-person prose paragraph 1" to "both prose paragraphs"
- `version` from "2" to "3"

#### `s01-A29-word`

- `stem` from "Read unworkable and reconsidering alone and in the context.\r\nI was reconsidering my advice. I saw it was unworkable.\r\nIt gave no way to improve the poem." to "Scored from your private reading of the word card. Write nothing here."
- `steps` from "Shape: actual whole-word decoding alone and in context; never infer speech from paper. | Day 29 children 1 to 5; day 31 children 6 to 10; day 32 children 11 to 15; day 33 children 16 to 20; day 34 children 21 to 25; day 37 children 26 to 30. Each later group uses five existing reading minutes, replacing optional conferences. | Earlier written feedback precedes each independently observed correction. The day 29 group corrects day 30 and is finalized day 31. Later groups remain diagnostic until actual feedback and a later correction; finalize eligible late evidence day 38, leave any missing component blank." to "Shape: actual whole-word decoding alone and in context; never infer speech from paper. | Day 29 children 1 to 5; day 31 children 6 to 10; day 32 children 11 to 15; day 33 children 16 to 20; day 34 children 21 to 25; day 37 children 26 to 30. Each later group uses five existing reading minutes, replacing optional conferences. Give the retained u01-7/probe-card.md only at the private turn. | Earlier written feedback precedes each independently observed correction. The day 29 group corrects day 30 and is finalized day 31. Day 38 Word work: return the day 37 written notes and card to children 26 to 30. Hear their independent retries privately, one minute each in the first five minutes. Record the word, the actual reading alone and in context, date and support. Finalize eligible late evidence after this window. Leave any missing component blank."
- `version` from "2" to "3"
- `answer` from "un-work-a-ble; re-con-sid-er-ing. un- means not, re- means again, -able means can be; bases work/consider. Read all sounds and parts before context." to "Reads both whole words accurately, alone and in the card sentences. Record observed use of syllables, sounds and meaningful parts as diagnostic notes."

#### `s01-A13c-role`

- `answer` from "carries out the assigned role action. Record actual speaker, date, behavior and support; paper cannot prove speech." to "Performs the assigned action: facilitator invites the next speaker, evidence-finder locates the requested words, or questioner invites a peer to ask a question. Record actual speaker, date, behavior and support."
- `steps` from "one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier actual components, written feedback and day 12 revised notes; finalize 14" to "one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier actual components, written feedback and day 12 revised notes; finalize 14 | Score only the assigned action. A questioner's own follow-up belongs under the question item. Reuse role evidence only when it shows the current assigned action."
- `samples` from "Observer: carries out the assigned role action. | Leaves the assigned invitation undone." to "Observer: the questioner invites a peer to ask about what was said. | The questioner asks a follow-up but never invites a peer to ask."
- `version` from "2" to "3"

#### `s01-A13c-question`

- `answer` from "asks about a peer's source detail. Record actual speaker, date, behavior and support; paper cannot prove speech." to "Asks a specific follow-up about a peer's stated idea, reading, writing or visual. A generic page request does not qualify. Record actual speaker, date, behavior and support."
- `steps` from "one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier actual components, written feedback and day 12 revised notes; finalize 14" to "one component | six groups of five minutes; one 45-second evidence contribution per child, 75 seconds per group for only missing exchanges; reuse earlier actual components, written feedback and day 12 revised notes; finalize 14 | Score how the child's own question clarifies a specific preceding contribution, regardless of role."
- `samples` from "Observer: asks about a peer's source detail. | Poses no specific question." to "Observer: the child asks which part of the peer's visual shows the detail just described. | The child asks only what page it is."
- `version` from "2" to "3"

#### `s01-A38b-role`

- `answer` from "carries out the assigned role action. Record actual speaker, date, behavior and support; paper cannot prove speech." to "Performs the assigned action: facilitator invites the next speaker, evidence-finder locates the requested words, or questioner invites a peer to ask a question. Record actual speaker, date, behavior and support."
- `steps` from "one component | ten-minute window: at most six missing spoken components, 45 seconds each; reuse eligible days 33/37 samples after feedback/revision; unheard stays blank" to "one component | ten-minute window: at most six missing spoken components, 45 seconds each; reuse eligible days 33/37 samples after feedback/revision; unheard stays blank | Score only the assigned action. A questioner's own follow-up belongs under the question item. Reuse role evidence only when it shows the current assigned action."
- `samples` from "Observer: carries out the assigned role action. | Leaves the assigned invitation undone." to "Observer: the questioner invites a peer to ask about what was said. | The questioner asks a follow-up but never invites a peer to ask."
- `version` from "" to "2"

#### `s01-A38b-question`

- `answer` from "asks about a peer's source detail. Record actual speaker, date, behavior and support; paper cannot prove speech." to "Asks a specific follow-up about a peer's stated idea, reading, writing or visual. A generic page request does not qualify. Record actual speaker, date, behavior and support."
- `steps` from "one component | ten-minute window: at most six missing spoken components, 45 seconds each; reuse eligible days 33/37 samples after feedback/revision; unheard stays blank" to "one component | ten-minute window: at most six missing spoken components, 45 seconds each; reuse eligible days 33/37 samples after feedback/revision; unheard stays blank | Score how the child's own question clarifies a specific preceding contribution, regardless of role."
- `samples` from "Observer: asks about a peer's source detail. | Poses no specific question." to "Observer: the child asks which part of the peer's visual shows the detail just described. | The child asks only what page it is."
- `version` from "" to "2"

#### `s01-A35-depth`

- `stem` from "Describe the encounter using several details about the speaker, place, and action." to "Explain how two details help you picture where the speaker is."
- `answer` from "Speaker regrets day; crow shakes snow from a hemlock down onto speaker, whose mood changes. Speaker need not be poet." to "Explains how two details help locate the speaker in the encounter. Accept a supported account of the speaker's position relative to the tree, crow or falling snow."
- `steps` from "connected speaker/setting/event details | six minutes | feedback 35, revise 37, score 38" to "Judge how two details work together to help locate the speaker, using the child's account. Score the main event and outcome in A35-summary only. If the same event mistake recurs, judge the descriptive connection using the child's account. | six minutes | feedback 35, revise 37, score 38"
- `samples` from "The speaker regrets the day. Snow from the crow in a hemlock changes the mood. | The speaker is brave." to "Snow shakes down from the tree and lands on the speaker. Those details put the speaker below the branches. | The speaker is brave."
- `version` from "" to "2"

#### `s01-A34b-evidence`

- `steps` from "Use the revised A34b-form answer as the student's own starting point | share the six-minute form block | Judge the connection between the chosen feature and what it does for the story. Carry forward the accuracy judgment from A34b-form and record an inaccurate feature there only. If the saved response omits the detail or claim needed for this judgment, leave it pending. | feedback 34, revise 37, score 38" to "Keep dated A34b-form and A34b-evidence together. Judge the explanation with the version of the form answer it addresses. If only form changes, keep an eligible explanation with the matching earlier form response. If only evidence changes, pair the independent revision with the form response it actually uses. If both change, use the revised pair when they match. Leave evidence pending when no matching eligible pair exists. | share the six-minute form block | Judge the connection to the story. Record feature accuracy only under A34b-form. | feedback 34, revise 37, score 38"
- `version` from "5" to "6"

#### `s01-A27-audience`

- `answer` from "orders/develops an informative explanation for the unfamiliar reader. Other grounded responses work." to "Explains source context a reader new to the work needs to understand an example. Judge reader orientation beyond naming the subject. Score order and factual development in their own rows."
- `steps` from "orders/develops an informative explanation for the unfamiliar reader | Written feedback 26, independent revision 27, score 36. Shared 40 minutes: 8 topic/groups, 10 development, 6 links, 5 precision, 6 close, 5 process. No extra sitting for records." to "Explains source context a reader new to the work needs to understand an example. Judge reader orientation beyond naming the subject. Score order and factual development in their own rows. | Written feedback 26, independent revision 27, score 36. Shared 40 minutes: 8 topic/groups, 10 development, 6 links, 5 precision, 6 close, 5 process. No extra sitting for records."
- `samples` from "Subject and sources are named before their connection is explained. | Unintroduced scraps leave the reader guessing." to "The writer explains what an unfamiliar reader needs to know about a source example. | A source example assumes that the reader already knows the poem."
- `version` from "" to "2"

#### `s01-A27-precise`

- `answer` from "Uses precise nouns and at least one poetry word. Any fair poetry word counts, such as line, image or stanza. Other grounded responses work." to "Uses a precise word of any fitting part of speech and at least one correctly used poetry term."
- `steps` from "Uses precise nouns and at least one poetry word. Any fair poetry word counts, such as line, image or stanza. | Written feedback 26, independent revision 27, score 36. Shared 40 minutes: 8 topic/groups, 10 development, 6 links, 5 precision, 6 close, 5 process. No extra sitting for records." to "Uses a precise word of any fitting part of speech and at least one correctly used poetry term. | Written feedback 26, independent revision 27, score 36. Shared 40 minutes: 8 topic/groups, 10 development, 6 links, 5 precision, 6 close, 5 process. No extra sitting for records."
- `version` from "2" to "3"

#### `s01-A27-opening`

- `answer` from "capitalizes sentence openings. These teacher-only illustrations are not practice prompts." to "Repairs the opening capital in the supplied sentence while preserving its meaning."
- `steps` from "day 24 speech/quotation/capital samples and day 25 sentence/spelling samples | feedback 26, independent revision 27, score 36 | no added sitting" to "Check the opening capital in C24-opening's supplied sentence. Accept a repair that keeps its meaning. A substitute sentence gives no evidence of this repair. | day 24 speech/quotation/capital samples and day 25 sentence/spelling samples | feedback 26, independent revision 27, score 36 | no added sitting"
- `samples` from "His poem uses short lines. | his poem uses short lines." to "The page rests beside a lamp. | the page rests beside a lamp."
- `version` from "" to "2"

#### `s01-A27-spelling`

- `answer` from "The retained final spelling matches the entry that the student consulted. Accept a correct initial spelling confirmed by checking and a spelling changed to match. A blank or none leaves evidence pending; use a later real dated check when available." to "The final spelling is correct for the word the child intended in the draft sentence. Accept an initially correct spelling that was confirmed. Judge the choice and documentation of the entry under reference. Leave missing evidence pending and use a later dated check when available."
- `steps` from "day 24 speech/quotation/capital samples and day 25 sentence/spelling samples | feedback 26, independent revision 27, score 36 | none on the slip: not yet seen, not wrong; a later real spelling check from the dated folder counts | no added sitting | accept documented confirmation or correction" to "Keep the student's draft sentence with the slip. Identify the intended word there and check its final spelling. Entry choice and documentation belong under reference. | day 24 speech/quotation/capital samples and day 25 sentence/spelling samples | feedback 26, independent revision 27, score 36 | none on the slip: not yet seen, not wrong; a later real spelling check from the dated folder counts | no added sitting | accept documented confirmation or correction"
- `version` from "3" to "4"

#### `s01-A36b-audience`

- `answer` from "orders/develops an informative explanation for the unfamiliar reader. Other grounded responses work." to "Explains source context a reader new to the work needs to understand an example. Judge reader orientation beyond naming the subject. Score order and factual development in their own rows."
- `steps` from "orders/develops an informative explanation for the unfamiliar reader | Written feedback 26, independent revision 27, score 36. Outside-class audit of retained work; no new sitting on day 36." to "Explains source context a reader new to the work needs to understand an example. Judge reader orientation beyond naming the subject. Score order and factual development in their own rows. | Written feedback 26, independent revision 27, score 36. Outside-class audit of retained work; no new sitting on day 36."
- `samples` from "Subject and sources are named before their connection is explained. | Unintroduced scraps leave the reader guessing." to "The writer explains what an unfamiliar reader needs to know about a source example. | A source example assumes that the reader already knows the poem."
- `version` from "" to "2"

#### `s01-A36b-precise`

- `answer` from "Uses precise nouns and at least one poetry word. Any fair poetry word counts, such as line, image or stanza. Other grounded responses work." to "Uses a precise word of any fitting part of speech and at least one correctly used poetry term."
- `steps` from "Uses precise nouns and at least one poetry word. Any fair poetry word counts, such as line, image or stanza. | Written feedback 26, independent revision 27, score 36. Outside-class audit of retained work; no new sitting on day 36." to "Uses a precise word of any fitting part of speech and at least one correctly used poetry term. | Written feedback 26, independent revision 27, score 36. Outside-class audit of retained work; no new sitting on day 36."
- `version` from "2" to "3"

#### `s01-A36b-opening`

- `answer` from "capitalizes sentence openings. These teacher-only illustrations are not practice prompts." to "Repairs the opening capital in the supplied sentence while preserving its meaning."
- `steps` from "day 24 speech/quotation/capital samples and day 25 sentence/spelling samples | feedback 26, independent revision 27, score 36 | no added sitting" to "Check the opening capital in C24-opening's supplied sentence. Accept a repair that keeps its meaning. A substitute sentence gives no evidence of this repair. | day 24 speech/quotation/capital samples and day 25 sentence/spelling samples | feedback 26, independent revision 27, score 36 | no added sitting"
- `samples` from "His poem uses short lines. | his poem uses short lines." to "The page rests beside a lamp. | the page rests beside a lamp."
- `version` from "" to "2"

#### `s01-A36b-spelling`

- `answer` from "The retained final spelling matches the entry that the student consulted. Accept a correct initial spelling confirmed by checking and a spelling changed to match. A blank or none leaves evidence pending; use a later real dated check when available." to "The final spelling is correct for the word the child intended in the draft sentence. Accept an initially correct spelling that was confirmed. Judge the choice and documentation of the entry under reference. Leave missing evidence pending and use a later dated check when available."
- `steps` from "day 24 speech/quotation/capital samples and day 25 sentence/spelling samples | feedback 26, independent revision 27, score 36 | none on the slip: not yet seen, not wrong; a later real spelling check from the dated folder counts | no added sitting | accept documented confirmation or correction" to "Keep the student's draft sentence with the slip. Identify the intended word there and check its final spelling. Entry choice and documentation belong under reference. | day 24 speech/quotation/capital samples and day 25 sentence/spelling samples | feedback 26, independent revision 27, score 36 | none on the slip: not yet seen, not wrong; a later real spelling check from the dated folder counts | no added sitting | accept documented confirmation or correction"
- `version` from "3" to "4"

#### `s01-X22-1`

- `answer` from "The opening names Hughes and the focus, such as details from his life and from his poem. Group the two life details together and the two details about the speaker together, or use another coherent grouping of all four notes. Accept labels, lists or another clear way to show the groups. Keep order and wording flexible." to "The opening gives an organizing focus for these notes. It may identify the poet from context without using Hughes's name. Group the two life details together and the two details about the speaker together, or use another coherent grouping of all four notes. Accept labels, lists or another clear way to show the groups. Keep order and wording flexible."
- `steps` from "The opening names Hughes and the focus, such as details from his life and from his poem. Group the two life details together and the two details about the speaker together, or use another coherent grouping of all four notes. Accept labels, lists or another clear way to show the groups. Keep order and wording flexible. | One scale: shown; shown with help; not yet seen." to "The opening gives an organizing focus for these notes. It may identify the poet from context without using Hughes's name. Group the two life details together and the two details about the speaker together, or use another coherent grouping of all four notes. Accept labels, lists or another clear way to show the groups. Keep order and wording flexible. | One scale: shown; shown with help; not yet seen."
- `version` from "3" to "4"

#### `s01-C24-opening`

- `steps` from "Retain initial independent slip. | Give dated feedback 26 without corrected answer. | Independently revise 27. | Audit convention component 36." to "Judge the opening capital on the supplied sentence. Accept repairs that preserve its meaning. | Retain initial independent slip. | Give dated feedback 26 without corrected answer. | Independently revise 27. | Audit convention component 36."
- `version` from "" to "2"

#### `s01-C25-spelling`

- `answer` from "The final word matches every letter in the consulted entry. If the student wrote none, mark this not yet seen, not wrong. Use a later real spelling check from the dated folder." to "The final spelling is correct for the word the child intended in the draft sentence. Accept an initially correct spelling that was confirmed. Judge the choice and documentation of the entry under reference. Leave missing evidence pending and use a later dated check when available."
- `steps` from "If the student wrote none, mark this not yet seen, not wrong. Use a later real spelling check from the dated folder. | Retain initial independent slip. | Give dated feedback 26 without corrected answer. | Independently revise 27. | Audit convention component 36." to "Keep the draft sentence to identify the intended word. Score its final spelling here and judge entry selection and documentation under C25-reference. | If the student wrote none, mark this not yet seen, not wrong. Use a later real spelling check from the dated folder. | Retain initial independent slip. | Give dated feedback 26 without corrected answer. | Independently revise 27. | Audit convention component 36."
- `samples` from "The final word matches every letter in the consulted entry. | The final word differs from the entry." to "The final spelling is correct for the intended word. | The child copies the spelling of a different word."
- `version` from "3" to "4"

#### `s01-A27-topic`

- `stem` from "Revise your essay with precise words and a poetry word, using day 26's written feedback." to "Revise your essay with precise words and a poetry word, using day 26's written feedback. Explain what a reader new to the sources needs to know about your examples."
- `version` from "3" to "4"


### `wrongs.csv`

#### `s01-X07`

- `note` from "One observed fault; no error diagnosis from missing evidence." to "Use Z for a demonstrated literal guarantee. Record the meaning, the earlier attempts and the effect of Leila's help separately."

#### `s01-A34b-infer`

- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Use A for an observed unsupported inference. Accept a distinct supporting detail from either prose version."

#### `s01-A29-word`

- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Use H for the actual later misreading. Leave an unheard word or setting pending."

#### `s01-A35-depth`

- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Use D for a missing descriptive connection between the details and the speaker's position. Charge a repeated event error in A35-summary only."

#### `s01-A34b-evidence`

- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Use A for a weak connection in a matched eligible pair. Record feature accuracy under A34b-form only. An unavailable match stays pending."

#### `s01-X22-1`

- `note` from "The groups mix life and poem details without a shared reason. Check the opening separately as part of the same plan." to "The groups have no shared reason. Check the opening for an organizing focus without requiring the poet's name."

#### `s01-C25-spelling`

- `shown` from "The final word differs from the entry." to "The child copies the spelling of a different word."
- `note` from "Diagnostic collection; feedback 26, revision 27, judgment 36." to "Judge spelling for the intended word. Record entry selection and documentation under C25-reference."

#### `s01-A13c-role`

- `shown` from "Leaves the assigned invitation undone." to "The questioner asks a follow-up but never invites a peer to ask."
- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Score the assigned role action here. Score the child's own follow-up in the question row."

#### `s01-A13c-question`

- `shown` from "Poses no specific question." to "The child asks only what page it is."
- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "A specific follow-up can clarify a peer's idea, reading, writing or visual."

#### `s01-A38b-role`

- `shown` from "Leaves the assigned invitation undone." to "The questioner asks a follow-up but never invites a peer to ask."
- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Score the assigned role action here. Score the child's own follow-up in the question row."

#### `s01-A38b-question`

- `shown` from "Poses no specific question." to "The child asks only what page it is."
- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "A specific follow-up can clarify a peer's idea, reading, writing or visual."

#### `s01-A27-audience`

- `shown` from "Unintroduced scraps leave the reader guessing." to "A source example assumes that the reader already knows the poem."
- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Record missing reader context only. Order and source accuracy are separate judgments."

#### `s01-A27-precise`

- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Use Q for vague wording. A precise word of any fitting part of speech can count."

#### `s01-A27-opening`

- `shown` from "his poem uses short lines." to "the page rests beside a lamp."
- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Check the opening of the supplied sentence. A substitute sentence gives no repair evidence."

#### `s01-A27-spelling`

- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Use AL for an observed wrong final spelling of the intended word. Score entry choice and documentation under reference."

#### `s01-A36b-audience`

- `shown` from "Unintroduced scraps leave the reader guessing." to "A source example assumes that the reader already knows the poem."
- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Record missing reader context only. Order and source accuracy are separate judgments."

#### `s01-A36b-precise`

- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Use Q for vague wording. A precise word of any fitting part of speech can count."

#### `s01-A36b-opening`

- `shown` from "his poem uses short lines." to "the page rests beside a lamp."
- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Check the opening of the supplied sentence. A substitute sentence gives no repair evidence."

#### `s01-A36b-spelling`

- `note` from "Assign only for this demonstrated fault; missing work needs evidence." to "Use AL for an observed wrong final spelling of the intended word. Score entry choice and documentation under reference."


## Exact pending prose and directions changes

The blocks below show the old and proposed new text. Context outside these blocks remains in the named file. The row-driven structured key fields are listed in the preceding sections.

### `courses/english-language-arts-grade-4/u01-2/d005.md`

```diff
- Other practice is self-checked from the day answer key, then stays in folders.
+ Show only the answers to practice the children have already attempted. Keep the full day answer key with the teacher. Keep practice in folders.
```

### `courses/english-language-arts-grade-4/u01-2/d006.md`

```diff
- Other practice is self-checked using the day answer key and stays in folders; no added conference today.
+ Show only the answers to practice the children have already attempted. Keep the full day answer key with the teacher. Keep practice in folders. No added conference today.
```

### `courses/english-language-arts-grade-4/u01-2/d008.md`

```diff
- Other practice self-checks against the day answer key after attempting it.
+ Show only the answers to practice the children have already attempted. Keep the full day answer key with the teacher.
```

```diff
- The questioner uses [[s01-P8-11]]; the responder locates its words.
+ The questioner invites a partner to ask. One partner uses [[s01-P8-11]] and the evidence-finder locates the words.
```

### `courses/english-language-arts-grade-4/u01-2/d007.md`

```diff
- Others check their expression selections using the day answer key after attempting them. Keep new Hope meaning work separate from these old comparison choices.
+ After children save their expression choices, show only the answers to those choices. Keep the exit and Hope meaning keys with the teacher.
```

```diff
- The response needs a conventional meaning and an action that supports it. Record these separately using shown, shown with help, not yet seen.
+ Record the meaning, what happened as Omar kept trying, and how Leila's help changed his next attempt. One sentence can give all three. Record each using shown, shown with help, not yet seen.
```

### `courses/english-language-arts-grade-4/u01-8/d034.md`

```diff
- Pairs try first, then consult the teacher-only day key.
+ Show only the W34 answer after pairs try it.
```

```diff
- Choose before opening the teacher-only key.
+ Show only the K34 answer after pairs choose.
```

```diff
- Judge the connection between the chosen feature and what it does for the story. Carry forward the accuracy judgment from A34b-form and record an inaccurate feature there only. If the saved response omits the detail or claim needed for this judgment, leave it pending.
+ Keep dated form answers and their matching evidence together. Judge the connection in the matching eligible pair. Score feature accuracy only in A34b-form. Leave evidence pending when an eligible match is missing.
```

### `courses/english-language-arts-grade-4/u01-8/d035.md`

```diff
- and consult the teacher-only key afterward; no simultaneous repair group.
+ and see only the W35 answer after attempting it. No simultaneous repair group.
```

```diff
- theme/summary seven minutes; encounter six;
+ theme/summary seven minutes; speaker's position six;
```

```diff
- The ten separate stems share these allocations. Collect originals.
+ The ten separate stems share these allocations. Judge the descriptive connection in A35-depth using the child's account. Record the main event and outcome only under A35-summary. Collect originals.
```

### `courses/english-language-arts-grade-4/u01-8/d036.md`

```diff
- , consulting the teacher-only key afterward.
+ . Show only the W36 answer after they try it.
```

```diff
- Accept a documented initial spelling that the reference confirms, or a spelling changed to match. Use a later dated check when needed. Leave missing evidence pending.
+ Judge whether the explanation gives an unfamiliar reader the context needed to understand a source example. Naming the subject belongs to introduction, grouping belongs to organization, and source accuracy belongs to development. Check the opening capital on C24-opening's supplied sentence. Accept repairs that preserve its meaning. A substitute sentence gives no evidence of the repair. Keep the draft sentence with the spelling slip. Judge the final spelling of the intended word, including an initially correct spelling the child confirmed. Judge entry choice and documentation under reference. Use a later dated check when needed. Leave missing evidence pending.
```

```diff
- Keep all teacher audit rows off student copies.
+ Keep teacher audit keys off student copies.
```

### `courses/english-language-arts-grade-4/u01-6/d027.md`

```diff
- Partners choose, then consult the teacher key.
+ Show only the two retrieval answers after partners choose.
```

```diff
- Accept a documented initial spelling that the reference confirms, or a spelling changed to match. Use a later dated check when needed. Leave missing evidence pending.
+ Judge whether the explanation gives an unfamiliar reader the context needed to understand a source example. Naming the subject belongs to introduction, grouping belongs to organization, and source accuracy belongs to development. Check the opening capital on C24-opening's supplied sentence. Accept repairs that preserve its meaning. A substitute sentence gives no evidence of the repair. Keep the draft sentence with the spelling slip. Judge the final spelling of the intended word, including an initially correct spelling the child confirmed. Judge entry choice and documentation under reference. Use a later dated check when needed. Leave missing evidence pending.
```

### `courses/english-language-arts-grade-4/u01-7/d029.md`

```diff
- Pairs choose, then check against the teacher key.
+ Show only the K29-1 answer after pairs choose.
```

```diff
- Prefix notes: __________
- 
- Use your reference
+ Prefix notes: __________
+ 
+ [[s01-A29-word]]
+ 
+ Use your reference
```

### `courses/english-language-arts-grade-4/u01-7/d028.md`

```diff
- Pairs try, then consult the teacher key.
+ Show only the W28-2 answer after pairs try.
```

### `courses/english-language-arts-grade-4/u01-7/d031.md`

```diff
- Children try first, then consult the teacher key and their reference.
+ Children try first and check their reference. Show only the W31-3 answer afterward.
```

### `courses/english-language-arts-grade-4/u01-8/d037.md`

```diff
- Read both whole words and match meanings before opening the key.
+ Show only the affix practice answers after children read both words and match meanings.
```

```diff
- followed by review of the actual assigned role: invite, locate, ask, answer, review.
+ followed by review of the three assigned roles. Use three roles from discussion-moves.md. The facilitator invites the next speaker. The evidence-finder locates the requested words. The questioner invites a peer to ask a question. Everyone asks a specific follow-up about a peer's idea, reading, writing or visual. Everyone answers, links a comment and says what listening clarified.
```

```diff
- Save any revisions to those two answers before giving the performance notes for their own questions.
+ Save any revisions to those two answers before giving the performance notes for their own questions. Keep each form answer beside the evidence written for it. On day 37, date any revision and identify the form answer it uses. If only form changes, keep earlier evidence beside its earlier form answer. If only evidence changes, keep it beside the form answer it explains. If both change, keep the matching revised pair. Judge the connection using the matching eligible pair. Leave it pending if none is available. Record feature accuracy only in A34b-form.
```

```diff
- Retain actual source/role/question/answer observations with dates and support for day 38.
+ Retain actual source/role/question/answer observations with dates and support for day 38. Record the role action separately from the child's own follow-up. Reuse role evidence only when it shows the current assigned action.
```

```diff
- Children keep their dated folders; this five-minute slot has no additional teacher conference.
+ Save their notes and card for the private day 38 retry during Word work. Children keep their dated folders.
```

### `courses/english-language-arts-grade-4/u01-1/discussion-moves.md`

```diff
- Questioner: ask a specific follow-up.
- Everyone answers questions and explains what listening made clearer.
- These are shared moves, not additional roles.
+ Questioner: invite someone to ask a question.
+ Everyone asks a specific follow-up and answers questions.
+ You can ask about an idea, reading, writing, or picture.
+ Everyone explains what listening made clearer.
```

### `courses/english-language-arts-grade-4/u01-1/d001.md`

```diff
- Add five responsibilities: facilitator invites, evidence-finder locates, questioner asks, responder answers, reviewer accounts for listening.
+ Use three roles from discussion-moves.md. The facilitator invites the next speaker. The evidence-finder locates the requested words. The questioner invites a peer to ask a question. Everyone asks a specific follow-up about a peer's idea, reading, writing or visual. Everyone answers, links a comment and says what listening clarified.
```

### `courses/english-language-arts-grade-4/u01-3/d010.md`

```diff
- Review its five assigned role actions.
+ Review its three assigned role actions. The questioner invites a peer to ask. Each child asks a specific follow-up.
```

### `courses/english-language-arts-grade-4/u01-3/d012.md`

```diff
- children perform their assigned role.
+ children perform their assigned role and ask their own specific follow-up.
```

### `courses/english-language-arts-grade-4/u01-3/d013.md`

```diff
- Then say, "Respond to another reader's idea." Score only
+ Then say, "Respond to another reader's idea." Use the three roles on discussion-moves.md. Each child asks a specific follow-up about a peer's idea, reading, writing or visual. Score only
```

```diff
- Record preparation, turn, role, question, answer, link and listening review in the seven s01-A13c columns.
+ Record preparation, turn, role, question, answer, link and listening review in the seven s01-A13c columns. Record the role action separately from the child's own follow-up. Reuse role evidence only when it shows the current assigned action.
```

```diff
- Take a linked turn. Retain earlier actual components
+ Use discussion-moves.md. The adult can take a role. Take linked turns and each ask a specific follow-up. Retain earlier actual components
```

### `courses/english-language-arts-grade-4/u01-5/d020.md`

```diff
- Give roles: facilitator, source finder, questioner, connector and listener; everyone still contributes and may pass publicly.
+ Give the facilitator, evidence-finder and questioner roles. Repeat roles where needed. The questioner invites a peer to ask. Everyone contributes, asks, answers and may pass publicly.
```

### `courses/english-language-arts-grade-4/u01-8/d033.md`

```diff
- Review day 1 roles: facilitator invites, evidence-finder locates, questioner asks, responder answers, reviewer accounts for listening. Assign one action to each child; everyone still asks and answers.
+ Review day 1's three roles. Use three roles from discussion-moves.md. The facilitator invites the next speaker. The evidence-finder locates the requested words. The questioner invites a peer to ask a question. Everyone asks a specific follow-up about a peer's idea, reading, writing or visual. Everyone answers, links a comment and says what listening clarified.
```

### `courses/english-language-arts-grade-4/u01-8/d038.md`

```diff
- Review the familiar roles and linked-question routine without coaching assessed answers.
+ Use three roles from discussion-moves.md. The facilitator invites the next speaker. The evidence-finder locates the requested words. The questioner invites a peer to ask a question. Everyone asks a specific follow-up about a peer's idea, reading, writing or visual. Everyone answers, links a comment and says what listening clarified. Record the role action separately from the child's own follow-up. Reuse role evidence only when it shows the current assigned action.
```

```diff
- Review familiar re-, again, through [[s01-W38]]. Pairs read every part, then consult the teacher-only key. Review grade 3 dictionary checking; reference spelling stays unjudged. No new root or dictation.
+ First five minutes: return the day 37 written note and retained u01-7/probe-card.md to each of children 26 to 30 at their private turn. Allow one minute each to retry the words independently, alone and in the card sentences. Record the word and the actual reading in each setting, date and support. Leave unheard evidence pending. Other children try [[s01-W38]]. In the last five minutes, show only the W38 answer after pairs finish and review grade 3 dictionary checking. Reference spelling stays unjudged. Finalize the eligible probe records after Word work.
```

```diff
- Build on each other's ideas. Keep what became clearer.
+ Build on each other's ideas. Use discussion-moves.md to assign roles. Each person asks a specific follow-up. Keep what became clearer.
```

```diff
- - **5 min. Word work.** Try [[s01-W38]], then check together.
+ - **5 min. Word work.** If the child is due for a word-card retry, return the written note and retained u01-7/probe-card.md. Hear the child read the words privately, alone and in the sentences. Record what was heard. Then try [[s01-W38]] and check it together.
```

```diff
- [[s01-A38c]]
- 
- Keep a paper version
+ [[s01-A38c]]
+ 
+ **Presentation record.**
+ 
+ [[s01-A38a-report]] [[s01-A38a-pace]] [[s01-A38a-clear]] [[s01-A38a-visual]]
+ 
+ **Discussion record.**
+ 
+ [[s01-A38b-prep]] [[s01-A38b-turn]] [[s01-A38b-role]] [[s01-A38b-question]]
+ [[s01-A38b-answer]] [[s01-A38b-link]] [[s01-A38b-review]]
+ 
+ Keep a paper version
```

```diff
- assessment-key-13.md
- ---
+ assessment-key-13.md; courses/english-language-arts-grade-4/u01-1/discussion-moves.md; courses/english-language-arts-grade-4/u01-7/probe-card.md
+ ---
```

```diff
- Set out prepared versions, visuals and actual day 33/37 discussion records
+ Set out the discussion moves chart, prepared versions, visuals and actual day 33/37 discussion records
```

### `courses/english-language-arts-grade-4/u01-8/assessment-035.md`

```diff
- Describe the encounter using several details about the speaker, place, and action.
+ Explain how two details help you picture where the speaker is.
```

### `courses/english-language-arts-grade-4/u01-6/assessment-pages.md`

```diff
- Revise your essay with precise words and a poetry word, using day 26's written feedback.
+ Revise your essay with precise words and a poetry word, using day 26's written feedback. Explain what a reader new to the sources needs to know about your examples.
```

### `courses/english-language-arts-grade-4/u01-6/convention-key.md`

```diff
- ## s01-C24-opening
- 
- The page rests beside a lamp.
- 
- Accept equivalent complete sentences and paired quotation styles.
+ ## s01-C24-opening
+ 
+ The page rests beside a lamp.
+ 
+ Check the opening capital on C24-opening's supplied sentence. Accept repairs that preserve its meaning. A substitute sentence gives no evidence of the repair.
```

```diff
- The final word matches every letter in the consulted entry, whether the starting spelling was confirmed or changed. If the student wrote none, mark this not yet seen, not wrong. Use a later real spelling check from the dated folder.
- 
- Accept equivalent complete sentences and paired quotation styles.
+ Keep the draft sentence with the spelling slip. Judge the final spelling of the intended word, including an initially correct spelling the child confirmed. Judge entry choice and documentation under reference. Use a later dated check when needed. Leave missing evidence pending.
```

### `courses/english-language-arts-grade-4/u01-5/exit-key.md`

```diff
- The opening names Hughes and the focus, such as details from his life and from his poem. Group the two life details together and the two details about the speaker together, or use another coherent grouping of all four notes. Accept labels, lists or another clear way to show the groups. Keep order and wording flexible.
+ The opening gives an organizing focus for these notes. It may identify the poet from context without using Hughes's name. Group the two life details together and the two details about the speaker together, or use another coherent grouping of all four notes. Accept labels, lists or another clear way to show the groups. Keep order and wording flexible.
```

### `courses/english-language-arts-grade-4/u01-5/d022.md`

```diff
- Check the opening sentence and two groups in the plan.
+ Check for an organizing focus in the opening and two related groups. The opening may identify the poet from context.
```

### `courses/english-language-arts-grade-4/u01-8/administration.md`

```diff
- Save form and evidence before performing.
+ Save form and evidence together before performing. Keep each form answer beside the evidence written for it. On day 37, date any revision and identify the form answer it uses. If only form changes, keep earlier evidence beside its earlier form answer. If only evidence changes, keep it beside the form answer it explains. If both change, keep the matching revised pair. Judge the connection using the matching eligible pair. Leave it pending if none is available. Record feature accuracy only in A34b-form.
```

```diff
- Discussion uses eligible day 33 records after feedback and revised preparation.
+ Discussion uses eligible day 33 records after feedback and revised preparation. Use three roles from discussion-moves.md. The facilitator invites the next speaker. The evidence-finder locates the requested words. The questioner invites a peer to ask a question. Everyone asks a specific follow-up about a peer's idea, reading, writing or visual. Everyone answers, links a comment and says what listening clarified. Record the role action separately from the child's own follow-up. Reuse role evidence only when it shows the current assigned action.
```

### `courses/english-language-arts-grade-4/u01-1/assessment-guide.md`

```diff
- Days 34 to 36 reading receives written feedback on collection, independent revision 37, judgment 38.
+ Days 34 to 36 reading receives written feedback on collection, independent revision 37, judgment 38. Keep each day 34 form answer with the explanation written for it. Use the matching eligible pair.
```

```diff
- Day 38: one prepared minute per child, thirty minutes total. Retain the actual visual and source link.
+ Day 38: one prepared minute per child, thirty minutes total. Retain the actual visual and source link. In Word work, hear five private word-card retries for children 26 to 30 after returning their day 37 written notes.
```

### `docs/courses/english-language-arts-grade-4/u01-1.md`

```diff
- Everyone also answers and reflects; these are moves, not extra roles.
+ The questioner invites a peer to ask. Each child asks a specific follow-up, answers and reflects.
```

### `docs/courses/english-language-arts-grade-4/u01-2.md`

```diff
- facilitator invites, evidence-finder locates, questioner asks. Everyone answers and reflects.
+ the facilitator invites the next speaker, the evidence-finder locates requested words, and the questioner invites a peer to ask. Each child asks a specific follow-up, answers and reflects.
```

```diff
- Key: practice can improve work when he changes technique; it cannot promise perfection after four attempts. Meets: "Trying a light circle helps. Repeating the hard pressing did not make perfect letters." Weak: "The saying promises a perfect fourth O" (Z).
+ Key: Practice can help you improve. Omar's O got worse as he kept pressing harder. Leila showed him how to start with a light circle, and his next O was rounder. Ask for the meaning and both parts of the evidence. One sentence can give all three. Weak: “The saying promises a perfect fourth O” (Z).
```

```diff
- Collect the independent Hope meaning record for written feedback after class. One five-minute repair group fits.
+ Collect the independent Hope meaning record for written feedback after class. Show only answers to attempted expression choices. The exit and Hope meaning keys stay with the teacher. One five-minute repair group fits.
```

### `docs/courses/english-language-arts-grade-4/u01-3.md`

```diff
- facilitator invites, evidence-finder locates, questioner asks. Everyone answers and reflects.
+ the facilitator invites the next speaker, the evidence-finder locates requested words, and the questioner invites a peer to ask. Each child asks a specific follow-up, answers and reflects.
```

```diff
- retain earlier actual role/question/response samples.
+ retain earlier actual role/question/response samples. The questioner invites a peer to ask. Each child asks a specific follow-up about a peer's idea, reading, writing or visual. Score the invitation and the child's own follow-up separately. A generic page request earns no question credit.
```

### `docs/courses/english-language-arts-grade-4/u01-5.md`

```diff
- The opening names Hughes and the focus, such as details from his life and from his poem. Group the two life details together and the two details about the speaker together, or use another coherent grouping of all four notes. Accept labels, lists or another clear way to show the groups. Keep order and wording flexible.
+ The opening gives an organizing focus for these notes. It may identify the poet from context without using Hughes's name. Group the two life details together and the two details about the speaker together, or use another coherent grouping of all four notes. Accept labels, lists or another clear way to show the groups. Keep order and wording flexible.
```

### `docs/courses/english-language-arts-grade-4/u01-6.md`

```diff
- Revise your essay with precise words and a poetry word, using day 26's written feedback.
+ Revise your essay with precise words and a poetry word, using day 26's written feedback. Explain what a reader new to the sources needs to know about your examples.
```

```diff
- Audience fit and convention slips add no sitting.
+ Audience fit and convention slips add no sitting. Judge whether the explanation gives an unfamiliar reader the context needed to understand a source example. Naming the subject belongs to introduction, grouping belongs to organization, and source accuracy belongs to development. Judge precision using a fitting word of any part of speech and a correctly used poetry term.
```

```diff
- Accept a documented initial spelling that the reference confirms, or a spelling changed to match. Use a later dated check when needed. Leave missing evidence pending.
+ Check the opening capital on C24-opening's supplied sentence. Accept repairs that preserve its meaning. A substitute sentence gives no evidence of the repair. Keep the draft sentence with the spelling slip. Judge the final spelling of the intended word, including an initially correct spelling the child confirmed. Judge entry choice and documentation under reference. Use a later dated check when needed. Leave missing evidence pending.
```

### `docs/courses/english-language-arts-grade-4/u01-7.md`

```diff
- Meeting record reads both in both settings and explains one meaningful part; weak substitutes working for the entire longer word (H).
+ Meeting record reads both whole words in both settings. Record any observed use of meaningful parts as diagnostic notes. Substituting working for the longer word is H.
```

```diff
- Written feedback day 29, independent correction day 30, finalize day 31.
+ First group: written feedback day 29, independent correction day 30, finalize day 31. Give children 26 to 30 written feedback after their day 37 turn. Hear private independent retries in the first five minutes of day 38 Word work. Record what was heard and leave any missing evidence pending.
```

### `docs/courses/english-language-arts-grade-4/u01-8.md`

```diff
- Judge the connection between the chosen feature and what it does for the story. Carry forward the accuracy judgment from A34b-form and record an inaccurate feature there only. If the saved response omits the detail or claim needed for this judgment, leave it pending.
+ Keep each form answer beside the evidence written for it. On day 37, date any revision and identify the form answer it uses. If only form changes, keep earlier evidence beside its earlier form answer. If only evidence changes, keep it beside the form answer it explains. If both change, keep the matching revised pair. Judge the connection using the matching eligible pair. Leave it pending if none is available. Record feature accuracy only in A34b-form.
```

```diff
- Reluctance/conflict fits wanting another turn and gripping last token. Unsupported anger A.
+ Accept a plausible feeling supported by a detail from either prose paragraph distinct from the action detail. Unsupported inference is A.
```

```diff
- | Character/setting/event, six | Describe the encounter using several details about the speaker, place, and action. | Speaker regrets day; crow in snowy hemlock shakes snow down; mood changes. Unsupported brave D. No claim the speaker is the poet. |
+ | Character/setting/event, six | Explain how two details help you picture where the speaker is. | Explain how two details help locate the speaker. Use the child's account to judge the connection. Main event and outcome belong in summary. An unsupported brave label is D. |
```

```diff
- Shape, depth: source-based encounter description; avoid complete descriptive models.
+ Shape, depth: connect two details to the speaker's position; avoid complete descriptive models.
```

```diff
- Audience fit uses grouping/clarity, not an added scoring scale.
+ Judge whether the explanation gives an unfamiliar reader the context needed to understand a source example. Naming the subject belongs to introduction, grouping belongs to organization, and source accuracy belongs to development. Use a precise word of any fitting part of speech and a correctly used poetry term.
```

```diff
- Accept a documented initial spelling that the reference confirms, or a spelling changed to match. Use a later dated check when needed. Leave missing evidence pending.
+ Check the opening capital on C24-opening's supplied sentence. Accept repairs that preserve its meaning. A substitute sentence gives no evidence of the repair. Keep the draft sentence with the spelling slip. Judge the final spelling of the intended word, including an initially correct spelling the child confirmed. Judge entry choice and documentation under reference. Use a later dated check when needed. Leave missing evidence pending.
```

```diff
- Component keys: located preparation J; turns K; role action AK; specific question AH; relevant answer AI; linked comment L; explanation after listening M.
+ Component keys: located preparation J; turns K; role action AK; specific question AH; relevant answer AI; linked comment L; explanation after listening M. The questioner invites a peer to ask. Judge the child's own specific follow-up about a peer's idea, reading, writing or visual only under question. A generic page request earns no question credit.
```

```diff
- - **10 min. Word work.** Retrieve taught roots/affixes, no new instruction.
- - **20 min. Independent reading.** Taught sources/log; use five minutes for eligible probe corrections and finish the second-audience paper adaptation in this existing slot.
+ - **10 min. Word work.** In the first five minutes, give children 26 to 30 their day 37 notes and word cards. Hear one private independent retry per minute. Record actual readings and support. Leave missing hearings pending. Retrieve taught roots and affixes with the rest of the class.
+ - **20 min. Independent reading.** Use taught sources and logs. Finish the second-audience paper adaptation.
```

### `docs/courses/english-language-arts-grade-4/s01.md`

```diff
- Score only the retained revised version; never a first-teaching attempt.
+ Score only eligible independent revisions. For A34b-evidence, preserve the form answer each eligible explanation actually addresses.
```

```diff
- D38c adds no sitting. | Word work takes 10; independent reading takes 20.
+ D38c adds no sitting. | Word work takes 10, including five private A29-word retries. Independent reading takes 20.
```

```diff
- (facilitator, evidence-finder, questioner: the year's one role set, every unit), ask a specific follow-up linked to the preceding comment,
+ (facilitator, evidence-finder, questioner), ask a specific follow-up about a peer's idea, reading, writing or visual,
```

```diff
- The teacher models a linked comment at first, records one look-for and gives written feedback; reduce prompting as children respond to each other.
+ The questioner invites a peer to ask. Record that role duty separately from the child's own question. Model a linked comment at first, record one look-for and give written feedback. Reduce prompting as children respond to each other.
```

```diff
- Follow the agreed turn-taking rule and assigned evidence-finder or facilitator role.
+ Follow the agreed turn-taking rule and perform the assigned role. The questioner invites a peer to ask.
```

```diff
- Any fair poetry word counts. Unexplained 'things' is Q.
+ A precise word of any fitting part of speech and a correctly used poetry term count. Unexplained 'things' is Q.
```

```diff
- Judge D27a against the named reader, informative purpose and four-paragraph organization. Ungrouped information is N.
+ Judge whether the explanation gives an unfamiliar reader the context needed to understand a source example. Naming the subject belongs to introduction, grouping belongs to organization, and source accuracy belongs to development.
```

```diff
- Judge the connection between the chosen feature and what it does for the story. Carry forward the accuracy judgment from A34b-form and record an inaccurate feature there only. If the saved response omits the detail or claim needed for this judgment, leave it pending.
+ Keep dated form answers and their matching evidence together. Judge the connection in the matching eligible pair. Score feature accuracy only in A34b-form. Leave evidence pending when an eligible match is missing.
```

```diff
- Describe the encounter using several details about the speaker, place, and action.
+ Explain how two details help you picture where the speaker is.
```

```diff
- An unsupported 'brave' label is D. Do not infer a biography from the speaker.
+ Judge how two details help locate the speaker using the child's account. The event and outcome belong to summary. An unsupported 'brave' label is D.
```

```diff
- The child reads un-work-a-ble and re-con-sid-er-ing whole and explains a meaningful part.
+ The child reads both whole words accurately, alone and in context. Note any use of word parts as diagnostic evidence.
```

```diff
- First-person paragraph 1. "Gripping her last token and wanting one more turn suggest she is reluctant to give it up." Other grounded feelings also meet.
+ Both prose paragraphs. Credit a plausible feeling supported by a different detail from the action response.
```

```diff
- | D35a, character, setting and event | Dust of Snow lines 1 to 8. "The speaker has been regretting the day but becomes less unhappy after snow falls from the crow's movement in a hemlock. The snowy tree and change of heart explain the encounter's effect." | "The speaker is brave," without a supporting thought or action, D. |
+ | D35a, character, setting and event | Dust of Snow lines 1 to 8. Snow shakes down from the tree and lands on the speaker. Those details put the speaker below the branches. Judge the descriptive connection. A35-summary scores the event and outcome. | "The speaker is brave," without a descriptive connection, D. |
```

```diff
- | D27a and D36b, conclusion and W.4.4 | Paragraph 4 returns to the explanation in accessible language for an unfamiliar reader. | End with "Now I will explain bicycles." Unrelated conclusion, R. |
+ | D27a and D36b, conclusion | Paragraph 4 returns to the explanation. | End with "Now I will explain bicycles." Unrelated conclusion, R. |
+ | D27a and D36b, W.4.4 | Judge whether the explanation gives an unfamiliar reader the context needed to understand a source example. Naming the subject belongs to introduction, grouping belongs to organization, and source accuracy belongs to development. | An example assumes the reader already knows the source. |
```

```diff
- Names and sentence opening each have their own score.
+ Names and sentence opening each have their own score. Check the opening capital on C24-opening's supplied sentence. Accept repairs that preserve its meaning. A substitute sentence gives no evidence of the repair.
```

```diff
- Retain correct reference-checked spellings, including an initial spelling confirmed by the entry.
+ Retain the draft sentence and judge the final spelling of the intended word. Judge choice of entry and documentation under reference.
```

```diff
- Meeting record: correctly reads both words in each setting, divides un-work-a-ble and re-con-sid-er-ing, and explains one meaningful part, such as un- meaning not. Use the actual oral record, not a spelling score alone.
+ Meeting record: reads both whole words accurately in each setting. Notes about word parts are diagnostic. Children 26 to 30 retry privately after their day 37 written feedback. Hear one child per minute in the first five minutes of day 38 Word work. Keep actual readings and support. Leave any missing hearing pending.
```

```diff
- Day 22 still analyzes the faulty essay during instruction. X22-1 judges a short plan with a topic sentence and two related groups using reading-022.md.
+ Day 22 still analyzes the faulty essay during instruction. X22-1 judges a short plan with an organizing focus and two related groups using reading-022.md. The opening may identify the poet from context.
```

```diff
- Accept a documented initial spelling that the reference confirms, or a spelling changed to match. Use a later dated check when needed. Leave missing evidence pending.
+ Keep the draft sentence with the spelling slip. Judge the final spelling of the intended word, including an initially correct spelling the child confirmed. Judge entry choice and documentation under reference. Use a later dated check when needed. Leave missing evidence pending.
```

### `_scratch/keyread/directions-english-language-arts-grade-4-u01.md`

```diff
- **X07, day 7:** `u01-2/reading-007.md`.
+ **X07, day 7:** At Exit, give `u01-2/reading-007.md` and the X07 half slip for `u01-2/d007.md`. Use the X07 section of `u01-2/exit-cards.md` only as a replacement for the slip. Students read and answer alone, with both sheets open. Allow four minutes and collect in the fifth.
```

```diff
- The student writes alone for six minutes on day 7, before partner work.
+ The student writes alone for six minutes on day 7, before partner work. In the day 7 Choice workshop, wait until the children save their expression choices. Show only the answers to those attempted choices. Keep all exit and poem-meaning keys with the adult.
```

```diff
- Your child answers A34b-action, A34b-infer and A34b-narrate alone; save all three first.
+ Your child answers A34b-action, A34b-infer and A34b-narrate alone. Both prose leaves stay open during A34b-infer. Ask the printed question using a different prose detail from the action response. Save all three first.
```

```diff
- Then give Side 2, the verse and the scene from the same source for A34b-form and A34b-evidence.
+ Then give Side 2, the verse and the scene from the same source for A34b-form and A34b-evidence. Collect the dated form and explanation together.
+ On day 37, use `u01-8/d037.md` and `u01-8/response-sheet.md` with the originals, written feedback and the returned text leaves. Ask the child to date the revision and identify the version of the form answer addressed by the explanation. Keep both versions.
```

```diff
- Solve only the items in your packet. Another new reader solves X06b, X06, X06c, X07, A07-meaning, A09a-action, A09a-infer, A09b-theme,
- A09b-summary, A09d, A34b-action, A34b-infer and A34b-narrate, because later sheets print their passages. Some directions below also name items
- that aren't in your packet. Use those only for the order in which things come out. The records for A35-range and any folder item may include the
- items above. Their prompts are printed near the end, under "Prompts for the items another reader solves". Use them only to judge the records.
- They get no rows in answers.csv.
+ Solve the items assigned in your packet. For any assigned held items, use `_scratch/keyread/directions-english-language-arts-grade-4-u01-held.md` first. Lock those answers before opening the later sheets here. When assigned A35-range, solve all its scored inputs in this read before working with the range records. The package should include the five named N9 items and the three prose items from The Last Token. The extra prompts below also identify records used in the range and folder sets.
```

```diff
- **A13c-prep:** The student has The Tray, A Whole Afternoon and revised role notes.
+ **A13c discussion:** Use `u01-3/d013.md` and `u01-3/role-feedback.md` with The Tray and A Whole Afternoon. Give `u01-1/discussion-moves.md`. The questioner invites a peer to ask. Everyone asks their own specific follow-up about a peer's idea, reading, writing or visual. Everyone answers, links an idea and says what listening clarified. Set out written day 10 feedback and day 12 revised notes.
```

```diff
- The student has the essay plan, earlier draft, day 26 written feedback and chosen texts.
+ Give `u01-6/d027.md`, `u01-6/folder-pages.md`, the plan, earlier draft, feedback and chosen texts. Use `u01-6/assessment-pages.md` only as a replacement for the prompt. Ask: “Explain what a reader new to the sources needs to know about your examples.”
```

```diff
- **A27-reference, A27-spelling, A36b-reference, A36b-spelling:** Set out the saved C25-reference and C25-spelling slips, including the reference entry used.
+ **A27-opening and A36b-opening:** Return the C24-opening slip from `u01-6/d024.md` Side 2 (or `u01-6/convention-slips.md` as a replacement) and the written note. Say to correct the opening capital on that same sentence. Save the original and the day 27 independent revision.
+ - **A27-reference, A27-spelling, A36b-reference, A36b-spelling:** Set out the saved C25-reference and C25-spelling slips, the draft sentence and the entry used.
```

```diff
- The child works alone and keeps the initial and checked wording.
+ The child works alone. Save the draft sentence, initial spelling, entry consulted and final spelling together.
```

```diff
- ## Day 34: The Last Token
+ - **A29-word:** At each private first turn, hand out `u01-7/probe-card.md`. Ask the child to read each word alone and then in the printed sentences. Give written feedback and save the card. On day 38, return the day 37 note and the same card to children 26 to 30 for independent private retries. Allow one minute each in the first five minutes of Word work on `u01-8/d038.md`. Record the actual word readings, date and support.
+ 
+ ## Day 34: The Last Token
```

```diff
- The child works alone and keeps the dated originals for written feedback and independent day 37 revision.
+ The child works alone. For A35-depth, say: “Explain how two details help you picture where the speaker is.” Keep the dated originals for written feedback and independent work on `u01-8/response-sheet.md` on day 37. Use `u01-8/assessment-035.md` only as a replacement.
```

```diff
- notes, poem explanation, visual and notes from the day 33 and 37 discussions. The discussion takes ten minutes.
+ notes, poem explanation, visual and notes from the day 33 and 37 discussions. Give `u01-8/d038.md`, `u01-8/discussion-notes.md`, `u01-8/visual-page.md` and the retained preparation. Give `u01-1/discussion-moves.md`. The questioner invites a peer to ask. Everyone asks their own specific follow-up about a peer's idea, reading, writing or visual. Everyone answers, links an idea and says what listening clarified. The discussion takes ten minutes.
```

```diff
- **X22-1, day 22:** Give `u01-5/reading-022.md` and the day 22 half slip, or `u01-5/exit-022.md` instead. Open the separate X22-2 Exit box on `u01-5/d022.md` at the same time.
+ **X22-1, day 22:** Give `u01-5/reading-022.md` and the half slip for `u01-5/d022.md`, or use `u01-5/exit-022.md` in place of the slip. Ask for one topic sentence and two related groups on the slip. Open the separate X22-2 Exit box at the same time.
```

### `_scratch/keyread/directions-english-language-arts-grade-4-u01-held.md`

```diff
- **X07, day 7:** `u01-2/reading-007.md`.
+ **X07, day 7:** At Exit, give `u01-2/reading-007.md` and the X07 half slip for `u01-2/d007.md`. Use the X07 section of `u01-2/exit-cards.md` only as a replacement for the slip. Students read and answer alone, with both sheets open. Allow four minutes and collect in the fifth.
```

```diff
- The student writes alone for six minutes on day 7, before partner work.
+ The student writes alone for six minutes on day 7, before partner work. In the day 7 Choice workshop, wait until the children save their expression choices. Show only the answers to those attempted choices. Keep all exit and poem-meaning keys with the adult.
```

```diff
- Students answer A34b-action, A34b-infer and A34b-narrate alone. Collect all three before Side 2 comes out.
+ Students answer A34b-action, A34b-infer and A34b-narrate alone. Both prose leaves stay open during A34b-infer. Ask the printed question using a different prose detail from the action response. Collect all three before Side 2 comes out.
```

## Exact record excerpts cited above

```text
316 Day 10 workshop role sheet. Assigned role: questioner. Source and location: "Dream Variation, second stanza." Mark: "sun." Child's question note: "How come?" Day 10 written note from Teacher: "Can you look again at the question on your role sheet?"
318 Day 12, after reading the note, Child 1 wrote alone: "Ask which part they were looking at." No lines from the day 13 leaves were on this slip yet.
322 Partner B said, "I kept looking at the time in the title." Child 1 waited for the raised finger, pointed to line 2 and said, "My mark is down here. Those title words again. I was thinking Ben might want to write about a clock." Child 1 asked, "Did you mean the title at the top or line two?" Partner B said, "The top. What did you put beside line two?" Child 1 said, "Can I take my paper back after?" Child 1 then said, "We both picked the time part, just in two spots." The child's listening note reads, "Partner B meant the words up top. I still think about a clock."
353 - s01-C24-opening. Day 24: `the page rests beside the lamp.` Day 26: "Can you look at how your line starts?" Day 27: `the page rests beside the lamp.`
364 - s01-C25-reference and s01-C25-spelling. Day 25 fields: first attempt "silance" from the draft, entry box "silen", reference field blank, checked spelling "sillence". Child 1 pointed to "silence" on a printed reference at the shared table, then carried only the slip back. Day 26: "Can you look back at the two boxes you filled by the word?" Day 27 fields: first attempt "silance", entry box "silenc", reference field still blank, checked spelling "silense". Child 1 reopened the same entry during the sitting and wrote the last form on the slip.
460 - s01-A34b-evidence: "The ends that stick out make it look taller."
466 Day 37, independent response with the verse and scene returned after the prose work window: "The prose has blocks. The poem takes up less room. The scene is a list of words in the order you need to say them." The evidence box was copied onto the response sheet as before. The other day 34 boxes were retained as written.
492 - s01-A35-depth: "The person talks as if they are looking out a window. It is early and the snow is piled up already."
617 - s01-C24-opening. Day 24: `the page rests near a lamp.` Day 26: "Can you look again at the front of that line?" Day 27, Child 2 wrote a different line in the box: `My paper lies under the clock.`
628 - s01-C25-reference and s01-C25-spelling. Day 25 fields: first attempt "decorashun" from the draft, entry "decorate", reference "printed spelling list", checked spelling "decorashun". Child 2 opened the list and touched "decorate" before writing. Day 26: "Can you look again at the entry you wrote down?" Day 27 fields: first attempt "decorashun", entry "decorate", reference "printed spelling list", checked spelling "decoraton". Child 2 opened the same list to that entry.
716 - s01-A34b-evidence: "Those spots in the verse tell me how many people should read it."
748 - s01-A35-depth: "I thought the person was by a road. They are talking about the part of the road that is covered. It sounds like they still have far to go."
752 Day 37, independent response with the enlarged poem leaf: "I think the person is looking from a path. I didn't see a road name." The other two boxes stayed as on day 35.
```

## Lead check (2026-12-01)

- This job stopped with error 206 after changing only rows. The matching page edits, my edits and my checks are in the fix3b report. Nobody ran the failed command again.
