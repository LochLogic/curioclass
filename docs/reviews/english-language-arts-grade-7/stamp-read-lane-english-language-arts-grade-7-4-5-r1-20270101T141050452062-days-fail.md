STATUS: FAIL
Line: days english-language-arts-grade-7 104-108

## Reader: clock (its own verdict: fail)

I read all five days in order, including their student and home pages, and walked the actions for one teacher and 30 students. The declared daily totals add correctly. The principal failures are inside individual blocks, where the teacher cannot complete the specified scans or return papers in the assigned seconds. Day 104 also has a short-day repair problem, and day 108 removes ten minutes of protected reading. Days 105 and 107 have workable classroom schedules under their stated allocations.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d104.md:31-33 | FIRM | timing | The first three minutes are assigned to the two returned records and visual retrieval. The final minute permits one second per reader. At three seconds for one mark, 30 × 3 = 90 seconds. The warm-up therefore needs at least 60 + 60 + 60 + 90 = 270 seconds against 240, even before separate filing time. This affects both classroom lengths. | Keep 60 seconds for each returned paper. Give 30 seconds for the visual mark and 90 seconds for the scan. During the scan, students locate the supporting words in paragraph 49 and file both corrected records. |
| d104.md:35-39 | FIRM | one-adult | Minute four contains the entire citation check. Reading 30 written pairs of paragraph numbers takes at least 30 × 5 = 150 seconds against 60. Even treating each pair as a single large mark takes 90 seconds. Minute five already holds checking and redirection. The teacher also has the priority repair in this block. | Have students read their own earlier cues. Use minute one for the priority demonstration or small-group instruction and minute two for preparing the two locations. Scan from 2:00 to 4:30 while students complete their claims and apply the cue independently. Use the final 30 seconds for redirection and flagging. Keep this sequence on both paths. |
| d104.md:16,37 | FIRM | lost | Error P requires checking the whole dictionary entry during the five-minute priority repair. The day's materials omit the dictionary, and `materials.csv:153` omits day 104. The returned E103 slip contains the student's gloss, but it does not supply the reference entry needed to verify it. | Retain each student's day 103 dictionary for day 104, list it in materials and the home swap, and have the relevant entry ready before the repair. |
| d104.md:43,69-75,79 | FIRM | timing | The 40-minute route uses 4 + 5 + 3 + 20 + 4 + 4 = 40 minutes. When revisions require the omitted five-minute replay slot, the instruction is to preserve the full day. That requires 50 minutes in a 40-minute period. The 39-minute home route likewise omits the only named extended revision opportunity. | On the short classroom repair branch use 4 + 5 + 8 + 15 + 4 + 4 = 40. Within Share allow two minutes to organize, three three-minute rounds covering all three cases and four minutes to reconsider. At home on this branch replace two discussion rounds with the five-minute revision opportunity, retaining both genres and the decision. |
| d106.md:37-49 | FIRM | timing | The first response is secured before the editorial is distributed. The final three minutes then require its return, two minutes of checking and one minute of collection. Even at one second per face-down return, 30 + 120 + 60 = 210 seconds against 180. The first sheet also needs its folder number before it leaves the student's hands. | Have students number each response on receipt. Secure the first response face down in its own closed packet at the student's seat during the two-minute editorial distribution and reading interval. Have students reopen it together at the collection signal, preserving two minutes to check and one to collect. |
| d108.md:30-34 | FIRM | timing | Four one-minute private returns consume 240 seconds, as required by `handbacks.csv:200,202-204`. The fifth minute has 60 seconds. A glance at each of 30 route signals takes 90 seconds. Ten private corrections at even three seconds each add 30 seconds. The ordinary miss branch therefore needs 240 + 90 + 30 = 360 seconds against 300, before any whole-class demonstration. | Mark the assigned route on the outside of each private feedback packet during preparation. Begin checking signals by rows during the second return minute while readers continue opening and marking their own papers. Reserve 90 seconds across minutes two and three for the scan, then the fifth minute for private redirects or a shared example and verification. |
| d108.md:15-16,26,60 | FIRM | lost | The exit's three-minute sourced revision requires both clean opinions. The materials list names the working pair. `materials.csv:144` supplies that working copy, while the separate clean pair at line 176 is retained only through day 100. The 15 preparation minutes already total 6 + 3 + 6, and the exit's 7 minutes already total 1 + 3 + 3. Neither contains time to replace 30 missing clean sets. | Extend the existing clean editorial sets through day 108. Name them separately in materials, preparation and the home swap. Keep them unmarked in the separate desk pockets and release them with E108. |
| d108.md:44,54,79-81 | FIRM | timing | The short route drops five minutes of reading with conferences and cuts the remaining ten to five. It provides 5 minutes against the 15 required by `days.csv:109`, `s04.md:305` and `scope-and-sequence.md:49,255`. The preserved work requires 5 returns + 7 words and rereading + 5 contrast + 11 transfer + 7 exit + 15 reading = 50 minutes. The short route is ten minutes short. | Remove the instruction to reduce reading to five minutes. Preserve the full 15-minute reading allocation and publish a lead-approved shorter response budget or a protected 50-minute exception. Retain the existing full route until that allocation is settled. |
| d104.md:51-53 and d108.md:36-40 | SOFT | timing | The weekly partner routines allocate 2 × 60 seconds to reading and 2 × 60 to feedback, filling all 240 seconds. The routine reminder, switching readers and getting the feedback card ready have no separate allowance. Familiar seated pairs could manage this with preparation. | Place feedback cards with the open passage beforehand. Give the routine reminder at the preceding transition and specify that the partner switch occurs on the minute signal. |
| d108.md:15-16,32 | SOFT | other | The four returns have recorded handback minutes and a private-folder preparation step, but the materials and print instructions do not enumerate the returned packets. Several original material rows end on the assessment day. The three-minute sorting allowance gives only 180 ÷ 30 = 6 seconds per folder. | List the four returned packets by day and item IDs. Nest each packet by folder number as its marking is completed, leaving the three preparation minutes for ordering and placement. |

