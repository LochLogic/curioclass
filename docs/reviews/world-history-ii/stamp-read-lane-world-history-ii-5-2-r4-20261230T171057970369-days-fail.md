STATUS: FAIL
Line: days world-history-ii 61-63

## Reader: clock (its own verdict: fail)

I read days 61 through 63, the section plan and all its pieces, the unit plan, the applicable course rules and the relevant data rows. I traced the classroom schedules for one teacher and 30 students, including missing tickets, simultaneous errors, small groups, the 45-minute versions, handwritten materials and home lessons. Two timing faults on day 62 need repair before the final read. The other schedules have workable allocations, with three smaller concerns across the section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d062.md:37 | FIRM | timing | The 150-second scan leaves fast finishers without sufficient work. After the 75 seconds for calculating and marking, the sole remaining instruction is to write what the trend cannot establish. “It cannot establish a cause” takes 20 seconds at 15 words per minute. Even allowing another five seconds to show the answer leaves 125 seconds unassigned. This exceeds the two-minute limit on both schedules and breaks lessons.txt rule 63. | Keep the 75/150/15 split. During the scan have students write the limitation, propose two different explanations for the decline and identify evidence that would distinguish them. Put those directions on the board before the scan. |
| d062.md:47-51,69,109; materials.csv:200 | FIRM | timing | The handwritten route loses the printed chart's visible row structure. Students copy two values and label the unit. To detect comparisons across bases the teacher must read the written pair, rather than glance at the position of one mark. At five seconds each, 30 × 5 = 150 seconds against the specified 90, an overrun of 60 seconds. The six-minute source block remains unchanged even on the 45-minute dual-repair route. | Display a miniature blank layout of the three German rows and five year positions. Have students reproduce it with dots and mark one adjacent interval with a large stroke during the marking minute. Scan the stroke's position in 30 × 3 = 90 seconds. Check the written values and unit during the seven-minute independent comparison. Retain the complete data display. |
| d061.md:55; d062.md:51; d063.md:56 | SOFT | one-adult | All three Together scans specify 90 seconds after marking without naming continuing work. A student checked last can spend 29 × 3 = 87 seconds holding a completed response. That is below the FIRM threshold. | Release students from holding up their pages as their row is checked. Give everyone a continuing evidence task before the scan. On 61 trace the next supplier, on 62 locate another interval in the same series, and on 63 locate the contrasting budget decision. |
| d063.md:70; e63.md:21-24 | SOFT | timing | The second 30 seconds of the exit must cover passing slips and reading the evidence neutrally. The back has 38 printed words or numerical entries, approximately 50 spoken words when the dates and percentages are expanded. At 120 spoken words per minute that takes 25 seconds, leaving five seconds to distribute. Possible with staged row stacks, but particularly tight with handwritten sets. | Stage sealed stacks by row before class. During the first 30 seconds collect grids and have students close their work. Release the stacks on signal and have students pass them while the teacher reads from the private master. State that sequence explicitly. |
| d061.md:16,27; d062.md:16,27; d063.md:17,28 | SOFT | other | The printed preparation route requires cutting 15 duplex sheets into 30 slips each day. Neither the daily materials nor materials.csv names the cutting implement. This is ordinary adult preparation equipment, and the handwritten route remains available. | Add one teacher-only paper cutter or pair of scissors to the three materials lines and one shared room row in materials.csv. Retain preparation before students arrive. |

**Counts: 2 FIRM, 3 SOFT**, counting repeated patterns once.

- Day 61: 0 FIRM, 2 SOFT.
- Day 62: 2 FIRM, 2 SOFT.
- Day 63: 0 FIRM, 3 SOFT.

The per-day counts include the shared findings wherever they occur.

**Data fixes for the lead:** In materials.csv, append to the note for `Read one series at a time` (line 200) “For the handwritten scan reproduce three German rows of five dots. Mark one adjacent interval. Check the copied values and unit during independent comparison.” Add this equipment row if adopting the preparation fix.

```csv
Teacher cutting implement,61,61 62 63,classroom,room,One paper cutter or pair of scissors for adult preparation of duplex tickets before class.,no
```

**For the layer above:** In u05-2.md:119, extend the work during the 150-second scan to include two possible explanations and distinguishing evidence. In line 120, specify the miniature row layout for the handwritten scan. Preserve the existing minutes, source comparison and repair allocations. The timing evidence is in the first two findings.

**Checked / not checked:**

