STATUS: FAIL
Line: section civics-government-and-civic-life 7.3

## Reader: clock (its own verdict: fail)

I read the section plan, opener, all seven remaining pieces, the unit plan, the relevant course rules and data rows, and days 105 through 107. I traced the work for one adult and 30 students. Two timing faults stand. Day 107 requires more individual checks than its five-minute Together block holds. Day 106 gives partners three minutes for a single edition lookup without enough work to fill that time.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-3.md:59,121 and d107.md:49 | FIRM | timing | Day 107 requires everyone to mark both the publisher's heading and the beginning of the legal sentence. These are two distinct marks on work-107.md:12,14, confirmed by items.csv:1117. At three seconds per mark, the first scan costs 30 × 2 × 3 = 180 seconds. Rechecking ten students costs another 60 seconds. The block needs 90 + 30 + 180 + 30 + 30 + 60 = 420 seconds against 300. Even the whole-class correction branch needs 390 seconds. Both classroom paths retain this block. | Keep both student marks. Specify that the teacher scans only the large mark at the start of the legal sentence. Reveal both locations during the explanation, have everyone verify the heading against the model, and individually recheck the boundary mark for up to ten misses. The original 300-second allocation then works. Make the same change on the day page. |
| u07-3.md:100 and d106.md:63 | FIRM | timing | The final 180 seconds of Partners are for checking the edition against the publisher's label. Work-106.md:10 supplies a single issue line. P106-6 asks only how the reader knows the edition. A fast pair can locate the line in 15 seconds, read it in 15 and give the evidence in 15 seconds each. That leaves 180 − 60 = 120 seconds with no further assigned work. The optional amendment distinction in the key is not assigned to students. This affects the full path only. | Keep the first two navigation turns. Use minute three to verify the edition, minute four to locate the amendment approval note and explain what it dates, and minute five to exchange and correct a claim that confuses the two dates. Put these directions on the day page too. |
| u07-3.md:59,73,96,119 and d105.md, d106.md, d107.md:33 | SOFT | one-adult | The Warm-up uses 60 + 15 + 45 + 30 × 5 + 30 = 300 seconds. Reading ordinary written answers at desks leaves no movement time. Even one second between 29 desks would bring the total to 329 seconds. A stationary scan of large, short responses is possible, but the pages do not specify how the teacher sees them while students continue writing. | Have students put the amendment, decision or reason in large lettering at the top of a loose sheet and present it by row while continuing their explanation below. Specify the visible response the teacher checks in the 150 seconds. Retain the written reasoning and the day 105 collection. |
| u07-3.md:55,59 | SOFT | timing | The marking estimate allows exactly 30 × 20 = 600 seconds for reading, judging, cueing, sorting and folding. A 12-second read and judgment, five-second cue and three-second fold use the entire allowance. The multipart maps and comparisons leave little margin for an ambiguous response. | Allow 25 seconds per slip including the cue, sort and fold, or 12 minutes 30 seconds for 30. Round the planning allowance to 13 minutes and update the three `mark_min` fields and the opener together. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead: none. The proposed timing repairs retain the existing questions and materials.

For the layer above: none.

For the layers below: Carry the two FIRM corrections into d106.md:63 and d107.md:49. The days report counts only additional findings.

Checked / not checked:

- Checked the 50-minute classroom days, the 45-minute versions, the 38-minute home versions, and the one-student and paper alternatives. The course has no once-a-week path. Its shorter-year route retains these three days.
- Checked the 30-copy reading sets, 15 two-up exit sheets, matching backs, prior readings, numbered folders, folded returns, private keys and teacher-prepared state masters against the pieces and materials rows.
- Checked the preparation, marking, repair branches and handback minutes. The copying estimate assumes ready matched masters and a copier capable of completing the batch in five minutes.
- Ran the read-only `dayshape.py shape` command. The mechanical reports and lesson checks belong to the other readers under the narrowed brief.
- Timing estimates are calculated from the supplied pages and the brief's observation allowances. Classroom performance, copier speed and alternative state packets were not tested. No outside factual claims or memory-derived facts were needed for this assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: pass)

I read the full section plan, all eight supporting pieces, the unit plan and the applicable course rules and data. The section's three exit designs preserve the distinctions between federal incorporation, independent state authority and interpretation. The reserved assessment selections remain separate. I found one SOFT issue in the source organizer and no FIRM fault originating in the section plan or pieces.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| work-107.md:32 | SOFT | key | The printed source log asks for maker, date, audience and purpose. `s07-P107-4` asks for makers, dates, protected objects and identification of the summary. Its key omits the makers and the federal protected objects. A student following the printed headings has no clear indication of where to record two requested distinctions. | Change the log headings to “Constitution or amendment / Date / Protected people or interests / Quotation or summary.” Ask students to identify the issuing jurisdiction separately from the publisher. Align the item and key with those fields. |

Counts: 0 FIRM, 1 SOFT

Data fixes for the lead: In `items.csv`, `s07-P107-4` (line 1119), revise `stem`, `answer`, `steps` and `samples` together. Require Washington's 1889 provision on private affairs and the home, and the 1791 federal amendment on persons, houses, papers and effects. Identify the former as a quotation and the latter as a summary. Update `wrongs.csv` line 1148 accordingly. Raise the item version from 1 to 2.

For the layer above: none

For the layers below: The day report identifies repeated repair evidence on days 105 and 107, an answer-bearing repair label and a restrictive comparison key on day 107.

Checked / not checked:

