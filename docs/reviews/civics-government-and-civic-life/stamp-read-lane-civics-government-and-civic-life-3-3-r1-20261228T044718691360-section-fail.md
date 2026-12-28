STATUS: FAIL
Line: section civics-government-and-civic-life 3.3

## Reader: clock (its own verdict: fail)

I read the section plan, opener, three source sheets and three evidence sheets against the unit plan, course timing rules and relevant ledger rows. The ordinary 50-minute allocations can work with one adult and 30 students. Day 41's shorter route loses the time allocated to its guided check. The section needs a correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-3.md:105,109-114` | FIRM | timing | Day 41 names an extra comparison as the first cut. Its only five-minute Together block contains the state and local model, every student's mark and the correction. There is no separate five-minute extra comparison to remove. Keeping the listed work takes 5 + 10 + 5 + 10 + 15 + 5 = 50 minutes in a 45-minute period. Dropping Together transfers its required check into the ten minutes already reserved for Repair 40 by `handbacks.csv:68` and `s03.md:116`. | Put five minutes of optional comparison inside Teach. Retain five minutes of core teaching, five minutes of Together for the park model and check, ten minutes of guided consent work, fifteen independent minutes and the five-minute exit. With the opening, the short route becomes 5 + 5 + 5 + 10 + 15 + 5 = 45. Change `drop_first` to `Teach: extra comparison` and specify the retained teaching steps. |
| `u03-3.md:68,112-113`, `opener.md:16` | SOFT | one-adult | The general repair directions put the small group in independent investigation. Day 41 specifically reserves guided comparison for that repair and protects all fifteen independent minutes. Following the general direction on that day would leave the group only 15 − 10 = 5 independent minutes. The specific day block supplies a workable exception. | State the Day 41 exception in both general directions. Run the repair during Together: consent and observe silently during independent work. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead: none. The proposed short route preserves the full-day allocations in `days.csv:42` and the ten-minute repair in `handbacks.csv:68`.

For the layer above: none.

For the layers below: Days 40 and 41 need workable retrieval checks. Day 41 needs its guided check separated from its repair. All three exits need earlier individual scans. Details follow.

Checked / not checked:
- Checked the section's allocations, preparation, paper quantities, fifteen simultaneous pairs, repair branches, marking and returns.
- Checked the 50-minute and 45-minute routes. The approximately 150-day route retains these three days. The course has no once-a-week route.
- Checked the source sheets, evidence panels, carried diagram, bill path, teacher record and key against the materials rows and available files.
- No unsafe activity identified.
- Mechanical checks, question quality and substantive hand-off review were outside this reader's assignment. No outside sources or memory-derived factual claims were needed. Timing estimates are untested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all seven supporting pieces, the unit plan and the relevant course rules and data. Three FIRM findings stand. Two independent investigations repeat material already solved in the model. The appointment exit also supplies the sequence its key rewards. The comparison and postal exits require genuine application.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-3.md:27-31`, `evidence-40.md:10-12`, `items.csv:209` | FIRM | key | E40 prints the Senate consent requirement, the House impeachment power, the Senate trial and the conviction threshold together. A student can reproduce these statements in order and satisfy all three printed look-fors, without identifying the consequence of the President's mistake. This breaks `lessons.txt:36,50`. The section key also stops at trial, although the actual teacher key requires conviction. | Keep the provisions required by `s03.md:193`. Ask “The President says the ambassador can begin work immediately. Is that correct? Explain what must happen first. Would a House vote to impeach another official settle whether that official leaves office? Explain who decides and what result removes the official.” Require both decisions and their reasons. Add the conviction requirement to the section key. |
| `u03-3.md:87-88`, `sources-40.md:17-25`, `d040.md:37,47` | FIRM | key | The teacher models a department secretary's nomination, Senate consent and presidential appointment. Independent file A follows precisely that route for the same office. `lessons.txt:42` requires a different independent case. The judge's acquittal in B provides a different outcome but does not repair A. | Keep the independent secretary file required by `s03.md:223`. Model a Supreme Court nomination that stops when the Senate withholds consent. Leave the successful secretary appointment for students to trace. Keep the ambassador reserved for E40. |
| `u03-3.md:133-135`, `sources-42.md:17-27`, `d042.md:35,45`, `items.csv:414-415` | FIRM | key | The teacher explains the lawful bank, constitutional restrictions and Maryland's interference. The sheet supplies the two holdings and their connection. The independent directions then supply borrowing and the bank's use for borrowed funds. The key accepts the same general explanation already given, without requiring the new borrowing application. Both the causal link and the nickname explanation can be reproduced from the model. This breaks `lessons.txt:40-42,50`. | Preserve the historical case required by `s03.md:225`. Model collecting taxes and explain the holdings. For independent work give an invented argument that the borrowing power permits borrowing but forbids Congress to create any unnamed institution to manage the funds. Ask students to evaluate it, explain how the bank could serve borrowing, and explain what would change in the supremacy argument if the federal measure lacked constitutional authority. Remove the supplied borrowing explanation. Require the application and conditional reasoning in the key. |

