STATUS: FAIL
Line: section world-history-ii 4.2

## Reader: clock (its own verdict: fail)

I read the section plan, all ten pieces, the unit plan, the relevant course rules and data rows, and the three day pages. The full and shortened schedules add up. Day 46, however, allocates every second of two classroom scans to looking at marks and giving cues, leaving no time to move between students. This affects both schedules.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-ii/u04-2.md:108,111` | FIRM | timing | Day 46 requires checking small scale bars and map symbols on individual pages. The Warm-up uses 300 seconds for returns and repair, 120 for drawing, 60 × 3 = 180 for looking and 60 for correction. That consumes all 660 seconds. Even allowing just one second between 30 desks adds 29 seconds. On your own likewise uses 300 + 120 + (90 × 3 + 30) + 120 = 840 seconds before the same 29 seconds of movement. Both parts overrun. Dropping Partners leaves both unchanged. | In Warm-up allow 210 seconds for the scan including movement and 30 for correction. In On your own allow 330 seconds for the scan including movement and cues, then 90 for verification and revision. Keep the map face visible and have students write in notebooks during the scan. Mirror both changes in `d046.md:41,63`. |
| `docs/courses/world-history-ii/u04-2.md:69` | SOFT | timing | The four-minute setup allowance covers checking keys, stacking pages, concealing tickets, filing returns and setting out 30 folders. Even four seconds to file and two seconds to place each folder consume 180 of 240 seconds. It is possible with ordered materials but leaves little margin. | Specify that tickets are sorted into student-number order during marking, practice remains in each folder, and the new pages and concealed tickets are stacked in desk-row order before distribution. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead: none for the section finding. The revised scan allocations preserve the existing part totals.

For the layer above: none

For the layers below: Carry the day 46 scan revisions into the day page. The day report identifies the separate supply problem.

Checked / not checked:

- Checked all three 50-minute schedules and their 45-minute versions, including returns, repairs, independent work, partner exchanges and exits.
- Checked the reusable materials route. Its stated preparation adds to 16 + 27 + 36 = 79 hours once. Raised-line preparation is separately identified.
- Checked the supervised makeup allocations, printed pieces and relevant materials and handback rows. The course has no once-a-week route. Its approximately 154-day route leaves these three days intact.
- Ran the read-only course shape command. Mechanical gates, question quality, historical verification and broader handoff review belong to the other readers under the narrowed assignment. No outside sources or memory-derived historical claims were used.
- Timing estimates are an arithmetic walkthrough, not a classroom trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, opener, three source sheets, three exit evidence sheets and three teacher keys against the unit plan and relevant course records. I solved the questions independently and inspected the embedded posters and drawing code. Two pieces supply answers to questions students are supposed to answer, one historical description exceeds its cited evidence, and one independent task permits repetition of a guided answer. The section needs revision before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/world-history-ii/u04-2/e47.md:16` | FIRM | key | `s04-X47` asks what action the poster seeks. The editorial caption supplies the answer by explaining the pledge and identifying conservation. A student can answer this scored component without interpreting the poster. This breaks `lessons.txt:37,46` and the requirement in `s04.md:109` that the student supply the reasoning. The graph judgment remains independent. | Keep the attribution and image. Replace the explanatory caption with a faithful transcription of the poster's own wording for students who need text access. Remove the editorial interpretation. Retain both exit questions and the existing scoring requirements. |
| `courses/world-history-ii/u04-2/sources-45.md:18` | FIRM | key | The final sentence supplies the terrain comparison requested by `s04-P45a`. It explicitly pairs the climb at Gallipoli with muddy trenches in France. The student can copy that comparison without comparing the two accounts. The profile question remains independent. This breaks `lessons.txt:37,46`. | Put the muddy terrain detail in the Somme account at line 16. End the Gallipoli account after its description of the steep slopes. Leave the comparison to the student. The [National Army Museum](https://www.nam.ac.uk/explore/battle-somme) and [Australian War Memorial](https://www.awm.gov.au/articles/first-world-war/gallipoli-1915) support the respective observations. |
| `docs/courses/world-history-ii/u04-2.md:132-133` | FIRM | key | Together has each student explain the military purpose of an order. The independent policy question then permits the same order and asks for its military purpose again. In particular, `d047.md:51` supplies the factory-to-military-supplies connection before `s04-P47b` asks for it. The household inference is new, but the military-purpose component can be repeated verbatim. This breaks `lessons.txt:43`. | Use factory direction for the guided case. Reserve compulsory military service and food rationing for the independent household-and-purpose question. State the choice in `s04-P47b`, the section plan, day 47 and its home directions. Keep all three required features of the policy answer. |
| `courses/world-history-ii/u04-2/sources-46.md:28` | FIRM | content | The sheet states that the retreating troops felled trees **across the road**. Source 46B identifies the road as the location of the loading and identifies the purpose of felling the trees. Its description does not establish that precise placement. `lessons.txt:74` requires the claim to stay within the source. | Use “Chinese workers loaded tree trunks onto a truck on a road near Picquigny. Retreating German troops had felled the trees to slow the Allied advance.” Keep reopening the road as a possible inference in the key. [Australian War Memorial, P01835.039](https://www.awm.gov.au/collection/C274013). |
| `courses/world-history-ii/u04-2/e47.md:16` | SOFT | content | The printed date loses the qualification recorded in source rows 47C and 47F. The [Library of Congress](https://www.loc.gov/pictures/item/2002722585/) catalogs the poster under an inferred 1917 date. The [Hoover Institution](https://digitalcollections.hoover.org/objects/35559/food-will-win-the-war-we-observe-meatless-days-wheatless-d?ctx=aea1f1f6730ddc7993837530434ac394833cac3f&idx=12) gives an uncertain 1917 or 1918 date. Day 47 already tells the teacher to treat it as approximate. | Print “about 1917” in the replacement caption. Keep the date unscored. |

**Counts:** 4 FIRM, 1 SOFT.

**Data fixes for the lead:**

- `items.csv:356`, `s04-P47b`, part (b). Replace “one British control” with “either British conscription or British food rationing.” Keep the actor, household adjustment and military purpose in `answer` and `steps`. Restrict the accepted independent cases accordingly. The existing conscription sample can remain.
- Retain the item ID and increment its version. Make the corresponding changes on `key-47.md:16` and `d047.md:51,55,61,86`.

**For the layer above:**

- `docs/courses/world-history-ii/s04.md:105` gives January through April 1918 as 994, 1179, 1388 and 1533 thousand. Replace those figures with **1199, 1388, 1533 and 1687 thousand**, respectively. Source row 47D, `u04-2.md:39` and `e47.md:28` agree on the latter sequence. The [scan of Ayres, diagram 26, printed page 64](https://upload.wikimedia.org/wikipedia/commons/2/26/The_war_with_Germany%3B_a_statistical_summary_%28IA_warwithgermanyst01unit%29.pdf#page=70) supports that sequence. The 994 figure belongs to December 1917. Preserve the section's graph and table while correcting the unit plan.

**For the layers below:**

- Day 45's workshop and exposure questions need their scoring requirements made explicit.
- Day 46's timeline question needs to identify the particular American combat event being assessed.
- Day 47's guided and independent policy cases need separating as specified above. The exit caption needs replacing. These two faults are counted here only.

**Checked / not checked:**

- Read the kit lessons first, the specified planning documents, relevant course rules, day shape and section-specific CSV records. Checked all 15 item rows, their wrong-answer records, answer requirements and available samples.
- Inspected the trench SVG, the two rifle SVGs, their accessible tables and both embedded poster images. The SVG coordinates agree with the printed values. The profile letters do not identify shelter or exposure for the student.
- Checked the service evidence against [Imperial War Museums](https://www.iwm.org.uk/sites/default/files/images/gallery/Researching_the_British_Empire_in_the_First_World_War.pdf), the [National Army Museum's West Africa account](https://www.nam.ac.uk/explore/west-africa-campaign), the [Australian War Memorial](https://www.awm.gov.au/collection/C274013) and the [British government's Khudadad Khan account](https://www.gov.uk/government/case-studies/ww1-pakistani-vc-recipient-khudadad-khan).
- Checked American entry, conscription and Russian withdrawal against the [Office of the Historian](https://history.state.gov/milestones/1914-1920/wwi), [National Archives](https://www.archives.gov/press/press-releases/2017/nr17-55), [US Army](https://www.army.mil/article/7916/u_s_declares_war_on_germany) and [Holocaust Encyclopedia](https://encyclopedia.ushmm.org/content/en/article/world-war-i).
- Checked the British controls against [UK Parliament](https://www.parliament.uk/globalassets/documents/outreach/Discussion-pack-resources/Parliament-and-WW1/WW1-info-handout.pdf) and Kealey's poster against [Te Papa's collection record](https://collections.tepapa.govt.nz/object/958810).
- The direct [Rankin and Weise textbook PDF](https://dc.etsu.edu/cgi/viewcontent.cgi?article=1012&context=etsu-oer) and [47D archive PDF](https://archive.org/download/warwithgermanyst01unit/warwithgermanyst01unit.pdf) were unavailable through the web tool. Used the course records, independently published historical accounts, indexed textbook text and the linked Ayres scan. The original scan image could not be visually retrieved through the web tool. Some automated transcriptions disagree, so the lead should visually confirm the figures when correcting the unit plan.
- No historical finding rests on memory. The error forecasts are labeled as memory-based in the existing plan.
- Mechanical checks, timing and handoff adjudication were excluded by this reader's assigned scope. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read the complete section plan, all ten nondaily pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining handoffs. The section preserves the three exit tasks, source reservations, retrieval activities and short-day cuts. Two promises remain unresolved. The draft-registration distinction recorded in the ledger never reaches students, and the repair plan lacks a route for a writer who needs two distinct corrections. The conflicting rifle figures originate in the unit plan and are reported separately below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-2.md:49-61`, `opener.md:16` | FIRM | handoff | The plan gives each writer one cue and one correction. It supplies different contrasts for different writers but does not route two distinct misses by the same writer. For example, `wrongs.csv:412-413` permits both K and H on E47. Correcting the inference about consent does not correct the inference about graph causation. This breaks `lessons.txt:9,26` and the brief's requirement that one repair cannot serve two different misses. | Specify separate assignments when a writer has two errors. Use the five-minute receiving Warm-up for the first contrast and the existing first five independent minutes for the other, with a separate written cue. Name the follow-up for a persistent miss and retain one independent retry per writer. Carry the routing into the receiving pages and handback notes. |
| `u04-2.md:110`, `sources-46.md:30` | FIRM | lost | `ledger.csv:2306` explicitly requires distinguishing registration from being called to serve. The Decisions account establishes compulsory service, but neither it nor the day explains that distinction. `key-46.md:18` assumes it by qualifying the consequence with “if called to serve.” | Add “Men had to register. Only some were called to serve.” to Decisions. Include the distinction in the planned discussion of the draft before P46b. The [National Archives account](https://www.archives.gov/press/press-releases/2017/nr17-55) supports it. |
| `u04-2.md:49` | SOFT | other | “More than ten of thirty” gives the correct threshold for thirty students, but the opener and daily pages use the transferable threshold required by `UNIT-PLAN.md:114`. | Replace it with “more than a third of the class.” |
| `u04-2.md:147,153` | SOFT | handoff | The accessible versions promise matching evidence and a one-child terrain comparison. The corresponding sheets exist, but the home directions leave some of those substitutions implicit. | Name the side-by-side terrain comparison and the alternative to squared paper in the relevant home blocks. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead: In `handbacks.csv:69-71`, retain the current receiving days, five-minute Warm-up and item lists. Amend `note` to distinguish a second error belonging to the same writer from another writer's first error. Identify the separate independent assignment and follow-up. No change to the existing error letters or standards.

For the layer above: Correct `s04.md:105`. Its January through April 1918 figures are 994, 1,179, 1,388 and 1,533 thousand. The [Ayres diagram 26 scan, printed page 64](https://upload.wikimedia.org/wikipedia/commons/2/26/The_war_with_Germany%3B_a_statistical_summary_%28IA_warwithgermanyst01unit%29.pdf#page=70) supports the sequence recorded in `sources.csv:225`, `u04-2.md:39` and `e47.md:28`, namely 1,199, 1,388, 1,533 and 1,687 thousand. The 994 figure belongs to December 1917. The [Library of Congress copy](https://tile.loc.gov/storage-services/public/gdcmassbookdig/warwithgermanyst00unit/warwithgermanyst00unit.pdf#page=70) has an extracted February reading of 1,398. Confirm that digit visually against the cited scan before publication. Preserve the cumulative measure and prewar-stock qualification.

For the layers below: Restore the day 46 discussion about what a battle-only map omits, the day 47 comparison of audiences, and the complete day 47 to 48 repair handoff. See the days report.

Checked / not checked:
- Read the section and unit plans in full, the opener, three evidence sheets, three practice sheets and three teacher keys.
- Traced the parts, frames, source reservations, paper sets, exits, error letters, returns and shorter versions against the relevant CSV rows.
- Both verbose day-shape reports ran. Neither flagged section 4.2 or its days. Eight plan flags concern other sections.
- The nonprint lesson check found zero failures in the ten section pieces. `frame.py check world-history-ii` returned zero failures.
- Verified the disputed graph sequence against external records and identified the reserved [food poster](https://www.loc.gov/item/2002722585/). The February digit has the qualification above.
- No finding rests on memory. The source plans themselves identify anticipated errors as memory-based.
- Print rendering, independent minute trials and blind question solving were outside this assigned read or unavailable in the sandbox.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:4.2": {"courses/world-history-ii/u04-2/e45.md": "164ec7dfdae93c8e", "courses/world-history-ii/u04-2/e46.md": "981cbbba06342b89", "courses/world-history-ii/u04-2/e47.md": "5b74a2952d42a0d6", "courses/world-history-ii/u04-2/key-45.md": "99efe0d61679fb3d", "courses/world-history-ii/u04-2/key-46.md": "16d4005fadaf4041", "courses/world-history-ii/u04-2/key-47.md": "8d3781b0b4ebb084", "courses/world-history-ii/u04-2/opener.md": "1bf62b58deb47f2a", "courses/world-history-ii/u04-2/sources-45.md": "425c5fd3c29c9006", "courses/world-history-ii/u04-2/sources-46.md": "b7b029388eb41b0d", "courses/world-history-ii/u04-2/sources-47.md": "8bd45e9bb8681f5f", "docs/courses/world-history-ii/u04-2.md": "80f01768cba2bbfd"}} -->
