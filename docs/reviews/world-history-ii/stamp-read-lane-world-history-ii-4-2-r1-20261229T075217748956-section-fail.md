STATUS: FAIL
Line: section world-history-ii 4.2

## Reader: clock (its own verdict: fail)

I read the section plan, all ten supporting pieces, the unit plan, the applicable course rules and the relevant course data. The printed classroom sequence has workable foundations, including simultaneous partner turns and private returns. Two problems remain on the clock and materials read. The work assigned outside the repair group runs short, and the room without printing equipment has no workable preparation schedule for its individual papers.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-2.md:111,133; d046.md:59; d047.md:57 | FIRM | one-adult | The first five minutes of independent work leave students outside the repair group without enough work. On day 46, allow 30 seconds to find the region, 60 to check both coordinate bands and 75 to explain the precision limit. That leaves 135 of 300 seconds. On day 47, allow 30 seconds to reread the short poster description and 60 each to annotate audience and action. That leaves 150 seconds. Both exceed the two-minute limit, including on the short path. | On day 46 have these students record both coordinate bands for two departure regions, explain the precision limit and correct an overprecise location claim. On day 47 have them annotate audience and action, cite the supporting wording, then draft and justify a comparison with one compulsory policy. Give the repair group the original shorter annotation task when it rejoins. Name the added work in both plan and day, with prompts and keys in the existing pieces. |
| u04-2.md:65,69; d045.md:27; d046.md:27; d047.md:27 | FIRM | timing | The room without equipment gets board drawings but no preparation route for the individual accounts and covered exit evidence. The daily allowance is six minutes for both sets. Even the exit text alone, excluding the plotted graph and table, requires 30 × 36, 75 or 70 words respectively. That requires handwriting 180, 375 or 350 words per minute for six minutes before making any practice sheets or cutting slips. No reusable sets are scheduled. | Specify advance preparation of 30 reusable work pages and 30 separate, folded evidence-and-prompt copies per day, stored privately. Give realistic one-time preparation totals, as the preceding section does. Students write on notebook paper and separate answer slips. Keep daily preparation for retrieving, arranging and returning the sets. Record the alternative in materials.csv. |
| materials.csv:113-115,130,132,134; u04-2.md:49,69 | SOFT | other | The evidence and practice sheets exist, but their usage rows stop on their issue days. The named next-day corrections use them again. The physical papers remain available in folders, so this does not establish a missing classroom resource. | Extend the six `used_days` cells through the return day as listed below. |
| u04-2.md:65,69,149; materials.csv:166-168 | SOFT | other | The shared inventory names ordinary notebooks but omits the board, means of marking it, and means of cutting the slips. Day 46 also depends on squared paper or making a grid. The available notebook and board alternatives make the ordinary printed sequence possible. | List the shared room supplies and specify squared notebook pages for day 46. Name the preparation method for any textured copies actually required. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead:

- In `materials.csv`, change `used_days` for `E45 | Evidence` and `Cover and exposure` to `45 46`, for `E46 | Evidence` and `World service grid` to `46 47`, and for `E47 | Evidence` and `Orders and appeals` to `47 48`.
- Add `Board and writing implement,45,45 46 47,room,room,Teacher drawings and shared corrections.,no`.
- Add `Teacher paper cutter,45,45 46 47,teacher file,room,Cut half slips before class.,no`.
- Amend the `Pencils and notebooks` note to specify squared pages for day 46 or a copied board grid.
- Add the reusable preparation instructions and measured preparation allowances to the corresponding evidence and source rows. Add the additional independent prompts and their keys for days 46 and 47 when the fix is written.

For the layer above: none

For the layers below: The days report identifies the repeated warm-up overrun, the day 46 role-symbol scan and the day 47 graph introduction. The two section-level FIRMs also require matching day-page changes and are counted here only.

Checked / not checked:

- Checked all six timed parts for 30 students, including simultaneous pairs, the five-minute repair branches, paper custody and the 45-minute versions.
- Checked the individual home schedules, the one-screen and board alternatives, and the available record sheets. The abbreviated school year does not combine these days. No once-a-week route applies.
- Ran the read-only course shape command. The independent-work floor is 13 minutes.
- Mechanical reports, question validity, historical source verification and cross-page promise review were assigned to the other readers. No outside sources or memory-based historical claims were used here.
- Timing estimates are walkthrough estimates, not classroom measurements. Printed layouts were not rendered.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all ten accompanying pieces, the unit plan, the relevant course rules and ledger rows, and days 45 through 47. I solved the twelve registered questions against the student materials and compared the answers with both sets of keys. The section needs corrections before the final read. The strongest problems are conflicting historical graph data, an unsupported interpretation of a photograph, missing evidence for a timeline, and keys that require particular examples where the questions permit alternatives.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-2.md:39`, `sources-47.md:26-28`, `e47.md:18-22` | FIRM | content | The plan assigns January through April 1918 the totals 994, 1,179, 1,388 and 1,533. The exit graph and table use 1,199, 1,388, 1,533 and 1,687. The teaching table already assigns 994 to December 1917. The [Ayres diagram 26 transcription](https://tile.loc.gov/storage-services/public/gdcmassbookdig/warwithgermanyst00unit/warwithgermanyst00unit.pdf#page=70) places 994 in December and gives January, March and April as 1,199, 1,533 and 1,687. The monthly labels in the plan are wrong. | Correct the unit plan's reservation first. Align section line 39 with the verified January through April series. Check February against the original second-edition image before settling that digit. Keep both accessible tables and both plotted series synchronized with the verified figures. |
| `u04-2.md:109`, `ledger.csv:586,592` | FIRM | content | The plan attributes Chinese transport or trench work to chapter 11. Source 43E explicitly directs the writer to separate records for Chinese labor. The [chapter text](https://www.scribd.com/document/744575456/World-History-Since-1500-An-Open-and-Free-Textbook) describes African military service and African porters. It does not supply the claimed Chinese account. This breaks `lessons.txt:71`. | Credit chapter 11 for African participation. Credit sources 46A and 46B for Chinese service in France and the photographed work. Remove the unsupported trench-work attribution unless a checked source for that detail is added. |
| `sources-46.md:24`, `key-46.md:14`, `items.csv:352` | FIRM | content | P46a's key says loading timber helped move materials to armies. The [Australian War Memorial photograph record](https://www.awm.gov.au/collection/C274013) identifies trees felled by retreating German forces to impede the Allied advance. It establishes loading the trunks onto a truck, without establishing delivery to armies as supplies. The key exceeds source 46B. | Add the road obstruction and its purpose to the student account. Key a supported inference that removing trunks could help reopen the road for movement. Accept other supported explanations of any group's contribution. |
| `sources-46.md:26-31,37`, `key-46.md:16`, `items.csv:353` | FIRM | key | P46b says to fill four timeline cells. The passage dates American entry and Russian peace but gives no year for American reinforcements and no Russian event for 1917. The key requires reinforcements by 1918 and supplies no fourth entry. E46's dated reinforcement card is unavailable during practice. This breaks `lessons.txt:56`. | Give practice a separately sourced, dated American development and a Russian development for 1917, or mark the unused Russian cell as outside this account. Specify what belongs in each remaining cell and key every cell. Preserve the reserved August reinforcement card. |
| `sources-46.md:24,37`, `key-46.md:16`, `items.csv:353` | FIRM | key | The question asks which record would test political equality. The sheet already pairs a voting law with eligibility. The key additionally requires actual access and comparison with the service roll. A student who correctly identifies the voting law answers the printed question without meeting those extra requirements. Neither record contains evidence of actual voting access. This breaks `lessons.txt:37,56,60`. | Remove the preassigned functions of the records. Supply brief invented examples of a service roll, eligibility law and voting register. Ask which would test legal eligibility, which would help test actual access, and why the service roll alone cannot settle either. Key those distinctions explicitly. |
| `key-47.md:14`, `items.csv:355` | FIRM | key | P47a permits one British control and asks whom the appeal sought to move. Its mandatory `steps` specify women urging men to enlist and conscription. The [museum's description](https://collections.tepapa.govt.nz/object/958810) identifies both women and men as audiences. Rationing and restrictions on changing jobs also answer the question. The general allowance for supported answers on key line 10 conflicts with the item-specific requirements. | Require a supported audience and an explanation of persuasion compared with one compulsory control. Explicitly accept women, prospective male recruits or both where justified, and any of the three controls. Retain the present response as one sample. |
| `sources-47.md:18,34`, `key-47.md:16`, `items.csv:356` | FIRM | key | P47b's household explanation can be completed by copying the policy account's statement that rationing limited purchases including sugar. The required sample adds no consequence beyond that supplied statement. The graph portion still requires reading an interval. The household portion breaks `lessons.txt:37,52`. | Keep the historical limits in the account. Ask for one resulting change a household might have to make and why. Key a plausible consequence linked to the control, such as adjusting meals to make a limited sugar allowance last. Require the inference separately from the graph reading. |
| `e46.md:16`, `items.csv:307` | FIRM | key | X46 asks for an effect of American entry. The Forces card expressly states the keyed effect that American troops reinforced the Allies. The sample's statement that new troops strengthened the Allies merely repeats it. This is the same answer on the reverse of the ticket, contrary to `lessons.txt:37,52` and `s04.md:109`. | Give a dated observation of American troops present in Europe without stating the military effect. Ask how the arrival changed available forces and require the student to explain the consequence. Retain both the independent service-route inference and the cause of entry. |
| `sources-45.md:14-16`, `items.csv:349` | SOFT | content | The Gallipoli paragraph itself supplies the comparison with the muddy French front. Students still have to mark the profile, but the terrain comparison is largely selected for them. | Put the French terrain detail in the Somme account. End the Gallipoli account after the description of the landing slopes. Let the student select the contrast. |
| `e47.md:12`, `sources.csv:224` | SOFT | content | The exit prints an unqualified 1917 date. The [Library of Congress](https://www.loc.gov/pictures/item/2002722585/) catalogs the poster as 1917, while the [Hoover collection](https://digitalcollections.hoover.org/objects/35559/food-will-win-the-war-we-observe-meatless-days-wheatless-d?ctx=aea1f1f6730ddc7993837530434ac394833cac3f&idx=12) gives approximately 1917 or 1918. Day 47 correctly tells the teacher to treat the year as approximate. | Print “about 1917” on the evidence sheet so students receive the same qualification. |

Counts: 8 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `ledger.csv:586` change the case to “Indian and African soldiers and Chinese laborers loading obstructing tree trunks in France.”
- `ledger.csv:592` change the text entry to “Rankin and Weise chapter 11 on prolonged fighting and African participation. Sources 46A and 46B on Chinese labor in France.”
- `items.csv:352`, `s04-P46a`, replace the timber-supply assertion in `answer`, `steps` and `samples` with the supported road-clearing inference. Require correct locations and roles plus any one supported contribution.
- `items.csv:353`, `s04-P46b`, revise `stem`, `answer`, `steps` and `samples` to match the dated cells and the separate eligibility and access questions described above.
- `items.csv:355`, `s04-P47a`, make the supported alternatives explicit in `answer` and `steps`. Keep the existing response in `samples`.
- `items.csv:356`, `s04-P47b`, revise the household clause of `stem`, `answer`, `steps` and `samples` to require a consequence inferred from a control.
- `items.csv:307`, `s04-X46`, clarify in `stem`, `answer` and `steps` that the effect must explain what the arrival changed for the forces available. Preserve the other two requirements.
- Retain item IDs and increment changed item versions.

**For the layer above:**

- `s04.md:105` repeats the incorrect January through April reservation. Replace it with the four verified month-end figures from [Ayres, second edition, printed page 64](https://upload.wikimedia.org/wikipedia/commons/2/20/The_war_with_Germany%3B_a_statistical_summary_%28IA_cu31924027816820%29.pdf#page=70). The accessible transcription corroborates the month displacement, but February still requires visual verification. Do not move December's 994 into January.
- `s04.md:103` change the attribution of Chinese participation from the base text to 46A and 46B. Source 43E already records that distinction.

**For the layers below:**

- Day 46 models the independent timber explanation before students attempt it.
- Day 47 supplies the answer to its extension during Teach.
- Carry the corrected section pieces and item requirements through the corresponding classroom and home directions.

**Checked / not checked:**

- Checked all registered practice and exit questions, their answers, wrong-answer rows, relevant ledger entries, supporting pieces, both sides of the student materials, and the SVG drawing code.
- Verified the [Somme account](https://www.nam.ac.uk/explore/battle-somme), [Gallipoli account](https://www.awm.gov.au/articles/first-world-war/gallipoli-1915), [imperial participation record](https://www.iwm.org.uk/sites/default/files/images/gallery/Researching_the_British_Empire_in_the_First_World_War.pdf#page=3), [Khudadad Khan citation](https://www.gov.uk/government/case-studies/ww1-pakistani-vc-recipient-khudadad-khan), [American entry account](https://history.state.gov/milestones/1914-1920/wwi), [reinforcements and Russian withdrawal](https://encyclopedia.ushmm.org/content/en/article/world-war-i), and [British wartime controls](https://www.parliament.uk/globalassets/documents/outreach/Discussion-pack-resources/Parliament-and-WW1/WW1-info-handout.pdf).
- Both graph polylines reproduce their respective printed tables. The accessible transcription reads 1,398 for February where the exit prints 1,388. I could not independently resolve that digit from the original image. The web screenshot returned no usable image, and automatic approval rejected the read-only network check because the approval request failed. Browser check required.
- No historical finding rests on memory. The proposed classroom examples are original suggestions.
- Mechanical gates, timing and hand-off judgments were excluded by the narrower reader assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all ten supporting pieces, the complete unit plan, relevant course rules and ledger rows, and the receiving and sending day pages. The section preserves the three daily exit questions and most planned routines. Four promises remain unresolved, including a conflict between the planned graph values and the historical source. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-2.md:39`, `s04.md:105`, `e47.md:14-22` | FIRM | content | Both plans prescribe January through April 1918 totals of 994, 1,179, 1,388 and 1,533 thousand. The exit prints 1,199, 1,388, 1,533 and 1,687. The [second-edition Ayres scan, diagram 26, printed page 64](https://upload.wikimedia.org/wikipedia/commons/2/26/The_war_with_Germany%3B_a_statistical_summary_%28IA_warwithgermanyst01unit%29.pdf#page=70) supports the exit sequence. The practice sheet already correctly assigns 994 to December 1917. Following the plans would duplicate December and misdate the series. | Correct both plans to 1,199, 1,388, 1,533 and 1,687 thousand after checking the scan's labels. Retain the exit graph, table, full measure and separation from practice. |
| `u04-2.md:11,130-135`, `parts.csv:47`, `s04.md:73` | FIRM | lost | The section claims **Evaluate** the extent of mobilization across three days. Its activities explain individual mechanisms, co-write and refine a question, and test whether a graph establishes compliance. No task actually asks students to judge the extent of mobilization. The day 57 assessment requires that judgment across combat, global participation and civilian control. | Add a brief independent judgment to day 47 using the earlier service work and one British control. Ask students to judge how far mobilization reached beyond fighting and identify a limit. Give it an item row, a look-for and a place in the existing independent block on both calendars. Preserve the full three-part synthesis for day 57. |
| `u04-2.md:11,39,131,133,153,157`, `sources-47.md:16`, `e47.md:12` | FIRM | lost | The plan promises reading an image, an enlarged poster for the projector, and descriptions alongside the visual evidence. Both delivered posters are words only. There is no supplied image or preparation instruction for obtaining the planned classroom image. The transcription fallback has become the only path. | Supply the credited Kealey image on the teaching sheet and the reserved food image on the exit evidence, retaining their neutral descriptions. Give the projector and print instructions and keep the exit image withheld. The [Te Papa Kealey record](https://collections.tepapa.govt.nz/object/958810) identifies the teaching poster. The reserved [food poster catalog entry](https://www.loc.gov/item/2002722585/) needs a browser check. |
| `s04.md:103`, `u04-2.md:109`, `sources-46.md:24-26`, `e46.md:14-16`, `ledger.csv:586,592` | FIRM | handoff | The unit assigns the African and Chinese teaching accounts and both American-entry cards to the base text. The delivered accounts credit other institutions. `sources.csv:213` explicitly calls for separate Chinese labor evidence, while the ledger attributes Chinese participation to chapter 11 and records trench labor that the delivered account never describes. A teacher following the source reservations would prepare different records. | Reconcile the source assignments with the checked selections. Preserve the separate evidence for Chinese labor and the two dated American records. Correct the unit's source directions and ledger attribution, and identify the actual chapter 11 contribution to teaching. Keep the reserved citation separate. |
| `u04-2.md:49`, `UNIT-PLAN.md:114`, `opener.md:14` | SOFT | handoff | The section defines the intervention threshold as more than ten of thirty. The opener and day pages use more than a third of the class. These agree for thirty students but give different guidance if the class is smaller. | Use “more than a third of the class” in the section plan. |
| `u04-2.md:25-27,41-43`, `s04.md:115,117` | SOFT | key | The unit asks whether the reports conflict, while the section asks whether both can be accurate. Their correct introductory answers consequently have opposite polarity. The reasoning is consistent. E47 also has two versions of the wording. | Align the unit's daily evidence entries with `s04-X45` and `s04-X47`, including the affirmative opening for E45. Keep the existing reasoning requirements. |

Counts: 4 FIRM, 2 SOFT

Data fixes for the lead:

- `ledger.csv:586` should describe the taught Chinese timber-loading and transport example. Remove the unsupported reference to trench labor unless a checked teaching selection is added for it.
- `ledger.csv:592` should identify chapter 11's actual contribution. Record the Chinese labor account separately on day 46 against sources 46A and 46B.
- Add a teacher-judged day 47 practice row under `MA.WHII.T4.2`, part `mobilization`, for the limited evaluative judgment described above, with corresponding practice key and wrong-answer row. Use a fresh stable ID.
- No numerical change to the delivered E47 graph or table.

For the layer above:

- `s04.md:105` needs the corrected January through April sequence documented above. The source is Ayres's [diagram 26](https://upload.wikimedia.org/wikipedia/commons/2/26/The_war_with_Germany%3B_a_statistical_summary_%28IA_warwithgermanyst01unit%29.pdf#page=70). The [Library of Congress scan](https://tile.loc.gov/storage-services/public/gdcmassbookdig/warwithgermanyst00unit/warwithgermanyst00unit.pdf#page=70) also places 994 in December and 1,687 in April. Its automated transcription differs on February, so confirm that label against the second-edition image before release.
- `s04.md:103` should identify the independent Chinese labor evidence and American-entry sources actually selected in `sources.csv:217-221`. The base-text record at `sources.csv:213` already directs the writer to separate Chinese labor evidence.
- Align the wording at `s04.md:115,117` with the item rows as a minor consistency correction.

For the layers below: Correct the return materials, home and equipment-free directions, missing-practice arrangements, repair routing, day 47 policy-writing criteria and promised language supports listed in the days report.

Checked / not checked:

- Checked all section pieces, three day blocks, the unit plan, relevant CSV rows, incoming E44 and outgoing E47 commitments, and the named course and lesson rules.
- Both `dayshape.py` reports completed. Neither identified section 4.2 or days 45 to 47. Eight plan findings concern other sections.
- `frame.py check world-history-ii` returned zero failures.
- The full `lesson.py check` encountered an unavailable temporary directory. The scoped non-rendering check completed with zero failures in all ten section pieces. The full non-rendering rerun had not finished at reporting time.
- Checked the disputed graph sequence and teaching-poster identity against the linked external sources. The food poster record requires a browser check. No historical finding above rests solely on memory.
- This read covered promises and mechanical checks. Independent timing, blind solving, picture quality and a general historical-source audit were outside this reader's assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:4.2": {"courses/world-history-ii/u04-2/e45.md": "c53265532fea84e7", "courses/world-history-ii/u04-2/e46.md": "0ebbfb718da2d80a", "courses/world-history-ii/u04-2/e47.md": "194d65bead373147", "courses/world-history-ii/u04-2/key-45.md": "99efe0d61679fb3d", "courses/world-history-ii/u04-2/key-46.md": "4536ed3017ad7f19", "courses/world-history-ii/u04-2/key-47.md": "5a23cf2c6cce6db2", "courses/world-history-ii/u04-2/opener.md": "c0028739245bc57f", "courses/world-history-ii/u04-2/sources-45.md": "27ea530e46e13486", "courses/world-history-ii/u04-2/sources-46.md": "d8e0648e7f03f983", "courses/world-history-ii/u04-2/sources-47.md": "5dd9cafe6e948b17", "docs/courses/world-history-ii/u04-2.md": "5d8f17664caf4eef"}} -->
