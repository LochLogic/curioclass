STATUS: FAIL
Line: days us-history-i 108

## Reader: clock (its own verdict: fail)

Read Day 108 in full against the section plan, all 15 non-day pieces, the unit plan, relevant course rules, assessment records and CSV rows. Walked the assessment for one adult and 30 students, including the shorter timetable, home, absence and accommodation paths. The opening exceeds its five minutes as written. The independent assessment is feasible with brief evidence notes and careful collection.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/us-history-i/u06-2/d108.md:37-41 | FIRM | timing | Set-up assigns 60 seconds to the private cue and putting materials away, 60 to labeling, 120 to reading prompts and 60 to glosses and writing directions. That totals 300 seconds before distribution. Even with five rows of six passing prepared sets simultaneously, five transfers at two seconds each add 10 seconds before the last student can begin the promised labeling minute. Minimum modeled total is 310 seconds against 300. The 45-minute timetable reserves five additional minutes, so it has the same overrun. | Give 60 seconds for the cue and closing folders, 20 for passing prepared sets while giving the warning, 60 for labeling while reading the goal, 100 for reading the five prompts and pointing to the panels, and 60 for glosses and writing directions. Total 300 seconds. The five prompts contain 125 whitespace-separated words, leaving room for pointing at that pace. |
| courses/us-history-i/u06-2/d108.md:50-52 | SOFT | timing | Collection depends on staggered finishes. The five tasks use all 2,700 independent seconds. Even five simultaneous rows require approximately 10 seconds to pass completed sets forward and another 15 seconds for the teacher to gather five stacks at three seconds each. Collection can overlap finishing, but the last writer has no explicit procedure. | During the final minute, have finished writers stack all three parts face down and pass them forward by row. Collect completed stacks while remaining writers finish. Take the last papers directly at the closing signal. |
| courses/us-history-i/u06-2/d108.md:19,74 | SOFT | other | Private recording is offered, but neither the materials line nor the Unit 6 materials rows provide recording equipment. The paper and scribe alternatives remain usable. | Add a school-provided recording device where available to the materials line and teacher-set row. Specify a scribe when recording is unavailable. |

Counts: 1 FIRM, 2 SOFT. Day 108: 1 FIRM, 2 SOFT.

Data fixes for the lead: In `data/plans/us-history-i/materials.csv:259`, append to the `Unit 6 teacher set` note, “For day 108 provide a school recording device when private recording is selected. Otherwise offer a scribe.” No change to `days.csv` minutes.

For the layer above: none.

Checked / not checked:

