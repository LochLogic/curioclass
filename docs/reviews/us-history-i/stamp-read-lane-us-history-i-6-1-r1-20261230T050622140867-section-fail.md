STATUS: FAIL
Line: section us-history-i 6.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all eleven supporting pieces, the five day pages, the unit plan and the relevant course rules and data rows. The ordinary schedule totals 50 minutes and the shortened schedule totals 45. The section needs a repair to the work assigned outside the teacher's group when a second repair moves into Teach. The problem affects both schedules.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/us-history-i/u06-1.md:63,96-99,134-137` | FIRM | one-adult | The plan moves a smaller group into Teach when another error needs the whole class during independent work. On day 98, `d098.md:43,59` gives the other students four minutes to read the quiet summary. `sources-98.md:16` has 67 words. Even allowing 67 seconds to read and 30 seconds to locate and reread a detail leaves 240 − 97 = 143 seconds without work. On day 100, `d100.md:42` gives them five minutes to read Fisk and trace the money. `sources-100.md:10` has 39 words. Allowing 39 seconds to read and 90 to trace both uses leaves 300 − 129 = 171 seconds. The teacher is committed to the smaller group throughout. Dropping Partners changes neither gap. | Specify parallel work in the plan and both days. On 98 give one minute to read, two to enter maker, date and target for each account on the existing organizer, and one to write a difference in reach. On 100 give one minute to read, two to illustrate both uses of the funds in notes and two to identify a supported effect and one outcome the account cannot establish. Check those notes during the following model. |
| `docs/courses/us-history-i/u06-1.md:61`; `courses/us-history-i/u06-1/opener.md:22` | SOFT | timing | A makeup ends exactly when the five-minute warm-up repair begins. The teacher still needs to read the new response, select a priority and supply a cue. Ten makeups at the plan's 18 seconds each take 180 seconds. The plan does not identify a common window for that work. Later independent writing can accommodate some of it, but a newly identified warm-up error needs an earlier decision. | Give the first part of the repair an independent written attempt. Specify when the teacher reads new slips, supplies cues and places late arrivals in the appropriate retry. Include a route for a newly identified warm-up error when its group has already met. |
| `docs/courses/us-history-i/u06-1.md:77,176`; `courses/us-history-i/u06-1/sources-97.md:12` | SOFT | other | The plan names a supplied unit 3 map and a fresh key. The available reading contains a directional strip and explanation. The materials record names the removal key but does not identify a separate map. The strip permits the day's actual marking activity. | Identify the printed strip as the supplied directional representation throughout the section plan and materials record, or supply and register the promised map with its key. |
| `courses/us-history-i/u06-1/opener.md:12`; `data/plans/us-history-i/materials.csv:239-244,253-257` | SOFT | other | The regular student papers exist. The unit 6 materials rows do not explicitly account for the teacher's scissors, marker, opener, family master or recording equipment offered as an accommodation. Day 99 also requires a retained teacher copy of the day 98 reading that appears in its preparation paragraph and CSV note but not its materials header. The ordinary paper route remains possible. | Register the common teacher supplies and family note, identify the optional recording arrangement, and add the retained reading to the day 99 materials header and dependencies. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead:

- Add `Unit 6 teacher supplies,97,97 98 99 100 101,teacher file,room,"Section 6.1 opener, scissors, marker, source masters and optional private recording equipment."`
- Add `Unit 6 family note,96,96,home,student,"Reading history together. Supply before day 97, directly to students eighteen or older where applicable."`
- In `materials.csv`, amend `Rules and participation` to identify the embedded removal strip and its retention for day 102. Include 102 in `used_days` if this same physical sheet is returned then.

For the layer above: none.

For the layers below: The day pages need the parallel work specified above. Additional day-specific timing findings appear in the days report.

Checked / not checked:

