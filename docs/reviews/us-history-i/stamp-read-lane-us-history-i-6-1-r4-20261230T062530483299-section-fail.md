STATUS: FAIL
Line: section us-history-i 6.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, all eleven supporting pieces, the unit plan, applicable course rules and relevant ledger rows. The ordinary schedule fits 50 minutes, and removing Partners saves five minutes without removing a repair or exit. The late-ticket schedule has one unresolved conflict over the time reserved for the core writing task.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-1.md:69-78, opener.md:26 | FIRM | timing | On days 98, 100 and 101, a late writer assigned to an independent repair owes two minutes of deferred recall, five minutes of repair and the thirteen minutes promised for the core claim. That requires 2 + 5 + 13 = 20 minutes in an 18-minute block. Only eleven minutes remain for the claim. Dropping the extension does not recover the missing two minutes. Both schedules retain this conflict. | On the late route, give the returning writer one minute for a brief independent recall and twelve minutes for the core claim, alongside the five-minute repair. Specify the abbreviated recall and the twelve-minute writing sequence in the plan, opener and affected days. This preserves thirteen minutes of independent work and twelve minutes on the main task. Keep the existing teacher marking windows. |
| u06-1.md:65, opener.md:12, materials.csv:239-257 | SOFT | other | The daily materials headers name scissors, a marker and a section opener. The unit's materials rows list the question board and private keys but omit those supplies and the opener. The numbered folders are named as storage. The advance family note also lacks a supply entry. The actual printed pieces exist. | Add a reusable Unit 6 teacher set row covering the board marker, scissors, opener and family-note master. Identify the numbered folders as one per student in the source-notes row. |
| u06-1.md:67-76, opener.md:24-26 | SOFT | one-adult | The full late-ticket route uses exactly 30 × 20 = 600 seconds on each day. The two seconds per desk already cover leaving the cue and moving. There is no allowance for finding a misplaced slip, answering a question or interrupting the circuit. | Specify that owed slips remain face down in a fixed position at each desk, that students expose the response when the teacher arrives and that the teacher completes each scheduled circuit before taking questions. Prepost the day 100 board question. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead:

- Add to `materials.csv` the row `Unit 6 teacher set,97,97 98 99 100 101,teacher file,room,"Board marker, scissors, section 6.1 opener and Reading history together master. Send the family note before day 97."`
- Append `One numbered folder per student.` to the note for `Unit 6 source notes`, row 254.
- No changes to `days.csv` or `handbacks.csv` are needed for the proposed timing correction.

For the layer above: none.

For the layers below: Correct the late-writer allocation on days 98, 100 and 101. The independent day findings below identify two stretches without sufficient student work and a separate scan overrun.

Checked / not checked:

- Checked the 50-minute and 45-minute routes, all repair branches, late-ticket circuits, preparation, marking, materials and classroom safety for thirty students and one adult.
- Checked that the 155-day route leaves these five days intact. The course specifies no once-a-week route.
- Verified the retained School access page on day 96, the five source sheets, student pages, exit rows, keys, record and family note.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course us-history-i` to establish the applicable minutes and independent-work floor.
- Mechanical gates, historical source verification, question quality and general handoff review were excluded by this reader's assignment. No outside sources or prior memory were used. Timing estimates are analytical and untested in a classroom.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all eleven non-day pieces, the unit plan and the relevant course and data rows. I checked the questions against their sources, including the alternative readings, and compared independently worked answers with the keys. The section needs revision before final read. The principal problems are a prediction supplied in an exit scenario, unsupported evidence claims and scoring requirements that exclude defensible answers.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-1.md:30`, `key.md:17`, `items.csv:763` | FIRM | key | X98 asks students to predict a change in an independent record. The scenario already says families stopped attending meetings. The key accepts a tenant log showing attendance fell. Students can repeat the stated outcome for the prediction. This breaks `lessons.txt:42,49`. | Preserve the organizer, threat and missed meetings. Ask students to predict **a further consequence beyond attendance** in a named independent record. Accept, for example, fewer joint rent proposals in separately kept tenants' minutes. Retain both exclusion mechanisms. |
| `key-practice.md:59`, `items.csv:836` | FIRM | content | P100-8 says enrollment rolls could establish who attended or registered. Registration does not establish attendance. This teaches the very inference the repair is supposed to correct. The [National Center for Education Statistics attendance guide](https://nces.ed.gov/pubs2017/NFES2017007.pdf#page=14) distinguishes registration from presence. | Replace the answer with “Dated enrollment rolls could show whether women registered after the rule changed. Attendance would require a separate record.” Require only evidence of enrollment. |
| `sources-99.md:16-17`, `sources.csv:502` | FIRM | content | The credit attributes both the wealth definition and the statement about earnings as a flow to U6-81. The [cited federal tax statistics glossary](https://www.irs.gov/statistics/soi-tax-stats-definitions-of-selected-terms-and-concepts-for-personal-wealth) defines net worth but does not supply the earnings and flow distinction. This breaks `lessons.txt:74`. The distinction itself is sound. | Keep U6-81 for net worth. Add the [Federal Reserve Bank of St. Louis explanation of income, saving and wealth](https://www.stlouisfed.org/publications/page-one-economics/2017/01/03/education-income-and-wealth) for the second sentence and credit both sources on the sheet. |
| `key-practice.md:27`, `sources-99.md:10`, `items.csv:787` | FIRM | key | P99-3 asks for the museum's book evidence. Its required scoring steps specify a book shortage. The sheet also documents used books from white schools. A student can construct a defensible conditional chain from that evidence, explicitly identifying possible outdated material as an inference, without claiming pupils had no books. The required starting point excludes that response. This breaks `lessons.txt:56,63`. | Require a documented book condition, either shortage or secondhand provision. Accept a justified chain from either, with the effects on preparation, employment, saving and the next generation's schooling marked as inferences. Retain the existing example. |
| `key-practice.md:31-33`, `items.csv:789-790` | FIRM | key | P100-2 asks for **a** contrast. The required steps specify smiling despite pain. The mask's apparent cheerfulness and deception also form a supported contrast in lines 21–23. P100-3 likewise requires concealed pain even though the question asks for a comparison of narrative choices. A comparison of Chesnutt's distancing attribution with Dunbar's first-person collective admission of concealment can meet the question without naming pain. `lessons.txt:56,63` requires credit for other supported reasons. | For P100-2 accept any supported contrast between outward appearance and concealed experience or intention. For P100-3 require an identified experience, a supported narrative choice in Chesnutt and a comparison with Dunbar's collective voice. Keep the existing readings as examples. |
| `key-practice.md:85-87`, `items.csv:842` | FIRM | key | The reserved P101-10 retry asks how many buyers supplied independent praise immediately after stating “one buyer's praise.” The requested count and its justification are already supplied together. This breaks `lessons.txt:37,49`. | Give four short catalog attributions with a shared identifiable origin, such as four entries quoting the same named purchaser and dated letter. Ask how many independent buyer responses they establish and which attribution detail establishes that count. |
| `key-practice.md:15`, `items.csv:781` | SOFT | key | P97-3 asks for a limit on turnout knowledge. The required steps name voting records, although `d097.md:63` makes specifying turnout records an extension. A response explaining that a law alone cannot establish how many people voted adequately states the limit. | Make the inability to establish actual participation the required limit. Move identification of particular turnout records to the optional evidence extension. |

**Counts:** 6 FIRM, 1 SOFT.

**Data fixes for the lead:**

- In `items.csv`, update `s06-X98` stem, answer, steps and samples with the further-consequence requirement. Update the matching `wrongs.csv` note.
- In `items.csv`, revise the required steps and corresponding answers and samples for `s06-P97-3`, `s06-P99-3`, `s06-P100-2`, `s06-P100-3` and `s06-P100-8` as specified above. Synchronize their `wrongs.csv` notes.
- Replace the stem and associated answer fields for `s06-P101-10` and its `wrongs.csv` note. Preserve its ID and day 102 reservation.
- Add `sources.csv` row `U6-99Income`, secondary, *Education, Income, and Wealth*, Federal Reserve Bank of St. Louis, January 3, 2017, [source](https://www.stlouisfed.org/publications/page-one-economics/2017/01/03/education-income-and-wealth), paraphrase only, grade 11, income as a flow and savings as a contribution to wealth, day 99, teach, checked 2026-12-29. Retain U6-81.

**For the layer above:** none. The unit's day 98 case requires the missed meetings and a test of the explanation. A further predicted consequence preserves both requirements.

**For the layers below:** Revise the day 97 mill retry, day 98 readiness and independent comparison tasks, day 100 agency retrieval and day 101 home teaching as detailed in the days report.

**Checked / not checked:**

- Checked the section's daily checks, anticipated errors, practice key, reserved repair cases, student materials, source notes, evidence record and question-bearing data rows.
- Checked the removal diagram and causal chain from their actual Markdown source. Checked the map against the [New Georgia Encyclopedia](https://www.georgiaencyclopedia.org/articles/history-archaeology/cherokee-removal) and [Cherokee Nation government](https://www.cherokee.gov/our-government/). The map provides the departure reference without supplying the explanation about government.
- Checked the [13th Amendment](https://www.archives.gov/historical-docs/13th-amendment), [14th Amendment](https://www.archives.gov/milestone-documents/14th-amendment), [15th Amendment](https://www.archives.gov/milestone-documents/15th-amendment), [Plessy](https://www.archives.gov/milestone-documents/plessy-v-ferguson), [Brown](https://www.archives.gov/milestone-documents/brown-v-board-of-education), [National Archives voting history](https://www.archives.gov/research/african-americans/vote) and [Library of Virginia poll-tax account](https://www.lva.virginia.gov/collections/educator-resources/dbva/items/show/338).
- Checked the [museum education account](https://www.abhmuseum.org/education-for-blacks-in-the-jim-crow-south/), [regional investigation](https://eji.org/reports/lynching-in-america/), [Hill testimony volume](https://archive.org/details/reportofjointsel05unit) and [readable testimony transcription](https://www.rootsandrecall.com/york-county-sc/files/2015/07/1477579757Elias_Hill_1871_Testimony.pdf). The testimony supports the date, demands and threat on the day 98 sheet.
- Checked [Fisk's history](https://www.fisk.edu/about/history/), [normal-school history](https://suny.buffalostate.edu/news/1871-2021-short-history-education-united-states), [20 USC 1060](https://www.law.cornell.edu/uscode/text/20/1060), [20 USC 1061](https://www.law.cornell.edu/uscode/text/20/1061), [Dunbar](https://scaexhibits.omeka.net/exhibits/show/pldunbar/lyrics-of-lowly-life) and [Chesnutt](https://nationalhumanitiescenter.org/pds/maai2/identity/text1/chesnuttyouth.pdf).
- Checked [Twain's chapter 31](https://www.gutenberg.org/files/76/76-h/76-h.htm), the [April 4 Hartford transcription](https://twainsgeography.com/node/16525/), [early reception account](https://firstamendment.mtsu.edu/article/adventures-of-huckleberry-finn/) and [2000 dispute](https://news.harvard.edu/gazette/story/2000/09/fight-over-huck-finn-continues-ed-school-professor-wages-battle-for-twain-classic/). The alternate Hartford transcription supports the printed paraphrase.
- No finding rests solely on memory. Proposed alternative answers and invented replacement cases are my judgments, untested with students.
- Mechanical checks, timing and handoff review were excluded by the assigned question-reader scope. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all eleven supporting pieces, the unit plan, the relevant course rules and data rows, and the adjoining handoffs. The section provides distinct cases and second tries for all seven exit error letters. Three discrepancies remain in the recorded handbacks, including the deferred removal retrieval. The receiving plan for section 6.2 also needs correction before day 102 is written.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-1.md:93`, `handbacks.csv:189`, `d096.md:86` | FIRM | handoff | Day 96 promises four warm-up minutes for a widespread readiness gap. The ledger specifies the first four. The section schedules four minutes followed by another three for feedback and the mill retry. Day 97 follows that seven-minute sequence. The feedback and retry are part of the promised repair. | Separate the opening from the repair. Use minutes 1–3 for distribution, both comments, the reminder and recall. Use minutes 4–7 for academy, apprenticeship, feedback and mill, divided 1 + 1 + 0.5 + 1.5. Keep minute 8 for enforcement. Update the ledger and day 97 together. Preserve the existing few-misses route. |
| `handbacks.csv:192,194,197`, `u06-1.md:43,49-55,135,154` | FIRM | handoff | The structured minutes omit required turns. X98 has five warm-up minutes plus two independent prediction minutes. X99 has separate five-minute A and C turns during independent work, but its independent row records five. X101 likewise requires separate five-minute I and E turns, but records five. The notes describe the additional work, while `plan.py:665-675,712-718` totals only the minutes cells. | Record the two-minute prediction group separately. Record ten independent minutes for X99 and ten for X101, retaining the two distinct five-minute turns, their letters and their alternate placements in the notes. Keep one priority per student. |
| `u06-1.md:45,93,193`, `materials.csv:240`, `handbacks.csv:189-198` | FIRM | handoff | The marked removal explanations and map have an explicit return and correction on 102. The materials row records use on 97, 102 and 104, but no handback row sends the marked work from 97 to 102. The recorded day 102 handback covers only X101. A teacher following the handback ledger misses the map and the conditional retrieval. | Add the 97-to-102 map handback with its five-minute correction and the additional three-minute deferred route. Identify `s06-P97-1`, the retained sheet, the governing nation and the subsequent use on 104. |
| `opener.md:28`, `key-practice.md:41-67` | SOFT | handoff | The opener directs teachers to the practice key for first-attempt feedback. That piece omits several first cases, including P100-4, P100-6, P101-4 and P101-5. The generated daily keys contain their answers, so the feedback remains available. | Add the missing first-case answers to the section practice key or explicitly direct teachers to the generated daily key for those cases. |
| `sources.csv:509,515`, `sources-100.md:10-11`, `d099.md:31,38` | SOFT | other | The Hill testimony is reused on 99, but its unit source row lists only 98. The congressional opportunity finding is printed for students on 100, while its source row calls it background. The materials and actual readings make the intended uses recoverable. | Add 99 to the Hill row and classify the printed opportunity finding as teach. |

**Counts: 3 FIRM, 2 SOFT.**

**Data fixes for the lead:**

- `handbacks.csv:189` — retain four minutes and change the widespread R1 repair window to warm-up minutes 4–7, following the three-minute opening.
- `handbacks.csv:192` — retain the five-minute Q row. Add `98,99,s06-X98,On your own,2,,Weak prediction group in minutes 4 to 5 or 9 to 10 with late tickets`.
- `handbacks.csv:194` — change `minutes` from `5` to `10`. Preserve the A and C turns and their late-ticket schedule.
- `handbacks.csv:197` — change `minutes` from `5` to `10`. Preserve the I and E turns and their respective case IDs.
- Add `97,102,s06-P97-1,Warm-up,5,,Return Rules and participation and repair the boundary and governing nation before the treaty. If deferred use the preceding three minutes for retrieval. Retain for 104.`
- `sources.csv:509` — change `U6-98Hill.days` to `98 99`.
- `sources.csv:515` — change `U6-100Access.use` to `teach`.

**For the layer above:** none.

**For the layers below:**

- Days 97–101 need the corrections identified in the days report.
- `u06-2.md:78,80,94,97` needs to receive the day 97 and 101 commitments explicitly. Its day 102 warm-up assumes existing removal marks even when retrieval was deferred. Its widespread-error branches move a repair into Teach, contrary to the two independent turns promised by `d101.md:102` and `handbacks.csv:197`. Preserve the deferred three-minute retrieval, the five-minute boundary correction and the independent I and E turns. State how an owed X101 is completed before feedback on the deferred route. Carry unresolved letters to 103 as promised.

**Checked / not checked:**

- Read the required kit, planning and lesson rules, section plan, unit plan, relevant frame and scope lines, defaults, pieces and matching ledger rows.
- Traced the five goals, practice sequences, supporting questions, source sheets, assessment reservations, error letters, retries, retained papers and short-day cuts.
- Both day-shape reports completed. Their eight reported exceptions concern earlier sections, with none in 6.1.
- The ordinary lesson check could not create a temporary print file. The text-only rerun reported zero failures for all eleven pieces and five days. Its repository-wide exit was 1. The fallback frame check reported zero failures.
- Checked the receiving section plan and available pieces. Day 102 itself is unwritten. Print rendering and independent historical source verification were outside this promises-only read. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:us-history-i:6.1": {"courses/us-history-i/u06-1/family.md": "90cb717cd3f6a6e5", "courses/us-history-i/u06-1/key-practice.md": "64dfa1c1eb5461a7", "courses/us-history-i/u06-1/key.md": "6cd24f7faf538008", "courses/us-history-i/u06-1/notes.md": "2b581d6cdfe6e7ce", "courses/us-history-i/u06-1/opener.md": "618be1e4fab172c6", "courses/us-history-i/u06-1/record.md": "0bb18e803b52cdab", "courses/us-history-i/u06-1/sources-100.md": "712db4e8f636b363", "courses/us-history-i/u06-1/sources-101.md": "b56ca8c92ed43093", "courses/us-history-i/u06-1/sources-97.md": "a96d353a67278a3f", "courses/us-history-i/u06-1/sources-98.md": "9d0db2c9b613496f", "courses/us-history-i/u06-1/sources-99.md": "b4d463156b8f226c", "docs/courses/us-history-i/u06-1.md": "fd9dffa62004ca58"}} -->
