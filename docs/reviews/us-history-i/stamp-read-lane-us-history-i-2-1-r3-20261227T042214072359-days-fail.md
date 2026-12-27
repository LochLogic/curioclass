STATUS: FAIL
Line: days us-history-i 20-25

Read all six days in order, including the teacher, student and home paths, together with their source sheets, questions, keys, error records and handoffs. All six classroom lessons meet their scheduled engine shapes and have defensible exit questions. One repeated FIRM prevents the home route from delivering the assigned readiness retries. It is counted once at its first occurrence.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d021.md:95,116-122; d022.md:95,116-122; d024.md:93,114-120 | FIRM | lost | The home instructions require the attendance, postal-road and search retries. None supplies its question. `LESSON-DAY.md:250-255,264-269` requires named home items to appear on the student page or paper ticket. The generated home views each contain only the exit question. The student pages and source sheets contain none of the three retry cases. A family cannot reconstruct the usher's count, the postal-road challenge or the speaker's position. This loses the separate evidence required by `u02-1.md:65` and `handbacks.csv:49-51`. | Add `[[s02-P21-4]]`, `[[s02-P22-4]]` and `[[s02-P24-4]]` to their respective student pages under an assigned-retry heading. Reference each by the same ID in its home block. Tell students to cover it until assigned. In the home directions require the press distinction, the court versus Congress distinction, and both union and search-limit judgments respectively. Preserve the folded return. |
| d020.md:52,117; sources-20.md:10 | SOFT | ladder | The two dates and Maryland's final approval are taught, but the reason final approval brought the plan into force is left implicit. A student can report the chronology without articulating the approval requirement behind the goal. | Add “All thirteen states had to approve the Articles. Maryland's approval completed that requirement in 1781.” The [National Archives](https://www.archives.gov/milestone-documents/articles-of-confederation) explicitly supports it. |
| d022.md:37 | SOFT | one-adult | While up to ten writers receive the five-minute cause repair, the remaining students check a single lawmaker against their diagram. That is named independent work, but it is thin for the entire interval. | Have the remaining students identify the lawmaker, contrast making with announcing, and write how the diagram distinguishes making, enforcing and reviewing a rule. Use the existing notebook and diagram. |

Counts: 1 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 20 | 0 | 1 |
| 21 | 1 | 0 |
| 22 | 0 | 1 |
| 23 | 0 | 0 |
| 24 | 0 | 0 |
| 25 | 0 | 0 |

The day 21 FIRM also affects days 22 and 24. Those occurrences are included in its fix.

Data fixes for the lead: none. The three missing home prompts already have keyed rows in `items.csv:263,270,283`.

For the layer above: none beyond the day 21 sensitivity flag identified in the section report.

Checked / not checked:

- Both verbose engine checks returned no scoped faults. The lesson check without browser printing returned zero scoped failures. Its notes concerned the unwritten day 29 and the plan's `kit: 21` entries on days 23-25. The original print check could not obtain a writable temporary directory.
- Verified the home omission using `lesson.py`'s student and home rendering functions in memory. All three retry cases appear in the teacher text and are absent from the corresponding home, student and source text.
- All 41 practice rows and six exit rows are referenced in the classroom lessons. All six answers in `key.md` match the exit answer cells word for word. Checked relevant wrong answers, samples, materials, ledger entries and error routes.

**Engine and time check**

Minutes below follow Warm-up, Teach, Together, On your own, Partners and Exit ticket, in that order.

| Day | Full path | Short path | Retrieval and teacher response before release |
|---|---|---|---|
| 20 | 10+10+6+15+5+4 = 50 | 45 without Partners | Lines 32-40 retrieve representation and constitutional limits. Line 60 checks every diagram and redraws levels. |
| 21 | 9+10+6+15+5+5 = 50 | 45 without Partners | Lines 33-35 retrieve causal reasoning. Line 61 checks every link and supplies the missing mechanism. |
| 22 | 8+10+6+15+5+6 = 50 | 45 without Partners | Lines 33-35 retrieve lawmaking. Line 61 checks every mark and redirects to the second chamber. |
| 23 | 8+9+8+15+5+5 = 50 | 45 without Partners | Lines 32-34 retrieve exclusion. Line 58 checks the restricted government and rereads the clause. |
| 24 | 9+10+6+15+5+5 = 50 | 45 without Partners | Lines 33-35 retrieve source suitability. Line 59 checks every verb and rereads the recommendation. |
| 25 | 5+7+14+13+8+3 = 50 | 5+5+12+13+7+3 = 45 | Lines 32-36 retrieve and correct a claim. Line 58 checks every connection and retraces the prior right. |

- All use `sources`, with `Show: mark the page` in Together. Independent work is 15 minutes on days 20-24 and 13 on day 25, meeting the 13-minute floor. The small-group exception operates within the named independent block. Other readers have source work.
- Readiness repair uses 5+3+2 = 10 minutes. On days 21, 22 and 24 the whole-class readiness route moves the previous ticket correction into five independent minutes, leaving ten for the new work. The small readiness group uses ten minutes while the remaining class continues independently. No simultaneous teacher-led groups are required.
- Fifteen simultaneous pairs at one minute each way take two elapsed minutes. The ordinary five-minute partner block leaves three for written checking. Day 25 assigns 5+3 minutes to comparison and sharing, reduced to 5+1+1 on the short path.
- Day 25's three-minute scan permits 180÷30 = 6 seconds per mark. Its 13 independent minutes are one minute of written notes plus twelve minutes of cartoon work. The closing three minutes permit two minutes of writing and one for collection.
- Ordinary marking is 30×18 seconds = 9 minutes. Thirty additional retries at 12 seconds add six minutes, totaling 15 on days 21, 22 and 24. Home totals are 34, 35, 34, 33, 35 and 33 minutes.
- Summed the student frames, source sheets, question stems, applicable branch sheet and returned prompts with `lesson.words()`, excluding explicitly timed whole-class reading. No demonstrated breach of the 450-word independent-reading limit.

**Exit and readiness evidence**

| Item | Teaching located | Answer exposure checked |
|---|---|---|
| X20 | d020:36-52,64-68; sources-20:10-22. Retained taxation, wartime cooperation and dependence on state contributions. | Checked the returned readiness question, diagram, fort and army examples, student page and ticket. The debt case requires a benefit and weakness together. Folders close at line 76. |
| X21 | d021:53-73; sources-21:14-26. Prior commercial reform, interrupted court proceedings and added pressure. | Checked the tracks, source summaries, flour example and home discussion. The counterfactual claim is new. Tracks and folders close at line 81. |
| X22a | d022:53,61,69-73; sources-22:16,29. Chamber representation and executive selection. | Checked diagram, chart, student summary and teacher modeling. The clerk's two-part reconstruction is withheld. Materials go away at line 81. |
| X22b | d022:57,69-77; sources-22:12. Chairmanship, planning and recording, advocacy and mediation. | Checked the named history, completed chart and partner comparison. The anonymous roles require identification after removal. |
| X23a | d023:54-68; sources-23:18-24. Restriction on Congress and compulsory return on claim. | Checked all three provisions and glosses. The paired 1805 letters are withheld until folders close at line 76. |
| X23b | d023:46-50; sources-23:14-16. Greater representation relative to exclusion, without individual votes. | Checked the model, gloss and independent work. The earlier explanation teaches the fact, with no copy available at the exit. |
| X24 | d024:51-75; sources-24:16-28. Approval, dissent, recommendations and subsequent adoption. | Checked the real tallies, comparison table, recommendation verbs and home prompt. The 30-to-20 record is new. Folders close at line 79. |
| X25 | d025:42-58,66-76; sources-25:10-26. Treaty supremacy and the distinction between reservation and enforcement. | Checked the fishing account, cartoon, discussion and question board. The hunting dispute is new. Folders close at line 80. |
| P20-4 | d020:36-48; sources-20:16,22. | New army expense following the contribution model. The comparison is available in class. |
| P21-4 | d021:43-51; sources-21:10-12. | Different attendance claim after conflicting headlines. Classroom evidence is available. Home prompt missing as reported. |
| P22-4 | d022:43-51; branches:14-20. | New constitutional challenge following the mail-law practice. Classroom evidence is available. Home prompt missing as reported. |
| P24-4 | d024:41-49; sources-24:10. | New speaker and search safeguard following the taxation example. Classroom directions require both judgments. Home prompt missing as reported. |

- Verified the day 19 returns, all intervening classroom ticket handoffs, and day 26's pickup of treaty enforcement and press credibility. The section 2.3 plan provides the later judicial-review, diagram and source returns. Days 29, 31 and 32 were not yet written for direct verification.
- No unsafe activity, compulsory disclosure, simulation of enslavement, forced representation of a nation or invented community testimony was found. The day 23 warning and day 25 drawing limits are explicit.
- Timing judgments are estimates from the written routines, not classroom observations. Historical verification and outstanding browser checks are listed in the section report. No finding relies solely on historical recall.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:us-history-i:20": {"courses/us-history-i/u02-1/d020.md": "3cc57b452229695f"}, "day:us-history-i:21": {"courses/us-history-i/u02-1/d021.md": "ece1090b0e801fde"}, "day:us-history-i:22": {"courses/us-history-i/u02-1/d022.md": "dec02b8e5baacdfa"}, "day:us-history-i:23": {"courses/us-history-i/u02-1/d023.md": "08a0463b01317189"}, "day:us-history-i:24": {"courses/us-history-i/u02-1/d024.md": "ca5ca2d76d3eafd5"}, "day:us-history-i:25": {"courses/us-history-i/u02-1/d025.md": "d86d01dd53633286"}} -->
