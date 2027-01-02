STATUS: FAIL
Line: section english-language-arts-grade-7 4.3

## Reader: clock (its own verdict: fail)

I read the complete section plan, all ten supporting pieces, the unit plan and the applicable course rules and data. I walked the full, shortened and home schedules, including the repair branches, for one teacher and 30 students. Two timing faults prevent a pass. The prepared discussion exceeds its allocation when the kit's minimum turn length is applied, and the planned preparation allowance omits five equipment minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-3.md:100,106` | FIRM | timing | Day 96 gives six 35-second speaking turns. Kit 21, `docs/pipeline/kit/voice.txt:9`, requires at least 45 seconds per turn. Both classroom routes need 30 seconds for preparation, 30 for the jot, 30 × 5 = 150 for the scan, 15 for redirection, 6 × 45 = 270 for speaking and 45 for recording. That totals 540 seconds in 480, even with all 15 pairs speaking simultaneously. | Keep the eight minutes. Use four 50-second turns and ten seconds for the switch. A paraphrases and asks, B responds with evidence and asks a reciprocal question, A weighs B's evidence and answers with evidence, B weighs A's evidence. Keep the individual written decision. The total becomes 30 + 30 + 150 + 15 + 200 + 10 + 45 = 480 seconds. Carry this into `d096.md:35-39` and adjust the five-minute home exchange to the same four-turn structure. |
| `u04-3.md:80,92,102` | FIRM | timing | The section explicitly adds six preparation minutes when equipment is listed. Day 96 uses the shared player, confirmed by `materials.csv:165` and `d096.md:14,25`. Six minutes copying, three ordering and six for equipment make 15 minutes against `prep_min: 10`. The day allows only one minute for cueing. | Set day 96 `prep_min: 15` in the section and day. Add `prep_why` naming shared playback. Give six minutes to setting out, cueing and checking both passages and the display. Retain the live-reading alternative with its shorter preparation. |
| `u04-3.md:84,147` | SOFT | one-adult | Day 98 has no spare time between conferences on the retry route if every conference starts after the retry. Five repair minutes + two retry minutes + eight one-minute conferences = all 15 reading minutes. Seven changes of reader at even three seconds each would require another 21 seconds. The independent retry and the students' own check make a workable overlap possible, but the sequence is unspecified. | Start the first conference during the independent retry, after displaying Moss 7. Reserve the final 50 seconds of the retry for ten five-second checks. Use minutes 8 to 15 for the remaining seven conferences and their changes. State the sequence on `d098.md:50-54` too. |
| `u04-3.md:80,193`; `sources.md:8-44` | SOFT | other | The section requires a folded source log. Its first use is day 99, whose preparation names only slips, returns, Jowett and the display. The log exists, but there is no instruction for getting 30 usable copies into the folders. At even three seconds per fold, folding separately costs 90 seconds of the three-minute ordering allowance. | Put a flat copy of the Source log into each prepared reading set before day 99 and remove the unnecessary fold requirement. Name the log in the day's copying and ordering instructions and count it as the second new printed item if issued separately. |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead: none. The preparation totals and print counts implicated here are in the plan and day headers.

For the layer above: none. The unit's eight-minute discussion and the prescribed 40-minute schedule can both stand.

For the layers below: Apply the two day 96 corrections and the day 98 conference sequence above. Clarify the day 99 source-log preparation. The days report records additional observations separately.

Checked / not checked:

- Checked all four 50-minute and 40-minute routes, the home adaptations, class size, preparation, marking and the repair and retry branches.
- Checked the named source passages, printed pieces, prior discussion record, reading log, playback script, access sheet and applicable CSV rows.
- Ran the read-only course shape command. The brief assigns mechanical checks and the independent question and handoff reviews to the other readers.
- Found no unsafe classroom action. Timing is a desk calculation using the supplied rates and page instructions, without a classroom trial. No outside factual claim or memory-based source was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all ten non-day pieces, the unit plan, the relevant course records and the numbered readings. I independently solved the questions against the available student materials. One retrieval question exposes its answer in the prescribed reading sequence. The four exit keys otherwise support the reasoning requested by their respective unit-plan questions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-3.md:144 | FIRM | key | The day 98 opening asks students to read the first two sentences of Moss 8 and then recall his recommendation and a reason. The third sentence prints the recommendation, and the second supplies a reason. The complete paragraph is available in `texts/g7-u4-03.md:63`. A student can copy the answer to `s04-P98-1b` without retrieving it. This breaks lessons 1 and 50. | Ask for the recommendation and reason with the editorial closed. Then open Moss 8, verify the response and bracket the two independent thoughts. Reverse the corresponding order in the student item and day instructions. |
| u04-3.md:124-125 | SOFT | key | The demonstration and individual gap check both use the common-sheet model. The demonstration risks identifying the missing link before students label it. The subsequent comparison with eligibility still requires an additional inference. | Demonstrate finding a missing explanation on a different short example. Reserve the common-sheet example for the individual judgment before discussion. |
| u04-3.md:124,128 | SOFT | key | The planned election-versus-drawing contrast anticipates the claim and alternative on E97. The exit still requires independent organization and two relevant editorial passages, so the complete answer is unavailable. | Demonstrate acknowledgment using an alternative about pictures versus written answers. Retain the election and drawing positions in the source readings and exit. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: In `items.csv:578`, `s04-P98-1`, replace the stem with “a. With the editorial closed, recall what Moss recommends and give one reason. b. Open Moss 8 and verify your answer. Bracket the first two independent thoughts and explain their tension.” Retain both existing scoring requirements.

