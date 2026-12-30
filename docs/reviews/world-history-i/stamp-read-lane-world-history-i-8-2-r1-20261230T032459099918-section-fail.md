STATUS: FAIL
Line: section world-history-i 8.2

## Reader: clock (its own verdict: fail)

I read the section plan, all nine supporting pieces, the unit plan, the relevant course rules and data rows, and days 113 to 116. I traced the work of one teacher and 30 students through the full and shortened schedules. The section needs a workable 45-minute schedule when both opening repairs are due on day 113 and time to collect the separate mission response on day 114.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/world-history-i/u08-2.md:62,68–76 | FIRM | timing | Day 113 protects two separate five-minute repairs. Lines 71–75 and handbacks.csv:285,305,312–313 require one in Warm-up and the other in Partners when both are due. Dropping talk saves no time on that branch. The shortest specified schedule is 8 + 10 + 7 + 14 + 5 + 6 = 50 minutes, five over the 45-minute period. Day 113:81 supplies no further cut. | Give day 113 an explicit two-repair short schedule of 10 minutes Warm-up, 5 Teach, 5 Together, 14 On your own, 5 protected repair and 6 Exit ticket. Keep the field model, shorten the preliminary review, and use the simultaneous direction check described in the days report. Use 10, 8, 7, 14, 5 and 6 on the full day to accommodate the opening scan. |
| docs/courses/world-history-i/u08-2.md:92–94 | FIRM | timing | Day 114 assigns every student 300 seconds of actor work and 600 seconds defending the mission inference. That consumes all 900 seconds. The separate numbered papers must then be collected before discussion, as specified on d114.md:53. Even allowing just one second per paper by row adds 30 seconds. Both the 50- and 45-minute routes are full. The teacher can scan the underlined phrases during revision, but cannot collect a finished paper while its writer is still entitled to use it. | Transfer one minute from Teach to the end of On your own. Give 5 minutes for actors, 10 for the mission response including revision, and 1 for collection by row. Use 8 + 9 + 7 + 16 + 5 + 5 = 50, or omit Partners for 45. Match d114.md. |
| courses/world-history-i/u08-2/insert-113.md:8–17, insert-114.md:8–14, insert-115.md:8–14, insert-116.md:8–20 | SOFT | other | All four inserts contain one student copy. The exit generator prints two half slips per sheet, while the blank-piece generator prints each insert once (scripts/lesson.py:2727,3725–3727). A straight duplex run of 15 sheets gives 30 fronts and only 15 insert copies. A copier can duplicate the backs, but the preparation directions omit that operation. | Lay out two identical inserts on each reverse master, aligned with the two half-slip fronts. Alternatively specify the copier's repeat-image setup and include a test sheet in preparation. |
| docs/courses/world-history-i/u08-2.md:60,151 | SOFT | other | The day headers name the board, marker, copier, stack cutter and private key. The section also describes projection. The applicable materials.csv rows list the student kit, record, slips and source pieces but omit this room equipment. The classroom procedure remains possible using the named equipment. | Add the room-equipment row specified below. Describe projection as optional and retain the board alternative. |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead: Add one materials.csv row with `material=Unit 8 section 8.2 room supplies`, `made_day=113`, `used_days=113 114 115 116`, `kept_in=teacher workspace`, `per=room`, `note=Board, marker, copier, stack cutter and private generated daily key. Optional projector for enlarged guided maps. Use the board and notebook alternative without copies.` The proposed timing changes retain the existing exit and handback minutes.

For the layer above: none.

For the layers below: Correct the opening scans, provide sustained work during small repairs, specify the direction check and clarify the paper setup as detailed below. Carry both section timing fixes into the corresponding day pages.