- Checked the full and short classroom paths. Day 61 totals 50 or 45 minutes, including its 9-minute makeup opening and 11-minute Teach alternative. Day 63 totals 50 or 45, including the 9-minute opening and 9-minute Teach alternative.
- Checked day 62's simultaneous math and credit repair. The full allocation is 9 + 16 + 18 + 7 = 50 minutes. The short allocation is 9 + 16 + 13 + 7 = 45. Both preserve the independent minimum.
- Checked private returns, silent makeup supervision, individual and widespread miss branches, parallel work, partner turns, collection, preparation and marking. The marking allocations calculate to 10, 10 and 45 minutes respectively.
- Checked the home allocations of 35, 37 and 37 minutes. No once-a-week route is specified for this course.
- Verified the source sheets, ticket evidence, keys, saved timeline route, practice grid, record sheet and corresponding materials rows. No unsafe classroom action or required personal disclosure found.
- Ran `dayshape.py shape --course world-history-ii` for the applicable time floor. Mechanical checks, historical source verification, question quality and hand-off completeness were outside this reader's narrowed assignment. No outside sources or memory-derived historical claims were used. Timing estimates are desk calculations, not classroom observations.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the three days in order, their student materials, evidence slips, keys, section and unit plans, relevant course rules, source records and item rows. I solved all 20 registered questions and checked the additional oral, written, repair and home tasks. The three exit tickets use fresh evidence. The principal faults concern answers supplied during practice, a gap in the home instruction and keys that require more than the question establishes. These need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d061.md:33,43 | FIRM | key | The second tests for B and I repeat answers students hold. Day 60's `s05-P60a` already required the trade, theater and political-control explanation and the dated sequence. Day 61 returns that completed timeline. The I direction even supplies the event, date and position to insert. This breaks `lessons.txt:59-61` and the fresh-test requirement in `opener.md:20`. | Keep the initial correction. For B, ask whether a newly permitted shopkeeper could choose the party secretary and why. For I, give an invented witness who says the union already existed when private trade returned. Ask which date disproves the account and why. Register both rechecks with their answers. |
| d061.md:73 | FIRM | key | The table instruction says to point to the borrower first. That identifies the exact buyer `s05-P61g` asks students to mark. The cash buyer and borrower are the only choices on `sources-61.md:22`. The gesture supplies the answer before the student's decision, contrary to `lessons.txt:59,63`. | Replace the instruction with “At a table, point to the two orders. Have the student mark a choice before discussing who borrows.” |
| d061.md:77-85,113 | FIRM | ladder | The home student must write a caption using *monetary policy* and *tight money*. Their definitions occur only in the classroom teaching at line 45. Neither the assigned banking words nor `sources-61.md:12-18` explains what those two terms mean. The home reader also misses the explanation of calling in a loan at line 69. | Add to the home reading directions “Monetary policy affects money and credit. Tight money makes borrowing harder or costlier. Calling in a loan means demanding repayment.” Keep the caption and independent exit. |
| items.csv:473 (`s05-P61r`) | SOFT | key | The required answer identifies building support among officeholders as the mechanism. Controlling appointments could also deny a rival an influential post. The question permits that explanation. | Require a plausible connection between appointment power and an advantage in the succession contest. Keep building support as the sample. |
| items.csv:482 (`s05-P62b`), sources-62.md:39-45 | FIRM | key | The question asks what the president's explanation establishes about a particular bank. “It cannot establish repayment because he gives no evidence about that particular bank” answers it correctly. The required steps additionally demand a cash-shortage explanation and absence of a balance sheet. No student text introduces a balance sheet. The key turns a particular example of missing evidence into a requirement, contrary to `lessons.txt:73,82`. | Ask “How could a bank with valuable loans run short of cash? Can the address establish whether a particular bank could repay? Explain.” Require the cash mechanism and the absence of bank-specific evidence. Make a balance sheet an optional example. |
| items.csv:479 (`s05-P62w`), d062.md:77-78 | SOFT | key | The class is asked what the trend cannot establish at line 37. The home wording asks only for the percentage, denominator and meaning of the falling segment. Its key also names the causal limit. | Append “What can the segment alone tell you about the cause?” to the common stem so both routes receive the same question. |
| items.csv:481 (`s05-P62a`) | SOFT | key | “All displayed price series fell” is too broad when read against the entire sheet. The displayed 1923 price series rise sharply. The stem's word “later” makes the intended comparison recoverable. | Change the answer, required steps and sample to “All displayed price series for 1929 to 1933 fell over their displayed intervals.” |
| items.csv:489 (`s05-P63q`), d063.md:48,116 | FIRM | key | The question allows any evidence distinguishing a spending shortage from an unsuitable investment. The required steps specify only the comparison of sales across sound firms with persistent losses on one project. A student could instead compare expected production costs with achievable selling prices at normal demand, showing whether the project could cover costs even with adequate orders. That valid test cannot satisfy the stated required steps. | Require evidence that distinguishes insufficient demand from a project that would remain unsound with adequate demand. Accept any defensible diagnostic comparison. Retain the existing answer as one sample. |
| items.csv:487 (`s05-P63a`), sources-63.md:14-27 | FIRM | key | Each printed paragraph supplies the corresponding problem, proposed response and historical challenge. A student can transfer all three into the immediately following grid and meet the CSV requirement for “one plausible objection.” The teacher and student directions at `d063.md:60,120` require an independent objection beyond the printed challenge. The generated key omits that condition, allowing a copied grid to meet every stated criterion. | Change the stem and required steps to demand a reason beyond the printed challenge for each author, explaining why the proposed action might fail or cause another problem. Keep the historical objections as reading evidence. |
| sources-63.md:35-39 | SOFT | key | The next question singles out leaving gold immediately below the request to mark the monetary choice. It strongly cues that choice, although it does not explicitly classify it as monetary. | Replace the opening of the next question with “What would you measure before and after the decision you marked?” Retain the comparison and competing-policy questions. |

