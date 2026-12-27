STATUS: FAIL  
Line: days world-history-ii 4-7

I read the four days in order, the section plan and all eight pieces, the unit plan, the applicable course rules and data rows, and the receiving and sending handoffs. The days teach the intended historical content, and all four exits use fresh evidence. Three FIRM findings remain. Day 4 loses the supporting-question revision on its shorter path and does not identify the previous exit's group during independent work. Day 6 requires a dated timeline entry without supplying its date. The days need a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d004.md:52,86` | FIRM | lost | `s01.md:23` requires students to co-write and revise the day 4 supporting question. `u01-3.md:102` specifies revising it to identify whose decisions mattered. The only revision is the last minute of the five-minute exchange. The shorter path eliminates that entire exchange. Its remaining 2 + 5 minutes contain the initial mark and consent repair only. | Keep the seven-minute Together on the shorter path. In minute 1 of On your own, have each student identify who could block reform and add that actor to the supporting question in the Inquiry folder. Retain the full five-minute retry and seven remaining organizer minutes. |
| `d004.md:56-62` | FIRM | engine | `ENGINES.md:35,70-71` requires the flexible group during On your own to come from the last exit. The only group identified here comes from today's consent probe. “Check prior ticket corrections” does not identify which E3 students receive further instruction or what the teacher does with them. The earlier Warm-up coaching does not supply this part of the engine. | Identify the E3 nearly and not yet students whose priority contrast remains incorrect. During minute 1, point retry writers in that group back to the pertinent grid evidence. During minutes 2 to 6, confer with the remaining E3 group while everyone else completes the assigned independent task. Keep the consent retry independent and the final seven minutes intact. Trim repeated directions elsewhere to stay within 750 teacher words. |
| `d006.md:37,59` | FIRM | ladder | The teacher directs students to add the empire to the Parallel timeline and later check that lane. `u01-2/timeline.md:10` requires exact dates. Both the lesson and `sources-6.md:10` supply 1799 and then say Napoleon “later became emperor.” Neither gives the year of the empire. The existing cited [Bowe chapter 8](https://pressbooks.bccampus.ca/europesince1600revised/chapter/chapter-8-napoleon/) explicitly distinguishes the seizure of power in 1799 from becoming emperor in 1804. | Say and print “Napoleon seized power in 1799 and became emperor in 1804.” Keep 1799 in the last row of Law and emergency. Enter 1804 separately in the French lane of the Parallel timeline. Check both dates during Partners. |
| `d004.md:66`; also `d005.md:64`, `d006.md:65`, `d007.md:66` | SOFT | timing | Each exit promises nine minutes of independent work and one minute of collection. That uses all 600 seconds before closing materials, distributing the covered ticket and giving directions. For example, six simultaneously supplied rows of five at two seconds per pass still need about ten seconds for passing, plus directions. A quick collection could absorb the difference, so this is not a demonstrated impossibility. | Budget 30 seconds to close materials, release row stacks and give directions, 8 minutes 30 seconds to read and write, and one minute to collect. Make the same adjustment on all four pages. |
| `d005.md:64`; `items.csv:6` | SOFT | key | X5(a) explicitly requires marking the Terror. The sample includes it, but the generated look-for names only the three dated events. A teacher relying on that line could overlook the missing period. | In both `answer` and `steps`, add “and mark the Terror as a period containing the law” to the first look-for. Retain the existing second look-for and sample. |
| `d006.md:69`; also `d007.md:70` | SOFT | engine | The no-copy directions emphasize oral reading, while P6-b, P6-r and P7-b require students to mark or underline wording. `u01-3.md:78` supplies a workable notebook-copy fallback, but the day pages do not specify which lines students need to retain. | On day 6 put the Vienna purpose and boundary sentences on the board for students to copy and mark. On day 7 put the emergency paragraph on the board for the same purpose. Retain the individual scan before partner work. |

**Counts: 3 FIRM, 3 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 4 | 2 | 1 |
| 5 | 0 | 1 |
| 6 | 1 | 1 |
| 7 | 0 | 0 |

Repeated findings are counted once at their first occurrence.

**Data fixes for the lead:**

- `ledger.csv:71`, day 6, existing case entry. Record “Napoleon seized power in 1799, became emperor in 1804, and was followed by the conservative settlement at Vienna.” Retain source 6A. Make the corresponding change to `sources-6.md:10`.
- `items.csv:6`, `s01-X5`. Change the first look-for in `answer` and `steps` to “Place the declaration, republic and law in order with dates and mark the Terror as a period containing the law.” Retain the second look-for. Increment item version 2 to 3 and the corresponding day version when applied.

**For the layer above:** None requiring an owner decision. The day 4 section block's `drop_first: Partners` at `u01-3.md:95` refers to paired work embedded in Together. The day header correctly identifies Together as the part being shortened. Reconcile that metadata when the plan is next updated.

**Checked / not checked:**

- **Mechanical checks.** Both verbose `dayshape.py` reports completed with no finding on these days or section 1.3. Eight findings concerned other section plans. The filtered `lesson.py check` completed with zero failures on all four days and eight pieces, although the repository-wide command exited 1. The four day notes concern header numbers. The separate range check also reported zero failures. `frame.py check world-history-ii` reported zero failures. Browser printing and physical page fit were not checked because that part of the checker writes files.
- **Engines and minutes.** Day 4 totals 10 + 5 + 12 + 13 + 10 = 50 minutes. Days 5 through 7 each total 5 + 10 + 7 + 13 + 5 + 10 = 50. The shorter paths total 45. All four retain 13 individual minutes, visible retrieval, an individual mark with a teacher response, and an exit for everyone. Day 4's final independent-work allocation is 60 + 150 + 210 = 420 seconds, exactly seven minutes for handling, 30 retries at five seconds each and 30 organizer checks at seven seconds each. The instructional group exception is recorded above.
- **Marking and handoffs.** Thirty tickets at 30, 30, 20 and 40 seconds respectively give 15, 15, 10 and 20 minutes. Checked X3 through X7 against `handbacks.csv:4-8`, the organizer returns at rows 21-24, day 3's Tomorrow and day 8's opening. The receiving pages carry the named exit repairs, including H and E on day 8.
- **Reading load.** `lesson.words()` gives 129, 125, 138 and 108 words for the respective student pages including practice stems. Adding the exit prompts and evidence gives 213, 259, 207 and 229 before the teaching sheets and reused materials. I also checked those materials, the assigned portions of returned work and the explicit read-aloud exclusions. I found no demonstrated breach of the 450-word course cap. This assumes students revisit the assigned portions of retained sheets rather than independently rereading every retained sheet in full.
- **Safety and access.** Executions are named plainly. No graphic imagery, reenactment, compelled personal disclosure or hazardous handling is required. The day 7 instruction prevents a debate over whether women belong in politics. All four days offer private participation and accommodations. No rendered figures required a factual comparison.

**Exit questions and answer exposure**

| Item | Where taught | Where the answer was sought |
|---|---|---|
| X4(a) | `d004.md:42-46,52`; `sources-4.md:12` | The debt model, hardship and privilege chains, student definitions and `e4.md:10`. The invented speakers supply grievances. Students must connect them. |
| X4(b) | `d004.md:44-46,54,58-62`; `sources-4.md:10-12` | Locke paraphrase, consent model, organizer, retry and lawyer's statement. No completed application to that lawyer is given. |
| X4(c) | `d004.md:52,60`; the contrast between the two chains | The removal exercise and invented scene. Neither supplies the requested explanation of why both complaints individually fall short. |
| X5(a) | `d005.md:38-42,52,58`; `sources-5.md:10-24` | Student chronology, earlier declaration, timeline and `e5.md:10-16`. The earlier dates are taught. The new law must be placed in the sequence after the timeline closes. |
| X5(b) | `d005.md:42,48,52-54`; `sources-5.md:14` | Emergency account, article 6, student summary, legal extract and glosses. The law supplies the trigger. Students infer how wartime suspicion widened detention. |
| X6(a) | `d006.md:47-49,53-55`; `sources-6.md:12` | Vienna account, comparison chart and `e6.md:10`. The new border is supplied without the buffer explanation. |
| X6(b) | `d006.md:37-39,49,53`; `sources-6.md:10-12` | Both government accounts, enforcement chart and settlement brief. The comparison chart closes before the response. |
| X6(c) | `d006.md:39`; `sources-6.md:10`, with the earlier equality declaration | The civil-law account, student page and border report. The surviving reform is taught, the relevant chart and notes close, and the new report does not name it. |
| X7(a) | `d007.md:38-42,48-54`; day 1's interpretation model at `d001.md:54` | Declarations, emergency account, Hunt summaries and `e7.md:10-15`. The current X7 stem requires the consequence for joint political action. Line 66 explicitly denies credit for merely naming the ban. |
| X7(b) | `d007.md:42,48-50`; `u01-1/readings.md:12-14` | Teaching paraphrases, paired evidence test and Amar's statement. Neither the earlier model nor the new account supplies the completed comparison and judgment about Amar. |
| X7(c) | `d007.md:38-40,54-60`; `u01-1/sources-1.md:10-12` | Both declarations, participation promise, earlier judgment about accused opponents and October evidence. Students must judge women's political equality by the specified date. |

**Outside source checks**

- Day 4's consent paraphrase, voting orders, fiscal pressure and harvest account were checked against [Locke, section 95](https://www.gutenberg.org/cache/epub/7370/pg7370-images.html), [Bowe, chapter 7](https://pressbooks.bccampus.ca/europesince1600revised/chapter/chapter-7-the-french-revolution/) and [Kordas and colleagues, section 7.3](https://openstax.org/books/world-history-volume-2/pages/7-3-revolutions-america-france-and-haiti).
- Day 5's participation clause and reserved legal wording were checked against the [French declaration](https://www.elysee.fr/la-presidence/la-declaration-des-droits-de-l-homme-et-du-citoyen) and [Law of Suspects, archive 417](https://revolution.chnm.org/d/417/). Bowe's summary timeline starts the Terror in June, while the chapter's account dates the committee's governing period from September. The lesson's September 1793 to July 1794 period is also supported by the [Getty historical record](https://www.getty.edu/cona/CONAIconographyRecord.aspx?iconid=901001046).
- Day 6's comparison and surviving reform were checked against [Bowe, chapter 8](https://pressbooks.bccampus.ca/europesince1600revised/chapter/chapter-8-napoleon/), the [Congress of Vienna account](https://courses.lumenlearning.com/suny-worldhistory/chapter/the-congress-of-vienna/), the [civil-code account](https://www.law.cornell.edu/wex/napoleonic_code) and the [Paris conference historical retrospect](https://history.state.gov/historicaldocuments/frus1919Parisv03/d65). The last source expressly supports the intended border mechanism, which the student extract withholds.
- Day 7's historical claims and competing interpretations were checked against [de Gouges's declaration](https://www.assemblee-nationale.fr/dyn/histoire-et-patrimoine/revolution-francaise/declaration-des-droits-de-la-femme-et-de-la-citoyenne-olympe-de-gouges), [Hunt's presidential address](https://www.historians.org/presidential-address/lynn-hunt/) and [the club suppression debate, archive 294](https://revolution.chnm.org/d/294/).
- No historical finding above rests solely on memory. The predicted misconceptions remain the unit plan's hypotheses. Classroom pacing and the illustrative paper-passing rate are estimates, not observed results. No independent blind key read, classroom trial or print rendering was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:world-history-ii:4": {"courses/world-history-ii/u01-3/d004.md": "608ada2343b33555"}, "day:world-history-ii:5": {"courses/world-history-ii/u01-3/d005.md": "9331d47b2b74ba09"}, "day:world-history-ii:6": {"courses/world-history-ii/u01-3/d006.md": "e71deaa128fd7543"}, "day:world-history-ii:7": {"courses/world-history-ii/u01-3/d007.md": "8d3516aa21e1b714"}} -->