Checked / not checked:
- Checked all four full schedules, 45-minute branches, home schedules, repair alternatives, preparation, marking and paper quantities against the applicable rows and pieces.
- Checked the course shape with `python -B -X utf8 scripts/dayshape.py shape --course world-history-i`. The course has one 50-minute block and a 13-minute minimum for independent work. No once-a-week route applies.
- The narrowed brief assigns mechanical checks, question validity and handoff completeness to the other readers. I did not run those checks or conduct an external historical-source review.
- Timing estimates use the brief's allowances and classroom judgment. No classroom trial, print trial or outside source was used. No safety fault found.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all nine supporting pieces, the unit plan, the relevant course and ledger rows, and the four days. I checked the questions against their sources, the information available to students and the required answers. Five FIRM findings remain. Two sheets disclose conclusions students are supposed to reach, two exit keys require information the questions do not request, and the silver map places the Andean mine under the wrong continent.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `insert-116.md:14-18` | FIRM | content | The table puts **Andes, Potosí** in the column headed **North America**. This contradicts `s08.md:61`, the Bolivian locator and X116's location key. Bolivia is in [South America](https://www.un.org/geospatial/sites/default/files/files/documents/2020/May/2020_un_southamerica_om.pdf). The erroneous heading is on the very map students must annotate to demonstrate location. | Change the third column heading to **Americas**. Label the Acapulco row **North America** and the mine row **South America, Andes**. Leave the mine country blank for students. Preserve separate exchange legs. |
| `sources-114.md:16-18`, `items.csv:918` | FIRM | key | P114-4 requires recognition of one reconstruction and distinct actors. The sheet explicitly supplies the first judgment in “These are separate details from one reconstruction.” Students can copy the independence judgment without comparing attribution. This breaks lessons 4 and 38. | Remove that final sentence. Keep Welch's attribution on both notes. Ask “Who reports both accounts? Mark a different actor in each. Would these notes count as two independent reports? Explain.” Require the common reporter, different actors and the resulting limit on corroboration. |
| `sources-113.md:26`, `items.csv:913` | FIRM | key | P113-3 asks which transfer needs a separate symbol and why. The sheet tells students to use a different mark for disease before they answer. That is the exact distinction the key scores, printed on the same sheet. The arrows themselves are legitimate evidence for the tracing task. | Replace the direction with “Choose marks that distinguish the different kinds of transfer. Explain your choice.” Retain the transfer names and arrows. Have the teacher confirm the disease distinction after students commit their marks. |
| `u08-2.md:27`, `items.csv:880`, `wrongs.csv:817` | FIRM | key | X114 requires “illness and care” as a separate condition. The question asks how illness and tribute could deepen population loss during war. A student could correctly explain that sick people could not plant, war disrupted harvesting and fish tribute reduced food available, increasing deaths. That uses both records and answers the question without discussing care. The required steps would deny full credit. | Preserve the intended care inference by asking “How did illness affect care in the Nahua account? How could those difficulties, war and imposed tribute together deepen population loss?” Use the same wording in field 3 and the item row. Keep the existing care and scarcity look-fors. |
| `u08-2.md:33`, `items.csv:881`, `wrongs.csv:818-819` | FIRM | key | X115 requires a **dated** Pueblo action. Neither version of the prompt asks for a date. A student can name the Pueblo Revolt, explain the twelve-year interruption and changed balance of power, and use the present land decision to rebut passivity without writing 1680. That is a complete answer to the printed question but misses a required key condition. | Ask “Use both accounts to replace a history that gives Native peoples no power to act. Name and date the Pueblo event, explain its political consequence and describe the Taíno decision.” Keep the date off the insert. |
| `insert-114.md:12` | SOFT | content | “Compiled later about 1520 in Mexico” allows 1520 to be read as the compilation date. [The Minnesota account](https://users.pop.umn.edu/~rmccaa/colonial/demogcas/tsld008.htm) dates the epidemic to 1520. [Welch's account](https://www.latinxproject.nyu.edu/intervenxions/digital-florentine-codex) dates completion of the manuscript to 1577. “Later” suggests the intended distinction, but the wording obscures it. | Write “A Nahua account of the 1520 epidemic in Mexico, recorded later in the Florentine Codex.” Retain the illness, hunger and care detail. |
| `u08-2.md:33` | SOFT | content | The plan's placement of “in 2025” can date the land acquisition itself. [The confederation's announcement](https://www.uctp.org/post/ta%C3%ADno-confederation-acquires-land-for-community-center-and-embassy) is dated January 2025 and describes an acquisition already completed. The student insert makes the distinction correctly. | Match `insert-115.md:14` by writing “In 2025 the confederation announced that it had acquired land in Mayagüez for a planned community center.” |

**Counts: 5 FIRM, 2 SOFT.**

**Data fixes for the lead:**

- `items.csv`, `s08-P114-4`, replace `stem` as above. Set `steps` to `Needed for has it: common reporter | distinct actors | why the notes are not independent corroboration`. Add the common-source explanation to `answer` and the correct sample. Update `wrongs.csv:873` to match.
- `items.csv`, `s08-X114` and `s08-X115`, replace `stem` as above. Retain their existing required evidence.
- `items.csv`, `s08-P113-3`, retain the distinct disease symbol and add the requested reason to `steps`. Align `wrongs.csv:868`.

**For the layer above:** none.

**For the layers below:** The days report gives the additional question faults. The sheet and exit faults above are counted here only.

**Checked / not checked:**

- Read the section plan and all supporting pieces, including the SVG coordinates, legends, labels, reverse-side arrangements and reserved inserts. The latitude drawing supports AB at approximately five degrees and BC at four.
- Checked the relevant `days.csv`, `items.csv`, `wrongs.csv`, `parts.csv`, `materials.csv`, `ledger.csv`, `sources.csv`, `source-map.csv` and handback rows against the questions and their intended evidence.
- Checked exchange evidence against [The Americans, chapter 1](https://onlinecampus.fcps.edu/media2/social_studies/usva_2010/topic01/Resources/The_Americans_CH01S05.pdf), [Nunn and Qian](https://economics.ubc.ca/wp-content/uploads/sites/38/2022/01/nathannunn-The-Columbian-Exchange.pdf), [Butzer](https://sites.utexas.edu/butzer/wp-content/uploads/sites/6106/2017/07/Butzer-1988-CattleandSheepSpai.pdf) and [World History for Us All](https://whfua.history.ucla.edu/units/six/panorama/06_panorama.pdf).
- Checked colonial labor and the two exit accounts against [the Jamaica archaeology study](https://www.floridamuseum.ufl.edu/wp-content/uploads/sites/44/2022/04/JCA-Woodward.pdf), [the colonial labor study](https://egc.yale.edu/sites/default/files/2025-01/the-impact-of-colonial-labor-market-institutions-on-colonial-development-in-mexico-and-peru.pdf), [the tribute register](https://collections.lib.utexas.edu/exhibits/a-new-spain/financing-an-empire), and the Minnesota and Welch sources linked above.
- Checked living-community evidence against [the confederation's history](https://www.uctp.org/taino-history-art), [the exhibition account](https://www.grinnell.edu/life-grinnell/arts-culture/smithsonian-exhibits/caribbean-indigenous-resistance), [the Indian Pueblo Cultural Center](https://indianpueblo.org/revolt/), [the Taos account](https://www.nps.gov/subjects/travelspanishmissions/san-geronimo-de-taos.htm), [the language revitalization collection](https://culturalcontinuity.al.uw.edu.pl/wp-content/uploads/2016/11/Integral-Straytegies-for-Language-Revitalization.pdf), [CHIRAPAQ's history](https://www.chirapaq.org.pe/es/quienes-somos/historia/) and [its youth video record](https://cendoc.chirapaq.org.pe/items/show/11276).
- Checked the mining and trade evidence against [Cieza de León](https://friendsofpotosi.tulane.edu/wp-content/uploads/sites/111/2019/05/Cieza-de-Leon-on-Potosi-1553.pdf) and [Chinese Porcelain, Mexican Consumption](https://humwp.ucsc.edu/cwh/porcelainpaper.htm). The two country-study URLs in the register returned retrieval errors. I checked the Library of Congress copies for [Bolivia](https://tile.loc.gov/storage-services/master/frd/frdcstdy/bo/boliviacountryst00huds_0/boliviacountryst00huds_0.pdf#page=51) and [Mexico](https://tile.loc.gov/storage-services/master/frd/frdcstdy/me/mexicocountrystu00merr_0/mexicocountrystu00merr_0.pdf#page=38).
- No historical finding rests on memory. The invented cases are identified as such in the ledger. I checked the drawing code without rendering the pages. Mechanical reports, timing and handoff review were left to the assigned readers.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read the complete section plan, its opener, four source sheets and four inserts against the unit plan, course requirements and relevant ledger rows. The section preserves the four daily goals and assessment sequence, but several promised sources, a map distinction and a question have not reached the pieces as specified. These require correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u08-2.md:155`, `sources-114.md:12`, `source-map.csv:5,74` | FIRM | handoff | The scope and sequence at line 117, `days.csv:115` and the section plan require the corrected chapter 1 encomienda material. The sheet credits two different studies, the day declares wholly original work, and the source map simultaneously records the chapter adaptation and an original inquiry. `sources.csv:659` assigns the chapter 1 background to day 110 alone. | Supply the corrected chapter 1 background promised for day 114, retaining the distinction between compulsory demands and ownership of land. Record its actual passage, rights and use, reconcile the two source-map entries and supply the corresponding day credit. |
| `u08-2.md:31,92,96`, `sources-114.md:16-18`, `items.csv:918` | FIRM | lost | The plan promises a mission schooling note and a separate Mexican community account, with students marking each speaker's reach. The sheet explicitly supplies two details from one reconstruction by Welch. The practice key reinforces that single reconstruction. Readers cannot perform the promised comparison of speakers from those materials. | Retain the schooling note and supply a separately attributed account from a Mexican community about its response or knowledge work. Revise `s08-P114-4` to distinguish the two makers and their respective reach. Preserve the independent mission inference and attendance limitation. |
| `s08.md:89`, `sources-115.md:14-16`, `sources.csv:606,661` | FIRM | handoff | The unit requires the named National Museum of the American Indian exhibition alongside the confederation's account on day 115. The sheet uses the Grinnell traveling exhibition instead. The source register explicitly distinguishes that corroborating exhibition from the required museum record and assigns the latter only to day 110. | Put the named museum exhibition and its attribution beside the confederation's history on day 115. Retain the traveling exhibition only as additional corroboration if needed. Add day 115 to the museum source's use days. |
| `u08-2.md:37,126`, `insert-116.md:14-18` | FIRM | content | The plan and key require students to distinguish the Bolivian mine from the Mexican location. The exit table places the Andes and Potosí under the column headed **North America**. This contradicts the separate Andean locator and encourages the very location error E that the lesson promises to repair. | Give the Andes a separate South America row or column, outside the North America heading. Keep Acapulco in North America and preserve the separate Pacific exchange legs and blank mechanism labels. |
| `s08.md:133`, `u08-2.md:127`, `sources-116.md:12-20` | FIRM | lost | The unit's practice shape calls for tracing the silver connections from Potosí to Manila and China on a map. The section's practice trace and printed Pacific sketch stop at Acapulco and Manila. The two locators and prose mention the remaining places, but no practice map task traces those connections. | Use separate practice views. Have students annotate the Andean supply and merchant connection on one view and extend the Pacific sketch from Manila to a Chinese market on another. Keep the combined four-place map reserved for E116. |
| `sources-113.md:32`, `d113.md:53`, `items.csv:914` | FIRM | lost | The sheet asks “What changed on each shore?” and the teacher explicitly requires an answer in its blank. Its supposed item, `s08-P113-4`, only asks students to support an answer already given. The first question has no corresponding item row, contrary to `LESSON-DAY.md:54-56,291`. | Put the shore question and its evidence request into one lettered `s08-P113-4` stem with separate look-fors, or give the initial question its own practice row and reference it in the first five minutes. Keep both shores and both cultivation details. |
| `u08-2.md:155-157`, `sources-116.md:12,20`, `sources.csv:633,636` | SOFT | handoff | Field 11 names specific draft and intermediary histories, while the finished sheet and register use the Bolivia country study and a different trade history. The concepts survive, but the source instructions remain inconsistent. | Reconcile field 11 with the checked source register, identifying which references supply the draft and intermediary evidence and which are background only. |
| `u08-2.md:23,27,33,37`, `items.csv:878,880-882` | SOFT | other | The four quoted exit prompts differ from their actual item stems. Most changes clarify the sheet name or requested detail. The day references do use the ledger items consistently. | Synchronize the four quoted prompts with the final item stems, preserving the present evidence requirements. |

Counts: 6 FIRM, 2 SOFT

Data fixes for the lead:

- `source-map.csv:5,74` and `sources.csv:659` need the reconciled day 114 chapter 1 assignment and actual passage record. Keep the day 110 passage separately identified.
- Add the independently attributed Mexican community source for day 114 to `sources.csv`. Update `items.csv:918` and `wrongs.csv:873` for the resulting two-maker comparison.
- `sources.csv:661`, `U8-nmai`, change `days` from `110` to `110 115`. Reconcile `U8-56` if the corroborating traveling exhibition is removed from day 115.
- `items.csv:914` and `wrongs.csv:869`, include the receiving-shores question and its evidence requirements. Preserve the existing item ID if combining the tasks.
- `items.csv:926`, include the separate practice tracing of the Andean and Chinese connections while retaining the intermediary and cargo-limit requirements.

For the layer above:

- `days.csv:114` assigns the two-direction exchange goal to `none`, although the unit explicitly assigns the revised two-way comparison to assessment item `s08-A6` (`s08.md:81,84`, `items.csv:897`). Name the assessed transfer component in `shows` and distinguish any disease-direction work that remains practice only.
- `days.csv:115` assigns missionary impact to `none`, although `s08-A3` explicitly judges missions and hierarchy (`items.csv:894`). Change the missionary-impact trace to `s08-A3`. Keep the separate day 114 independent inference.

For the layers below: Days 113-116 have additional handoff faults detailed in the days report, including the missing return to saved map notes, short-day repair coverage, incomplete alternative-room directions and downstream retry routing.

Checked / not checked:

- Read all nine pieces, the complete section and unit plans, applicable course and kit requirements, and the relevant data rows.
- Both `dayshape.py` verbose reports completed. Neither named section 8.2 or days 113-116. `frame.py check world-history-i` reported zero failures.
- Full `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. The scoped `lesson_course.py` check with printing disabled reported zero failures across the four days and nine pieces. Printed fit remains unverified.
- This was the promised-materials and handoff read. Source identities were checked against repository records. External historical verification, independent question solving, full timing analysis and rendered-art review were outside this reader's assignment. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:8.2": {"courses/world-history-i/u08-2/insert-113.md": "1ae210310338bf60", "courses/world-history-i/u08-2/insert-114.md": "37e1a511fa041b69", "courses/world-history-i/u08-2/insert-115.md": "d9e9e9178b55a5d5", "courses/world-history-i/u08-2/insert-116.md": "0c5862ae403f5256", "courses/world-history-i/u08-2/opener.md": "6277a607a18f40f4", "courses/world-history-i/u08-2/sources-113.md": "7de107d48cdf70c3", "courses/world-history-i/u08-2/sources-114.md": "04a3175d9d8fa063", "courses/world-history-i/u08-2/sources-115.md": "a920ef1b153adfd4", "courses/world-history-i/u08-2/sources-116.md": "ca34e78acdf494dd", "docs/courses/world-history-i/u08-2.md": "6d561983b9ce44d9"}} -->