- Checked the full 50-minute sitting and the scheduled 45-plus-five-minute sitting. Neither drops an assessment item. The course meets five days a week and specifies no weekly alternative.
- Checked independent work at 8 + 10 + 6 + 10 + 11 = 45 minutes, including six minutes of reading and rereading. The suggested 250 written words leave 39 minutes for reasoning and writing. Brief notes and shared citizenship rules make this plausible.
- Checked the private day 107 return, deferred corrections, supervised makeup, home sitting, accommodation options and day 109 repair allocations. No competing live repair occupies the assessment.
- Checked preparation at 6 + 2 + 2 = 10 minutes and marking at 30 × 4 = 120 minutes. The record has 24 criteria per paper. Four minutes is demanding but possible with single-digit recording and a short cue.
- Verified the assessment pieces, ticket, numbered folders, writing supplies, key and evidence record against the relevant materials rows and source pages. No unsafe classroom action identified.
- Ran the course shape command. Mechanical reports, question validity, historical source verification and independent handoff review were outside this reader's assigned scope.
- Timing estimates are desk estimates from the supplied instructions and untested classroom assumptions. No outside factual claims or external sources were needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read Day 108 in full, including both student sides, the home version, the evidence booklet, the five expanded assessment items, their keys and the scoring record. I checked them against the section and unit plans, earlier teaching and the cited sources. Three separately scored components allow students to copy the expected judgment from the evidence booklet. The remaining questions require reasoning that earlier lessons taught.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/us-history-i/u06-2/d108.md:96`, `evidence.md:18–20`, `items.csv:775` | FIRM | key | **s06-E2, Twain.** S5 and S6 supply the two judgments almost word for word as `key.md:31` gives them. Copying both sentences into the Twain row satisfies the model's entire Twain comparison. The evidence record at `u06-1/record.md:15` scores Twain and limits separately. This breaks `lessons.txt` rules 1 and 4. | Require an inference about the novel's impact from the contrasting judgments. Ask “What does comparing the two reviews show about Twain’s impact?” Require an explicit conclusion supported by both reactions. Accept other defensible conclusions. Two copied summaries alone cannot earn the Twain judgment. |
| `courses/us-history-i/u06-2/d108.md:106`, `evidence.md:26`, `items.csv:776` | FIRM | key | **s06-E3, settlement.** W3 gives the complete conditional settlement mechanism that `key.md:33` expects, including division, negotiation, tribal agreement, congressional approval and settlers. `u06-1/record.md:16` gives that mechanism its own score. A student can copy W3 without explaining any consequence of the conditions. This breaks `lessons.txt` rules 1 and 4. | Retain W3 and ask students to apply its conditions. Replace “Address consent, settlement and how assimilation could affect continuing nationhood” with “Compare consent in W1 and W2. Could settlers obtain remaining farmland under W3 if Congress withheld approval? Explain how assimilation could affect continuing nationhood.” Require the conditional explanation alongside the existing land and continuity reasoning. |
| `courses/us-history-i/u06-2/d108.md:110–114`, `evidence.md:30`, `items.csv:777` | FIRM | key | **s06-E4, Native routes.** C2 supplies both the failed jurisdiction judgment and the treaty and statutory alternatives in the form required by `key.md:35`. Copying its first two sentences into the Native routes cell earns that independently scored component under `u06-1/record.md:17`. The separate membership question does not prevent this. This breaks `lessons.txt` rules 1 and 4. | Replace the interpretive opening of C2 with the case facts and the Court's timing rule. Use “Elk (1884). Born under tribal allegiance, Elk later left his community. The Court considered jurisdiction at ‘the time of birth.’” Retain the treaty or statute extract and dual-membership note. Require students to explain why the later departure did not establish birth citizenship. |
| `courses/us-history-i/u06-2/evidence.md:36` | SOFT | content | **s06-E4, Chinese parents.** “Chinese immigrants barred (1882)” leaves the object of the restriction unstated. A student can read this as an entry restriction, although the scored distinction concerns naturalization. Day 107 explicitly separates the two. | Print “Chinese immigrants barred from naturalization (1882).” |
| `courses/us-history-i/u06-2/d108.md:121`, `items.csv:778` | SOFT | key | **s06-E5.** The prompt requests school and western details. `s06.md:89` specifies two cited sources. The model uses source labels, but the prompt does not tell students to identify their sources explicitly. | Replace “use school and western details” with “cite one school source and one western source.” Continue accepting identifiable source names or labels. |

**Counts:** 3 FIRM, 2 SOFT.  
**Day 108:** 3 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s06-E2`, row 775. Change the comparison sentence in `stem` as above. In `steps`, require a supported inference about Twain's reception from both reviews. Add “Together these show divided reception of the novel’s moral influence” to the meeting `answer` and `samples`. Update the corresponding `wrongs.csv` notes at rows 808–810 and the printed key.
- `items.csv`, `s06-E3`, row 776. Change `stem` as above. Require in `steps` the consequence of withheld ratification. Add “Without congressional approval the proposed purchase could not be completed under W3” to `answer` and the meeting sample. Update `wrongs.csv` notes at rows 811–814 and the printed key.
- `items.csv`, `s06-E4`, row 777. In `steps`, make explicit that the jurisdiction explanation connects birth allegiance with later departure. Update its meeting answer and sample, `wrongs.csv` notes at rows 815–820 and the printed key accordingly. Existing source `U6-16` supports the replacement evidence.
- `items.csv`, `s06-E5`, row 778. Make the suggested source-identification change in `stem`.
- Retain all item IDs and scored components. Recount the student reading after revisions.

**For the layer above:** none. The unit plan permits the necessary source selections and requires the judgments these changes preserve.

**Checked / not checked:**

