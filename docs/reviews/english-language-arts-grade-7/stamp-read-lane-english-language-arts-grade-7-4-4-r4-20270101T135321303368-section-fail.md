STATUS: FAIL
Line: section english-language-arts-grade-7 4.4

## Reader: clock (its own verdict: fail)

I read the complete section plan, opener, Feedback margins, Sentence record and four exit pieces against the unit plan, course timing rules and relevant ledger rows. I checked the full and shortened schedules for one teacher and 30 students. The ordinary 50-minute schedules balance, and the conference rotations accommodate the delayed retries. The section cannot deliver the required shorter calendar as written. That problem needs a decision at the higher layer.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-4.md:155-157,183 | FIRM | timing | Day 102 explicitly requires 50 minutes despite the 40-minute route in scope-and-sequence.md:255. The protected typing, reading and exit alone take 22 + 15 + 4 = 41 minutes, before the return, retrieval, individual check or consultation. Keeping those adds 4 + 5 = 9 minutes, bringing the total to 50. The calendar decision is still pending. | Obtain the higher-layer calendar allocation described below. Then publish the actual shorter schedule in the section plan and day 102 together. Preserve the typing sitting, reading conferences, consultation, individual check and exit. |
| u04-4.md:112-113,134 | SOFT | timing | The two handwritten drafting periods have little margin at the slower rate specified in s04.md:298. At 12 words per minute, 450 words require 2,250 seconds of the available 2,340. Two 15-second collections and the initial 30-second repair explanation leave 30 seconds for additional interruptions. The repair can contribute directly to the draft, which keeps this possible. | Explicitly count the comparison and retry sentences toward the draft. Give slower writers a cumulative 450-word target and establish the collection routine before drafting starts. |
| u04-4.md:81,113,134 | SOFT | one-adult | Both drafting days allow 15 seconds to deposit 30 sets of papers. A single collection point gives each writer half a second. Parallel passing could work, but the plan supplies no arrangement. | Have writers keep their numbered drafts and Feedback margins together. Use five seated rows of six, passing packets forward simultaneously in the final 15 seconds. Collect the five stacks during the next transition. |
| u04-4.md:85,113 | SOFT | other | Feedback margins first appears on day 100. The plan allows a second sheet only for the sentence record, although the writer must submit Feedback margins separately from the draft. Notebook paper makes the task possible, but the preparation route for the existing form is unclear. | Use the first lined notebook sheet as Feedback margins. Display comments.md and have students label the sheet with their folder number and date before the initial drafting period. Retain that sheet through revision. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead: In materials.csv, retain the existing `feedback margins` row and change its `note` to `Use a separate numbered notebook sheet following Feedback margins. Return it with both drafts and retain through day 107.`

For the layer above:

- **Day 102 shorter calendar.** Resolve the conflict between scope-and-sequence.md:255, s04.md:299 and days.csv:103. The latter two require the entire 22-minute typing sitting, and the course protects the 15-minute reading block. Give day 102 an explicit longer-period exception with a funded calendar allocation, or revise the higher-layer distribution of the required work and demonstrate a complete 40-minute schedule.
- **The 150-meeting calendar.** Replace the day 103 into day 102 fold at scope-and-sequence.md:268 with a different, timed fold. The listed six-minute edit and three-minute word-part slot occupy nine minutes. Adding them to day 102's protected 22 + 15 + 4 already consumes 50 minutes. No time remains for feedback, consultation or the individual check. The fold also gives no minutes for the separate 14-minute sentence record and eight-minute exit required by s04.md:300. Preserve both evidence tasks in any replacement calendar.

For the layers below: Day 103 needs an individual copy of the sentence that students bracket. Day 100 needs a clearer route for marking the clean editorial evidence. The days report gives the details.

Checked / not checked:

