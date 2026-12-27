STATUS: FAIL  
Line: days us-history-i 26-27

I read both day files in order, including their teacher, student and home versions, all fourteen associated practice and exit rows, the wrong-answer rows, linked pieces and relevant incoming and outgoing handoffs. Both days run the sources engine in substance and offer fresh exit situations. Day 26 has one required practice question outside the item ledger. Day 27 has no separate FIRM beyond the shared makeup fault counted in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d026.md:75–77 | FIRM | lost | The required weather comparison asks students to record what the televised map lets viewers locate. Neither the announcement nor that response has an item row. The day 26 practice rows end at `s02-P26-7`, the parks bulletin. This breaks LESSON-DAY.md:54–56,291–294 and lessons.txt:8, which require every student question to have its own row. | Add `s02-P26-8` as specified below. Reference it in Partners in place of the untracked question. Keep the existing two minutes for simultaneous exchanges and three for written checking. |
| d026.md:39–41,96; sources-26.md:32 | SOFT | key | The log says “Open at noon.” The example answer and home guidance describe a noon opening. Being open at noon establishes that the dock was not closed all day, but does not independently establish when it opened. The distinction matters in a lesson about evidentiary limits. | Change the log to “Opened at noon today.” Alternatively, keep the log and change the example answer and home guidance to “The dock was open at noon.” Accept either supported explanation of the conflict. |
| d026.md:63–73,124 | SOFT | other | The teacher permits a short supported sentence for the press repair group. The student page directs everyone to write a paragraph. The most occupied group has only 15 − 10 = 5 minutes left for its timeline, access explanation and current-report checks. The teacher's accommodation makes the work feasible, but students have conflicting directions. | Replace the paragraph direction with “Explain the change and one remaining barrier. If you had a retry, one supported sentence is enough. Otherwise write a paragraph.” |
| d027.md:32–34,76 | SOFT | other | The paper-only route reads the theater handbill aloud but asks every student to mark its wording. The handbill is absent from both the survey and student page. Students can reproduce a clue in their notebooks, but the instructions do not tell them to do so. | Add “Without a display, have everyone jot the audience clue in the notebook and underline it.” Scan those marks before proceeding. |
| d027.md:50–54 | SOFT | engine | The teacher is told to scan “both dates,” although the two panels contain three dates. The correction itself correctly names three. The intended separation between the periods is clear. | Say “Scan all three dates on every sheet. Check that 1787 is separated from 1827 and 1847.” |

**Counts:** 1 FIRM, 4 SOFT.

- Day 26: 1 FIRM, 2 SOFT.
- Day 27: 0 FIRM, 2 SOFT.
- The shared makeup fault is counted once in the section report.

**Data fixes for the lead:**

- Add `items.csv` row `s02-P26-8`, stretch `2`, unit `2.2`, day `26`, check `practice`, n `8`, code `MA.NML.T2.1`, part `whole`, judged `teacher`, skill `us1-press-history`. Leave the computation, figure and source fields empty for this invented, teacher-judged example.
  - **Stem:** “An invented radio announcement says ‘Rain near the river.’ A televised map shades the west bank. What can viewers locate more precisely? Explain what the picture adds.”
  - **Answer:** “The map locates the rain on the west bank. The spoken announcement identifies only the vicinity of the river.”
  - **Steps:** “identifies the west bank | distinguishes the map's location detail from the spoken report”
  - **Samples:** “The map identifies the west bank, while the announcement gives no bank. | Both announcements name the west bank.”
- Add `wrongs.csv` row for `s02-P26-8`, shown `Both announcements name the west bank.`, error `x`, with the computation and value empty.
- If retaining the original dock log, change `s02-P26-3` answer and meeting sample to “The right to publish protects expression. It does not establish accuracy. The log reports that the dock was open at noon.” Change its second look-for to “identifies the log's report that the dock was open at noon”.

**For the layer above:** The section-level makeup schedule needs the change reported above. No additional unit-plan change is necessary for these two days.

**Checked / not checked:**