- Checked all five questions in order, including the identical home assessment. Day 108 is a Check day with no additional warm-up, partner, practice or exit questions. Checked the title, spoken goal, glosses, response labels, opposite side, supplied evidence and private-cue instructions for disclosed answers.
- **E1.** Teaching at `d099.md:44–48,58–64` and `d100.md:38` establishes the economic chain and the difference between a ruling and recovery. Checked `U6-08` [Cumming](https://www.law.cornell.edu/supremecourt/text/175/528) and `U6-09` [Brown](https://www.archives.gov/milestone-documents/brown-v-board-of-education). Neither selection supplies the intergenerational explanation.
- **E2.** Teaching at `d100.md:42–54` and `d101.md:42–56` establishes opportunity, representation, reception and limits. Checked `U6-10` [Howard charter](https://www.govinfo.gov/content/pkg/STATUTE-14/pdf/STATUTE-14-Pg438.pdf), `U6-45` [Howard history](https://howard.edu/about/history), `U6-80` [normal schools](https://suny.buffalostate.edu/news/1871-2021-short-history-education-united-states), `U6-11` [Cambridge Tribune review](https://chesnuttarchive.org/item/ccda.rev00221) and `U6-12` [the two 1885 reviews](https://twain.lib.virginia.edu/huckfinn/concordcon.html). The last source was available through indexed search text.
- **E3.** Teaching at `d102.md:48,60–64`, `d103.md:40`, `d104.md:40–44` and `d105.md:44–58` establishes consent, allotment and continuing political authority. Checked `U6-13` [Fort Laramie Treaty](https://www.archives.gov/milestone-documents/fort-laramie-treaty), `U6-14` [Sioux Nation](https://www.law.cornell.edu/supremecourt/text/448/371) and `U6-15` [Dawes Act](https://www.archives.gov/milestone-documents/dawes-act). The scoring instructions appropriately accept a qualification about the different descriptions of the signature populations.
- **E4.** Teaching at `d107.md:44–62` and `sources-107.md:10–22` establishes the legal distinctions. Checked `U6-07` [Fourteenth Amendment](https://www.archives.gov/milestone-documents/14th-amendment), `U6-16` [Elk](https://www.law.cornell.edu/supremecourt/text/112/94), `U6-17` [Wong Kim Ark](https://www.law.cornell.edu/supremecourt/text/169/649), `U6-18` [Yick Wo](https://www.law.cornell.edu/supremecourt/text/118/356), `U6-21` [Minor](https://www.law.cornell.edu/supremecourt/text/88/162), `U6-34` [dual citizenship](https://www.bia.gov/faqs/are-american-indians-and-alaska-natives-citizens-united-states) and `U6-98` [tribal enrollment authority](https://www.bia.gov/guide/tracing-american-indian-and-alaska-native-aian-ancestry).
- Checked the statutory applications against `U6-19` [1855 citizenship law](https://www.govinfo.gov/content/pkg/STATUTE-10/pdf/STATUTE-10-Pg604.pdf), `U6-20` [1870 naturalization law](https://www.govinfo.gov/content/pkg/STATUTE-16/pdf/STATUTE-16-Pg256.pdf), `U6-33` [racial eligibility](https://www.archives.gov/publications/prologue/2002/summer/immigration-law-1), `U6-51` [marriage and naturalization](https://www.archives.gov/publications/prologue/1998/summer/women-and-naturalization-1.html) and `U6-78` [Chinese Exclusion Act, section 14](https://www.archives.gov/milestone-documents/chinese-exclusion-act).
- **E5.** Checked agency at `d100.md:37–44`, counterclaim and reply at `d091.md:45–58` and `d096.md:53`, and evidence limits at `d105.md:56–58`. The packet supplies relevant facts without supplying the integrated argument.
- No assessment drawings or figure codes were present. No historical finding rests on memory. Mechanical gates, timing and interday handoffs were outside this reader's assignment.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read Day 108 against the complete unit and section plans, all section pieces, the relevant course records and the neighboring days. The assessment carries all five item IDs, and Day 109 provides the group repair and independent retry. Three FIRM findings remain, including a mechanical failure on the assessment return, an unaccounted late ticket and a discrepancy in the promised packet reading count.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d108.md:82`, `d109.md:37` | FIRM | mechanical | The lesson check reports that items 1 through 5 are judged after class but Day 109 never hands back “day 108's assessment.” The receiving page actually returns the three papers, but its wording fails the explicit recognition rule in `LESSON-DAY.md:357–360` and `scripts/lesson.py:543–549`. | In Day 109's opening minute, replace “day 108 questions, Evidence and marked responses” with “day 108's assessment (questions, Evidence and marked responses)”. Retain the private return and existing minutes. |
| `d108.md:19,37` | FIRM | handoff | `u06-2.md:80` promises that each late ticket marked after class comes back at the next opening. `d107.md:38,98` collects and finishes marking late Day 106 tickets. Day 108 specifies only yesterday's ticket and process cue. A student who completed X106 late on Day 107 has no named return of that marked paper. | Include any late `s06-X106` in the numbered folder alongside `s06-X107`. Return both face down in the existing first minute. Read only the process cue and put both away. Preserve the separate scope correction on Day 109. |
| `d108.md:88–121`, `questions.md:8–41` | FIRM | content | `u06-2.md:224` explicitly requires the entire packet, including prompts, to fit 450 words and allocates 139 to Freedom after 1877. The lesson counter finds 51 frame words and 124 prompt words on Day 108. With Evidence's 311, that is **486 words**, 36 over the promised total. The separate question sheet counts 176 with its title and name line. The general read-aloud exception does not fulfill this section's explicit all-text promise. | Reconcile the question sheet and student page with the 139-word allocation, retaining all scored distinctions, and recount both with the expanded item stems. If that cannot be done, follow the section plan's instruction to flag the cap for the lead before printing. |
| `d108.md:64`, `d109.md:75–81` | SOFT | handoff | At home the adult marks one passage, but the following day expects an assigned Revision and transfer letter. The home instructions leave the selection of that letter implicit. | After marking the passage, direct the adult to select its matching error letter from the Section 6.2 key and retain the corresponding repair and fresh panel for tomorrow. |
| `ledger.csv:711–715,1398` | SOFT | other | The five reserved assessment cases remain marked `planned`, with blank day values, although the assessment is now written and its general Day 108 entry is present. | Promote the five existing case entries to Day 108 through the ledger command, preserving their reservation notes. |

**Counts:** 3 FIRM, 2 SOFT. Day 108: 3 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `handbacks.csv:204` — Append to the existing Day 107 to 108 Set-up note that any late `s06-X106` completed on Day 107 accompanies the private return, remains covered and receives no assessment-day teaching. Keep the one-minute allocation.
- `ledger.csv:711–715` — Set `day=108` and `stage=written` for the five existing `u06-2` assessment case entries through `ledger.py`.
- No change to the assessment item IDs, standards, scoring criteria or `days.csv` minutes.

**For the layer above:**

- `s06.md:89,166–169`, `u06-2.md:241` — Item 4's listed errors are D and N, confirmed by `wrongs.csv:821–822` and `key.md:37`. The response allocation posts item 4 under school mechanism, whose available letters are A, B and C. Specify that an item 4 error D receives the evaluation repair and an item 4 error N receives the citizenship repair, while the writer still revises the original paragraph. Retain the school route for a school-mechanism miss. Align the posted grouping on Day 109 with that clarification.
- `u06-2.md:224` — The stated 139-word question-sheet count is stale. Reconcile the packet as specified in the third finding. This is the same discrepancy, counted once.

**Checked / not checked:**

- Checked the Day 107 process cue, Day 108 collection and scoring, Day 109 paper return, six-minute groups, four-minute parallel retry, separate outstanding corrections, revision and subsequent Day 110 access retry.
- Traced all sixteen assessment error letters A through P to the repair sheets and parallel questions. Checked the distinction between the two uses of N, interview scope and citizenship routes.
- Checked assessment IDs, response spaces, key correspondence, material names and `used_days`, home instructions, makeup sitting and shorter calendar.
- Both `dayshape.py report` commands produced no finding naming Day 108 or `u06-2.md`. `frame.py check us-history-i` returned zero failures.
- The full `lesson.py check` stopped because the sandbox had no usable temporary directory. The read-only course checker with print rendering disabled reproduced one section failure, reported above. Printed sides were not verified.
- This was the assigned handoff read. Independent timing feasibility, blind question solving and external historical fact verification were outside this reader's scope. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:us-history-i:108": {"courses/us-history-i/u06-2/d108.md": "21b01d1cd5c06fc5"}} -->