For the layer above: `DEFAULTS.md:13` prohibits cards invented for exits, while `s04.md:244,257-260` explicitly supplies four such cards. E98 is particularly clear because its item has no anchor-text dependency. The lead should reconcile the unit's commissioned exit cards with the course rule, specifying whether reserved original writing samples are permitted for these writing-analysis tasks. The section reproduces the assigned cards, so I have not counted this upstream conflict against it.

For the layers below: Correct the day 98 opening order and the independent question and key faults identified in the days report.

Checked / not checked:

- Checked every section piece, the corresponding item and diagnostic rows, and the source texts students receive. No question in this section depends on a drawing.
- Verified the historical distinctions against [Aristotle, The Athenian Constitution, sections 42 and 43](https://classics.mit.edu/Aristotle/athenian_const.2.2.html) and [Blackwell, Athenian Democracy, an Overview](https://generales.uprrp.edu/humanidades/wp-content/uploads/sites/5/2018/09/AthenianDemocracy.ABriefOverview.pdf).
- The registered Columbia scans of Jowett [page 117](https://www.columbia.edu/cu/lweb/digital/collections/cul/texts/ldpd_7914460_001/pages/ldpd_7914460_001_000001141.html), [page 118](https://www.columbia.edu/cu/lweb/digital/collections/cul/texts/ldpd_7914460_001/pages/ldpd_7914460_001_000001142.html) and [page 120](https://www.columbia.edu/cu/lweb/digital/collections/cul/texts/ldpd_7914460_001/pages/ldpd_7914460_001_000001144.html) were inaccessible through the web tool. The repository transcription and a [second published excerpt](https://pohlmanpavilion.weebly.com/uploads/2/1/2/6/21268594/considering_the_evidence_political_authority_in_classical_civilizations.pdf#page=2) support the relevant interpretation. Exact scan comparison remains unchecked.
- No finding rests on memory. Mechanical checks, minutes and handoffs were excluded by the assigned reader role.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all ten pieces, the unit plan, the relevant course rules and ledger rows, and the receiving pages for the section's hand-offs. The five argument components, formative writing, source records and assessment trail are accounted for. One required contrast disappears on two versions of day 99. The section needs a correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-3.md:69,163-168` | FIRM | lost | `s04.md:170,189` requires the water-clock contrast for error I on day 99. The section makes that entire example the first thing to drop. `d099.md:69,80` consequently removes it at home and in the 40-minute lesson. The herald example teaches a limit but omits the specified contrast. | Move the short water-clock claim, shared need and one local difference into the retained analogy demonstration. Make the additional testing of local speaking times the five-minute extension that drops first. Carry that distinction into both day 99 alternatives. |
| `u04-3.md:60,126` | SOFT | handoff | The summary routes only a source-location correction to day 97. The detailed day block and `handbacks.csv:185` also route a missing alternative there. The repair exists, but the summary could misdirect sorting. | Change the day 97 entry in line 60 to “a missing source location or alternative.” |

Counts: 1 FIRM, 1 SOFT.

Data fixes for the lead: none. The existing error I entry in `errors.csv:102` already specifies the required contrast.

For the layer above: Reconcile `DEFAULTS.md:13` with `s04.md:244,257-260`. The default prohibits invented exit cards, while the unit expressly commissions these four cards. State the approved exception for unit-plan-specified original argument stimuli or replace the conflicting unit specifications. The section follows the specific unit assignments. I have not counted that upstream conflict against it.

For the layers below: Restore the day 96 in-class argument check and promised language support, distinguish home working copies from clean exit copies, and restore student sentence combining on day 98. Carry the day 99 contrast correction into both alternative versions. See the days report.

Checked / not checked:

- Read the section plan, opener, argument guide, argument map, source log, writing page, short models and E96 through E99 in full.
- Compared all four day blocks with their headers, parts, minutes, `Show:` moves, first cuts, item rows and supporting materials.
- Traced the day 92 and 95 returns, day 96 writing feedback, daily repairs, day 100 drafting, day 101 closing contrast and day 107 assessment records through the day 108 return.
- Both `dayshape.py` reports completed with no finding for section 4.3. `frame.py check` reported zero failures.
- `lesson.py check` stopped at `scripts/lesson.py:4268` because the sandbox has no usable temporary directory. The read-only day and piece checks reported no FAIL for these files. Printed fit remains unverified.
- No outside research was required for this assigned hand-off read. Findings rely on the repository text and data. The section's anticipated errors are labeled as originating from memory.
- Independent timing and question-solving reviews were outside this assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:4.3": {"courses/english-language-arts-grade-7/u04-3/e96.md": "5eaeb603654931a8", "courses/english-language-arts-grade-7/u04-3/e97.md": "1c454c68e581f450", "courses/english-language-arts-grade-7/u04-3/e98.md": "2a60610a5c76d3d7", "courses/english-language-arts-grade-7/u04-3/e99.md": "c5b1c60fe0f9e635", "courses/english-language-arts-grade-7/u04-3/guide.md": "75e9c72a125d97f2", "courses/english-language-arts-grade-7/u04-3/map.md": "e57161062021442a", "courses/english-language-arts-grade-7/u04-3/models.md": "b4885bcbace29fb4", "courses/english-language-arts-grade-7/u04-3/opener.md": "2c522a29ef7cd3c1", "courses/english-language-arts-grade-7/u04-3/sources.md": "e49695036f2e872c", "courses/english-language-arts-grade-7/u04-3/writing.md": "8e05c585b8c6fee7", "docs/courses/english-language-arts-grade-7/u04-3.md": "f632cbf7331c12c5"}} -->