- Checked all four ordinary schedules, their shorter routes, home allocations, weekly rereading, conference turns, repair branches, preparation, collection and marking.
- Checked the relevant materials and handback records, referenced student forms and source passages.
- Confirmed the course shape with `dayshape.py shape`. Mechanical reports, question judgments and general handoff review were outside this reader's assignment.
- Timing estimates use the supplied reading, writing and scanning assumptions. No classroom trial, outside research or memory-based factual claims were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all seven accompanying pieces, the unit plan, the relevant course rules and data, and the four lessons. Two independent repair questions have answers supplied by the section’s prescribed reading selections. Both need changes before the final read. The four exit tickets and the separate sentence record otherwise provide defensible applications of the taught skills.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/english-language-arts-grade-7/u04-4.md:134` | FIRM | key | The prescribed reading for `s04-P101-4` includes Pike 7’s last sentence. The student assigned the limit must qualify “Outreach guarantees a balanced council.” The teacher has just read “It can’t promise us a perfect mix afterward.” That supplies the entire required qualification. The citation alternative also gives away its required paragraph through “Use Pike 7.” Each student answers only one alternative. This breaks the same-question rule in `AGENTS.md:114-116`. | Use Pike 6’s last sentence and Pike 7’s first, second and fourth sentences. Omit the prediction and its qualification until responses are in. Ask readers to locate the age comparison across the two paragraphs and explain what it could reveal. Keep the outreach and limit alternatives. Apply the selection to `d101.md:47,63-69` and the clean repair display. |
| `docs/courses/english-language-arts-grade-7/u04-4.md:155` | FIRM | key | The prescribed reading for `s04-P102-4` includes Moss 8’s first sentence, “A printed sheet cannot erase the advantage of a familiar name.” That sentence itself is a complete formal replacement for “That sheet is dumb.” The key requires only a supported concern and gives this very concern as its example. The student assigned tone can repeat the teacher’s sentence without performing the revision. The same problem occurs at home. | Read Moss 4’s first two sentences and Moss 8’s last sentence. Reserve the first sentence of Moss 8 for checking responses. For tone, ask for a specific limitation of asking everyone the same question. Accept, for example, that a single question may leave candidates’ other priorities unknown. Keep the ending and connective alternatives. Update `d102.md:48,70` accordingly. |

**Counts:** 2 FIRM, 0 SOFT.

**Data fixes for the lead:**

- `items.csv:620`, `s04-P101-4`. Replace the stem with “Use Pike 6 and 7. For H, match a detail to reaching overlooked volunteers. For C, locate the age comparison and explain what it could reveal. For a limit, qualify ‘Outreach guarantees a balanced council.’” Require the comparison’s location and purpose for C. Update the C sample to “Pike 7 compares volunteer and town ages to identify age groups the invitation may have missed.” Change `text_ref` to `Pike 6 and 7`.
- `items.csv:622`, `s04-P102-4`. Replace the tone instruction with “For tone, replace ‘That sheet is dumb’ with a precise concern about asking everyone one question.” Update the tone sample in `answer` and `samples` to the limitation above. Retain the requirement for a supported concern in `steps`.
- `materials.csv:177`, `clean repair excerpts`. Change the day 101 entry to specify the selected sentences of Pike 6 and 7 before Moss 4 and 7. Change the day 102 entry to specify Moss 4’s first two sentences and Moss 8’s last before Pike 3 and 9.

**For the layer above:** none.

**For the layers below:** Apply both excerpt changes to the classroom and home directions. Additional question findings appear in the days report.

**Checked / not checked:**

- Checked all four exit prompts, both sides of their slips, Feedback margins, the Sentence record, the opener, the section’s examples and the prescribed practice and retry selections.
- Checked the historical claims against `sources.csv:51-52,137` and the registered feature and constitution. [Blackwell’s Athenian Democracy](https://generales.uprrp.edu/humanidades/wp-content/uploads/sites/5/2018/09/AthenianDemocracy.ABriefOverview.pdf) supports the voting restriction and show-of-hands evidence. [The Athenian Constitution, sections 42 and 43](https://classics.mit.edu/Aristotle/athenian_const.2.2.html) supports the enrollment checks, service and Council selection.
- Checked the fictional proposals against `sources.csv:138` and the complete numbered editorials in `texts/g7-u4-03.md`. The invented scenarios are recorded in `ledger.csv:1301-1308`.
- No question in these pieces uses a drawing or figure. No safety fault found.
- Mechanical checks, timing and interday promises were outside this reader’s assigned scope. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all seven supporting pieces, the unit plan, the applicable course rules and the relevant ledger rows. The ordinary drafting, feedback, revision and publication sequence is traceable through day 107. The section needs corrections before final read. Its printing directions omit a required new form, its designated cuts contain protected work, and its vocabulary routine loses a requirement from the unit plan. The shorter calendar also needs a decision above this section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-4.md:85,105,113; comments.md:8-42; materials.csv:155 | FIRM | handoff | The section permits a second sheet only for the sentence record and counts one new print on day 100. Feedback margins is made on day 100, collected with that day's draft, used for the dated peer question on day 101 and needed for the explained revision on day 102. Day 100's print and preparation directions supply only the slip and lined paper. No earlier day issued Feedback margins. | Make Feedback margins the second new printed item on day 100. Set `new_print: 2` in the plan and day header. Print one numbered copy per writer, place it with the writing paper before class and retain it through submission. Amend line 85 and account for its preparation. |
| u04-4.md:150,154,172,177,183 | FIRM | lost | Day 102 designates Together for removal even though it contains the only individual check, the model and the consultation that line 183 protects. Day 103 designates Together: word study, which contains the only individual check and the four promised contrasts. The short version relocates the check but still needs the contrasts and word comment. Neither designated part can simply go when class runs late. This breaks `voice.txt:9` and `lessons.txt` rules 33 and 60. | Restructure both days so the individual check, necessary contrasts and consultation have protected locations. Give each day a separately named, genuinely dispensable five-minute part and use its exact name in both `drop_first` fields. Resolve day 102's calendar allocation before assigning that cut. |
| u04-4.md:85,132,177; s04.md:268 | FIRM | lost | The unit promises that each weekly word is inferred in its supplied sentence, verified and used to explain the text's civic claim. The section ends the routine with unspecified comments on day 101 and a comment about the revision on day 103. A writer can complete both without explaining either editorial's civic claim. The same omission reaches the day pages and home directions. | Require the day 101 comment to explain how Moss connects comparable answers to his election recommendation. Require the day 103 comment to explain how sentence choices clarify a civic claim for its audience. Retain the four assigned words, source clues and verification on each day. Carry the same requirement into both home versions. |
| u04-4.md:55; u04-5.md:112,208,211 | SOFT | handoff | “Send any remaining need to day 108” is broader than the receiving section's single lowest-component repair. The receiver supplies all the lettered routes, but it selects one priority across the records. | Say that unresolved needs remain recorded and that one priority receives the day 108 repair. Specify how the teacher carries forward the remaining flags without assigning a second repair to that slot. |
| u04-4.md:191; g7-u4-03.md:59 | SOFT | handoff | The practice-return paragraph distinguishes the scheduling and grammatical senses of *coordinate*. Neither sense is explicitly connected to the other on these four pages. The scheduling sense returns on day 108. | Add the distinction to the spoken comparison of equal and subordinate clauses on day 103, or identify day 108 as the intended return for the scheduling sense. |

Counts: 3 FIRM, 2 SOFT

Data fixes for the lead: In `materials.csv:155`, keep `made_day=100` and `used_days=100 101 102 103 107`. Replace the generic note with `Issue one numbered Feedback margins sheet on day 100. Retain both written comments, the dated peer question and the explained revision through day 107.` No change to the normal-calendar draft handback rows is needed.

For the layer above:

- **The 40-minute classroom route needs an allocation for day 102.** `scope-and-sequence.md:255` provides a shorter route, while `s04.md:299` and `days.csv:103` protect the complete 22-minute typing sitting and 15-minute reading block. Those two commitments and the four-minute exit already require 41 minutes, before the opening, feedback and consultation. `u04-4.md:183` explicitly defers the decision. Supply an approved alternate allocation in the scope and unit plan that preserves the work, or identify the required longer meeting and where its additional minutes come from.
- **The 150-meeting route loses assessed evidence.** `scope-and-sequence.md:257,268,272` folds day 103 into day 102, retaining six minutes of editing and three minutes of word work. `s04.md:126,129,300-301` also requires a separate 14-minute sentence record, an eight-minute exit with a checked gloss, written feedback and revision on day 104. The fold names no place for those 22 minutes, no substitute for the E102 handback and no source of the two revised records scored on day 107. Replace this fold with one that preserves the full evidence sequence, or move the fold to another meeting with identified duplicate practice that can be removed. Specify the resulting handbacks before implementing the shorter calendar below.
- **Resolve the original-slip rule.** `DEFAULTS.md:13` excludes invented exit cards, while `s04.md:244,261-264` explicitly supplies them. `items.csv:497,499` records the entirely original E101 and E103 as `needs_text=no`. The unit 4 text catalogue at `data/plans/ela-texts.csv:705-713` contains no separate registration for these slips. Clarify which original unit-plan stimuli may supply formal daily evidence, especially the E103 gloss carried into `s04-A13`. Until resolved, distinguish practice feedback from formal evidence as section 4.1 already does at `u04-1.md:280`.

For the layers below: Correct the day 100 marking surface, day 101 question and display agreement, home writing handoffs and day 103 descriptive feedback identified in the days report. The receiving day 104 also needs the reference used in its error P repair.

Checked / not checked:

- Checked the full section plan, opener, Feedback margins, Sentence record and E100 through E103 against the unit plan, course rules, relevant CSV rows and receiving pages.
- Checked ordinary and alternate-calendar promises, named parts, `Show:` locations, paper counts, source selections, feedback records, error routes and submission requirements.
- Both verbose `dayshape.py report` runs completed with no finding naming section 4.4 or days 100 through 103.
- The filtered `lesson.py check` stopped with `FileNotFoundError` because the sandbox had no usable temporary directory. `frame.py check english-language-arts-grade-7` completed with zero failures.
- This was the assigned promises and mechanical read. Independent timing, blind solving and historical source verification were outside this reader's assignment. No outside sources were required for the findings. The unit and section identify their anticipated errors as drawn from memory. My findings rest on the files read here.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:4.4": {"courses/english-language-arts-grade-7/u04-4/comments.md": "71f1893a4e68a9c5", "courses/english-language-arts-grade-7/u04-4/e100.md": "3619c3ae2fe7f215", "courses/english-language-arts-grade-7/u04-4/e101.md": "55b9d65831292622", "courses/english-language-arts-grade-7/u04-4/e102.md": "72175dc01c2c4bfc", "courses/english-language-arts-grade-7/u04-4/e103.md": "72031a1cc1fb4aa2", "courses/english-language-arts-grade-7/u04-4/opener.md": "fbe28a6c6e33b56e", "courses/english-language-arts-grade-7/u04-4/sentences.md": "a5cb4dfb22f78069", "docs/courses/english-language-arts-grade-7/u04-4.md": "02f5cc014e754960"}} -->
