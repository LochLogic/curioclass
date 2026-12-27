STATUS: FAIL
Line: days english-language-arts-grade-7 11-16

I read days 11 through 16 in order, the section plan and opener, the complete unit plan, the relevant course rules and data, and the referenced passages and neighboring hand-offs. Three FIRM findings prevent readiness for the final read. The short schedule loses required reading access, day 12 lacks the required caption work, and day 14 assigns more partner reading than its minutes allow. The assessment questions themselves have identifiable teaching and protected evidence.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d011.md:78-80, d012.md:80-82,92, d013.md:78 | FIRM | timing | The 40-minute route explicitly stops working without evening access. This breaks `scope-and-sequence.md:49,63,70,255` and `s01.md:69`. Day 11 spends 5 + 4 + 4 + 15 + 8 + 4 = 40 minutes, leaving 1,246 words of chapter 12 for home. Day 12 spends 5 + 3 + 3 + 15 + 8 + 6 = 40, leaving 2,275 words through 14.48 for home. Day 13 spends 5 + 2 + 7 + 15 + 5 + 6 = 40 and assumes both assignments are complete. The missing 3,521 words require 29 minutes 21 seconds even at 120 words per minute, or 50 minutes 18 seconds at 70. Referring the problem to the lead supplies no class route. Counted once at the first missing hand-off. | Rebudget the unit's existing supported reading blocks before day 15. Give the short no-home route dated class allocations covering all 1,246 and 2,275 words in sequence, with actual stopping places on both sides of each hand-off. Protect the assessment, repair, individual work and chapter 15 reading. Reconcile the section plan and all three pages before release. |
| d012.md:24,36-52,60 | FIRM | lost | `days.csv:13` requires students to cite text, captions and data. `s01.md:209,306` repeats that requirement. The sole supplied caption, `g7-u1-02.md:31-33`, must remain sealed for day 20 under `u01-4.md:25,106,131`. No released caption is cited in teaching or practice. The flow clause, forecast and Fort Goff figures cannot supply that missing evidence. | Preserve the day 20 hold. Add the separate Chinook caption from the [NOAA Fisheries feature](https://www.fisheries.noaa.gov/feature-story/building-network-restored-habitat-klamath-river-watershed) to the teaching excerpt, with its original credit and without the photograph. Have students connect the caption to A2 with a short located citation during the existing annotation interval. Update the source selection, practice row and home directions together. |
| d014.md:43-45,74,81 | FIRM | timing | `u01-4.md:161` and `days.csv:15` require four partner-rereading minutes with private feedback. The assigned 12.65 to 69 contains 132 words. Each partner gets one reading minute. Even at 120 words per minute, two readings require 132 seconds, plus 120 seconds of feedback = 252 seconds against 240, before switching. At the unit's 70-word planning allowance, the pair needs about 346 seconds. The 15 concurrent pairs do not shorten either reader's turn. This also makes the longest independent reading path vulnerable to exceeding the 400-word cap. | Assign the first reader 12.65 to 66 (70 words) and the second 12.67 to 69 (62 words). Give each one minute to read their portion and one minute of private feedback, switching within the interval. Use the same split at home. Retain the complete passage for the teacher's model and sign comparison. |
| d011.md:34-36,84 | SOFT | content | The planned day 11 contrast between a topic and a supported message (`s01.md:231`, `u01-4.md:85`) is implicit in the hint model. The explicit tradition contrast appears only conditionally on day 12. Earlier lessons already establish the distinction. | When entering the hint, contrast the topic “listeners” with the complete message already modeled. Briefly recall the earlier tradition example without interpreting the held passage. |
| d012.md:13-14,36,42,50-52 | SOFT | handoff | The materials name individual agency excerpts, but the print line displays the teaching excerpts and prints only A4 for students. The text explicitly directs copying the flow clause, while saving the dated forecast phrase is less clear. Day 13 expects that individual note. | Specify that every student copies the date and an A1 forecast phrase beside the flow clause, marks those notebook entries and saves them for days 13 and 20. Bound that reading within the stated 70-word review allowance. |
| d013.md:70-73 | SOFT | handoff | The home reading starts after 13.61, but the instruction to try the speaker question “at the calendar” refers to 13.38 to 40, already passed in evening reading. The relevant passage remains available. | Direct the parent to reopen 13.38 to 40 for the speaker question before continuing from 13.62. |
| d015.md:74 | SOFT | handoff | The routing instructions name fixed labels for viewpoint but omit reversed voices, which `s01.md:259` assigns to the same group. Day 16 explicitly handles error Z at line 42, so those readers still have a repair slot. | Add “or reversed voices (error Z)” to the viewpoint routing sentence. |

**Counts: 3 FIRM, 4 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 11 | 1 | 1 |
| 12 | 1 | 1 |
| 13 | 0 | 1 |
| 14 | 1 | 0 |
| 15 | 0 | 1 |
| 16 | 0 | 0 |

**Data fixes for the lead:**

- `items.csv`, `s01-P12-3` — retain the forecast question and add “Which salmon does the caption place in California? Cite the caption and the matching detail in A2.” Add the Chinook identification and both locations to `answer`, `steps` and the meeting sample. Extend `text_ref` to include the new teaching caption. Retain the existing error U example.
- `materials.csv`, `agency excerpts` — include the new teaching caption in the released portion. Retain the existing A4, B2 and C restrictions.
- `sources.csv`, `g7-u1-src01` — add the separately selected Chinook caption and its credit to the selection note. Update `ela-texts.csv`, `g7-u1-02`, for that selection and the resulting word count.
- No change to the six `days.csv` goals or the scored item stems is needed.

**For the layer above:**

- `u01-4.md:215` needs a complete 40-minute no-home schedule consistent with the unit's protected class-reading allocation. The present section guidance does not resolve the 3,521-word shortfall documented above. The lead must identify the receiving class blocks and reconcile earlier stopping places before the day pages can promise this route.
- `u01-4.md:106,130-132` and the teaching selection in `s01.md:281` need the additional nonreserved caption and its citation task. Keep B2 and the last sentence of B1 sealed for day 20.
- `u01-4.md:161` should specify the two short sign-reading portions so the four minutes have an executable interpretation.

**Checked / not checked:**

- Read the required plans, opener, six day files, relevant CSV rows, engine rules, lesson-day rules, unit-plan rules, course defaults, and applicable frame and scope provisions. Checked the incoming day 10 and receiving day 17 pages and later passage reservations.
- Both verbose `dayshape.py` reports found no fault in section 1.4 or days 11 through 16. Nine plan findings elsewhere in the course are outside this read. `frame.py check` returned zero failures.
- The original `lesson.py check` stopped because the sandbox provided no writable temporary directory. With browser printing disabled, the filtered check reported zero failures for all six day files, and `lesson_course.py` independently confirmed zero failures for the six days and opener. The full repository rerun had not finished at reporting time. Printed sides and slip fit remain unchecked.
- Verified the 26 section item references and the ten exit and assessment stems against the section plan. The printed role headings, minutes and `Show:` methods agree with the section blocks. The text days supply at least ten individual minutes, and day 16 supplies six independent revision minutes plus seven independent log minutes. Day 15 correctly uses the Check exception.
- Checked the actual passage lengths, normal and short schedules, individual conferences, assessment windows, return routes and marking. Day 15's five windows total 50 minutes. Its 30 packets at five minutes each require the stated 150 minutes. Day 16's response components total 15 minutes and the chapter reading block totals 25.
- Counted student pages and additional questions using `lesson.py`'s `words()`. Before additional independent passages and earlier work, the totals for days 11 through 16 are 132, 163, 145, 165, 193 and 141 words. Day 16's longest assigned repair selection adds 187 words, plus up to 60 reviewed words, totaling 388. Day 14's full partner passage and variable-length earlier notes need the tighter reading allocation above.
- Checked the following teaching and answer-access evidence individually.

| Question | Teaching evidence | Answer-access check |
|---|---|---|
| E11 | `d002.md:34`, `d005.md:36`, `d011.md:34,40-50` | Checked the earlier whistle, calendar and twins work against 11.50 to 69. The model does not supply Grandma's complication or its interpretation. |
| E12 | `d001.md:40-46`, `d012.md:36-44,50-52` | Checked A1 to A4, released B1 and 12.53 to 64. A4 supplies facts for extraction. The bounded inference and distinction from fictional knowledge remain the student's work. |
| E13 | `d003.md:34-42`, `d007.md:34-40`, `d013.md:38-50` | Checked the Len model, essay planning and both held passages. The model does not resolve the siblings' competing motives or the effect on the show. |
| E14 | `d012.md:52`, `d014.md:33-45` | Checked the saved sentence, replacement draft, sign model and 12.48 to 52. The passage supplies the necessary qualification. Students still have to revise their sentence and explain the choice. |
| 15.1 | `d001.md:38-46`, `d002.md:30,42` | Checked 3.24 to 33 and earlier recording examples. No supplied pair of evidence sets answers this question. |
| 15.2 | `d002.md:34-42,113`, `d010.md:35-47`, `d011.md:34-50` | Checked 4.45 to 47, 6.10 to 14 and 6.44 to 49. Earlier work teaches neutral reporting and theme development without completing the held comparison. |
| 15.3 | `d002.md:38-40`, `d005.md:40-48` | Checked 5.23 to 30 against the earlier view and towel-signal examples. The specific condition, choice and consequence remain unworked. |
| 15.4 | `d003.md:34-42`, `d007.md:34-40`, `d013.md:44-50` | Checked both kitchen accounts, 13.1 to 19 and 14.1 to 13. Neither the earlier examples nor the Len model supplies the comparison. |
| 15.5 | `d001.md:36-40`, `d002.md:42,48`, `d013.md:50`, `d014.md:49` | Checked the recurring river question and the clean packet. The student's preceding answers are authorized evidence. No completed synthesis is available. |
| E16 | `d001.md:40-46`, `d002.md:34-42`, `d003.md:34-42`, `d005.md:40-48`, `d011.md:34`, `d013.md:44`, `d016.md:37-48` | Checked all four cue routes against 10.59 to 73, including the earlier hold at `d010.md:47`. The private cue identifies a repair without supplying the new passage's answer. |

- Verified the Fort Goff measurements and 64 upstream nests against [NOAA Fisheries](https://www.fisheries.noaa.gov/feature-story/building-network-restored-habitat-klamath-river-watershed). The [USGS study](https://www.usgs.gov/centers/california-water-science-center/science/klamath-dam-removal-studies) flow wording matched the indexed source text, although the direct page did not open. Verified the fictional setting's background against the [Yurok Tribe](https://www.yuroktribe.org/post/there-will-be-no-salmon-at-the-59th-annual-klamath-salmon-festival), [Karuk Tribe](https://www.karuk.us/departments/natural-resources-dnr/watersheds) and [California Department of Fish and Wildlife](https://wildlife.ca.gov/News/Archive/recreational-ocean-in-river-salmon-fisheries-in-california-to-close-for-remainder-of-2023).
- Checked privacy, illness, financial hardship, Tribal attribution and classroom safety. No additional safety fault found. No instructional picture required a factual correction.
- No finding rests on outside facts recalled from memory. Timing calculations use the manuscript and the course's stated planning rates. Classroom performance and actual marking speed remain untested. This was a contributor page read, not a blind key certification.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:english-language-arts-grade-7:11": {"courses/english-language-arts-grade-7/u01-4/d011.md": "eee04de57b3b7cc9"}, "day:english-language-arts-grade-7:12": {"courses/english-language-arts-grade-7/u01-4/d012.md": "2b4547f45f196b7d"}, "day:english-language-arts-grade-7:13": {"courses/english-language-arts-grade-7/u01-4/d013.md": "2430e1b0d3462c8e"}, "day:english-language-arts-grade-7:14": {"courses/english-language-arts-grade-7/u01-4/d014.md": "7a490ffd4b788529"}, "day:english-language-arts-grade-7:15": {"courses/english-language-arts-grade-7/u01-4/d015.md": "209d4c0f04b467a7"}, "day:english-language-arts-grade-7:16": {"courses/english-language-arts-grade-7/u01-4/d016.md": "d4cf1abc4a5ed02e"}} -->
