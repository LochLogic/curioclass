STATUS: FAIL
Line: days world-history-i 151-153,155

## Reader: clock (its own verdict: fail)

I read Days 151, 152, 153 and 155 in full and walked each block for one adult and 30 ninth graders. The nominal totals reach 50 minutes, and the named cuts reach 45 minutes. The required individual checks exceed their assigned time on both paths. Two recurring timing faults and two softer implementation issues remain after excluding the faults already counted against the section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d151.md:32-46`, `d152.md:33-45`, `d153.md:33-43`, `d155.md:31-37` | FIRM | timing | The prescribed opening scans run faster than the brief's minimum of three seconds per mark and five per written answer. **151** Warm-up needs 30 + 90 + 90 = 210 seconds in 180. Together needs 120 + 60 + 90 + 60 + 120 = 450 in 420. **152** Warm-up needs 60 + 120 + 90 = 270 in 240. Together needs 120 + 60 + 150 + 60 = 390 in 360. **153** Warm-up needs 60 + 60 + 90 = 210 in 180 even for labels alone. Reading the actual questions promised in `u10-6.md:202` costs 150 seconds instead of 90. Together needs 30 + 30 + 90 + 15 = 165 in 120, before checking row totals. **155** Opening, priority, retrieval, a single-mark scan and retry need 60 + 60 + 60 + 90 + 60 = 330 in 300. These are favorable lower bounds. Every shortened path retains these parts. | **151** Use 30 seconds to open, 60 to write and 90 to scan. Reduce the initial Together model to 90 seconds. **152** Use 30 seconds to open, 120 to write and 90 to scan. Reduce the initial Together discussion to 90 seconds and allow 150 to read reasons. **153** Use two minutes for row submission and writing, then three minutes for the class question, marking, a 90-second scan and a 30-second repair. Read each supporting question with its evidence link in the existing five-minute individual pass. Update the section plan to match. **155** Allow 45 seconds each for opening and priority marking, 60 for retrieval, 90 for a single underlined-word scan and 60 for repair. Give students a continuing comparison or evidence-marking task during every scan. |
| `d152.md:59-61`, `d155.md:41-52` | FIRM | one-adult | The closing checks lack enough individual teacher time. On 152 the six speakers take 6 × 45 = 270 seconds. Confirming 30 private choices at even three seconds each requires another 90, making 360 seconds in 300. On 155 checking each written reason against its cue requires at least 30 × 5 = 150 seconds in the last 60. Even a single-mark glance takes 90. The 155 check remains on the short path. | On 152 have writers confirm their own choices privately in the last 30 seconds and reserve adult verification for the already budgeted routing pass on 153. On 155 give writers a simultaneous last-minute self-check against their own cues. Have the teacher check individual reasons during a named 150-second pass within the application period, with all groups continuing independently and no simultaneous coaching assigned. |
| `d151.md:15-16,26`, `d152.md:16-17,27`, `d153.md:16-17,27`, `d155.md:14-15,25` | SOFT | other | The return papers exist, but the materials ledger lists each folded exit only on its original day. The private folder instructions depend on those slips being available again. The classroom master entry also limits its explicit copier and cutter provision to Days 138 to 144, although all four days use them. | Add the return days to the existing folded-exit rows, name each returned material consistently in the receiving header and extend the classroom master supply note through the section. |
| `d155.md:25,31,60-62` | SOFT | timing | Three minutes for 30 folders gives six seconds per writer to place the assessment, three final products, records, delayed ticket and matching variant. This can work with portfolios already assembled and sorted by priority. The page does not explicitly establish that preparation condition. | Assemble the marked work into numbered packets during the second marking evening, sort packets by variant and state that the three preparation minutes cover inserting the matching sheet and placing completed folders. Time the assembly and include it in the appropriate estimate. |

Counts: 2 FIRM, 2 SOFT. Repeated patterns are counted once overall.

| Day | FIRM affecting day | SOFT affecting day |
|---|---:|---:|
| 151 | 1 | 1 |
| 152 | 2 | 1 |
| 153 | 1 | 1 |
| 155 | 2 | 2 |

Data fixes for the lead: In `materials.csv`, change `used_days` for `Folded exit 150` to `150 151`, `Folded exit 151` to `151 152`, `Folded exit 152` to `152 153`, and `Folded exit 153` to `153 155`. Update the `Classroom masters` note at row 343 to include copying and cutting on Days 151, 152, 153 and 155. Make the corresponding receiving headers name the returned materials exactly.

For the layer above: The section findings cover the routing, response workload, simultaneous repair and dictation problems. Update `u10-6.md:202-204` alongside the Day 153 opening revision. The scope and sequence at line 189 keeps respond days whole on its 45-minute route. Retain the full Day 155 allocation for that route while treating the page's shorter version as a separate contingency.

Checked / not checked:

- Walked all four full schedules and the cuts of Partners on 151 and 152, Second reading on 153 and Extra comparison on 155. The cuts save five minutes each. They do not solve the opening overruns.
- The first five-minute repair slots on 151 and 152 can accommodate either the whole-class or small-group branch while other writers use their own records. Day 153 combines both returned cues into a single revision.
- Each five-minute exit can fit 20 seconds to close and open materials, 240 seconds for writing and 40 seconds for simultaneous row collection, assuming prepositioned folded slips.
- All four home schedules total 40 minutes. The single-reader routes remove the classroom scan and routing bottlenecks. The added three-minute extensions are separate from the ordinary schedules.
- Checked student work during teacher conferences, simultaneous pair turns, private participation, handling of sealed work, delayed feedback and the stated preparation and marking totals. No additional physical safety fault was evident.
- The Day 150 lesson page was unavailable in this checkout. Its sealed products were traced through the preceding section plan, item rows and materials ledger.
- Mechanical gates, blind question solving, historical source verification and broader hand-off judgments were outside this reader's assignment. Timing estimates are untested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 151, 152, 153 and 155 in order, including the student and home versions, and solved all 18 practice rows, four exits, associated oral questions, extensions and repair variants. I also compared the revised public account with its portfolio key. Three additional FIRM findings stand. The four exit defects and the succession evidence defect originate in the section materials and are counted in the section report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/world-history-i/items.csv:1138`; `courses/world-history-i/u10-6/d153.md:94` | FIRM | content | The scored public-account sample says the Mount Vernon account places Washington’s selection on May 14. The student’s actual summary at `u10-1/bank.md:12` links the opening date with the selection without expressly dating the vote. The original [Mount Vernon wording](https://www.mountvernon.org/george-washington/constitutional-convention/convention-president) permits that ambiguity. The [Journal and Yates](https://tile.loc.gov/storage-services/public/law/llfr001/llfr001.pdf#page=30) establish the May 25 choice. The sample upgrades an ambiguous relationship into a definite error. This violates the source-strength rule in `lessons.txt:94` and the section’s conditional treatment at `u10-6.md:281`. | Replace the sample’s second sentence with “The account, consulted December 25, 2026, links the May 14 opening to Washington’s selection without clearly distinguishing the dates.” Explain that the Journal and Yates support May 25 for the selection. Explicitly credit confirmation of the chair claim with contextual clarification. |
| `courses/world-history-i/u10-6/d155.md:33-37,79,106`; `items.csv:1236` | FIRM | key | `s10-P155-1` states “by descent” and awards full credit for “descent or inheritance.” A student can reproduce the exact keyed word without recognizing a hereditary claim. The home question repeats the same demand. The item supplies its entire scoring criterion, contrary to `lessons.txt:54,66`. | Use “An island ruler says, ‘My mother governed this island, so the office belongs to me.’ What ground does the ruler offer for governing?” Retain the inheritance criterion and the discussion about whether residents accept the claim. |
| `courses/world-history-i/u10-6/d155.md:47,60`; `repair-1.md:18` | FIRM | key | In the suspension route, the guided case is a royal delay of a bridge law. The independent case is a royal pause of a road law. The legally material facts and the complete answer are unchanged. A student can repeat the guided answer verbatim. This fails the independent-case requirement in `lessons.txt:60` and the section’s requirement for a different parallel example at `u10-6.md:254`. | Retain the bridge case. Change the independent case to “The crown announces a pause of a road law. A dated parliamentary vote specifically authorizes that pause. An official says the order must be invalid because the monarch announced it alone. Is the official right? Explain.” Credit the distinction between announcing and authorizing the suspension. |
| `courses/world-history-i/u10-6/d151.md:40-46`; `items.csv:1225` | SOFT | content | The retry asks for a fresh detail about entry after students mark the attendant’s observation. There is only one observation establishing entry. Students can revisit its maker or wording, but there is no second independent entry detail to discover. | Supply a brief additional retry record after the first attempt, such as a visitor’s dated note describing walking through the gate. Ask which detail establishes entry and what remains unknown. |
| `data/plans/world-history-i/items.csv:1226`; `courses/world-history-i/u10-6/d151.md:52-56` | SOFT | key | The chair option’s positive sample tells the teacher to compare the opening and ballot dates. It does not actually demonstrate the two comparisons, provisional judgment and limit required by its own `steps` cell. The location option is more complete. | Supply a complete second sample. For example, “Mount Vernon introduces Washington’s leadership. The Journal records the unanimous ballot on May 25, and Yates separately records agreement that day. Confirm the choice and distinguish it from the May 14 gathering. Neither record establishes every delegate’s private reasons.” |
| `courses/world-history-i/u10-6/d152.md:33-35,106-108`; `items.csv:1228-1229` | SOFT | key | The posted student page contains the completed performance immediately below the warm-up about what could be known beforehand. The distinction remains answerable because the warm-up explicitly limits the organizer’s knowledge to the earlier moment. The second record nevertheless weakens the retrieval. | Display the program question alone. Reveal the stage manager’s record after students commit to the organizer’s knowledge and its limit. |

Counts: **3 FIRM, 3 SOFT**

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 0 | 2 |
| 152 | 0 | 1 |
| 153 | 1 | 0 |
| 155 | 2 | 0 |

These counts exclude findings already counted in the section report.

**Data fixes for the lead:**

- `items.csv:1138`, `s10-P` — amend `answer` and the positive `samples` entry to distinguish ambiguous dating from an explicit May 14 election claim. Preserve the five existing criteria and acceptance of other supported outcomes.
- `items.csv:1236`, `s10-P155-1` — replace `stem` with the family-succession example above. Retain `steps` and the existing inheritance answer.
- `items.csv:1237`, `s10-P155-2` — change the independent suspension portion of `answer` and `samples` to “Parliament has already authorized this pause. The monarch’s announcement alone does not make it unlawful.” Preserve the separate wool-tax answer and approval-rule criterion.
- `items.csv:1226`, `s10-P151-3` — supply the complete chair example in `answer` and `samples`.
- If adding the day 151 retry, give it a fresh practice id, its actual observation and a matching positive and negative sample. Do not replace or reuse an existing id.
- No added changes to `days.csv`, `wrongs.csv`, `parts.csv` or `sources.csv` are required by these day-level findings.

**For the layer above:** none beyond the section findings already reported.

**Checked / not checked:**

- **151:** Checked `s10-P151-1` through `-4` and `s10-X151`, both bank options, the independently supplied-text route, annotation prompts and home questions. The sourcing method is taught at `d011.md:39-45`, `d021.md:38` and `d151.md:38-56`. Independent tracing is rehearsed at `d147.md:32-34,50-52`. The garden model supplies no public-bath record. The exit wording defect is reported above.
- **152:** Checked `s10-P152-1` through `-4` and `s10-X152`, including the private audience choice and home program question. Editorial decisions are taught at `d152.md:39-51`, alternative reasoning at `d147.md:54`, and the adult-contact restriction at `account.md:18-20` and `d152.md:55`. The theater example does not settle the harbor case.
- **153:** Checked `s10-P153-1` through `-4`, `s10-X153`, source tracing, the home reader question, reflection and portfolio P. Supporting questions are taught at `d004.md:40,53`. Source selection and revision are taught at `d147.md:50-54` and `d153.md:35-49`. Reception is distinguished from historical evidence at `d153.md:59`. The earlier transmission lesson at `d131.md:34` explicitly warns against treating precedence as proof of borrowing. The independent display case therefore has a teaching foundation.
- **155:** Checked `s10-P155-1` through `-6`, `s10-X155`, every assigned front and reverse task, the extra comparison and home prompts. Relevant earlier teaching includes `d138.md:40-46`, `d139.md:42-44`, `d140.md:36-42`, `d141.md:42-54`, `d142.md:44`, `d143.md:44-60` and `d147.md:32-54`. The returned S1 and S4 panels supply the constitutional clauses. The library, mint and depot tasks permit qualified explanations, including uncertainty about whether the proposed cause was sufficient.
- Checked headings, goals, displayed questions, teacher examples, sentence frames, returned materials, both sides of the repair sheets, other questions on the same student page and the stated closures before exits. No question-dependent images were present.
- The checkout did not contain `d145.md`, `d149.md` or `d150.md`. I checked the corresponding section-plan lines and available earlier instruction without representing those missing day pages as verified. No historical finding relies solely on memory.
- Mechanical checks, minute arithmetic and handoffs were left to the other readers under the narrowed assignment. No unsafe disclosure requirement was found. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 151, 152, 153 and 155 in order, including teacher, student, home and alternative-room directions. All four have the planned part headings, minutes, `Show:` words, exit references and `drop_first` values. The handoff from the day 138 invitation through the day 152 draft is present. Day 153 does not reliably deliver both promised corrections, and day 155 does not give the home adult the assigned repair route. The section-level faults are counted in the preceding report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d153.md:33-35,47; d152.md:92-94; handbacks.csv:356,362 | FIRM | handoff | The prior day returns two distinct judgments. E152 can require a fair rival, while the account note may require a missing source origin, reference or evidence limit. Both handback rows promise five minutes in On your own. The day gives five minutes before sharing and orders both cues to produce one change. A writer missing a locator and dismissing a rival can fix one without fixing the other. The two promised five-minute returns total ten minutes when the corrections differ. | Keep the five-minute account revision. Give the E152 correction its own five-minute task at the start of the silent evidence and reader-note preparation, using the rival's strongest reason to test the account. Preserve the remaining sharing work. Identify both intervals on the page, in the section plan and in the two handback notes. Permit one combined edit only when it actually demonstrates both corrections. |
| d155.md:72-82,108-118; u10-6.md:245-252,275; items.csv:1237-1240 | FIRM | lost | The home route says to use “the matching sheet” but never names the four sheets, gives a selection rule or references any of the four matching practice items. It names only the island question, year review and exit. The generated home view therefore gives the adult no answer or look-fors for the main correction. The promised one-adult discussion and independent parallel correction depend on an unexplained written move. | In the home block name *Order and authority*, *Testing a ruler*, *Ideas and access* and *Evidence and revision*. Match each to its criteria and reference `[[s10-P155-2]]` through `[[s10-P155-5]]`, directing the adult to use only the selected row. Name the front, covered reverse, written move and notebook. Retain the year review and independent exit. |
| d155.md:47,60,70,80-81; repair-1.md:12-18; items.csv:1237 | FIRM | lost | The first J case, a bridge-law suspension, exists only in the teacher's group directions. The assigned sheet's front has no suspension case and its practice key has no bridge-law decision. The home adult and student using the printed front encounter only ordering, funding and taxation before the road-law retry. This loses the first of the two suspension applications promised at u10-6.md:249. | Print the bridge-law case on the front of *Order and authority*, add its Parliament-consent decision to `s10-P155-2` and its key, and identify it in both room routes. Keep the different road-law case on the reverse. |
| d151.md:40-54; u10-6.md:263 | SOFT | handoff | The source comparison asks students to trace copying, and the sheet asks about independence. The planned spoken question “Could the second writer have copied the first?” is never put to the class explicitly. The substantive check remains. | Ask the planned question before the independent comparison. Expect a check of each account's origin and evidence. |
| d152.md:39-45; u10-6.md:263 | SOFT | handoff | The planned question “When would the original wording stand?” is implemented through the program example and a reason for keeping it, without the promised general question. | Ask the planned question after the performance record is compared. Accept confirmation where the wording remains supported and distinguish an addition supplying missing context. |
| d153.md:51,55; u10-6.md:145,263 | SOFT | handoff | Writers mark uncertainty, but the planned reader question is implicit. The optional second reading also gives simultaneous turns without identifying the rotating speakers the teacher will hear. | Ask “What remains uncertain for this reader?” during reader-note preparation. When discussion is chosen, identify the rotating pairs to hear and retain the private reference check. |
| d153.md:71-79; u10-6.md:204,275 | SOFT | handoff | The home sharing step tells the writer to give the adult reader notes. It never says to prepare those notes, although the classroom version specifies an ordered decision, reasons, examples and a limit. The draft and reflection are still available. | In the home sharing step tell the writer to prepare a short reader note from the revised account, giving the decision, supporting details and remaining limit before the adult receives it. |

**Counts:** 3 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 151 | 0 | 1 |
| 152 | 0 | 1 |
| 153 | 1 | 2 |
| 155 | 2 | 0 |
| **Total** | **3** | **4** |

**Data fixes for the lead:**

- `handbacks.csv:356` retain five minutes in On your own for `s10-X152` and specify the first five silent sharing-preparation minutes when the correction differs from the account note.
- `handbacks.csv:362` retain five minutes in On your own for the annotated account and specify the first five revision minutes.
- `items.csv:1237` add the front bridge-law suspension case and its keyed decision. Align `wrongs.csv:1225` with the added branch.
- Apply the shared material, scoring and repair-route corrections listed in the section report.

**For the layer above:** The section plan's day 153 block at `u10-6.md:204` must distinguish the two corrections when one edit cannot demonstrate both. The day 155 priority, repeated-miss and calendar conflicts are reported at their origin in the section report.

**Checked / not checked:**

- Matched all 18 practice items and four exits to their assigned pages. No assigned item was missing or assigned to the wrong day.
- Matched the four day blocks against the section plan's part names, minutes, `Show:` lines and first cuts.
- Traced the incoming F correction from 150, K from 151, I from 152, H and L from 153, and D from 155. Checked the four response sheets against the unit's lettered routes.
- Confirmed that day 155's `returns` field contains the delayed exit and all 26 assessment and portfolio item IDs in the corresponding handback row.
- Confirmed all four home versions retain their own exit. Checked the shortened routes and the named supervision and make-up arrangements.
- Both day-shape reports had no in-scope findings. The full lesson check stopped on temporary-directory access. The course-specific check without browser printing reported zero failures on four days and seven pieces. The structural frame check passed.
- Actual receiving pages for 150, 154, 156 and 160 were unavailable. No printed-page inspection, independent historical research, full timing audit or blind key solve was performed in this handoff read.
- Findings rest on the supplied repository text and check output. None rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"day:world-history-i:151": {"courses/world-history-i/u10-6/d151.md": "7c272fc0ca241ee1"}, "day:world-history-i:152": {"courses/world-history-i/u10-6/d152.md": "200d798ab1f36310"}, "day:world-history-i:153": {"courses/world-history-i/u10-6/d153.md": "d2d809134e876006"}, "day:world-history-i:155": {"courses/world-history-i/u10-6/d155.md": "20f269e1a1042415"}} -->