**Counts: 6 FIRM, 4 SOFT.**

- Day 61: 3 FIRM, 1 SOFT.
- Day 62: 1 FIRM, 2 SOFT.
- Day 63: 2 FIRM, 1 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s05-P61r`, `steps`: require a supported way that appointment power could advantage one contender over another.
- Add practice rows `s05-P61b` and `s05-P61i` for the fresh rechecks above. Key B to the distinction between commercial permission and party authority. Key I to trade returning in 1921 before union formation in 1922. Add corresponding B and I misconceptions to `wrongs.csv`.
- `items.csv`, `s05-P62w`, `stem`: add the causal-limit question.
- `items.csv`, `s05-P62a`, `answer`, `steps`, `samples`: restrict the falling-price statement to the later annual series.
- `items.csv`, `s05-P62b`, `stem`, `steps`: use the two-part prompt above. Require an explanation of unavailable ready cash and the lack of evidence about the particular bank. Move the balance-sheet example to `Extra, never required`.
- `items.csv`, `s05-P63q`, `steps`: require a defensible test distinguishing weak demand from unsuitable investment, with the existing comparison retained as a sample.
- `items.csv`, `s05-P63a`, `stem`, `steps`: require each independent objection to go beyond the printed challenge.
- `items.csv`, `s05-P63b`, `stem`: synchronize with the revised evidence question above.
- Preserve existing IDs and increment changed item and day versions.

**For the layer above:** `s05.md:109` gives 1913 = 100 for both later German price indices. Change that passage to “wholesale prices, 1913 = 100, and consumer prices, 1913/14 = 100.” The section plan at `u05-2.md:168`, student sheet at `sources-62.md:24` and source row U5S97 already distinguish the bases. The [German statistical publication](https://www.statistischebibliothek.de/mir/servlets/MCRFileNodeServlet/DEMonografie_derivate_00001286/statistik-verbraucherpreise-1920-37.pdf#page=41) corroborates the consumer-price base.

**Checked / not checked:**

- Checked all registered stems, keyed responses, required steps, wrong answers, supporting readings, previous teaching, alternative answers, additional repair questions, home prompts and both sides of the exit materials. No student-facing drawing occurs in these pieces. The numerical displays are tables.
- Verified the Russian retrieval evidence against [Siegelbaum](https://seventeenmoments.web.illinois.edu/1924-2/lenins-succession/), [Kramp](https://www.museen.koeln/en/discovery/entertainment/magazines/free-play/theatrical-thunder), [Roudik](https://blogs.loc.gov/law/2013/01/treaty-on-the-creation-of-the-soviet-union-signed-sealed-and-delivered/?loclr=bloglaw) and [Lenin's 1921 text](https://www.marxists.org/archive/lenin/works/1921/apr/21.htm).
- Checked the economic observations against [UK unemployment](https://fred.stlouisfed.org/data/UNRTUKA), [UK consumer prices](https://fred.stlouisfed.org/data/CPIUKA), [Hetzel, table 2](https://www.richmondfed.org/-/media/richmondfedorg/publications/research/economic_quarterly/2002/winter/pdf/hetzel.pdf#page=19), [Bry, table A-41](https://www.nber.org/system/files/chapters/c2511/c2511.pdf#page=124) through indexed table excerpts, and [Brunnermeier and colleagues](https://libertystreeteconomics.newyorkfed.org/2023/07/inflating-away-the-debt-the-debt-inflation-channel-of-german-hyperinflation/). The E63 rates agree with the annual reconstruction.
- Checked banking claims against [Roosevelt's address](https://millercenter.org/the-presidency/presidential-speeches/march-12-1933-fireside-chat-1-banking-crisis) and [the Philadelphia banking history, page 12](https://fraser.stlouisfed.org/files/docs/publications/education/frbphi-chapters-fed-first-100-years.pdf#page=12).
- Checked the economic arguments against [Keynes](https://la.utexas.edu/users/hcleaver/368/368KeynesOpenLetFDRtable.pdf), [von Mises](https://mises.org/online-book/causes-economic-crisis-and-other-essays-and-after-great-depression/3-causes-economic-crisis-address-1931/iv-there-way-out), [Hayek](https://cdn.mises.org/prices_and_production_and_other_works.pdf), [the 1932 letters](https://thinkmarkets.wordpress.com/wp-content/uploads/2010/06/keynes-hayek-1932-cambridgelse.pdf), [Fisher](https://cooperative-individualism.org/fisher-irving_the-debt-deflation-theory-of-great-depressions-1933-oct.pdf), [Sraffa](https://gken.sakura.ne.jp/grad2/index.php?openfile=sraffa1932_0.pdf&plugin=attach&refer=%E3%83%AC%E3%82%B8%E3%83%A5%E3%83%A1%E3%83%BB%E8%8D%89%E7%A8%BF) and [Bernanke's 2004 account](https://www.federalreserve.gov/boarddocs/speeches/2004/200403022/default.htm).
- Checked actual policy and institutional claims against [Bernanke's 2013 lecture](https://www.federalreserve.gov/newsevents/speech/bernanke20130325a.htm), [the 1931 benefits debate](https://hansard.parliament.uk/Commons/1931-09-29/debates/ab7f977c-6ad9-4952-801d-1d36ae0f2436/Supply), [the 1932 distressed areas debate](https://hansard.parliament.uk/commons/1932-06-13/debates/6f9640c8-a715-4a12-80e9-f2a4ec2d16af/DistressedAreas) and [the Holocaust Encyclopedia's political history](https://encyclopedia.ushmm.org/content/en/article/the-nazi-party-1?series=29).
- Browser check remains for the exact [Hamburg yearbook scan](https://img.sub.uni-hamburg.de/kitodo/PPN719785847_1935_36/PDF/00000173.pdf#page=1) and the full [Rankin and Weise textbook](https://dc.etsu.edu/etsu-oer/13/). Their direct PDF requests failed. Relevant facts were cross-checked separately. No factual finding rests solely on memory. The anticipated misconceptions are labeled from memory in the course data.
- No safety fault found. Mechanical gates, timing and handoffs were outside this reader's assigned scope. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read all three days in order, the section plan and all ten supporting pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining pages for days 60, 64 and 67. The ordinary paper returns and their five-minute allocations agree. Four FIRM findings remain, principally in the handoff from day 63 to day 64. The section is not ready for the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-2/d063.md:100`, `u05-3/d064.md:33,41,55` | FIRM | mechanical | Two lesson-check FAIL lines. Tomorrow sends errors S and T, but day 64 never names either letter. It describes both contrasts. Error AI is also described without its letter. `LESSON-DAY.md:357-360` requires the receiving page to name the errors. | Label the existing contrasts error S for 1963 versus 1931, error T for national recovery versus local hours, and error AI for monetary easing versus budget cuts. Retain error D. Counted once for the repeated naming fault. |
| `u05-2/d063.md:86,100`, `u05-3/d064.md:33,77` | FIRM | handoff | `u05-2.md:56,150`, `opener.md:31` and `handbacks.csv:92` promise a written missing diagnosis-to-remedy or action-to-outcome link on the returned grid. Day 64 asks which diagnosis supports a remedy through `s05-P64r`, then keeps the grid. It never directs writers to add the missing link in writing, and the question omits the policy-to-result alternative. The home version merely says to use the cue. | In day 64's existing five-minute return, direct each writer to enter the missing link on the grid using the written cue, then check it against evidence before filing the grid for day 67. Carry both alternatives into `s05-P64r` and the home review. |
| `u05-2/d063.md:100`, `u05-3/d064.md:19,31-43,69` | FIRM | handoff | The first section's `opener.md:22-36` and `u05-2.md:56` specify the E63 makeup schedule and fresh written tests. Day 64 does not list that opener among its dependencies or reproduce the schedule. Its generic instruction to finish missing work before feedback leaves the ordinary eight-minute opening unchanged. The promised path needs 8 minutes for E63 plus 3 for retrieval, followed by 9 for Teach. | Add the section 5.2 opener and E63 evidence to day 64's dependencies. State the supervised 11-minute opening and 9-minute Teach replacement explicitly. Keep returns covered until collection, then give a private cue and the assigned fresh test. Retain the four parallel tests from `opener.md:33-36`. |
| `u05-2/d063.md:44,82`, `items.csv:484-489` | FIRM | lost | The AD repair asks students to calculate basket counts from pay of 24 then 12 and prices of 6 then 4. The home page prints the question directly. No day 63 item row holds that question or its answer. `LESSON-DAY.md:54-56,264-269,291` requires student questions to have rows and home questions to use those same items. | Add a judged practice row for the AD repair, reference it in Teach and the home review, and put the corresponding conditional item on the student page. Preserve the calculation and the lost-income comparison. |
| `u05-2/d061.md:77-85`, `d062.md:73-81`, `d063.md:78-86` | SOFT | handoff | All three home versions assume the previous private cue is available. None tells the adult how to proceed when the previous ticket was unattempted. The classroom makeup routes are explicit, and each home version still carries its current exit. | Add a short conditional instruction identifying the sealed previous ticket and its evidence, with private completion before discussing the cue. Use the existing makeup durations and adjust the home review directions accordingly. |