Counts: 3 FIRM, 0 SOFT.

Data fixes for the lead:

- `items.csv`, `s03-X40` — replace the stem as above. Set the look-fors to `nomination insufficient and Senate consent required | House impeachment alone insufficient | Senate trial and conviction required for removal`. Align the answer and passing sample. Retain errors O and E in `wrongs.csv`.
- `items.csv`, `s03-P42-6` — require a supported borrowing application and the consequence of an unauthorized federal measure for the supremacy argument. `s03-P42-7` should require explaining the nickname through that particular application. Align both answers, samples, steps and corresponding `wrongs.csv` notes.
- `ledger.csv:434,438` — retain the secretary investigation and historical bank case. Add separate rows for the unsuccessful Supreme Court nomination model and the invented borrowing argument. Preserve the reserved cases at lines 439-441.

For the layer above: `s03.md:193` should add “Senate conviction is required for removal” to the E40 key and require the two case-specific decisions in the prompt. The existing key ends at trial. Article II, section 4 of the [Constitution](https://www.archives.gov/founding-docs/constitution-transcript) and the unit's own assessment key at `s03.md:53` require conviction. Keep the named constitutional provisions and the existing appointment and impeachment goals.

For the layers below: Apply the three changes above to the corresponding teacher, student and home directions. The separate day-level findings follow.

Checked / not checked:

- Checked all section questions, source passages, reverse-side evidence, diagram blanks, guided tables and the corresponding item and error rows.
- Verified constitutional provisions against the [National Archives transcription](https://www.archives.gov/founding-docs/constitution-transcript), the override denominator against [House Practice, chapter 57](https://www.govinfo.gov/content/pkg/GPO-HPRACTICE-115/html/GPO-HPRACTICE-115-58.htm), and both bank holdings against [McCulloch v. Maryland](https://www.archives.gov/milestone-documents/mcculloch-v-maryland).
- Checked the comparison against [Parliament and the Government](https://www.parliament.uk/about/how/role/relations-with-other-institutions/parliament-government/), [Parliamentary sovereignty](https://www.parliament.uk/about/how/role/sovereignty/), [Commons confidence](https://www.parliament.uk/site-information/glossary/confidence-motion/), [English council duties](https://www.gov.uk/understand-how-your-council-works) and [State and Local Government](https://obamawhitehouse.archives.gov/1600/state-and-local-government).
- The anticipated error frequencies remain memory-based as labeled in the plan. No factual finding here rests solely on memory.
- Mechanical checks, timing and handoffs were outside this reader's assigned scope. No rendered pictures occur in these pieces.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, opener, three source sheets and three evidence sheets against the unit plan, relevant course rules, ledger rows and adjoining sections. The three exit cases and the reserved assessment cases are distinct. The plan loses two day 41 requirements from the unit plan, gives conflicting directions about the shortened lesson and repair groups, and promises source information the pieces do not supply. The section needs a fix round before final reading.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u03-3.md:105,111-112` | FIRM | handoff | The five-minute Together holds the check of every student's mark and the response to a wrong grant. `drop_first` names an extra comparison, but neither Together block is identified as that optional comparison. Dropping the five-minute block as written loses the promised check. `lessons.txt:14,20` protects it. | Name the five-minute block `Together: extra comparison`. Put the park model in Teach and the required mark, scan and correction at the start of `Together: consent`. Explicitly retain them on the 45-minute path. Reconcile the repair allocation with the finding below. |
| `u03-3.md:47,68,109-113`; `opener.md:16` | FIRM | handoff | The general directions send a small repair group to the first ten independent minutes and a widespread miss to five independent application minutes. Day 41 expressly protects all 15 independent minutes. `s03.md:116,210` and `handbacks.csv:68` put this repair in guided comparison. The opener gives no exception. | State the day 41 exception in both general directions and the opener. Route O and E to the guided comparison after the common model, with separate work for each need and no withdrawal from the independent chart. Give the grant check and national comparison their own stated places in the guided sequence. |
| `u03-3.md:109` | FIRM | lost | `s03.md:224` promises retrieval of officials and agencies on day 41. The opening instead retrieves Parliament and reconstructs nomination and consent. Neither asks students to recall an agency's relationship to an official. | Keep the Parliament retrieval. In the remaining opening work have students name the executive official and agency from day 39 and distinguish their jobs before rebuilding the appointment arrow. Supply the corresponding practice row and expected answer. |
| `u03-3.md:110-113`; `sources-41.md:15,19-25,35-44` | FIRM | lost | `s03.md:224` requires students to chart British branches **and local services** beside American institutions. The guided chart has only law, administration and courts. The two remaining records are American. The English service appears in prose and in a comparison that disappears on the short path. There is no British local-service entry to complete. | Add a local-services row to the guided comparison. Have students enter the English council's assigned service and the American town's assigned park duty under the applicable grant. Keep this row on both calendars and include it in the guided practice item and key. |
| `u03-3.md:64`; `sources-40.md:13-19`; `sources-41.md:13-17`; `sources-42.md:13-19`; `evidence-40.md:10`; `evidence-42.md:10` | FIRM | lost | The section and `s03.md:134` promise maker, date, audience and purpose beside real selections. The constitutional panels omit audience or purpose, and the institutional accounts collapse several makers into unnamed guides with no dates. The source pieces also omit the individual rights lines required by `LESSON-DAY.md:441-445`. The CSV records alone do not deliver those details to students. | Give each constitutional panel a compact Convention, 1787, audience and governmental-purpose credit. Attribute the institutional summaries to the relevant makers in `sources.csv`, marking undated references as undated. Retain Marshall's existing context. Add the applicable public-domain or original-paraphrase line under each selection. |
| `opener.md:16`; `handbacks.csv:70,72` | FIRM | handoff | The opener and these repair notes use “more than ten” while `s03.md:116`, `u03-3.md:68` and `UNIT-PLAN.md:114` require more than a third. In a class of 24, nine misses trigger whole-class repair under the plan and small-group repair under the opener. | Replace the fixed head count with “more than a third of the class” in the opener and both handback notes. |
| `u03-3.md:29` | SOFT | key | The abbreviated E40 answer ends at Senate trial. `items.csv:209` and `u03-4/key.md:48` explicitly require conviction for removal. The section's own error E contrast supplies the missing distinction elsewhere. | Complete the answer with “The House charges and the Senate tries and must convict for removal.” |
| `u03-3.md:144,156` | SOFT | other | The plan describes units 1 and 2 as planned only and several references as still needing checks. The earlier lessons now exist, including `d005.md:35-41`, `d006.md:44` and `d024.md:39`. The pertinent source records have checked statuses. | Update the production notes to identify the existing retrieval lessons and checked reference rows. Retain the instruction to reconstruct the examples for students who need them. |

Counts: 6 FIRM, 2 SOFT.

Data fixes for the lead:

- `handbacks.csv:70,72`, replace “more than ten misses” with “more than a third of the class miss”.
- `handbacks.csv:68`, retain `40,41,Repair 40,consent,10` and specify separate O and E contrasts and rechecks, preserving all 15 independent minutes.
- `items.csv`, add `s03-P41-8`, day 41, practice, `D2.Civ.4.6-8`, `limits`, unscored. Ask “Which official headed the department in yesterday's diagram? What did the agency do under the law?” Accept the department secretary heading the department and the agency implementing its assigned law. Add the matching wrong-answer row for P.
- `items.csv:409`, `s03-P41-6`, retain the national comparison and court difference. Add the assigned English and American local services to the stem, answer, look-fors and samples. Update its corresponding `wrongs.csv:366` explanation and increment the item's version.
- `days.csv:43`, set the blank `note` for day 42 to `lit:RH.6-8.4`, consistent with `frame.md:86-89`, `scope-and-sequence.md:5`, `s03.md:195` and `u03-3.md:9`. Refresh generated tables through the normal script.

For the layer above:

- `s03.md:193` should include Senate conviction in the E40 answer when this key is next synchronized. Its abbreviated answer is the source of the wording difference noted above. The existing error E contrast and assessment already require the distinction.
- The missing day 42 literacy note is identified under Data fixes. No change to the instructional goal or standard is needed.

For the layers below: The day pages lose the planned accountability question, sentence frame, separate repair routes, home feedback, carried papers and no-printer source work. Day 42 also gives conflicting instructions about custody of its source sheet. See the days report.

Checked / not checked:

- Read the kit lessons first, the complete unit and section plans, all seven section pieces, the named course rules and the applicable CSV rows. Traced the adjoining day 39 and day 43 promises and the reserved assessment cases.
- Verified that all three evidence texts match the section plan and that the exit stems match their item rows. The named teacher key matches the three exit answer rows.
- Both verbose day-shape reports found no in-scope fault. They flagged the unrelated unit 10.1 plan for day 151.
- The full filtered lesson check stopped because the sandbox had no writable temporary directory. The course-specific check with printing disabled found zero failures in the three days and seven pieces. The frame check found zero failures. Printed fit was not checked.
- This was the promises-between-pages read. I did not independently solve the questions, assess general pacing or verify external historical claims. No finding rests on memory. The plan itself identifies its anticipated errors as memory-based.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:3.3": {"courses/civics-government-and-civic-life/u03-3/evidence-40.md": "e8df650ecd6a4036", "courses/civics-government-and-civic-life/u03-3/evidence-41.md": "bbabfed7dbb597df", "courses/civics-government-and-civic-life/u03-3/evidence-42.md": "ee4e44f97b81a0d4", "courses/civics-government-and-civic-life/u03-3/opener.md": "de7bcd9efddb6342", "courses/civics-government-and-civic-life/u03-3/sources-40.md": "b2063eedf7cdc392", "courses/civics-government-and-civic-life/u03-3/sources-41.md": "62eb9b11b286f6bc", "courses/civics-government-and-civic-life/u03-3/sources-42.md": "28a08e90753f35f1", "docs/courses/civics-government-and-civic-life/u03-3.md": "4d1ee105b8c19268"}} -->