- Checked the section's questions against `s07.md` lines 62–63, 81–83, 246–248 and 279–281, the three `days.csv` rows, relevant item and error rows, supporting ledgers, materials and source records.
- Checked the diagram, arrow, headings, quotations, summaries, case backs and private Washington key. There are no separate drawing files for these questions.
- Verified the constitutional wording against the [Washington Constitution](https://leg.wa.gov/media/bciphbdi/statecon.pdf), [Massachusetts Constitution](https://malegislature.gov/Laws/Constitution), [Bill of Rights](https://www.archives.gov/founding-docs/bill-of-rights-transcript) and [Fourteenth Amendment](https://www.archives.gov/founding-docs/amendments-11-27).
- Checked the Washington worked version and the instructions for preparing another state's version. Unwritten local selections and their future keys cannot be verified here.
- Mechanical checks, timing and hand-off administration were outside this reader's assigned scope. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan and all eight pieces against the unit plan, course rules, relevant CSV rows and receiving pages. The three exit goals, assessment reservations and scheduled handbacks largely agree. The local master instructions lose a promised comparison, the opener omits required teacher guidance, and the final exit lacks its promised source credit. The section needs another contributor read after correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| key-state.md:18,23 and work-105.md:24-31 | FIRM | handoff | `u07-3.md:75` promises both the Washington summary and a distinct class-state summary. `d105.md:45` repeats that promise. The private master directs teachers to replace state entries in place and identifies only the first Washington search comparison as retained. Replacing the sole Washington speech entry leaves no Washington summary for the guided comparison or the Washington questions in `items.csv:1105,1107`. | Retain the Washington speech summary on every version. Add a separately labeled local summary and qualification when the state differs. Identify which state the independent fair claim uses, and match the local student page, adult key and exit to it. |
| opener.md:8-16 | FIRM | lost | `LESSON-DAY.md:32-34` assigns the opener the adult explanation, model rationale, error register in plain words and supplies. `u07-3.md:11,43-49,53` supplies that content. The opener gives copying and sorting directions but omits the distinction between federal incorporation and independent state authority, the limits of textual inference, why the sequence and paired texts are used, and the actual M, E and Z contrasts. | Add a short teacher explanation of the two legal routes and the difference between express language and interpretation. Explain the timeline and paired sources. Give the M, E and Z correction contrasts and their receiving days. Consolidate the recurring supplies and retained readings there. |
| e107.md:10-12 | FIRM | content | `u07-3.md:25,37` requires a real federal source note and source labels beside the invented state provision and editor. `frame.md:65-66` requires a rights line for each source. The exit paraphrases the Fourth Amendment without attribution or a rights line. The generic setting label does not establish the source of the federal statement. | Label the federal statement as a summary of the real Fourth Amendment. Add the credit “National Archives. Curio Class summary of public domain law.” Identify the state provision and editor as invented for practice. Use the existing U7-10 record. |
| key-state.md:12 | SOFT | key | The private Washington guide summarizes the independent state route and incorporation but leaves out the original federal restriction expressly required by `u07-3.md:27` and the complete generated key in `items.csv:1039`. A teacher consulting the shorter guide could overlook that component. | Add “The First Amendment originally restricted federal action” to the Washington E105 guidance. |
| work-107.md:32 and items.csv:1119 | SOFT | other | The printed log names maker, date, audience and purpose. The assigned search log asks for dates, makers, protected objects and identification of the summary. The reader has to reconcile two different sets of fields. | Give the search exercise its own matching headings for maker, date, protected objects and quotation or summary. Keep the general sourcing routine in the teacher explanation. |

Counts: 3 FIRM, 2 SOFT

Data fixes for the lead: none. The existing U7-10 source row supports the missing federal credit. Preserve the Washington practice rows when preparing the additional local summary.

For the layer above: none.

For the layers below: Day 105 loses the return of collected retrieval work and two planned instructional moves. Day 106 does not conduct the saved speech review. Day 107 has inconsistent repair routing, a missing question record and an incomplete home handoff into day 108. See the days report.

Checked / not checked:

- Read `lessons.txt` first, the complete section and unit plans, all eight pieces, relevant course rules and targeted ledger rows. Checked the reserved selections against packet Q.
- Traced the preparation counts, named sheets, private keys, state contents, saved claim, handbacks, alternate versions and assessment reservations.
- Both `dayshape.py report` commands produced no finding for this section. The unrelated plan finding concerns day 151.
- The full `lesson.py check` stopped because the sandbox had no usable temporary directory. The scoped `lesson_course.py` check with printing disabled returned zero failures for all eight pieces and three days. `frame.py check` returned zero failures.
- Print fit, external legal-source verification, independent question solving and detailed timing were outside this contributor assignment. No finding relies on memory or an outside factual claim.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:7.3": {"courses/civics-government-and-civic-life/u07-3/e105.md": "77d5516b70e77a53", "courses/civics-government-and-civic-life/u07-3/e106.md": "8b81e5b334f8608e", "courses/civics-government-and-civic-life/u07-3/e107.md": "33175724b107f13d", "courses/civics-government-and-civic-life/u07-3/key-state.md": "ce310f063c1c1eb3", "courses/civics-government-and-civic-life/u07-3/opener.md": "63425340bfb19d39", "courses/civics-government-and-civic-life/u07-3/work-105.md": "a239cea195277580", "courses/civics-government-and-civic-life/u07-3/work-106.md": "0356b64cfbd208eb", "courses/civics-government-and-civic-life/u07-3/work-107.md": "22dcd1fd3ab4de35", "docs/courses/civics-government-and-civic-life/u07-3.md": "ab11b2707c5a663d"}} -->
