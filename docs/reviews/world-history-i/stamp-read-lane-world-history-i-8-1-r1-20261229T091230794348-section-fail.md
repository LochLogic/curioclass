STATUS: FAIL
Line: section world-history-i 8.1

## Reader: clock (its own verdict: fail)

I read the section plan, all nine accompanying pieces, the unit plan, the relevant course rules and data rows, and days 110–112. The section has one hard timing fault. Day 110 promises more independent work than its fourteen minutes hold for a student returning to a marked claim or revision.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-i/u08-1.md:63–65` | FIRM | timing | The plan gives a writer one minute to answer a returned cue, then requires everyone to spend five minutes using the map key and comparing distances and nine minutes drawing and defending the trade chain. That writer needs 60 + 300 + 540 = 900 seconds in an 840-second part. The same minute cannot serve both the returned paper and the distance comparison. This affects both class lengths. The return is required by `handbacks.csv:254` and `d109.md:147`. | Give Teach nine minutes and On your own fifteen on day 110. Use the first minute for cues or locating the bar, the next five for measuring and comparing, and the last nine for the chain and defense. Make the same change in `d110.md:39,51–53`. Both class totals stay unchanged. |
| `docs/courses/world-history-i/u08-1.md:47,51` | SOFT | timing | The nine preparation minutes cover copying, cutting, folding and filing. The room without copies instead needs prepared coastlines, a usable latitude bar, source notes and a concealed exit stimulus. The plan gives no preparation allowance for that alternative. | Add a separate preparation estimate for the board route. Prepare the three days' guided notes and diagrams before class, with each exit stimulus on a separately covered board area. Specify how students reproduce the latitude bar and the points at the same scale. |

Counts: 1 FIRM, 1 SOFT.

Data fixes for the lead: none. The proposed day 110 redistribution preserves the six-minute exit and both recorded readiness repair alternatives.

For the layer above: none.

For the layers below: Apply the day 110 redistribution above. The days report also identifies insufficient work during the alternative opening practice, the detachable family note, scan timing and the materials register.

Checked / not checked:

- Checked the 50-minute and 45-minute schedules, the two readiness items, the alternative five-minute repair slots and the distribution and collection arrangements for 30 students.
- Checked the opener, family note, record, three source sheets and three exit inserts. Inspected the map elements and labels for the materials review.
- Confirmed the course meets five times a week. The 153-day alternative combines other days. There is no once-a-week version of this section.
- Ran `dayshape.py shape --course world-history-i`. The mechanical reports and lesson gate belong to the other readers under the narrowed assignment.
- No historical fact-checking, external research or memory-based factual judgments were needed for this assignment. Timing estimates are desk estimates.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all nine non-day pieces, the unit plan, the applicable course rules and the relevant ledger rows. I independently solved the questions and checked the source sheets, inserts and SVG drawings against their intended use. The section needs revision before final read. Several source summaries supply the conclusions students are supposed to draw, two historical attributions need correction, and the day 112 exit names part of its own answer.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-1.md:29, items.csv:877 | FIRM | key | E112 asks about “conquest and conversion” while the key awards credit for identifying those two Spanish purposes. The prompt supplies that component. It also requires a Mexico-to-Philippines link without explicitly requesting the departure point. Unit plan s08.md:57 asks students to explain the link and difference themselves. | Replace the prompt in both places with “Where did the Spanish expedition to the Philippines start, and what two purposes did it serve? How did Portugal gain Ceuta, and how did its setting differ?” Retain the existing historical requirements. Accept equivalent explanations. |
| sources-110.md:22, items.csv:901 | FIRM | content | The dated Galata sentence is the entire answer to P110-3. It is the only dated detail available. It also compresses different events into a claim about merchants negotiating after 1453. [Mercan, pp. 601–605](https://dergipark.org.tr/en/download/article-file/2163955) distinguishes the local community's agreement at conquest, subsequent diplomatic negotiations and later evidence of actual commerce. The key requires negotiations specifically, although the question asks for evidence of continuing trade. | Replace the second Commerce sentence with “Ottoman customs records from 1486 to 1489 list Genoese merchants and shipowners trading on the Black Sea.” Ask students to explain what this record establishes about the effect of the conquest and what it cannot establish about the amount of trade. Key the date, continued commerce and the limit. Update the corresponding teaching and repair references. |
| sources-111.md:12, items.csv:905 | FIRM | key | P111-3 asks for the reported requirement and a limit on the writer's access. The summary explicitly gives both, including the conclusion that the writer's location is uncertain. Students can copy the source criticism itself. The [1495 account](https://sourcebooks.web.fordham.edu/jewish/1492-jews-spain1.asp) supplies evidence from which to reason about access. | Delete the final sentence. Add that the writer was writing in 1495 and described making inquiries about the number of families. Ask whether the account establishes that the writer personally heard the announcement and why. Accept uncertainty grounded in the absence of a firsthand claim. |
| sources-111.md:14 | FIRM | content | The sheet attributes the 1496 decree date to the [Center for Online Judaic Studies](https://cojs.org/portugal/). That page gives the November 1497 departure deadline and the forced baptisms of 1497. It does not state the 1496 issue date. The date itself is supported by [Vanderbilt, chapter 28, p. 5](https://cdn.vanderbilt.edu/t2-my/my-prd/wp-content/uploads/sites/1281/2014/01/Chapter-TwentyEight.-Beginning-of-the-Burning-Times-in-Western-Christendom.pdf). | Credit Vanderbilt for the late 1496 order and the Center for Online Judaic Studies for the subsequent forced baptisms, including those of children. Preserve both years in the lesson and key. |
| sources-111.md:18, u08-1.md:84 | FIRM | key | Partners asks what language choice could establish about belief. The Memorial summary gives Núñez Muley's conclusion in precisely those terms. A student can repeat it without examining his evidence. | Replace the opening sentence with an attributed factual summary of his example of Christians who spoke and wrote Arabic. Ask students what that example allows them to conclude about inferring faith from language. The [memorial, pp. 6–7](https://scholarsbank.uoregon.edu/server/api/core/bitstreams/9cdf700e-92c6-4805-91ab-9dac062510fa/content) supplies the example. |
| sources-112.md:20, items.csv:910 | FIRM | key | The last sentence supplies the exact required limit for independent work and the home question about one alliance. It also leaves the earlier encounter undated beside the 1564–1571 expedition. The [Library of Congress account](https://blogs.loc.gov/international-collections/2021/10/negotiating-empire-part-i-from-magellan-to-the-founding-of-manila-16th-18th-centuries/) discusses conversion amid rivalries in 1521 and later dependence on local support separately. | Remove the final interpretive sentence. Give dated evidence about the 1521 reception at Cebu and resistance at Mactan, or use the account's evidence of local intermediaries supporting Spanish rule and Catholic teaching in Manila in 1571. Have students establish the limit themselves. Accept any defensible limit specific to the supplied evidence. |
| u08-1.md:25 | SOFT | key | The planned E111 wording leaves the intervening forced conversions implicit even though the planned key requires them. The actual item in items.csv:876 already asks for them. | Use the existing s08-X111 stem verbatim in field 3. |
| sources-110.md:16 | SOFT | content | The exhibition description refers generally to living voices. The [Grinnell exhibition record](https://www.grinnell.edu/life-grinnell/arts-culture/smithsonian-exhibits/caribbean-indigenous-resistance) describes contemporary objects, survival and present-day identity, without identifying a particular speaker in the supplied summary. | Attribute the present-day statement directly to the [United Confederation of Taíno People](https://www.uctp.org/taino-history-art). Describe the exhibition's contemporary objects and discussion of continuing Indigenous identity separately. |

**Counts: 6 FIRM, 2 SOFT**

**Data fixes for the lead:**

- `items.csv`, `s08-X112` — replace `stem` as specified above. Retain the Mexico link, both Spanish purposes and the Portuguese military seizure in their respective settings.
- `items.csv`, `s08-P110-3` — replace `stem`, `answer`, `steps` and `samples` with the customs-record inference and limitation above. In `wrongs.csv`, change its `note` to “Dated commerce after conquest and a limit on what the record establishes.”
- `items.csv`, `s08-P111-3` — revise `stem` to ask for the requirement and the evidence for or against personal attendance. Require a reason for uncertainty in `steps` and `samples`.
- `items.csv`, `s08-P112-4` — retain the two purposes and two-source requirement. Revise `answer` and `samples` to fit the replacement evidence, allowing other supported limits.
- `sources.csv`, `U8-33` — add the Portuguese order of late 1496 to `why`. For `U8-30`, specify the departure deadline and forced baptisms in 1497. For `U8-65`, specify the 1486–1489 customs evidence.

**For the layer above:** None. The unit plan permits these corrections without reducing its goals.

**For the layers below:** Day 110's agency repair, day 111's opening and trade repair, and day 111's independent paragraph need the changes in the days report. Carry the section's source corrections through all classroom and home directions.

**Checked / not checked:**

- Checked all three planned exits, their inserts, practice evidence, intended answers and wrong-answer rows. Inspected SVG coastlines, point labels, coordinates and the latitude scale. AB measures five degrees and BC six. The three-port locator identifies Veracruz as a reference point and supplies no route arrows.
- Checked the historical references linked in the findings, the [1609 edict and chronology](https://ballandalus.wordpress.com/2015/06/29/the-royal-edict-of-expulsion-1609-and-the-last-andalusi-muslims-moriscos-of-spain/), [Ceuta history](https://assets.cambridge.org/97805214/09087/excerpt/9780521409087_excerpt.htm) and [Portuguese expansion overview](https://discovery.ucl.ac.uk/id/eprint/10118027/1/Biedermann%20ORE%20Estado%20da%20India%202020.pdf).
- The registered [Strayer](https://marcuse.faculty.history.ucsb.edu/classes/2c/2c14/StrayerChap14ocr.pdf), [Putong](https://memory.nhcp.gov.ph/wp-content/uploads/2024/03/Putong-Bohol-and-its-People-1965.pdf), [American history chapter](https://onlinecampus.fcps.edu/media2/social_studies/usva_2010/topic01/Resources/The_Americans_CH01S05.pdf) and [Mexico country study](https://sites.usc.edu/latinamerica/files/2022/04/Mexico.-A-Country-Study-1997.pdf) did not open through the web tool. Their precise attributions require a browser check. Independent corroboration came from the [Metropolitan Museum of Art](https://www.metmuseum.org/it/learn/educators/curriculum-resources/art-of-the-islamic-world/unit-seven/chapter-two/venice-and-the-ottomans), [Philippine National Commission for Culture and the Arts](https://ncca.gov.ph/about-culture-and-arts/in-focus/philippines-gateway-to-the-orient-from-legazpi-to-malaspina/), [Library of Congress](https://www.loc.gov/classroom-materials/spanish-and-portuguese-exploration-in-the-americas/) and [NASA's Veracruz locator](https://eol.jsc.nasa.gov/Collections/EarthFromSpace/photoinfo.pl?PHOTO=STS094-731-17).
- No historical finding rests on memory. Anticipated student errors are predictions as identified in the plans.
- Mechanical gates, timing and handoffs were assigned to the other readers. No files changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine non-day pieces, the unit plan, the applicable course rules and ledger rows, and the neighboring handoffs. The section is not ready for Claude's final read. Its principal gaps concern the practice promised by the unit plan, the assigned sources and the allocation of repairs. The three independent exits retain their intended subjects and reserved stimuli.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u08-1.md:53,66,84,102 | FIRM | handoff | The plan explicitly protects a second repair need, including when optional talk drops. Its three `drop_first` lines remove Partners, with no alternative allocation for that second need. On day 112, for example, a class needing B and a smaller group needing Q have two named repairs under lines 38-39. The short version leaves one five-minute opening slot. `lessons.txt:9,34` requires separate available slots and relocation of a protected retry. | State the priority rule and both destinations in field 6. On the full day put the first need in Warm-up and the distinct second need in Partners. On the short day retain the first opening repair and give the second group a separate five-minute slot at the start of independent work, with corresponding independent work for everyone else. Reconcile the day blocks and handback rows with that route. |
| s08.md:127,129; u08-1.md:65,69,99-105 | FIRM | lost | The unit promises students will list what made a sea route attractive on 110 and map Spanish and Portuguese expeditions on 112. The section substitutes defending an intermediary's leverage on 110 and identifying sponsorship and inferring purposes on 112. Those are useful tasks, but neither requires the promised list or student mapping of the two crowns' expeditions. The teacher tracing a route does not produce the student's map. | Add a short list of route incentives beside the day 110 trader chain. On day 112 require students to trace the Portuguese and Spanish routes on separate practice sketches and mark their purposes. Keep the combined assessment schematic and Three ports locator reserved. Carry these requirements into the practice rows and pages. |
| u08-1.md:129; sources-110.md:16,22; sources-111.md:14; sources-112.md:12,16-20 | FIRM | handoff | Field 11 directs use of credited chapter 1 and 2 references and names the Portuguese and Philippine chronologies. `scope-and-sequence.md:117`, `days.csv:111,113` and `source-map.csv:2,13` retain the chapter assignments. The pieces and source register instead supply other references, with no chapter credit and no record of those two named chronologies. The exhibition credit also points to a different record from `s08.md:89`. A teacher following the plan and one following the source register would consult different materials. | Restore the assigned chapter references as background credits on 110 and 112 and record their actual use. Reconcile the exhibition and chronology references against the assigned readings, retaining the alternative sources as corroboration where appropriate. Record the checked sources and rights before assigning them. |
| u08-1.md:37; errors.csv:158 | FIRM | handoff | The register's `if_many` for A requires rebuilding an Atlantic crossing alongside a continuing eastern link. The section assigns only the change-of-control contrast on 111. Day 110's Atlantic repair is conditional on the earlier readiness result, so it cannot discharge a repair triggered by E110 afterward. | Make the day 111 A repair explicitly juxtapose the Atlantic alternative and a still-operating eastern link. Use a fresh two-line sketch with the permit example, and require students to identify which route remained open. |
| u08-1.md:35-43; opener.md:17-31 | SOFT | other | The error list omits I, although `wrongs.csv:688` assigns I to R2 and `errors.csv:159` places it on 110. The actual choice-versus-force contrast is present in the plan and day, so the repair itself survives. | Add I to the section register and opener with the voluntary versus compelled crossing contrast and its day 110 destination. |
| u08-1.md:21,25,29; items.csv:875-877 | SOFT | other | The quoted exit questions differ from the generated stems. The generated E111 stem makes the intervening conversions more explicit. The three generated questions still address the intended exit goals. | Copy the three current `stem` cells into field 3 exactly, retaining the fuller teacher guidance separately. |

Counts: 4 FIRM, 2 SOFT.

Data fixes for the lead:

- `source-map.csv:2,13,70,72` should distinguish the retained chapter references from the original inquiry and exit writing. Add the missing checked reference records to `sources.csv` with the actual day, use, rights and verification status.
- `items.csv:902,909-910` should carry the student practice products named in the unit plan. Preserve the current inference and evidence requirements.
- Coordinate the handback allocation with the day report below. Do not remove a promised repair to balance the ledger.

For the layer above: `s08.md:56` describes the Portuguese entry as a 1496 order to leave or convert. `insert-111.md:14`, `sources-111.md:14` and `items.csv:876` distinguish the departure decree in 1496 from forced baptisms in 1497. Reconcile the unit's stimulus description with that explicit distinction while retaining the intervening-conversion requirement. The discrepancy does not justify weakening the day.

For the layers below: The day report identifies missing support and extension work, the incomplete day 111 paragraph criteria, the omitted day 112 discussion question, paper and map handoffs, and the alternate-room path. The section-level repair and practice findings above also require corresponding day changes and are counted only here.

Checked / not checked:

- Read the section and unit plans in full, the nine pieces, applicable frame and scope lines, defaults, engine and lesson rules, and relevant CSV rows. Checked the embedded map labels, keyed points and scale references.
- Traced the assessment ownership through `record.md`, the section 8.4 plan, assessment booklet and item rows. A1 and A2 remain reserved.
- Both verbose dayshape reports completed. Neither named section 8.1 or days 110-112. Earlier sections had findings.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. `frame.py check world-history-i` returned zero failures. Direct read-only lesson checks on all nine pieces returned no failures. Printed page fit remains unverified.
- This was the independent promises read. Historical source contents and blind question solving were outside this assignment. Source comparisons used the repository's citations and registers. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:8.1": {"courses/world-history-i/u08-1/family.md": "ca88faf8e627793a", "courses/world-history-i/u08-1/insert-110.md": "1d279be4db62f909", "courses/world-history-i/u08-1/insert-111.md": "2e6e9a4a46defd9b", "courses/world-history-i/u08-1/insert-112.md": "30b914aaffbdd54b", "courses/world-history-i/u08-1/opener.md": "7a87563813df4ebb", "courses/world-history-i/u08-1/record.md": "51200bda31814aca", "courses/world-history-i/u08-1/sources-110.md": "392c1c2e820ca4aa", "courses/world-history-i/u08-1/sources-111.md": "ac327915e6d23ea2", "courses/world-history-i/u08-1/sources-112.md": "5d48b845a2189bbb", "docs/courses/world-history-i/u08-1.md": "daf030634937ceb0"}} -->
