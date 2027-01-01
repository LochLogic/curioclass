STATUS: FAIL
Line: section english-language-arts-grade-7 3.6

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 18 pieces, the unit plan, the applicable course rules and the relevant ledger rows. The section is not ready for final read. The opening scan on day 82, the student workload during day 83 evidence review and collection, and the marking allowance on day 86 need changes. The findings below concern time, staffing and materials only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-6.md:170, d082.md:33–35 | FIRM | timing | Each reader marks the evidence and geographic limit. The teacher must scan both marks during the two partner minutes. At three seconds per mark, 30 × 2 × 3 = 180 seconds against 120 available. The first two minutes already hold the return and individual attempt. This affects both classroom lengths. | Keep both marks and the two partner turns. Have partners check the geographic limit while the teacher scans one designated evidence mark per reader, taking 90 seconds. Use the remaining 30 seconds for listening and redirection. |
| u03-6.md:195–196, d083.md:45–51 | FIRM | one-adult | The plan leaves students without enough work during evidence review and collection. On the day page, five successive two-minute timestamp checks take ten minutes. A student whose own check takes two minutes has eight other minutes without a defined individual job. Even if everyone helps check every row, the subsequent four minutes to return equipment in place give five students only a recorder and player to put away. After collection, matching 30 speakers to two segments takes at least 30 × 2 × 3 = 180 seconds with no remaining student task. The paper-only route loses the recording checks as well. | Give everyone a simultaneous audit using the existing log and reflection. Have each student trace all five segment boundaries, compare their own formal and informal choices with their notes, and identify any missing evidence. Move the individual reflection into the final five minutes while the teacher matches the logs. Assign equipment return to two students per group during the audit. On paper, use the same presentation audit against live notes and flag unavailable evidence. |
| u03-6.md:250–265, d086.md:90 | FIRM | timing | The ten-minute marking allowance pays for 20 seconds per reader. Four written council observations at five seconds each consume all 20 seconds. Checking the separate correction and its source-based reason requires at least another five seconds. The minimum is 30 × 25 = 750 seconds, or 12.5 minutes, before recording the missing foundation required by s04.md:47–52. | Set `mark_min: 15` in both files. Allow 30 seconds per reader, with 20 for the four observations, five for the correction and five to record the priority. |
| u03-6.md:172, d082.md:47–49 | SOFT | timing | The two-group case uses 2 × 300 + 5 × 60 = 900 seconds of a 900-second block. It fits only if log directions, movement and label rechecks occur inside those appointments. The one-group case has three minutes available. | On the two-group branch, reuse three recent records and see four readers. Reserve the resulting minute for opening directions, movement and checking the repaired labels. |
| u03-6.md:213–220, materials.csv:105–109 | SOFT | other | The printed general reference is recorded as a room supply, although the day requires 30 copies backed onto the third leaf. The separate reading booklet, its return on day 86 and the unit record are also missing from the relevant materials rows. The source pages exist. | Separate the individual booklet and general reference from the room display in the ledger. Register the unit record and its use on the assessment and return days. |

Counts: 3 FIRM, 2 SOFT.

**Data fixes for the lead**

In `materials.csv`, using the existing column order, replace `word panels` and add the following rows.

```csv
word panels,84,84,teacher file,room,Keep the medical display covered until release. Retain the large-print backup.,no
Reading record booklet,84,84 86,teacher file,student,Three reading leaves on two sheets. Back the third leaf with General reference. Return privately on day 86.,no
unit record,83,83 84 85 86,teacher file,room,Keep individual component marks and private return directions.,no
```

Retain the existing `trial accounts` row and the dated selections under `research tickets`.

**For the layer above**

- `days.csv:84` and `s03.md:93,286,358` give incompatible observation schedules. Six simultaneous groups have only five successive speaking slots. One teacher cannot observe a complete formal presentation in each of six groups during those five slots. Six complete formal and informal performances would require 6 × 4 = 24 minutes. Replace the day 83 note's rotation and 18-minute observation instruction with the unit plan's five complete observations in one group and private review of the remaining 25 recordings. Preserve the 20-minute performance block and six flagged one-minute reviews.
- `s03.md:357` places display and clip completion after logging during the independent-reading block. The section places that block before rehearsal. Allow students to start their display and recording from the day 81 notes during reading after logging, then finish and test them during Partners. This keeps the existing 15-minute reading allocation and avoids requiring an already completed rehearsal.