- **Day 26 engine.** I1 at lines 31–41 retrieves sponsorship, treaty sequence and press freedom. I2 at lines 53–59 requires a page mark, inspection of every band and correction of reversed chronology. I3 at lines 61–73 provides independent source work and identifies the repair groups. I4 at lines 79–83 and 108–110 collects every exit and routes the returned work to day 27.
- **Day 27 engine.** I1 at lines 30–38 retrieves audience and checks coexistence. I2 at lines 48–54 requires marks and an individual scan with a correction. I3 at lines 56–62 provides both surveys to every writer and names the five-minute repair group. I4 at lines 68–72 and 97–99 routes the reception issue to day 28. The receiving page at `d028.md:32–54` returns the tickets, addresses error F, confirms the case choice and takes up the saved question proposals.
- **Day 26 timing.** 10 + 8 + 7 + 15 + 5 + 5 = 50 minutes. Dropping Partners leaves 45. The press repair costs 5 + 3 + 2 = 10 minutes. On the class-model branch its model moves to Warm-up, allowing the five-minute treaty correction in independent minutes 6–10. The two repairs do not occupy the same slot. The two-minute readiness scan is tight at 120 ÷ 30 = 4 seconds per writer before writing time, but simultaneous writing and scanning are possible. Marking costs 30 × 18 + 30 × 12 = 900 seconds, or 15 minutes.
- **Day 27 timing.** 8 + 7 + 8 + 17 + 5 + 5 = 50 minutes. Dropping Partners leaves 45. Fifteen simultaneous pairs need two minutes for both turns and three for checking. The choice inspection allows 600 ÷ 30 = 20 seconds per student. Marking costs 30 × 18 = 540 seconds, or nine minutes. Both home routes total 35 minutes.
- **Reading load.** Using `lesson.words()`, the day 26 student page, source sheet and remaining distinct current-day item stems total approximately 444 words before excluding material explicitly read aloud. Day 27 totals approximately 335. Both fit 450 for the new materials. The reports do not require a complete independent rereading of returned ticket stems.
- **Readiness item 3 and P26-3/P26-4.** The legal protection and independent-evidence distinction is taught at `d021.md:37–47` and `d004.md:36`. Day 26 models it at lines 43–45 and rehearses it at lines 63–67. I checked the dock notice, log, concert stem, student directions and home wording. The concert retry changes the event and requires an independent check. The separate retry result and folded return are preserved.
- **X26, change and persistence.** The printing mechanism is taught at `d026.md:49–51`, signal transmission at line 55 and the chronology and access conditions at `sources-26.md:22–26`. I checked the title, ship example, access account, current bulletin, student page and home route. None supplies the complete answer to the overnight newspaper case. The [media history account](https://courses.lumenlearning.com/suny-massmedia/chapter/1-3-the-evolution-of-media/), [telegraph history](https://www.americanyawp.com/text/08-the-market-revolution/), [network publishing account](https://courses.lumenlearning.com/suny-massmedia/chapter/11-3-social-media-and-web-2-0/), [First Amendment transcript](https://www.archives.gov/founding-docs/bill-of-rights-transcript) and [Puyallup Tribe's account](https://www.puyalluptribe-nsn.gov/news/reflecting-on-50-years-since-the-boldt-decision/) support the relevant distinctions.
- **X27(a), framing a question.** `d027.md:42–46` models interpreting paired notices and drafting a public-voice question. Lines 50–62 apply the comparison to the two investigations. I checked both notices, both survey panels, the question-board directions and the student and home pages. The policy-and-subscriber pair remains fresh.
- **X27(b), limiting reception claims.** `d027.md:46` distinguishes requests from actual responses. `sources-27.md:14,18` supplies the limits of representation and the meaning of reception. The [Buffalo State Archives account](https://library.buffalostate.edu/archives/mfc/freedoms_journal) supports the newspaper's founding, coverage and opposition to slavery and racial bias. The case-specific inference about one subscriber's evidence is not supplied in advance.
- **Safety and access.** Private responses, written exchanges, anti-Black exclusion notice and non-disclosure safeguards are present. No hazardous activity or compulsory personal disclosure was found.
- **Mechanical checks.** Neither verbose dayshape report named either day. The text-only lesson checks returned zero failures for both. The notes about 21 refer to the kit number. The sandbox prevented rendered print checks. No classroom timing was observed and no historical verdict relies solely on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:us-history-i:26": {"courses/us-history-i/u02-2/d026.md": "a2baca96c8fc4bda"}, "day:us-history-i:27": {"courses/us-history-i/u02-2/d027.md": "447acce6d4aeb2c7"}} -->
