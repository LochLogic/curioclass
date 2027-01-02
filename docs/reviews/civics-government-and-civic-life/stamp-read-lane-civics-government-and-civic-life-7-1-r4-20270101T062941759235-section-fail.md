STATUS: FAIL
Line: section civics-government-and-civic-life 7.1

## Reader: clock (its own verdict: fail)

I read the section plan, all nine non-day pieces, the unit plan, the applicable course rules and the relevant data rows. The ordinary classroom schedule can accommodate the repair groups and independent work. The promised scribe provision creates a one-adult conflict across all three days. The materials ledger also needs a small correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-1.md:59,142 and opener.md:12 | FIRM | one-adult | The section offers a scribe throughout while committing the teacher to uninterrupted checks during students' written work on days 100, 101 and 102. The last six solo minutes require 30 × 10 seconds plus 60 seconds for movement and cues = 360 seconds. Even one 30-second dictated revision makes 390 seconds. Day 101 also requires 30 × 5 = 150 seconds of opening checks while students diagram their reasoning. A teacher serving as scribe cannot carry out both jobs in those seconds. Dropping Partners leaves both conflicts intact. | Give the one-adult scribe path its own schedule. During the final six minutes, check one marked feature at each desk for eight seconds, allow 60 seconds for movement and reserve 60 seconds for dictated revisions. This totals 360 seconds. During opening scans, allow the learner to rehearse the explanation and reserve a separate dictation interval before releasing the class. Specify the same arrangement for repair work and a student needing a scribe outside the coached group. Carry these directions into all three days. |
| u07-1.md:57,59 and materials.csv:256,275,345 | SOFT | other | All three days name a board and private answer key. The existing room-board row covers days 74 to 76. The section supplies row omits the board and key, and the private state master covers only days 100 and 101. The board can be used and the daily keys can be generated, so this omission does not prevent teaching. | Extend the room-board row to these three days and record the generated private daily keys as one teacher set for days 100 to 102. Keep the localized answers in the state master. |

Counts: 1 FIRM, 1 SOFT.

**Data fixes for the lead**

- `materials.csv`, row `room board`, change `used_days` from `74 75 76` to `74 75 76 100 101 102`.
- Add the following row to `materials.csv`.

```csv
private daily answer keys 7.1,100,100 101 102,teacher file,room,One generated daily key per lesson. Keep private. Use the matching state master on days 100 and 101.,no
```

**For the layer above:** None. The section can schedule the accommodation within the existing course minutes.

**For the layers below:** Correct the shared scribe conflict on days 100 to 102. Day 102 also has an opening overrun, detailed in the days report.

**Checked / not checked**

- Checked the section's 50-minute schedule, preparation, marking, repair allocation, physical papers and one-adult responsibilities against the unit plan and data.
- Checked the three 45-minute routes and the one-parent routes. The course meets daily. There is no once-a-week route.
- Confirmed the source sheets, incident sheets, family note, state-master instructions and record sheet exist. Daily tickets and answer keys are generated from data.
- Ran the course engine shape lookup. Mechanical reports and question and handoff judgments were assigned to the other readers.
- Timing is a desk simulation using the brief's rates. Preparation and marking have not been classroom-tested. No outside factual claims or memory-based findings were needed for this assignment.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all nine non-day pieces, the unit plan and the relevant course and data records. The three exit situations are distinct from practice and require students to apply what they learned. Five FIRM findings remain in the practice and retry questions. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `work-100.md:28-31`, `u07-1.md:75-78` | FIRM | key | The two Repair cards in `s07-P100-3` repeat both branch-and-level combinations students have just written immediately above them. Together A is federal legislative and Together B is state judicial. Repair A is state judicial and Repair B is federal legislative. The Warm-up also explicitly asks for the state judge. A student can reverse the two completed rows without understanding either distinction. This breaks lessons 39 and 46 on fresh cases. | Replace Repair A with “A federal agency carries out a transport law” and Repair B with “A state legislature votes on a school law.” Require federal executive and state legislative, with the action and jurisdiction clues. Keep the original Together cards. |
| `work-100.md:35`, `items.csv:1078` | FIRM | key | The Calendar notice supplies the complete answer to `s07-P100-5`. Its two sentences identify the only office setting the minimum and exactly what the local office may change. The key requires those same two statements. Although the prompt asks students to mark evidence, the required steps contain no application beyond reproducing the notice. This breaks lessons 1 and 4. | Keep the notice as evidence. Ask “A district already at the minimum wants to cancel two school days without replacing them. Who could lower the minimum? How could the district change its calendar while keeping the current minimum? Mark evidence for both decisions.” Require the state board and a supported local rescheduling that retains the required days. |
| `work-101.md:14-20`, `u07-1.md:100-101,134`, `items.csv:1084` | FIRM | key | The Washington version of `s07-P101-5` directs students back to the very grant they circled and discussed in Together. The separate adoption account supplies the first paragraph's remaining answer. Students outside the repair group have already matched the exact property restriction and its effect in `s07-P101-4`. Combining those completed answers satisfies the Washington key without a new application. The opener expressly permits this version for Washington. This breaks the independent-work requirement and lesson 46. | Retain the adoption, body, grant and cited-limit requirements. Add a fresh proposed law for the second paragraph. For Washington, use a proposal to confine a person without any legal process. Ask how the cited limit affects that proposal. Require application of Article I §3 to liberty. Prepare an equally fresh application of the selected limit in each localized version. Keep the property and initiative bills in the earlier table. |
| `work-101.md:16`, `u07-1.md:102`, `items.csv:1085` | FIRM | key | For `s07-P101-6`, the History paragraph gives both dated events and their different roles in the same two sentences the key accepts. Students can copy the entire paragraph as their explanation. The history note is also read aloud before Partners. This breaks lessons 1 and 4. | Keep the history evidence. Ask “An editor dates the start of Washington's voter powers to the lawmakers' proposal. What date belongs on the label, and why was the earlier action insufficient?” Require November 1912 and the explanation that proposing the amendment did not itself secure voter approval. |
| `u07-1.md:123`, `d102.md:47-49` | FIRM | key | On the many-miss path, the teacher models taxation's concurrent placement and immediately asks students to retry by marking that same column. The new mark can reproduce the placement just supplied. It cannot provide the fresh second try required by lesson 39 and the kit's second-tries check. The initial tax code question is sound. | Keep the tax model as correction. Give a new, explicitly invented constitutional example for the retry, such as a provision allowing both governments to maintain public parks. Ask for its column and the clue supporting it before showing the answer. Keep the school and treaty cases for Partners. |