**For the layers below**

Day 82 also overruns Together and the exit scan and cuts protected reading on the short path. Day 83 needs an explicit shorter student schedule and prompt timing. Day 84 needs a workable release procedure. Day 86 needs a longer route scan and the prescribed short-day allocation. See the days report.

**Checked / not checked**

- Checked the section and pieces, all five day files, the relevant unit, scope, frame and ledger entries, the engine rules and the referenced physical records.
- Walked the full, shortened, home, equipment-failure and repair paths for 30 students where applicable. No separate once-a-week timetable is specified for these days.
- Ran the read-only course shape command. The mechanical reports and lesson gate were left to the other readers under the narrowed assignment.
- Timing estimates use the brief's specified minimum observation costs and the course's reading allowance. They are planning estimates, not classroom measurements.
- No outside factual research was needed for this assignment. No findings rest on memory. Question quality, keys and general handoffs were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 18 non-day pieces, the unit plan, the relevant teaching passages, assessment texts and data rows. The question review finds one FIRM. The youth council retrieval requires a writing move that the progression explicitly reserves for grade 7 and that the course has yet to teach. Three smaller issues concern what the examples and keys establish.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-6.md:261; council.md:12,20-23; items.csv:481 | FIRM | ladder | `s03-P86-6` requires acknowledgment of an alternative position as evidence of `e6-argument-writing`. The progression explicitly limits grade 6 to one claim with its reasons (`data/progressions/ela.csv:197`). Acknowledging opposing claims enters at grade 7 (line 225). The first planned model is day 96 (`days.csv:97`). The card also supplies the opposing position, preferred position and reason in the order of the meeting sample. A student can reproduce that sequence without constructing an outline independently. | Resolve the enclosing unit-plan conflict described below. Ask students to outline a position about the proposed training, with a reason connected to a card detail. Require an independently supplied reason. Keep the opposing-claim requirement for its scheduled teaching. |
| u03-6.md:170; retrieval.md:18; items.csv:472 | SOFT | content | H2 already links childhood vaccination to likely protection using “therefore.” Reading the sentence aloud supplies the requested explanation in logical order. Students must still identify and mark the support and geographic limit, so the whole task cannot be passed by recitation alone. | Retain the marking. Ask students to correct a speaker who claims every adult everywhere is protected, explaining which words constrain the conclusion and why. |
| u03-6.md:24,38; items.csv:351,381 | SOFT | key | The informal meeting examples ask the informed listener a question about the display. They leave most of the explanation of the finding implicit. The prompts require the speaker to explain the same finding in the changed register. | Give the partner version an explanatory sentence before the question. For the polio example, use “You know how the body gets ready. That preparation helps it fight the virus. Which step should we show first?” |
| u03-6.md:52; leaf-2.md:25; items.csv:354 | SOFT | key | The plan says to require the noun after “of” in “copy of.” The actual prompt asks for grammatical function, and the item row accepts noun function plus a paragraph clue. A student can correctly identify the noun that “our” and “evaluation” help specify without naming that preposition. The general equivalent-response rule at line 20 mitigates this. | Describe “copy of” as one acceptable grammatical clue. Explicitly accept another accurate account of the noun's function combined with a clue establishing the sheet's purpose. |

Counts: 1 FIRM, 3 SOFT.

**Data fixes for the lead:** In `items.csv`, after the unit-plan correction, retain `s03-P86-6` and its `e6-argument-writing` skill. Change `stem` to “Should everyone selected receive training? Outline your position and a reason connected to a detail on the card.” Change `answer` and the meeting sample to “I support training. Since drawing names does not establish what volunteers already know, training could help them prepare.” Change `steps` to “Needed for has it: A position about training, an independently supplied reason and a relevant detail from the card. Accept either supported position.” Retain the existing unsupported miss.

**For the layer above:** Correct `s04.md:47-50`, including the day 87 retrieval description. Replace the required opposing-view outline with a claim and supported reason about training. The current wording conflicts with `data/progressions/ela.csv:197,225`, `days.csv:87-88,97` and the scheduled teaching in `s04.md:228-229`. Preserve the four unmarked retrieval components and the supplied civic text. No progression change is needed.

