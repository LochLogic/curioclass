STATUS: FAIL  
Line: days us-history-i 108

I read Day 108 in full against the unit plan, section plan, all 15 section pieces, relevant course rules, ledger rows and surrounding teaching and handback pages. The assessment covers all three standards, uses reserved evidence and follows the Check engine. One mechanical failure prevents advancement to Claude’s final read. The receiving day returns the correct papers but lacks the wording required by the handback check. Two smaller issues concern scoring consistency and directions for the citizenship grid.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/us-history-i/u06-2/d108.md:84`, receiving `d109.md:37` | FIRM | mechanical | `lesson.py` lines 541–549 fails all five teacher-judged items because the receiving page says “day 108 questions, Evidence and marked responses.” `LESSON-DAY.md:357–360` requires the receiving page to name day 108’s assessment or items. The actual return is scheduled correctly. | In `d109.md:37`, replace “day 108 questions, Evidence and marked responses” with “day 108 assessment questions, Evidence and marked responses.” This satisfies the checker without changing the return or its minutes. |
| `courses/us-history-i/u06-2/d108.md:78–80` | SOFT | key | The day directs teachers to the section key, whose E2, E3 and E4 examples at `key.md:31–35` omit or leave implicit the explicit Twain synthesis, consequence of missing ratification and birth-allegiance reasoning required by `items.csv:775–777`. The day itself supplies all three requirements, so a teacher following the complete directions can score correctly. | At line 78 direct teachers to use the generated Day 108 key and its full item criteria for scoring. Retain the three reminders at line 80. |
| `courses/us-history-i/u06-2/d108.md:41,49,80,112–120` | SOFT | content | The printed instruction “Explain every cell” can lead students to repeat the same three general rules across all rows. The scoring directions allow one explicitly shared rule, but students hear only that longer notes can be numbered. This matters most in the ten-minute comparison. | During the existing explanation of where to write, say “You may write a rule once on lined paper and put its number in every cell it covers.” Give the same direction at home. |

Counts: 1 FIRM, 2 SOFT.  
Day 108: 1 FIRM, 2 SOFT.

Data fixes for the lead: none.

For the layer above: none.

Checked / not checked:

- **Mechanical checks.** Both verbose `dayshape.py` reports completed with no finding for section 6.2 or Day 108. All eight flagged days and plan entries belong to unit 5. `frame.py check us-history-i` returned zero failures.
- **Sandbox limitation.** The full filtered `lesson.py check` stopped because no writable temporary directory was available. Running its read-only day, piece and additional gate functions directly across section 6.2 reproduced the single FIRM above. The course plan check returned no relevant failure. Printed pagination remains unverified.
- **Engine and handoffs.** `ENGINES.md:107` exempts Check days from retrieval, `Show:` and a separate exit ticket. Day 108 provides setup, independent assessment and collection. Day 107 lines 96–98 and `handbacks.csv:204` agree on the private process cue. Day 109 lines 31–63 receive the assessment, assign groups, preserve outstanding corrections and provide a parallel retry. The mechanical wording failure is counted once.
- **Timing.** Opening actions total 60 + 20 + 60 + 100 + 60 = 300 seconds. Prepared row sets permit simultaneous distribution and labeling. The five independent allocations total 8 + 10 + 6 + 10 + 11 = 45 minutes, including six minutes for reading. The estimated 250 written words across 39 remaining minutes average 6.4 words per minute, including reasoning time. Collection occurs by row as students finish. Home uses the same 50 minutes. The shorter timetable explicitly reserves five additional minutes, as required by `u06-2.md:250`. Preparation totals 6 + 2 + 2 = 10 minutes. Marking totals 30 × 4 = 120 minutes in two sets of fifteen. These are planning calculations, untested in a classroom.
- **Reading and materials.** The repository’s `words()` function counts 311 words in Evidence and 139 in the expanded standalone question sheet, exactly 450 combined. The day’s student-page body and expanded prompts count 138 before the generated heading. All five item references agree across the two question versions. Two sheets of lined paper provide overflow space. The teacher closes notes and folders, covers displays and keeps keys private. The assessment requires no unsafe handling, personal disclosure or student device.

**Scored questions and answer exposure**

| Item | Where taught | Where checked for the answer and result |
|---|---|---|
| s06-E1, school access | `d099.md:42–48,58–64`, `sources-99.md:13–29` | `evidence.md:10–12`, question 1, setup and glosses. The sources give the decisions. Students must construct the intergenerational economic chain and distinguish a ruling from measured recovery. No supplied complete answer. |
| s06-E2, educational and literary impact | `d100.md:42–54`, `d101.md:42–56` | `evidence.md:14–20`, response-table labels and question 2. The new charter and reviews furnish evidence. Students must judge opportunities, representation, disputed reception and limits. The two Twain summaries alone do not satisfy the scoring row. |
| s06-E3, consent and nationhood | `d102.md:48,60`, `d103.md:40`, `d104.md:40–44,56`, `d105.md:40–56` | `evidence.md:22–26`, question 3a and glosses. The packet states the threshold, recorded share and statutory conditions. Students must compare consent, apply the ratification condition and explain pressure on continuing government. The evidence does not supply that complete explanation. |
| s06-E4, citizenship and protections | `d107.md:44–62`, `sources-107.md:10–22` | `evidence.md:28–38`, question 3b, grid, membership box and private cue instructions. The new marriage application, distinctions between generations, explanation of allegiance at birth and application of protections require reasoning. The earlier case notes are put away. |
| s06-E5, closing argument | `d091.md:45–58`, `d092.md:50`, `d099.md:58–64`, `d100.md:37–54`, `d102.md:60`, `d105.md:56–58` | Both packet pieces, all earlier assessment prompts, spoken goal and glosses. Students receive no completed cross-setting argument, answered objection or evidence limit to reproduce. |

**Outside source checks**

- School evidence agrees with [Cumming v. Richmond County Board of Education](https://www.law.cornell.edu/supremecourt/text/175/528) and [Brown v. Board of Education](https://www.archives.gov/milestone-documents/brown-v-board-of-education).
- Educational and literary evidence agrees with the [Howard charter](https://www.govinfo.gov/content/pkg/STATUTE-14/pdf/STATUTE-14-Pg438.pdf), [Howard University history](https://howard.edu/about/history), [Cambridge Tribune review](https://chesnuttarchive.org/item/ccda.rev00221) and the opposing [1885 reviews reproduced in The Critic](https://twain.lib.virginia.edu/huckfinn/concordcon.html).
- Land evidence agrees with [Fort Laramie Treaty article XII](https://www.archives.gov/milestone-documents/fort-laramie-treaty), [United States v. Sioux Nation](https://www.law.cornell.edu/supremecourt/text/448/371) and [Dawes Act section 5](https://www.archives.gov/milestone-documents/dawes-act).
- Citizenship evidence agrees with the [14th Amendment](https://www.archives.gov/milestone-documents/14th-amendment), [Elk](https://www.law.cornell.edu/supremecourt/text/112/94), [Wong Kim Ark](https://www.law.cornell.edu/supremecourt/text/169/649), [Yick Wo](https://www.law.cornell.edu/supremecourt/text/118/356), [Minor](https://www.law.cornell.edu/supremecourt/text/88/162), [1855 citizenship statute](https://www.govinfo.gov/content/pkg/STATUTE-10/pdf/STATUTE-10-Pg604.pdf), [1870 naturalization statute](https://www.govinfo.gov/content/pkg/STATUTE-16/pdf/STATUTE-16-Pg256.pdf), [1882 exclusion statute](https://www.archives.gov/milestone-documents/chinese-exclusion-act), [National Archives eligibility history](https://www.archives.gov/publications/prologue/2002/summer/immigration-law-1) and [Bureau of Indian Affairs citizenship guidance](https://www.bia.gov/faqs/are-american-indians-and-alaska-natives-citizens-united-states).
- No substantive historical finding rests on memory. Classroom pacing and handwriting feasibility remain professional estimates. No rendered-image review or separate blind key read was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:us-history-i:108": {"courses/us-history-i/u06-2/d108.md": "952fc30632814e52"}} -->