**Counts: 4 FIRM, 1 SOFT.** The recurring home finding is counted once, at its first occurrence.

| Day | FIRM | SOFT |
|---|---:|---:|
| 61 | 0 | 1 |
| 62 | 0 | 0 |
| 63 | 4 | 0 |

### Data fixes for the lead

- `items.csv` — Add `s05-P63ad`, stretch `5`, unit `5.2`, day `63`, check `practice`, number `63ad`, code `MA.WHII.T4.7b`, part `prices`, judged `teacher`, skill `wh2-great-depression`, version `1`. Stem: “Lost hours cut pay from 24 to 12. How many baskets could you buy before and after if the price fell from 6 to 4? What happened to buying power?” Answer: “Four baskets before and three afterward. The loss of pay outweighed the lower price.” Require both counts and the direction of the change. Use the existing AD misconception as the nonmeeting sample.
- `wrongs.csv` — Add `s05-P63ad,Falling prices mean nobody lost income.,,,AD,Use only for this misconception.`
- `items.csv:490` — Revise `s05-P64r` to “Use the cue on your returned grid. Write one missing link between a diagnosis and its remedy or between a British policy decision and its possible result.” Accept either supported link in the answer, steps and samples. Retain the ID and increment the version.
- `handbacks.csv:89-92` — No changes. The receiving instructions need to fulfill the existing rows.