Counts: 5 FIRM, 0 SOFT.

Data fixes for the lead:

- `items.csv`, `s07-P100-3`: replace `answer`, required `steps` and the meeting sample with federal executive for the agency carrying out the law and state legislative for the legislature voting on the law. Replace the failing sample with a corresponding branch-level confusion. Update `wrongs.csv` for that ID.
- `items.csv`, `s07-P100-5`: replace `stem` with the cancellation proposal above. Require identification of the state board, a permissible local alternative and evidence for each. Update the meeting sample and `wrongs.csv` note.
- `items.csv`, `s07-P101-5`: retain the first paragraph and add application to a fresh proposal in the second. Update the Washington example, required steps, meeting sample and `wrongs.csv` note. Add the matching proposal to the opener's localization instructions and private answers.
- `items.csv`, `s07-P101-6`: replace the stem with the editor's claim above. Require the correct approval date and why proposal alone was insufficient. Update the answer, samples and `wrongs.csv` note.
- Add a fresh unscored day 102 retry row, `s07-P102-10`, with the invented parks provision, concurrent classification and evidence from both grants. Add a corresponding wrong-answer row. Keep `s07-P102-2` for the original tax check.
- Retain existing IDs and increment the versions of changed items and their days.

For the layer above: none. The unit plan allows these fixes while preserving the required goals and exit questions.

For the layers below: The day 101 lawmaking-body retry and day 102 bank repair have additional answer-access faults detailed in the days report. Carry the five section corrections through the affected day and home instructions.

Checked / not checked:

- Checked every section practice and exit stem against its answer, required steps, samples, wrong answers, visible source material and earlier teaching. The three actual exits retain their reserved cases.
- Checked the federal provisions against the [National Archives Constitution transcript](https://www.archives.gov/founding-docs/constitution-transcript), [Bill of Rights](https://www.archives.gov/founding-docs/bill-of-rights-transcript), [Fourteenth Amendment](https://www.archives.gov/founding-docs/amendments-11-27), [McCulloch decision](https://www.archives.gov/milestone-documents/mcculloch-v-maryland) and [constitutional founding history](https://www.archives.gov/founding-docs/more-perfect-union).
- Checked the [Washington Constitution](https://leg.wa.gov/media/bciphbdi/statecon.pdf), including ratification, voter powers, due process and taxation, and [Washington school board authority](https://app.leg.wa.gov/RCW/default.aspx?cite=28A.320.015). Checked Massachusetts against the [Commonwealth Museum's constitutional text](https://www.sec.state.ma.us/divisions/commonwealth-museum/exhibits/v-tour/vt-details/vt-mass-constitution.html), [Massachusetts judicial history](https://www.mass.gov/info-details/john-adams-and-the-massachusetts-constitution) and [chapter 71, section 37](https://law.justia.com/codes/massachusetts/part-i/title-xii/chapter-71/section-37/). The Massachusetts Legislature's two direct pages did not open.
- Checked the opener against the [2025 executive order](https://www.whitehouse.gov/presidential-actions/2025/03/improving-education-outcomes-by-empowering-parents-states-and-communities/), [July 14 stay](https://www.supremecourt.gov/opinions/24pdf/24a1203_new_6j37.pdf), [Public Law 119-21](https://www.govinfo.gov/content/pkg/PLAW-119publ21/pdf/PLAW-119publ21.pdf) and [state and local government overview](https://obamawhitehouse.archives.gov/1600/state-and-local-government).
- Checked the family note's historical references against the [Medicine Creek Treaty](https://goia.wa.gov/resources/treaties/treaty-medicine-creek-1854), [Puyallup Tribe's account](https://www.puyalluptribe-nsn.gov/about-our-tribe/) and [HistoryLink's account of Leschi's execution](https://www.historylink.org/File/5145).
- The printed Washington version was available. Future localized replacements were unavailable. No substantive factual finding rests on memory. The anticipated student errors are identified as memory-based in the course records.
- No figure files or item figures occur in this section. Checked the printed tables and diagram prompts. Timing, handoffs and mechanical checks were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the full section plan, all nine section pieces, the unit plan, the applicable course rules and the relevant ledger rows. I traced the promised work through days 100–102 and checked the receiving pages for retained work and repairs. The section needs two corrections before final reading. The opening repair differs from the unit plan, and the promised access supports do not reach the teaching materials.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-1.md:50,75,78` | FIRM | handoff | `s07.md:44` assigns the small-group branch repair to the opening while other students build the grid in pairs. The section postpones the group to On your own and assigns the others individual patrol work. These are different instructions for organizing the class. The discrepancy also appears on `d100.md:35,57`. | Restore the opening small-group duty sort and the paired grid start required by the unit plan. Use the existing opening scan to identify the group. Keep the later Repair cards for students still needing practice. Reconcile the early paired work with I2 as described under For the layer above. |
| `u07-1.md:142,146` | FIRM | lost | The section promises large linear lists, written talk prompts and an adult who waits for a written reason before helping. `opener.md:12` offers large print, reading and a scribe. The three Other rooms blocks require only an attempt before answers. Neither the opener nor the work sheets give the promised linear alternative or directions for supplying the talk prompts in writing. Large print alone does not convert the grids to ordered lists. | Add a standing direction to the opener to provide each grid as a large-print list with the same headings repeated for each entry, give the discussion questions in writing, and wait for the learner’s written reason before supplying help. Apply it to the branch and levels grids, grant comparison and powers sort. |
| `materials.csv:285,346` | SOFT | handoff | The E102 sheet row ends its `used_days` at 102. A separate folded-return row correctly identifies the same marked paper and its use on 103. The return is covered, but the split naming makes an inventory by sheet title incomplete. | Add 103 to the E102 sheet row’s `used_days` and retain the folded-return row as the description of its changed form. |

Counts: 2 FIRM, 1 SOFT.

**Data fixes for the lead:** In `materials.csv`, row `E102 sheet and half slip`, change `used_days` from `102` to `102 103`. No handbacks.csv change.

**For the layer above:** Reconcile `s07.md:44` with `ENGINES.md:53,99`. The unit directs pairs to begin their grid during the opening, while the sources engine places the required individual Show before release to pairs in Together. If that opening pair arrangement cannot be retained, amend the unit instruction to have the other students begin individual grid entries during the opening repair and compare them after the Together check. Preserve the opening diagnosis and repair.

**For the layers below:** Days 100–102 have the handoff, home-view and sentence-frame faults listed in the days report. Section 7.2 also needs the home repair for E102 on day 103.

**Checked / not checked:**

- Checked the day blocks, six error letters, assessment reservations, all 19 assessment-record mappings, bilingual family note, state master, source-sheet versions and retained organizers.
- Confirmed that the day 100 diagram returns on day 108 and the grant and powers sheets are retained for day 111.
- Both verbose day-shape reports produced no findings for this section.
- The full lesson check and its course-specific fallback stopped because the sandbox had no usable temporary directory. `frame.py check` returned zero failures. The nonprinting lesson checks returned zero failures for all nine pieces.
- This was the assigned promises read. I did not independently assess pacing, solve the questions, inspect rendered pages or verify external factual sources. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:7.1": {"courses/civics-government-and-civic-life/u07-1/e100.md": "085d2f528229b8d8", "courses/civics-government-and-civic-life/u07-1/e101.md": "6dddeeb93bbe7be5", "courses/civics-government-and-civic-life/u07-1/e102.md": "cccdf02062fd3a4b", "courses/civics-government-and-civic-life/u07-1/family.md": "1392c137f61d413f", "courses/civics-government-and-civic-life/u07-1/opener.md": "f7fb10937a474e9e", "courses/civics-government-and-civic-life/u07-1/record.md": "a9820820693ccbd3", "courses/civics-government-and-civic-life/u07-1/work-100.md": "55fff97f7835fd90", "courses/civics-government-and-civic-life/u07-1/work-101.md": "1b738ca65f965d23", "courses/civics-government-and-civic-life/u07-1/work-102.md": "b83c1c87f8798745", "docs/courses/civics-government-and-civic-life/u07-1.md": "1e9a1bcb160712a1"}} -->