**Counts:** 8 FIRM, 2 SOFT. The repeated partner routine is counted once, on day 104.

| Day | FIRM | SOFT |
|---|---:|---:|
| 104 | 4 | 1 |
| 105 | 0 | 0 |
| 106 | 1 | 0 |
| 107 | 0 | 0 |
| 108 | 3 | 1 |
| **Total** | **8** | **2** |

**Data fixes for the lead:**

- `materials.csv:153`, dictionary made on day 88. Change `used_days` from `88 89 92 96 103 108` to `88 89 92 96 103 104 108`.
- `materials.csv:176`, clean Pike and Moss. Change `used_days` from `97 99 100` to `97 99 100 108`. Change the note to “Keep the unmarked pair separate from working texts through E108.”
- `materials.csv:133`, E104. Change `used_days` from `104` to `104 108` and append “Return privately with the marked response on day 108.”
- `materials.csv:157`, appeal pair. Change `used_days` from `105` to `105 108` and append “Return with the day 105 response in the private folder.”
- Retain the existing handback minutes and item IDs. Resolve the shorter-period allocations at the higher layer before changing any assessment budget.

**For the layer above:** `scope-and-sequence.md:49,255` protects two weekly 15-minute reading and conference blocks. In week 22 those blocks are days 107 and 108. `s04.md:305` requires another 35 minutes on day 108, comprising three minutes of word work, four of partner rereading and 28 of response. The lead should explicitly authorize a protected 50-minute sitting for day 108 on the shorter timetable or revise the unit's response allocation while preserving the reading block, both repair stages and the assessed skills. Days 105 and 106 also need the 20-minute combined timetable resolution identified in the section report.

**Checked / not checked:**