### For the layer above

- `s05.md:109` assigns the 1913 base to both German price indices. Change the wording to “wholesale prices (1913 = 100) and consumer prices (1913/14 = 100).” The latter base agrees with `u05-2.md:168`, `sources-62.md:24` and `sources.csv:368` (`U5S97`). The consumer-price base is independently supported by the [historical German cost-of-living table](https://www.statistischebibliothek.de/mir/servlets/MCRFileNodeServlet/DEAusgabe_derivate_00001137/Wirtschaft_und_Statistik-1941-01.pdf#page=13). The two yearbook links in U5S97 were inaccessible to the browser tool. Keep the day 62 sheet unchanged.

### Checked / not checked

- Checked all planned parts, retrieval links, source sheets, printed evidence, questions, frames, extensions, optional partner cuts and exit handoffs against the specified layers.
- Traced B, I and J into day 61, K, L and AC into day 62, C, M and AD into day 63, and D, S, T and AI into day 64. Checked the corresponding second attempts and the retained grid through day 67.
- Checked the paper, no-printer, home and shorter-calendar instructions. The three home versions retain their respective exits.
- Both `dayshape.py report` runs found no fault naming these days or their section plan. Eight reported plan faults concern other sections.
- The ordinary lesson check stopped because the sandbox provided no writable temporary directory. The nonprinting filtered check and the scoped `lesson_course.py` rerun both reported the two day 63 failures above. The scoped check found zero failures on all ten supporting pieces. Printed page fit was not checked.
- `frame.py check world-history-ii` returned zero failures.
- Independent timing and question-quality judgments were left to the other assigned readers. No unsafe handoff was identified. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-ii:61": {"courses/world-history-ii/u05-2/d061.md": "4b39b0cfe57faaf1"}, "day:world-history-ii:62": {"courses/world-history-ii/u05-2/d062.md": "b8f7d1aae28e5105"}, "day:world-history-ii:63": {"courses/world-history-ii/u05-2/d063.md": "d696ebbd283f19d9"}} -->