**For the layers below:** Day 84 has a relationship-key requirement that its question does not explicitly request. Day 86 strengthens the supplied polio wording. Both are detailed in the days report. The inherited council requirement is counted above only.

**Checked / not checked:**

- Checked question content, worked examples, student-held materials, alternative valid responses, earlier teaching and all four fresh repair selections.
- Checked the historical gathering against [Montagu's letter](https://www.gutenberg.org/ebooks/17520.html.images), the vocabulary clues against the entries for [immunity](https://www.etymonline.com/word/immunity), [epidemic](https://www.etymonline.com/word/epidemic) and [pandemic](https://www.etymonline.com/word/pandemic), and the clinical vocabulary against the [Vaccine Glossary](https://www.cdc.gov/vaccines/glossary/).
- The two trial accounts have registered text rows at `ela-texts.csv:703-704`. Their separate actual authorship remains unverified. The section correctly withholds that judgment.
- No supplied question figure requires a drawing-code inspection. The visuals in this section are student-created.
- Mechanical checks, timing and handoffs were excluded by the assigned reader role. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 18 pieces, the unit plan, the relevant governing documents and data rows, and the adjoining handoffs. The section preserves the main assessment sequence and the individual scoring records. It is not ready for the final read. Several promised repairs, materials and assessment arrangements have no corresponding provision, and the day 86 response master disappears from the blind reader's view.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-6.md:114-144,258-261` | FIRM | handoff | The repair sequence ends without a second place for a student whose E86 correction still fails. `wrongs.csv:508-512` identifies C, M, N, G and R. `handbacks.csv:149` returns the correction for one minute. `u04-1.md:118-121` assigns its three-minute return and five-minute repair to the separate civic foundations. Neither supplies a retry of the unsuccessful correction. This breaks `lessons.txt:40`. | Arrange a distinct five-minute E86 follow-up during day 87 independent reading, separate from the civic repair and membership conference. Give each student one matching written move on a different released example, with a private check. Record the receiving allocation in the next section and handbacks ledger. |
| `u03-6.md:114,118-144,255-258`, `routes.md:10-23` | FIRM | lost | The plan promises written contrasts for the students outside the teacher's group. The supplied master has blank cue fields. The four broad directions on `d086.md:110-118` omit specific promised moves, including shared evidence before priorities (U), moving a definition (P), explaining a quotation (AA), changing a connector (AB), and setting an owner and deadline (X). `s03.md:224` assigns these errors to distinct routes. `lessons.txt:50` requires the independent groups to have the actual moves. | Supply a teacher preparation chart with the letter, route, familiar example, exact first move and follow-up for each contrast in lines 118-144. Put the selected written instruction on the individual returned record before the discussion. Keep the fresh paragraph sealed until the independent correction. |
| `u03-6.md:170-173` | FIRM | handoff | `errors.csv:86` assigns a widespread Z miss to day 82. `wrongs.csv:595` shows it on the day 81 discussion. The plan provides only the C and S repairs from the caption. The Z action, stating what new evidence changes, has no day 82 slot. The revised discussion is subsequently scored on day 85. | Add a distinct Z response using the student's own day 81 exchange and a new qualifying detail before the assessment. Reserve its own minutes, preserve the original discussion record and identify the receiving task in the ledger. Do not count the C or S repair as Z. |
| `u03-6.md:172`, `handbacks.csv:157` | FIRM | handoff | The section explicitly promises separate five-minute slots when both caption errors occur. The ledger records only one five-minute display group for labels or source support. `d082.md:47-49` implements two. The ledger understates the receiving allocation by five minutes on the two-group path. | Replace the combined ledger entry with separate conditional rows for C and S, each five minutes in On your own. Identify the first and second intervals and retain the reduced conference rotation when both run. |
| `u03-6.md:172-174` | FIRM | lost | `s03.md:357` promises that students who finish their reading log can finish the display and clip during independent reading. The section places the first creation of both after that reading block. `d081.md:47` explicitly postpones building the display until day 82. The promised completion opportunity therefore cannot operate in the published order. | Provide an initial individual sketch and clip draft from the day 81 notes early enough for logged readers to finish them during independent reading. Keep the subsequent paired rehearsal and its access checks. State where the device is available and mirror the sequence on day 82. |
| `u03-6.md:193-198,279` | FIRM | lost | `s03.md:387` specifies informed student panels and novice listeners from another class. The section arranges only six groups of classmates. `d083.md:33` instructs those classmates to act as newcomers. No classroom arrangement supplies the promised novice audience. | Arrange a novice listener from another class for each concurrent group, with a defined listening arrangement that preserves private records and the informed follow-up. If that audience cannot be supplied, refer the audience requirement to the unit-plan owner before substituting a simulated audience. |
| `index.md:10-25`, `u03-6.md:235` | FIRM | handoff | The index tells students to keep it as they save each piece, and day 85 requires submission of the retained index. `materials.csv:108` first makes it on day 85. `d085.md:14,30` opens it read-only and asks for a mental check. The existing `u03-5/index.md:8` is a released source index, a different document. No completed folder index is produced. | Introduce the Folder index when research records begin on day 75. Add the locations as the records are saved, including the day 83 talk location. Freeze it for day 85 submission. Update the earlier materials and day instructions. Alternatively, make the day 85 sheet explicitly an unfilled navigation guide and remove the submission requirement throughout. |
| `routes.md:8` | FIRM | mechanical | The title “One private repair” breaks `lessons.txt:103`. The word “private” matches `scripts/keyread.py:94,210-213` and hides the entire response master. I checked the reader's extraction in memory and it returned an empty body for this sheet. | Rename the printed title to “One repair” and update the day 86 print line and home directions. Retain the privacy directions on the teacher page. Verify that the blind reader receives the stem and response spaces. |
| `routes.md:8-30`, `council.md:8-26` | FIRM | handoff | Both papers are collected, sorted by individual need and returned privately on day 87. Neither master provides an owner field, and day 86 never directs students to identify them. `lessons.txt:43` requires an owner's number on a paper that changes hands. Blank pieces print as written under `scripts/lesson.py:3722-3727`. | Put a folder-number line on both masters and have students complete it at issue. Keep the two numbered papers together when filed and returned. |
| `u03-6.md:283` | SOFT | content | The statement that the trial pair lacks registered text rows is obsolete. `ela-texts.csv:703-704` registers both texts. Distinct authorship remains unresolved and is appropriately held open elsewhere. | Replace the registration statement with the two existing text IDs and retain the separate-byline condition. |
| `u03-6.md:32,46,67,96` | SOFT | content | The quoted versions of A6, A9, A16 and X86 differ from the current stems in `items.csv:349,352,359,382`. The printed reading leaves and repair master use the ledger wording. The section's surrounding explanations retain the major requirements. | Replace the quoted prompts with the exact current stems. Keep component guidance outside the quotation. |
| `u03-6.md:195-196` | SOFT | handoff | `s03.md:93` places the brief audience-change reflection in the final collection allocation. The section moves it into evidence review, with collection afterward. The reflection itself survives. | Put the brief audience-change entry in the final collection block, retaining timestamp and file checks in evidence review, and synchronize the day page. |
| `u03-6.md:269` | SOFT | content | The statement that earlier Grade 7 units are planned only is stale. For example, `u02-6/d060.md:86` already sends talk order to day 82. | Identify the existing day 60 handoff and retain the local retrieval directions for students who need them. |

**Counts: 9 FIRM, 4 SOFT.**

**Data fixes for the lead:**

- `handbacks.csv:157` should become two rows with `from_day=81`, `to_day=82`, `where=own`, `minutes=5`. Use `what=Evidence group,error=C` for the first interval and `what=Display group,error=S` for the second conditional interval.
- Add the Z response to `handbacks.csv` from day 81 to day 82, with its own receiving interval and the action in `errors.csv:86`.
- Retain `handbacks.csv:149` for the one-minute private return. Add a separate day 86 to 87 conditional follow-up row for the unsuccessful correction, `where=own`, `minutes=5`, with the assigned C, M, N, G or R action in the note.
- In `materials.csv:108`, if the retained index is preserved, change `made_day` to 75 and `used_days` to `75 76 77 78 79 80 81 83 85`. Update the note to distinguish the saved location record from the source index.
- In `materials.csv:109-110`, include day 87 in `used_days` for the returned repair and council card, and describe the separate purposes of the two papers.
- Correct `ledger.csv:1129` to distinguish the day 82 audience-change sheet from the day 83 recording timestamps and reflection. The latter are on `times.md` and `reflection.md`.

**For the layer above:**

- `days.csv:84` and the generated `s03.md:286` require the teacher to observe one formal talk in each group. `s03.md:93,358` and `u03-1/record.md:15` instead require five complete observations in one group and review of the other 25 records. Reconcile the day row with the complete-observation arrangement. Six simultaneous groups of five provide only five successive formal speaking slots, so one adult cannot observe six complete formal talks in those five slots.
- `s03.md:243,247` identifies older cholera editions. The registered source rows `sources.csv:30-31` and the actual excerpts use the reviewed Causes page and the December 16, 2026 Prevention page. Update the unit's edition record and retain its restrictions on quoted instructions.
- `s03.md:120` and `texts/g7-u3-listen.md:27` provide different closing sentences for account B. Establish the registered manuscript as the canonical complete reading and synchronize the unit's assessment text. Retain the authorship hold.
- `days.csv:85` explicitly includes synonym, antonym and analogy on day 84. `s03.md:133` and A15 elicit opposition and example-to-category analogy only. Add the promised synonym application to the governing item and its corresponding ledger, key and leaf.
- `s03.md:289,318` differ on whether the day 86 repair is restricted to source, citation or vocabulary work or can address the other assessed components. Reconcile the day-row note with the component-specific repair requirement and the four groups in field 7.

**For the layers below:** Day-specific faults appear in the days report. The section-level faults above also require corresponding day updates and are counted here once.

**Checked / not checked:**

- Read the complete section plan, all 18 pieces, complete unit plan, relevant frame and scope provisions, defaults, engine and lesson rules, and the specified course data.
- Traced the incoming day 60 and day 81 commitments, assessment records, repair letters and outgoing day 87 plan.
- Both dayshape reports returned no finding for section 3.6 or days 82-86. The frame check returned zero failures.
- The original lesson check stopped because the sandbox has no writable temporary directory. The non-print rerun reported zero failures for every in-scope piece and day. Printed sides and physical slip fit remain unverified.
- This was the assigned handoff and mechanical read. Independent timing and question-solving reviews were outside this assignment. No external factual research was required. No finding rests on outside memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:3.6": {"courses/english-language-arts-grade-7/u03-6/audience.md": "4cb4cf7b2fe2f210", "courses/english-language-arts-grade-7/u03-6/council.md": "d985f3e0649c6393", "courses/english-language-arts-grade-7/u03-6/e82.md": "88c15be0b9418bf7", "courses/english-language-arts-grade-7/u03-6/e86-b4.md": "e31d8d6de0e5d04a", "courses/english-language-arts-grade-7/u03-6/e86-e4.md": "56e80bafd4a87a4a", "courses/english-language-arts-grade-7/u03-6/e86-i7.md": "2208c994997b231c", "courses/english-language-arts-grade-7/u03-6/e86-j4.md": "7df2cbc1c4c7e98c", "courses/english-language-arts-grade-7/u03-6/general.md": "c6ef6a0ced98baa9", "courses/english-language-arts-grade-7/u03-6/index.md": "c263e8c8f96a63e6", "courses/english-language-arts-grade-7/u03-6/leaf-1.md": "01944e6ba3aa06a9", "courses/english-language-arts-grade-7/u03-6/leaf-2.md": "ed01b613199fb7aa", "courses/english-language-arts-grade-7/u03-6/leaf-3.md": "757d2be6830eba12", "courses/english-language-arts-grade-7/u03-6/medical.md": "275be65b6344fb93", "courses/english-language-arts-grade-7/u03-6/opener.md": "8204c2281e9f1313", "courses/english-language-arts-grade-7/u03-6/reflection.md": "95de8177c076c30d", "courses/english-language-arts-grade-7/u03-6/retrieval.md": "c5f203ee69727869", "courses/english-language-arts-grade-7/u03-6/routes.md": "1019cb3612ab3cab", "courses/english-language-arts-grade-7/u03-6/times.md": "78902f0482c9e807", "docs/courses/english-language-arts-grade-7/u03-6.md": "145b82d46e499a31"}} -->