- Checked the shared schedules, simultaneous groups, overlapping needs, paper quantities, preparation, hand-backs and written marking for 30 students.
- Confirmed the course shape using `python -X utf8 -B scripts/dayshape.py shape --course us-history-i`. The individual-work floor is 13 minutes.
- Checked the existence of the day 96 School access page, section readings, organizers, keys, record and exit item rows.
- The narrowed assignment excludes mechanical reports, historical-source verification, question quality and general hand-off review. No outside sources were needed. Timing estimates are desk calculations, untested in class.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all eleven non-day pieces, the unit plan and the relevant course and source records. The section is not ready for final reading. Two historical statements exceed their cited sources. The underlying teaching can be preserved with more precise attribution. The practice key also needs clearer provision for valid alternative readings.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| sources-100.md:10, d100.md:44,102 | FIRM | content | U6-02 documents [Fisk’s history](https://www.fisk.edu/about/history/), including student fundraising and institutional survival. It does not establish the founding mission of historically Black colleges generally. U6-80 is a [Buffalo State university history](https://suny.buffalostate.edu/news/1871-2021-short-history-education-united-states) explaining normal schools, incorrectly called federal education history in the credit. This breaks lessons.txt:74. | Retain the Fisk example. Attribute the broader claim about educational opportunity and institutional mission separately to [20 USC 1060](https://www.law.cornell.edu/uscode/text/20/1060) and [20 USC 1061](https://www.law.cornell.edu/uscode/text/20/1061). Credit Buffalo State for the normal-school definition. |
| sources-101.md:26 | FIRM | content | U6-49, the [First Amendment Encyclopedia](https://firstamendment.mtsu.edu/article/adventures-of-huckleberry-finn/), establishes Concord’s rejection and describes objections to coarseness. Its specific example about personal manners belongs to a different library two decades later. The sheet assigns the combined grounds to Concord without a corresponding record. This breaks lessons.txt:74. | Write “The Concord library rejected the novel. Critics objected to its coarseness.” If retaining more specific grounds, use the [contemporary account reproduced in the teaching guide](https://www.pbs.org/wgbh/cultureshock/teachers/huck/aboutbook.html) and identify objections to dialect, grammar and morality. |
| key-practice.md:31, items.csv:789 | SOFT | key | P100-2 asks for a contrast in the speaker’s voice. The key gives only smiling through pain. A reader can also contrast the apparent cheer of the mask with its deception, supported by the opening line. | Add “Accept another contrast supported by the speaker’s words, including apparent cheer and deception.” Alternatively ask specifically for the contrast between outward expression and inner feeling. |
| sources-98.md:18-22 | SOFT | content | The organizer asks for maker and date. The study gives the period investigated, while Hill’s account gives a testimony date. The study’s publication date is absent. A careful student could reasonably leave its date blank. | Change the heading to “Maker and date or period covered.” Keep the distinction between the investigation’s coverage and the date of testimony. |
| sources-100.md:15, sources-101.md:18 | SOFT | content | The internal omission marks replace punctuation where the originals contain no intervening words. See [Dunbar’s text](https://scaexhibits.omeka.net/exhibits/show/pldunbar/lyrics-of-lowly-life) and [Twain’s chapter 31](https://www.gutenberg.org/files/76/76-h/76-h.htm). Readers could infer that substantive material was removed at those points. | Use a line break after “eyes” and a full stop before the final action in the Twain selection, identifying normalized punctuation in the credit. Retain omission marks where words really were removed. |

Counts: 2 FIRM, 3 SOFT.

Data fixes for the lead:

- Add day 100 background rows `U6-100Mission` and `U6-100Access` in `sources.csv`, citing 20 USC 1061(2) and 1060(1), respectively, with the links above, public-domain statutory text, the checked date and the precise claims supported.
- Keep U6-49 if the Concord sentence is narrowed as proposed. Otherwise add a separate day 101 source row for the contemporary account.
- In `items.csv`, `s06-P100-2`, add the alternative-answer instruction to `steps`.

For the layer above: none.

For the layers below: Days 98 and 99 need their full exit questions restored. The day-level report also identifies practice and repair questions with answer exposure or mismatched scoring requirements.

Checked / not checked:

- Read `u06-1.md`, `s06.md`, the opener, family note, record, notes, both keys, all five source sheets, relevant course rules and targeted CSV rows.
- Checked the historical claims against the [National Archives voting history](https://www.archives.gov/research/african-americans/vote), [Cherokee removal account](https://www.georgiaencyclopedia.org/articles/history-archaeology/cherokee-removal), [Virginia voting record](https://www.lva.virginia.gov/collections/educator-resources/dbva/items/show/338), [Plessy](https://www.archives.gov/milestone-documents/plessy-v-ferguson), [Brown](https://www.archives.gov/milestone-documents/brown-v-board-of-education), [museum education account](https://www.abhmuseum.org/education-for-blacks-in-the-jim-crow-south/), [racial terror investigation](https://eji.org/reports/lynching-in-america/) and [wealth definition](https://www.irs.gov/statistics/soi-tax-stats-definitions-of-selected-terms-and-concepts-for-personal-wealth).
- Checked the [Chesnutt selection](https://nationalhumanitiescenter.org/pds/maai2/identity/text1/chesnuttyouth.pdf), [Hartford editorial transcription](https://twainsgeography.com/node/16525/) and [2000 reception account](https://news.harvard.edu/gazette/story/2000/09/fight-over-huck-finn-continues-ed-school-professor-wages-battle-for-twain-classic/), alongside the literary sources above.
- The [Hill testimony volume](https://archive.org/details/reportofjointsel05unit) opened, but its page-level text search failed. I checked the course’s day 86 transcription and the [independent historical transcription](https://www.digitalhistory.uh.edu/disp_textbook_print.cfm?psid=513&smtid=3) available in search results. The precise page reference remains independently unconfirmed.
- No historical finding rests solely on memory. The section’s anticipated student errors remain predictions.
- Mechanical checks, timing and handoffs were excluded by the narrowed assignment. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all eleven pieces, the unit plan, the applicable course rules and the relevant data rows. I traced the incoming work from day 96 and the outgoing work into section 6.2. The section covers both assigned standards and preserves the assessment cases, but its repair arrangements and removal-map handoff need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-1.md:63,134-135 | FIRM | handoff | The plan transfers repairs into Teach when groups compete. This includes the day 98 readiness repair and the day 100 access repair. UNIT-PLAN.md:109-113 and LESSON-DAY.md:156-158 protect the worked example from repairs. The general instruction at line 41 also sends small groups to independent work, while the day 100 and 101 pages coach small B and D groups during the warm-up. | Replace the conflicting routing instructions with one schedule. On 98 keep readiness in the warm-up or its separate independent slot. On 100 retain B in the warm-up and separate A and C during independent work. On 101 retain D in the warm-up and E during independent work. Give the largest group direct coaching and the others their individual written correction and distinct retry. Preserve the full teaching models and revise the associated day pages and handback notes together. |
| u06-1.md:41-51 | FIRM | handoff | The initial repairs have destinations, but students who fail those repairs have no guaranteed second place. The repeat A and E entries depend on a new exit showing the error again. Q, B, C, D and I have no corresponding repeat route. The assessment groups on 109 depend on the assessment result. This breaks the second-try requirement in lessons.txt:26. | Add a contingency to each named repair for a failed first attempt, with a separate fresh application and counted minutes. Specify the receiving day for any unresolved work carried beyond that repair. Record unresolved letters separately from the new exit priority. Carry the I and E contingency into the day 102 instructions. |
| u06-1.md:77,176; sources-97.md:12; notes.md:21-25 | FIRM | handoff | The plan promises the earlier removal map and a fresh key. The supplied strip explicitly shows direction only. It names no governing boundary to mark. The source-notes sheet contains no removal key, although materials.csv:254 assigns it one. The actual marked sheet is listed for day 97 alone in materials.csv:240. Section 6.2 requires the marks on 102 and the same removal key on 104 (u06-2.md:94,134 and sources-104.md:10). | Supply a keyed, described Cherokee homeland and removal map with a labeled boundary and governing nation on the day 97 reading. Name that reading as the retained paper on 97, 102 and 104. Put the marks in the numbered folder and correct both materials rows. Add the unit plan's deferred retrieval branch from s06.md:51 for a warm-up occupied by Gap 1. |
| sources-97.md:14-26; sources-98.md:12-16; sources-99.md:10-12; sources-100.md:10-28; sources-101.md:10-30 | FIRM | lost | LESSON-DAY.md:441-445 requires a rights line under each source. The pieces give attribution or a general credit header, but none supplies the individual rights lines. The corresponding records already exist in sources.csv. | Add a short rights line under each selection, distinguishing public-domain original text from Curio Class paraphrases of copyrighted accounts. Use the existing source records and preserve the recorded restrictions on modern editorial material. |
| u06-1.md:165-168 | SOFT | other | The four entries for days 98 to 101 differ from hard-to-see.csv:94-97. They remain broadly equivalent, but the plan labels them for data entry and the brief requires matching copies. | Synchronize the four idea and note cells with the section plan. |

**Counts: 4 FIRM, 1 SOFT.**

**Data fixes for the lead:**

- `materials.csv:240`, `Rules and participation`: change `used_days` to `97 102 104`. Add the retained removal map and marks to the note.
- `materials.csv:254`, `Unit 6 source notes`: remove the attribution of the removal key to this sheet once it is assigned to the retained day 97 reading.
- `handbacks.csv:190,193-197`: synchronize the conditional routing notes with the corrected repair schedule. Keep the destinations and distinct five-minute A/C and I/E turns explicit. Remove the instructions to take time from Teach.
- `hard-to-see.csv:94-97`: copy the corresponding idea and note text from `u06-1.md:165-168`.

**For the layer above:** None. The unit plan already supplies the missing map requirement, the conditional retrieval move and the protection for worked examples.

**For the layers below:** The days report identifies the additional faults in exit wording, readiness follow-through, the economic explanation, home materials and student supports. Day 102 must receive the retained map and both exit routes from day 101.

**Checked / not checked:**

- Read the kit lessons, required engine and day rules, unit and section plans, all section pieces, applicable frame and scope lines, and relevant course ledger rows.
- Traced all five daily plans, the two incoming readiness items, the nine exit-error routes, the question-board routine, repeated practice, assessment preparation, paper retention and the alternative paths.
- Both verbose day-shape reports completed without a finding for this section. `frame.py check us-history-i` reported zero failures.
- The full lesson check encountered a sandbox temporary-directory error. The course-specific check with printing disabled found zero failures in the five days and eleven pieces. The additional repository-wide nonprinting run had not finished at reporting time.
- Checked source-record correspondence. No independent historical-source investigation was required for this allocation. No finding rests on outside recollection. The plan's anticipated errors and timing estimates remain marked as untested.
- Day 102 has a plan and pieces but no day file. Its actual classroom return remains unverified.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:us-history-i:6.1": {"courses/us-history-i/u06-1/family.md": "90cb717cd3f6a6e5", "courses/us-history-i/u06-1/key-practice.md": "6645963bf9779ff2", "courses/us-history-i/u06-1/key.md": "6cd24f7faf538008", "courses/us-history-i/u06-1/notes.md": "2b581d6cdfe6e7ce", "courses/us-history-i/u06-1/opener.md": "249b3ca6d4908179", "courses/us-history-i/u06-1/record.md": "ac48a2c644750fc5", "courses/us-history-i/u06-1/sources-100.md": "013c59dc90b46202", "courses/us-history-i/u06-1/sources-101.md": "0bd49f3fab6da29e", "courses/us-history-i/u06-1/sources-97.md": "385d74894661987e", "courses/us-history-i/u06-1/sources-98.md": "da7c8e92202da1b6", "courses/us-history-i/u06-1/sources-99.md": "1cbee5370ac6a1a9", "docs/courses/us-history-i/u06-1.md": "a93f77c0c0538087"}} -->