- Walked each classroom block on the full schedule and every stated shorter route. Checked the home totals of 39, 50, 50, 50 and 40 minutes respectively. No separate once-a-week meeting schedule is specified. The weekly rereading and conference requirements were included.
- Checked the day 103 priority branches, the day 108 individual and whole-class repair branches, all four private returns, the independent transfer and verification, simultaneous partner work, and the work available while the teacher confers.
- Checked preparation and marking arithmetic, including day 104's 15 minutes, day 106's 120 minutes, day 107's 360 minutes and day 108's 20 minutes. The submitted product and earlier evidence require the advance marking described in the opener.
- Verified the referenced print sources and pieces against the checkout. Production notes and stills exist. Actual recorded performances and classroom transition times were not tested. The protected replacement sitting remains necessary when required playback is unavailable.
- Found no additional unsafe activity within this reading assignment.
- Ran the read-only course shape query. Mechanical reports, content judgments, blind key solving and the wider handoff review belong to the other readers under the narrowed brief.
- No files changed. No outside sources or memory-derived claims were used.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 104 through 108 in order and worked through all 33 associated item rows, including practice, individual answers, portfolio judgments, exits and the corresponding home prompts. I also checked the additional questions and repair directions printed outside those rows. Four FIRM findings originate in the day materials or their keys. The assessment wording and shared-text findings above are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/english-language-arts-grade-7/u04-5/d104.md:33,69,101` | FIRM | key | **s04-P104-1.** The printed question asks students to mark a visual detail a reader might overlook. It never identifies the passage. The key at `items.csv:600` confines credit to paragraph 49. Section plan line 132 specifies that paragraph, but the day first identifies it during playback at line 43, after the answer. A reader marking the three dents in the clay in paragraph 26 has answered the actual question correctly. The home route has the same problem. | Put the locator directly in the stem. “Reread paragraph 49 of Two Amounts. Mark a visual detail a reader might overlook while following the action.” Give the same direction before the classroom scan. Accept any supported detail in that paragraph. |
| `data/plans/english-language-arts-grade-7/items.csv:521` | FIRM | key | **s04-A20, scored on `d107.md:122`.** The original question in `u04-4/sentences.md:30–32` requires equal statements for the first two events and a reason for withdrawal. The day 107 key additionally requires subordination. “Two groups applied, but one withdrew, for the room was too small” preserves both events as independent statements and provides the requested reason. A student who explains that choice has met the printed task. The key excludes it because *for* coordinates an independent clause. [Purdue OWL's explanation of coordinating conjunctions](https://owl.purdue.edu/owl/general_writing/punctuation/commas/commas_vs_semicolons.html) confirms this construction. | Accept a correctly explained compound construction using causal *for*, alongside the compound-complex example. Require equal status for the two events, a clear reason for withdrawal and a justified choice of structure. Preserve the original submitted work. |
| `courses/english-language-arts-grade-7/u04-5/d108.md:15,32–38,54–56,113–116` | FIRM | content | **s04-P108-2 through s04-P108-4.** Students have the answers to several assigned questions in their retained work. Day 92 explicitly completed the same Pike 7 demographic comparison in Word notes (`d092.md:32,107–109`, `items.csv:549`). Day 103 repeated and recorded the volunteer example (`d103.md:32`, `items.csv:593`). Day 108 supplies those notes again. Its independent word repair then uses democracy in Ames 5, already verified and used in the same notes on day 88 (`d088.md:34`). The independent media repair repeats the path comparison marked on day 104 (`d104.md:49,113`), with the earlier media notes available. For position, the first example repeats the exact Ames 15 bracket-and-turn task from `d087.md:46`, retained in the working text. These are answers to the same tasks, violating kit lessons 1, 46 and 61 and the section's fresh-evidence requirement at line 212. | Keep old answers, annotated texts and media notes closed until the new attempt is complete. Supply clean excerpts. For the word check, ask students to explain what the age comparison in Pike 7 can reveal and what it cannot guarantee, using *demographic* accurately after verification. Give the word repair a different contextual application. For media, require an unworked comparison of the change from the path view to the final wider exchange, with evidence from both shots. For position, use a new contrast instead of repeating the existing Ames 15 markings. Apply these changes at home too. |
| `courses/english-language-arts-grade-7/u04-5/d108.md:109–119` | FIRM | content | **s04-P108-3 and s04-P108-4.** The fixed passage sequence cannot support every assigned move in `routes.md`. For B, students must bracket a rival reason and circle the turn (`routes.md:16`), but the independent Ames 12 passage contains two questions about method and eligibility and no stated rival reason. For R, neither Ames 15 nor 12 supplies the required residence contrast (`routes.md:48`). For I, Pike 6 and Moss 4 contain no historical comparison whose limit can be tested (`routes.md:30`). For K, neither contains the mockery students must replace (`routes.md:34`). For U and V, marking evidence alone for another turn provides no new partner claim or information to question or reconsider (`routes.md:54–56`). Kit lesson 5 requires each assigned version to support every required point. | Give each affected letter a usable paired case and a different independent case. For B, supply two short opposing positions with identifiable concessions and turns. For R, pair Ames 4 and 8 with two new resident-versus-eligibility claims. For I, supply two distinct claims comparing an ancient method with a modern proposal, with the relevant source details. For K, give two different derisive draft sentences to revise. For U and V, provide a new attributed partner statement for the independent written response. Keep the other routes where their materials support the assigned move. |
| `data/plans/english-language-arts-grade-7/items.csv:601` | SOFT | key | **s04-P104-2.** The positive sample directs the reader to compare a correction and a repeated appeal. It does not itself provide the requested claim about emphasis. | Supply a complete sample, such as “Doro's correction in 65–66 emphasizes the difference between goods and promises. Pike's repeated openings in 9 give selection and training similar weight.” Continue accepting other supported claims. |
| `data/plans/english-language-arts-grade-7/items.csv:602` | SOFT | key | **s04-P104-3.** “Mark the words you hear her correct” can reasonably mean marking only the mistaken words. The sample supplies the replacement as well. | Ask “Where does Doro interrupt? Mark Meles's mistaken words and Doro's correction.” Accept an accurate marking of both phrases without requiring a separate explanation. |
| `courses/english-language-arts-grade-7/u04-5/d108.md:32,72,103` | SOFT | content | **s04-P108-1.** The reader is asked to mark a nearby clue for *coordinate* before the teacher direction at line 38 identifies Moss 6. The complete editorial is available, so the word can be found, but the intended passage is unnecessarily uncertain, especially at home. | Begin the stem with “In Moss 6, mark a nearby word that helps you interpret *coordinate*.” Retain verification against a reference. |

Counts: 4 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 104 | 1 | 2 |
| 105 | 0 | 0 |
| 106 | 0 | 0 |
| 107 | 1 | 0 |
| 108 | 2 | 1 |
| **Total** | **4** | **3** |

**Data fixes for the lead:**

- `items.csv:600`, `s04-P104-1`. Replace `stem` with “Reread paragraph 49 of Two Amounts. Mark a visual detail a reader might overlook while following the action.”
- `items.csv:601`, `s04-P104-2`. Replace `answer` and the positive portion of `samples` with the complete example above. Set `steps` to “Needed for has it: Make a supported claim about emphasis, marking a story line and locating an editorial passage. Accept other supported comparisons.”
- `items.csv:602`, `s04-P104-3`. Replace `stem` with the two-part direction above.
- `items.csv:521`, `s04-A20`. Replace `steps` with “Needed for has it: Keep the first two events as equal independent statements, make the room's size a clear reason for withdrawal and explain how the chosen structure creates those relationships. Accept equivalent compound or compound-complex constructions.” Keep the existing positive sample and add the causal *for* construction as an accepted alternative.
- `items.csv:605`, `s04-P108-1`. Add “In Moss 6” to the beginning of `stem`.
- `items.csv:606`, `s04-P108-2`. Replace `stem` with “In Pike 7, use the root and context to explain demographic. Verify the meaning. What can this comparison reveal before the drawing, and what can it not guarantee afterward?” Require an accurate population meaning, a possible gap in volunteer age representation and the limit on predicting the final selection. Update `answer`, `steps` and the positive portion of `samples` accordingly.
- `items.csv:607–608`, `s04-P108-3` and `s04-P108-4`. Replace the generic examples in `answer`, `steps`, `samples` and `text_ref` with the actual paired and independent cases for each route. Preserve the single assigned correction and require evidence from the assigned case. Include an independent response to a new partner statement for U and V.
- `materials.csv:143–144,151–152,164`. Add a day 108 instruction to provide clean practice excerpts and keep previously completed answers, marked shot lists, media notes and earlier word entries closed until the corresponding independent attempt is complete.

**For the layer above:**

- Update `u04-5.md:209–212` to distinguish the new word application from the previously completed example and specify valid paired and independent cases by repair letter. Preserve the one-component repair and the original assessment records.
- The day 107 sentence-key correction preserves the actual question in `u04-4.md:47` and the sentence-choice requirement in `s04.md:129`. No reduction in the assessed standard is needed.
- The 106.2 wording correction is recorded in the section report only.

**Checked / not checked:**

- Checked the six day 104 item rows, the two day 105 judgments, both day 106 comparisons, all eighteen day 107 portfolio judgments and the five day 108 item rows.
- Traced earlier instruction for position, evidence and inference to days 87–90, fiction comparison to days 91–93, discussion to days 92 and 96, media techniques to days 93–95, and argument and language work to days 96–103.
- Checked student-facing titles, printed sources, notes, feedback sheets, index, repair routes, home prompts and both exit-sheet sides. Inspected the SVG stills and checked the proposed playback against the production directions.
- The sealed assessment passages and exit cards do not print the scored interpretations. Actual audio, film, individual student publications and completed personal records were unavailable. Performance-dependent judgments remain conditional on actual presentation.
- No additional safety fault found. No mechanical, timing or handoff checks undertaken under the narrowed assignment.
- No finding relies on remembered historical facts or earlier review reports.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 104 through 108 in order, including teacher, student, home and alternate-calendar versions, and checked the preceding exit and subsequent planned handoffs. All 33 assigned item IDs appear on their respective day pages. The four one-minute returns on day 108 agree with the ledger. Seven additional FIRM findings remain at the day layer. The section-level faults above are counted only where they originate.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d104.md:33,69,101; items.csv:600 | FIRM | lost | `u04-5.md:132` specifies paragraph 49 for the opening visual retrieval. Neither the day directions nor the printed P104-1 stem tells the reader which passage to use. The location occurs only in the item's `text_ref` and later playback directions. The opening and home task therefore omit the assigned passage. | Begin P104-1 with “In paragraph 49 of Two Amounts,” and tell the teacher and parent to open that paragraph before the mark. Keep the retrieval independent of the later playback. |
| d104.md:33–39,87; d108.md:32,48–56,116 | FIRM | handoff | `u04-4.md:55` explicitly sends remaining sentence and word needs to day 108. Day 104's final check flags missing seminar citations, and Tomorrow carries only E and Q from E104. Day 108 selects its priority from the four later returns. It never receives an unresolved E103 need separately, particularly misplaced *only*, which the day 107 placement item does not test (`items.csv:522,598,646`). | Check the returned language correction during day 104's existing repair. Carry any unresolved letter or distinct lamp cue on the returned record. On day 108 include that record in the priority sort and provide a different language example for a retry. Keep the actor, lamp attachment and limiting-word cues distinct. |
| d104.md:61–75; d108.md:64–77 | FIRM | lost | The generated home view supplies the student page and ticket, plus the questions named in the block (`LESSON-DAY.md:250–255`, `lesson.py:2574–2577`). Day 104 does not identify the E104 reverse-side sheet, paragraph 49 stills, shot list, media notes or partner card. Day 108 does not identify E108, Word notes, dictionary, reading log or the required media references. The home directions also omit the actual exit delivery specifications. A parent cannot reliably reproduce the same two paired-media exits from those instructions. | Name the required sheets and reused folder papers in each Swap line, including the E104 or E108 reverse side. Identify the prepared recordings or give the adult the exact delivery directions from `u04-5.md:23,65`. Name the shot list, stills and associated notes where the assigned comparison uses them. Retain the protected sitting when playback is unavailable. |
| d104.md:43,83; d108.md:48–56,83–85 | FIRM | lost | `u04-5.md:227` promises the practice frame “The shift in ___ suggests ___.” Neither day supplies it. The direction to fade seminar starters does not remove the separate practice support. | Offer the exact frame during day 104's playback annotation, before the seminar, or during the day 108 media contrast. Print it beside the corresponding practice task and remove it before the independent assessment. |
| d106.md:31,37,41,49 | FIRM | handoff | The first response is secured before the second set is released. Only afterward does line 41 direct students to put the same folder number on both sheets. The first sheet has already left their hands. This breaks the identification needed to return both comparisons together and the paper rule in `lessons.txt:43`. | Have students put their folder number on the first response when it is distributed and on the second when it is released. Match the numbers before returning the first response for the final check. |
| d108.md:48–56,109–121; items.csv:607–608 | FIRM | lost | `u04-5.md:219` names the question “Which part of your reason has evidence?” The day never asks it. P108-3 asks for the cue move, and P108-4 asks generally for support. Neither directs argument students to identify the supported part of their reason. | Put the exact question in the argument branch of P108-3, with a look-for identifying the particular supported claim or phrase and its source. Ask it during the partner contrast and carry the same branch into the home version. |
| d108.md:42–44,54,81 | FIRM | lost | The 40-minute route removes the five-minute conference block and reduces the other ten reading minutes to five. It leaves **5 + 10 − 5 − 5 = 5 minutes** of independent reading. `days.csv:109`, `s04.md:305` and `scope-and-sequence.md:49,255` protect 15 minutes on this reading day. Reusing conference records preserves observations but does not restore reading time. | Retain the full 15-minute reading allocation on the shorter route. Use the lead's revised 40-minute allocation requested above. Until allocated, state that this version requires the full period instead of presenting the five-minute reading route as complete. |
| d104.md:12,16,43,79 | SOFT | other | `drop_first` names all of Together, while the materials and teacher directions specify only the second replay. The more precise directions preserve the first presentation, but the header alone gives a different instruction. | Set the header to `second replay`, matching the section plan, and carry that wording into the reorganized seminar. |
| d108.md:15–18,60; materials.csv:176 | SOFT | other | The exit calls for both clean opinions. The ordinary working-text row includes day 108, while the separate clean Pike and Moss row ends on day 100. The print line does not say to reserve another unmarked pair. | Append `108` to the clean pair's `used_days`, reserve an unmarked pair per student and name it in the exit materials and print directions. |
| d108.md:26,34,107–117; routes.md:14–64 | SOFT | other | The teacher displays four routes, the student page lists five categories, and One repair supplies 26 lettered actions. The teacher's fourth finger includes other evidence, so discussion can be accommodated, but the student directions do not explicitly connect it to that fourth route. | Label the fourth route “Language or discussion and other records” and identify the discussion examples beneath it. Keep the individual lettered action visible to each student. |

**Counts:** 7 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 104 | 4 | 1 |
| 105 | 0 | 0 |
| 106 | 1 | 0 |
| 107 | 0 | 0 |
| 108 | 2 | 2 |
| **Total** | **7** | **3** |

Repeated findings are counted on their first affected day. Day 108 also shares the home-material and practice-frame findings. Day 104's mechanical failure is counted in the section report.

**Data fixes for the lead:**

- `items.csv:600`, `s04-P104-1`, change the stem to “In paragraph 49 of Two Amounts, mark a visual detail a reader might pass over when following the action.”
- `items.csv:607`, `s04-P108-3`, append “For an argument, which part of your reason has evidence?” Add the corresponding supported-phrase and source look-for.
- `materials.csv:153`, dictionary, add `104` for the whole-entry check in `d104.md:37`.
- `materials.csv:176`, clean Pike and Moss, change `used_days` to `97 99 100 108`, with an unmarked pair reserved for E108.
- Carry the unresolved day 103 language cue on the existing record into day 108's priority sort. Add that qualification to `handbacks.csv:199` and the day 108 language-return instructions without assigning another student's repair to the same slot.

**For the layer above:** Correct the seminar allocation, letter-specific repair passages, argument-map return, weekly word routine, assessment wording and E108 follow-up identified in the section report. The 40-minute reading allocation and the folded day 103 evidence trail require the calendar decisions identified there.

**Checked / not checked:**

- Read the preceding day 103 exit and Tomorrow, all five assigned days, the relevant earlier sheets and assessment texts, and the planned day 109 through 112 transition.
- Checked the day 104 return of both marked papers, day 105 and 106 deferred marking, day 107 frozen publication and revised evidence, and day 108's four returns against the ledger.
- Matched all 33 item IDs against the day files. Checked their promised use and wording, including the separate earlier-evidence judgments on day 107.
- Confirmed the day 105 position result carries without rescoring in the course-check plan. Day 109 has no written lesson page yet, so its actual receipt of E108 remains unverified.
- `dayshape.py report` flags day 104. The full `lesson.py check` stopped on the sandbox's unavailable temporary directory. `lesson_course.py` with printing disabled returned zero failures for the five days and five pieces. `frame.py check` returned zero failures.
- This was the promises and mechanical-check read. Independent timing trials, blind key solving, actual media performance and rendered print checks were outside the completed verification. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:104": {"courses/english-language-arts-grade-7/u04-5/d104.md": "5511fc888d9ea97e"}, "day:english-language-arts-grade-7:105": {"courses/english-language-arts-grade-7/u04-5/d105.md": "7d57eb5a2d2707f8"}, "day:english-language-arts-grade-7:106": {"courses/english-language-arts-grade-7/u04-5/d106.md": "a19ed609bbfb3a80"}, "day:english-language-arts-grade-7:107": {"courses/english-language-arts-grade-7/u04-5/d107.md": "d671ef4c94d0ee52"}, "day:english-language-arts-grade-7:108": {"courses/english-language-arts-grade-7/u04-5/d108.md": "5a45dc84fb11e6c9"}} -->
