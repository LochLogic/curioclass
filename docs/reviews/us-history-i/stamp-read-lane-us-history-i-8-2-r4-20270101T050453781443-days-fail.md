STATUS: FAIL
Line: days us-history-i 129-132

## Reader: clock (its own verdict: fail)

I walked all four days in order, including their full, shortened, home, reusable-paper and repair routes. The nominal totals add correctly. Two FIRM findings remain. Day 131 assigns an additional spoken question during an uninterrupted scan on the short route. Day 132's specified duplex sheet cannot accommodate the student page at the repository's standard print dimensions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d131.md:31,59,96` | FIRM | one-adult | Before class requires practice to be read aloud by stage. Together puts the 17-word `s08-P131-6` in the last 30 seconds of the first scan. Those seconds already belong to the last ten students, 10 × 3 = 30 seconds. When many miss, the short route allows 300 − 15 = 285 seconds. Reading and marking 60 + first scan 90 + separating roles and relabeling 30 + second scan 90 + hearing the reason 15 = 285. Even a seven-second separate reading brings it to 292. The teacher cannot read the new prompt and give the last ten marks their allotted attention simultaneously. | Read both `s08-P131-4` and `s08-P131-6` in the opening minute, allowing about 30 seconds for the two prompts and 30 for the first mark. Tell students in advance to answer the campaign question during the last 30 seconds of the scan. Keep the two 90-second scans, correction and final response unchanged. |
| `d132.md:19-20,110-140` | FIRM | other | The print line puts the student page on the reverse of *Separate decisions*. At the standard dimensions in `scripts/lesson.py:1101-1107`, the printable height is 720 points. Expanding the actual item stems and measuring the installed Georgia font at the specified width gives at least 31 body lines, two title lines and 15 paragraphs. Even counting only 14 intervening paragraph gaps gives 31 × 20.3 + 2 × 28.42 + 14 × 6.3 = 774.34 points before the footer. The student page requires another side. The 30 promised duplex sheets therefore cannot carry the source and all the student work, including the final barrier task. | Shorten the title to “Who still faced voting barriers?” Remove the duplicated general directions at lines 116, 118 and 138, retaining the repair directions on the teacher page. Shorten the recall lead-in to “Show the second label first.” Keep every item and the independent-work directions. Recheck the expanded student page for one-side fit before backing it with the source. |
| `d129.md:19,22,39` | SOFT | other | Both opening routes use yesterday's exclusion branch. Day 128 placed it on *Who could act?* and filed it for 135. The sheet exists in the folder, so retrieval is possible, but neither the day 129 materials nor the relevant `materials.csv` used-days cells name it. | Add *Who could act?* and the retained reform chain to the day 129 materials and `u08-1/sources-123.md` to `leans_on`. Tell students to open the retained chain with their returned slip and refile it after the comparison. |
| `d130.md:54-58,97` | SOFT | timing | On the short route Together has 405 seconds. The stated reading 120 + marking and folding 60 + scan 90 + correction and recheck 120 + passing choices 15 consumes exactly 405. The strategy contrast, temperance explanation, club connection and appeal prompt must all fit inside the initial reading interval. This is possible with a concise interleaved explanation, but the instructions currently describe those moves after the reading. | Give the first 120 seconds an explicit split of 90 for the selected headings, entries and study directions, then 30 for the three brief connections and `s08-P130-4`. Preserve the full minute for marking and folding and the full recheck. |
| `d130.md:20-21,40,46,62,80` | SOFT | other | The regular print route displays the student page in stages. The one-projector route says to show founding dates only. The latter leaves the written repair and retry directions without a clear display while the teacher coaches the larger group. The reusable sets contain the missing student pages, so an existing alternative can supply them. | On the one-projector route, issue the reusable student pages before class or display the common repair and retry directions by stage. Restrict the dates-only instruction to the research choice and claim-writing interval. Keep individual choices covered. |
| `d129.md:19`, `d130.md:20`, `d131.md:19`, `d132.md:19` | SOFT | other | All four regular preparation routes specify a marker and stack cutter. The relevant room-supply row in `materials.csv:300` lists the record, board and covers but omits those two supplies. The cutter matters to the six-minute copying allowance, particularly for day 130's 45 ticket sheets. | Add the marker and stack cutter to the room-supply row, with the cutter reserved for adult preparation. Keep the existing reusable-paper alternative. |

Counts: 2 FIRM, 4 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 129 | 0 | 2 |
| 130 | 0 | 2 |
| 131 | 1 | 0 |
| 132 | 1 | 0 |

The recurring supply-list finding is counted once on day 129.

Data fixes for the lead:

- `materials.csv:301`, `Reform chain` — change `used_days` from `123 128 135` to `123 128 129 135`.
- `materials.csv:335`, `Who could act?` — change `used_days` from `123 125 128 135` to `123 125 128 129 135`.
- `materials.csv:300`, `Unit 8 record, board and opaque covers` — append to `note` the sentence “For days 129 to 132 supply a board marker and an adult-operated stack cutter for the regular print route.”

For the layer above: none. Both FIRM fixes preserve the section plan's minutes, tasks and repair allocations.

Checked / not checked:

- Checked every classroom part for 30 students and one adult. Full days total 50 minutes. Removing Partners and moving the closing 15 seconds from Together produces the intended 45-minute totals, subject to the day 131 finding.
- Checked day 131's alternative readiness allocations. Both 12 + 5 + 15 and 7 + 5 + 20 give 32 minutes across Teach, Together and On your own. The ten-minute readiness sequence and separate representation repair have distinct places.
- Checked the priority, second-letter and continuing-miss routes, including the two separate Teach retries on 132 and the reform board retry on 129.
- Checked home totals of 36, 40, 40 and 40 minutes respectively. The home routes retain their named retries and three-minute exits.
- Checked row collection, folder returns, day 130's three option stacks and matching procedure, numbered continuations, the returned investigation, readiness slip and source sheets. The day 130 verification allows 120 seconds for 90 seconds of matching and 30 seconds of corrections.
- Checked marking totals of 10, 40, 10 and 10 minutes. Day 130's 30 one-minute research comments supplement its ten minutes of ticket marking. The 20-second ticket allowances are tight and untested.
- Checked student-page fit through read-only, in-memory expansion of the item rows and local font measurements. No PDF was generated or inspected. The day 132 calculation excludes the footer and already exceeds the available height.
- No additional safety fault identified. Mechanical checks and the independent content and question reads were outside this assignment. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: questions (its own verdict: fail)

I read days 129 through 132 in order, including the teacher, student, home, shorter and extended routes. I solved the 33 assigned item rows and checked the additional spoken questions, alternate tasks and the carried P128-8 repair. Five further hard faults remain in the day questions and their delivery. Faults originating in the section plan or pieces are counted only in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d129.md:41,118`, `items.csv:1086` | FIRM | key | P129-1 asks what stays fixed immediately after specifying the same start and weekly pay. The answer is printed in the stem. Moreover, a student who names the starting time gives a true answer to that question while the key requires weekly pay. This breaks kit lessons 1 and 41. | Give two records, such as “Current week, 8 a.m. to 6 p.m., $24. Proposed week, 8 a.m. to 4 p.m., $24.” Ask students to mark whether hours or weekly earnings change and describe both comparisons. Keep shorter hours and unchanged weekly earnings as the required answer. |
| `d130.md:97,137`, `items.csv:1134` | FIRM | key | P130-8 asks students to test the universal membership claim and say what remains unknown. The key requires using both lists. “The cook in West disproves it. We cannot determine the association's overall occupational proportions” fully answers the question without describing East. The key could reject it. The section plan expressly wants both rosters used at `u08-2.md:162`. | Change the question to “Explain what each roster shows about the claim that only teachers belong to this association. What can the two rosters together still not establish?” Retain the two-list criterion. |
| `d131.md:37-41,120`, `u07-2/ticket-122.md:12-16` | FIRM | key | Students reopen day 122's second readiness cue before P131-1. The first question on that same slip states that the Fifteenth Amendment prohibits voting exclusion on racial grounds. That supplies the V response and the central explanation being retrieved. “Keep sources closed” does not withhold the separately reopened readiness slip. This breaks kit lessons 29 and 50. | Have the teacher use the recorded readiness result privately. Students can circle their organization revision priority without opening the readiness slip. Open the second readiness cue only after P131-1 responses are complete, as the home route already permits. |
| `d131.md:47,63,88,122`, `items.csv:1097` | FIRM | key | P131-3 asks which protection the discriminatory test evades. The key requires the Fifteenth Amendment. A student can correctly identify unequal treatment under the Fourteenth Amendment, explain the harder test and explain why the Nineteenth alone falls short. Equal protection was explicitly taught on day 85 and revisited in `u08-1/comparison.md:14`. [Louisiana v. United States](https://supreme.justia.com/cases/federal/us/380/145/) confirms the relevance of both amendments to discriminatory voter testing. The current stem does not specify which protection must be identified. | Ask “Which amendment specifically protects voting against this kind of discrimination? Explain how the official evades it and why the Nineteenth Amendment alone does not resolve the problem.” Update the accompanying retry question on `sources-131.md:28` to ask for the same voting-specific protection. |
| `d132.md:45,61,136`, `items.csv:1139` | FIRM | key | Students outside the continuing-miss groups chart the grant and later ruling during Teach and compare who acted and with what authority. The same students then trace dates before P132-9 asks them to date the law and account and identify those same decisions. Their completed chart and date marks supply the required answer. The independent comparison repeats the guided case, contrary to kit lessons 29 and 46. | During the preview, compare the 1882 restriction and 1943 change, identifying what a statute and a diplomatic record can document. Reserve the 1924 statute and the 2021 account of the 1948 ruling for P132-9. In the elementary date-marking step, ask students to mark source credits without recording the decisions. |
| `d129.md:55,59,124`, `items.csv:1131` | SOFT | key | The teacher has just supplied two valid limitations of the store averages before P129-6 invites any comparison and limitation. The factory evidence introduces a new comparison, so the entire response is not given away. The limitation can nevertheless be repeated with little additional reasoning. | Ask which comparison of retail and factory earnings the figures support and whether those figures measure a racial wage gap. Require a reason tied to what the survey reports. |
| `d132.md:63,140`, `sources-132.md:12-22` | SOFT | key | P132-5 asks for each barrier record. The handout contains more barriers than the three the key expects, including intimidation, discriminatory literacy tests and a poll tax. The instruction to write three entries helps, but the three intended records are clearer to the teacher than to the student. | Begin P132-5 with “Use the Hampton registration account, Arizona court account and Chinese naturalization laws.” Retain all five requested fields and the independent explanation. |

Counts: 5 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 129 | 1 | 1 |
| 130 | 1 | 0 |
| 131 | 2 | 0 |
| 132 | 1 | 1 |

Data fixes for the lead:

- `items.csv`, `s08-P129-1`, `stem`: use the two records and explicit comparison above. Keep the current minimum reasoning and specify that the proposed daily shift is two hours shorter.
- `items.csv`, `s08-P130-8`, `stem`: explicitly require an explanation of each roster and the remaining limit.
- `items.csv`, `s08-P131-3`, `stem`: explicitly request the voting-specific amendment. Retain the existing access chart and minimum reasoning.
- `items.csv`, `s08-P129-6`, `stem` and `steps`, if the SOFT is adopted: require a comparison of first-year occupational averages and an explanation that they do not establish a racial wage gap in the samples. Update `wrongs.csv`, `s08-P129-6`, `note` accordingly.
- `items.csv`, `s08-P132-5`, `stem`, if the SOFT is adopted: name the three intended records.
- No change to the P131-1 or P132-9 minimum answers is needed. Their faults are in the sequence of information supplied.

For the layer above: none beyond the section findings already listed. The unit goals and daily evidence requirements can be preserved.

Checked / not checked:

- **129.** Checked coverage and its retry, bargaining retrieval, the hospital model, retail sourcing, wage limitations, both independent comparisons, the carried reform-board repair, partner attribution, both exit accounts and home questions. Earlier teaching is present in `d114.md:50` and `d128.md:47-61`. The new wage and diary evidence supports E129.
- **130.** Checked both first repairs and continuing cases, audience identification, the model appeal, all organization choices and original-source combinations, evidence limits, citation checking, the roster extension, all three statement slips and the home prompts. Checked the audience routine against `d055.md:52`.
- **131.** Checked the representation repair, returned readiness material, amendment recall, test case, proposal and campaign questions, arguments, tactics, formal votes, partner check, family-influence exit and home prompts. Checked the constitutional claims against the National Archives texts of the [Thirteenth](https://www.archives.gov/milestone-documents/13th-amendment), [Fourteenth](https://www.archives.gov/milestone-documents/14th-amendment), [Fifteenth](https://www.archives.gov/milestone-documents/15th-amendment) and [Nineteenth](https://www.archives.gov/milestone-documents/19th-amendment) Amendments and [Article V](https://www.archives.gov/founding-docs/constitution-transcript). Campaign evidence was checked against [National Archives suffrage history](https://www.archives.gov/education/lessons/woman-suffrage), [lobbying history](https://www.nps.gov/articles/lobbyforsuffrage.htm), [Black women's organizing history](https://www.nps.gov/articles/african-american-women-and-the-nineteenth-amendment.htm) and [opposition history](https://www.nps.gov/articles/anti-suffragism-in-the-united-states.htm).
- **132.** Checked both opening repairs, the three continuing cases, citizenship retrieval, government decisions, source chronology, the three barrier records, the independent explanation, partner and home questions and the receipt exit. The earlier citizenship distinction is taught in `d107.md:44-48`. Checked the [1924 statute](https://www.govinfo.gov/content/pkg/STATUTE-43/pdf/STATUTE-43-Pg253.pdf), [citizenship history](https://www.bia.gov/faqs/are-american-indians-and-alaska-natives-citizens-united-states), [Dawes Act](https://www.archives.gov/milestone-documents/dawes-act), [Zitkala-Sa biography](https://sos.oregon.gov/archives/exhibits/pages/bonnin.aspx), [Yankton Sioux Tribe](https://www.yanktonsiouxtribe.net/), [Arizona voting case](https://www.eac.gov/sites/default/files/2021-11/Voting_Access_for_Native_Americans-Case_Studies_%26_Best_Practices.pdf), [1882 law](https://www.archives.gov/milestone-documents/chinese-exclusion-act), [1943 diplomatic record](https://history.state.gov/historicaldocuments/frus1943China/d700), [Ocoee history](https://calendar.eji.org/racial-injustice/nov/02) and [voting exclusion history](https://www.nps.gov/articles/who-was-excluded-women-s-suffrage.htm).
- The registration case is explicitly invented. The [Virginia registration history](https://uncommonwealth.lva.virginia.gov/blog/2020/09/16/really-and-truly-a-citizen-virginia-women-register-to-vote-in-1920/) documents the 1920 receipt procedure. The [1922 enactment](https://modelingjimcrow.virginia.edu/volume/1922/law/269) identifies the earlier law and continuing tax requirement. I did not independently establish the exact 1921 statutory wording.
- No finding rests on memory. Mechanical checks, timing and handoffs were left to the other readers as assigned. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read days 129 through 132 in order, including their student, home, alternative-room and shorter-calendar instructions. I traced the incoming day 128 work, day 122 readiness result, every assigned error letter, the organization investigation and the outgoing day 133 and day 137 promises. The principal repair sequence is intact. Six FIRM findings remain, including one repeated pattern counted once across the four days.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/us-history-i/u08-2/d129.md:19,22,39` | FIRM | handoff | `u08-2.md:15` explicitly starts with the exclusion branch. `d128.md:61` puts that branch on *Who could act?*, and day 129 asks both repair routes to revisit it. Neither the sheet nor the reform chain appears in day 129's materials or dependencies. `materials.csv:301,335` omits 129 from both use lists. | Add the reform chain and *Who could act?* to the materials, add `courses/us-history-i/u08-1/sources-123.md` to `leans_on`, and identify the retained chain in the home and reusable-paper directions. Add day 129 to both material rows. Preserve the later day 135 use. |
| `courses/us-history-i/u08-2/d129.md:47` | FIRM | content | The teacher must underline the same evening duty in both hospital accounts. In `sources-129.md:14` the notice names evening duty, while the trainee's account says only that training cost study time. The second occurrence the teacher is directed to underline does not exist. This breaks the paired-perspective model promised at `u08-2.md:77`. | Change the trainee sentence to “A trainee describes learning a skill while evening duty takes away study time.” Keep the notice and the teacher's comparison. |
| `courses/us-history-i/u08-2/d129.md:39,77`, `d130.md:80`, `d131.md:39,79`, `d132.md:79` | FIRM | lost | `LESSON-DAY.md:54-56,291-294` requires questions answered during a lesson to have item rows. The delivery-worker rule revised for loaders on 129, the unanimous officers' vote on 131 and the repeated alternative-room question “Why cite that source?” have no corresponding item rows in these days. The existing cashier, meeting-speaker and main investigation items ask different questions. | Add practice rows and matching wrong-answer rows for the delivery rule and officers' vote. Give each day's alternative-room citation question a day-specific evidence reference and item row, or use the day's existing source-check item where it genuinely asks that question. Replace the free-standing questions with the corresponding references. |
| `courses/us-history-i/u08-2/d130.md:20-21,80,119-135` | FIRM | handoff | The ordinary print instructions provide the sources and investigation on one duplex sheet and require the student page to be displayed in stages. The one-projector version says to show founding dates only. That removes the only specified classroom display of the repair rows, retries and investigation directions, including the written route required by `u08-2.md:35,47,166`. | On the one-projector route, display the common student-page prompts in stages, including the distinct repair and retry rows. Show founding dates during the model. Keep individual choices, claims and matching statements private. Alternatively, explicitly supply individual reusable student pages for that route. |
| `courses/us-history-i/u08-2/d130.md:42,125` and `data/plans/us-history-i/items.csv:1090` | FIRM | lost | `u08-2.md:94,96,158` promises retrieval of day 55's women's-rights organizing through an unfamiliar rights appeal. `s08-P130-1` mentions only booking halls and inviting neighbors to a rally. Nothing in the prompt identifies a rights campaign, and the instructed response requires only the organizer/guest distinction. | Identify the rally as a women's-rights rally in the invented appeal. Retain the organizer/guest contrast and ask for the words identifying the organizers. Update the item's answer and look-fors consistently. |
| `courses/us-history-i/u08-2/d130.md:105` | FIRM | handoff | `u08-2.md:154` says to check the question, two attributed sources, purpose, formation, aim, tactic and a justified limit. Tomorrow directs close reading of aims, tactics, exclusions and source use, with formation only spot-checked. It never directs checking the research question and both sources' purposes. Students can therefore reach the day 137 revision without the promised check of their research evidence. | Give the teacher the complete seven-part checklist when reading each investigation. Verify the question, two source identities and purposes, formation, aim, tactic and supported limit, then write the prioritized revision cue. Retain the unscored status and the day 131 return. Reconcile the marking allowance if the complete check changes it. |
| `courses/us-history-i/u08-2/d130.md:84-92` | SOFT | handoff | The home materials line omits the retained *What did a wage change?* even though the student repair directions at line 119 use Lowell or Terrell. Day 129's home route saves the sheet, and the repair prompts still provide independent cases. | Name the retained sheet in the home Swap line and tell the adult to use its Lowell or Terrell entry during the first repair. |
| `courses/us-history-i/u08-2/d131.md:87-92,104` | SOFT | handoff | The home route names the representation flag and checks the opposition ticket afterward. It does not expressly direct the adult to flag presidential confusion from the formal-vote paragraph. The classroom Tomorrow line does, and the home practice item still contains the formal steps. | Add a brief instruction after the paragraph to flag presidential authority separately for tomorrow's sequence repair, even if the opposition ticket is correct. |
| `courses/us-history-i/u08-2/d132.md:104` | SOFT | handoff | The outgoing instruction names discriminatory delay and a fresh rejection reason. `u08-3.md:34,57,60` accepts this sequence, but the available `u08-3/sources-133.md:10-12` supplies only the discriminatory-delay file. The receiving day has not yet been written. | When writing day 133, supply the second, distinct rejection case and its check within the named repair sequence. Preserve the separate opening retrieval and minute-one return. |

Counts: 6 FIRM, 3 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 129 | 3 | 0 |
| 130 | 3 | 1 |
| 131 | 0 | 1 |
| 132 | 0 | 1 |
| **Total** | **6** | **3** |

The repeated missing-item pattern is counted on day 129 only.

Data fixes for the lead:

- `materials.csv:301`, Reform chain, change `used_days` to `123 128 129 135`.
- `materials.csv:335`, *Who could act?*, change `used_days` to `123 125 128 129 135`.
- `items.csv:1090`, `s08-P130-1`, change the appeal to “You book our meeting halls. Invite your neighbors to the women's-rights rally.” Keep the organizer and guest distinctions in the answer, steps and samples.
- Add `s08-P129-7` for revising the delivery-only rule to include loaders and `s08-P131-7` for testing whether unanimous officers establish neighborhood agreement. Use errors A and E respectively in `wrongs.csv`.
- If retaining separate alternative-room citation questions, add `s08-P129-8`, `s08-P130-9`, `s08-P131-8` and `s08-P132-10`, with each question tied to that day's evidence and matching `wrongs.csv` rows.
- No change to the existing handback minutes or error-letter routes is indicated.

For the layer above: The day 131 `shows` correction and unit assessment links are listed in the section report. No additional change.

Checked / not checked:

- Checked all four engine sequences, role headings, `Show:` moves, plan-to-day part allocations and `drop_first: Partners`. Each regular route totals 50 minutes, and dropping Partners retains the exit on the 45-minute route. Day 131 retains its alternate readiness allocation.
- Checked the complete paper sequence from day 128's restriction ticket through the day 130 research collection, day 131 feedback, day 137 revision, day 138 scoring and planned day 139 return.
- Verified the separate repair routes for A, D, M, E, J, G and F. The double-miss routes distinguish opening repair, solo repair and their respective follow-ups. Day 131's representation follow-up occupies day 132's third and fourth Teach minutes separately.
- Checked day 122's second readiness result against `handbacks.csv:246`, day 123's retention instruction and day 131's ten-minute routes.
- Checked all existing day-specific item references, exit cases, section-key entries, material counts and home exits. The four home routes total 36, 40, 40 and 40 minutes respectively.
- Day 133 and days 137-139 have plans and ledger destinations but no written day pages in this checkout. Their eventual execution could not be checked.
- Both verbose day-shape reports had no in-scope findings. The full lesson check stopped for lack of a writable temporary directory. The frame check passed, and direct nonprinting checks of all four day pages and thirteen pieces found notes only. Printed sides and physical slip fit were not verified.
- Detailed classroom timing and independent question solving belonged to the other readers. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:us-history-i:129": {"courses/us-history-i/u08-2/d129.md": "7afd4440eee0f117"}, "day:us-history-i:130": {"courses/us-history-i/u08-2/d130.md": "96d8346c40218fe1"}, "day:us-history-i:131": {"courses/us-history-i/u08-2/d131.md": "0d67aea2b64dd990"}, "day:us-history-i:132": {"courses/us-history-i/u08-2/d132.md": "352624ebf2489875"}} -->
