STATUS: FAIL
Line: section world-history-ii 6.1

## Reader: clock (its own verdict: fail)

I read the full section plan, all 21 non-day pieces, the unit plan, the relevant course rules and data rows, and the four day pages. The section needs a timing correction before the final read. The day 74 opening cannot accommodate the prescribed written check alongside the five-minute map repair. The paper alternatives also need clearer preparation instructions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-1.md:110, d074.md:33-35 | FIRM | timing | The seven-minute Warm-up reserves 300 seconds for the map return and repair. Checking 30 written judgments for the distinction between deliveries and available aircraft takes at least 30 × 5 = 150 seconds. That makes 450 seconds against 420 before reading the question or allowing students to answer. The 45-minute version retains this entire block. | Keep the five-minute repair. Use the remaining 120 seconds for 15 seconds of reading, 45 seconds of individual writing, 30 seconds of whole-class comparison with the monthly labels and 30 seconds of self-correction. Specify that the teacher models the comparison and students check their own explanations. Retain the individual objective check in Together. |
| u06-1.md:69,172, d073.md:27,67 | SOFT | timing | The no-copier route asks students to reproduce grids and copy source notes. The day also requires individual maps and offers raised outlines. Its 600 preparation seconds are already assigned to copying, cutting, filing and stacking. Neither route identifies when the additional maps are prepared. | Use previously prepared individual grids and outlines on the no-copier route. Name the reusable masters, the advance preparation and the tactile alternative in the opener and materials row. Remove in-class grid copying from the plan unless it receives its own minutes. |
| u06-1.md:71,112, d074.md:27,49,63 | SOFT | one-adult | Five-batch preparation depends on day 73 choices. One master and one spare slip per option do not establish how several students changing to the same battle get their own accounts and matching slips within the nineteen research minutes. | Prepare reusable reserve sets of each account and its concealed matching evidence card before the section. Specify how a student exchanges sets during the four survey minutes, without copying the account by hand during research. |
| u06-1.md:71, d075.md:101, key-exits.md:18-20 | SOFT | timing | The common twenty-second marking allowance is particularly tight for E75. Thirty students × 20 seconds exhausts the entire ten minutes. The teacher must distinguish three attributed harms, a limit, the sorting decision and sometimes two written cues. | Give E75 thirty seconds per student, fifteen minutes total, including the separate cue where needed. Change the day 75 plan and page to `mark_min: 15` and state the reason. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead:

- `materials.csv`, row 241, `Battle account`. Add the reserve-account arrangement and advance preparation.
- `materials.csv`, row 243, `E74 evidence and half slip`. Add the matching concealed reserve evidence cards.
- `materials.csv`, rows 226 and 242. Specify advance provision of reusable classroom and individual outline sets, including the raised versions.
- `materials.csv`, row 171, `Board and writing implement`. Add days `73 74 75 76` to `used_days`.
- `materials.csv`, row 212, `Half slips`. Add `73` to `used_days` for the returned E72 slip.
- `materials.csv`, row 260, `Unit 6 record`. Clarify that the room set contains thirty individual records and identify `key-exits.md` as the accompanying private key for days 73-76.

For the layer above: none.

For the layers below: Day 73 has two additional timing overruns. Day 75 needs more time for the individual retry check and follow-up record. Day 76 needs a workable sequence for written chart feedback. The day 74 opening fault is counted here only.

Checked / not checked:

- Checked the 50-minute and 45-minute schedules, preparation, marking, group repairs, simultaneous partner work, individual paper availability and home schedules.
- Checked the shorter-year arrangement. It does not combine or remove any of these four days. The course specifies five meetings per week and provides no separate once-a-week route.
- Ran `python -B -X utf8 scripts/dayshape.py shape --course world-history-ii`. The course uses a 50-minute block with a 13-minute independent-work floor.
- Mechanical reports, question quality, historical verification and instructional handoffs were outside this reader's narrowed assignment. No outside sources or memory-derived historical claims were used.
- Timing estimates are desk calculations using the brief's rates. No classroom or physical printing trial was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all 21 non-day pieces, the unit plan and the relevant course rules and data. I checked the questions against the evidence students receive, including both SVG maps, all five battle options and the reserved exit records. The section needs corrections before its final read. Two exits require evidence their prompts do not explicitly request, one battle comparison supplies its own conclusion, and one chronology entry needs a supporting source.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-1.md:29-31`, `key-exits.md:10-12`, `items.csv:604` | FIRM | key | X73 asks for dated landing arrows. The key requires two incoming sea arrows. E73:10 merely says troops landed. A student could correctly represent an airborne landing in Normandy and lose credit. The section's own [Canadian defense source](https://www.canada.ca/en/news/archive/2009/06/backgrounder-day-battle-normandy.html) confirms that Canadian troops also parachuted inland. This breaks lessons.txt 41. | Change the question to “Trace this June stage on both outlines. Draw an arrow from the sea to each landing place. Date the arrows and number them in time order.” Keep the existing sea-arrow requirement. |
| `e73.md:12,16` | FIRM | content | The instruction specifies the exact dot and the exact inset for Saipan. The SVG confirms that the northern member of the close pair is uniquely identifiable. A student can mark that destination without determining which theater contains Saipan. That gives away the location being checked for error AA, contrary to the independent plotting requirement at `u06-1.md:33` and lessons.txt 38. | Remove the instruction naming the lower-right detail and exact dot. Give a geographic locator instead, such as “Saipan lies in the Mariana chain east of the Philippines, just northeast of Tinian.” Supply Tinian as a reference point on an otherwise unmarked locator or give coordinate ticks. The [park's Tinian history](https://www.nps.gov/amme/learn/historyculture/battle-of-tinian.htm) supports the relationship. |
| `sources-73.md:26,37`, `sources.csv:450-451` | FIRM | content | The 1940 entry puts Japanese forces in northern French Indochina. The named [museum chronology](https://encyclopedia.ushmm.org/content/en/article/world-war-ii-key-dates) gives an Indochina landing in December 1941. [U6S84](https://history.state.gov/milestones/1937-1945/pearl-harbor) discusses the later advance under the agreement with Vichy France. Neither cited passage establishes the earlier northern movement. The date is historically supportable, but the credited chronology exceeds its identified evidence, contrary to lessons.txt 13. | Retain 1940 and add the [US diplomatic record, paragraph concerning the Burma Road](https://history.state.gov/historicaldocuments/frus1931-41v02/d237), which explicitly dates the northern movement to 1940. Credit the additional record on the sheet and in the source map. |
| `account-iwo-jima.md:10`, `items.csv:650` | FIRM | content | P74s6 asks students to compare the photograph of a captured position with the campaign chronology. The preceding sentence already states the keyed comparison, that the flag went up while combat continued. There is also no photograph on the sheet. The student can repeat the conclusion without comparing evidence. This breaks lessons.txt 29 and 41. | Supply a dated description of the February 23 flag photograph and a separate March 26 campaign endpoint. Remove the sentence explaining their relationship. Ask what the photograph alone would leave uncertain about the campaign. The [Pacific war museum account](https://www.pacificwarmuseum.org/learn/articles/battle-of-iwo-jima) supplies both dates. |
| `u06-1.md:41-45,136,172`, `key-exits.md:18`, `items.csv:606` | FIRM | key | X75 asks for one documented effect of each kind and one limit. The key additionally requires identifying whose account supports each effect. A student could accurately report insufficient rice, unpaid tunnel work under threat and captivity, then explain the limits of three testimonies, yet lose credit for omitting names. The unit goal map at `s06.md:99` requires citing records, and the section expressly retains all three citations. | Preserve the unit's question and add “Name the speaker for each effect.” Print that direction on the ticket itself. Keep the acceptance of nongraphic equivalent language and the evidence limit. |

Counts: 5 FIRM, 0 SOFT.

Data fixes for the lead:

- `items.csv`, `s06-X73`, replace `stem` with “Use E73. Trace this June stage on both outlines. Draw an arrow from the sea to each landing place. Date the arrows and number them in time order.”
- `items.csv`, `s06-P74s6`, replace `stem` with “What can the dated flag photograph establish? What does the campaign chronology show that the photograph cannot?” Retain the distinction in the existing answer and steps.
- `items.csv`, `s06-X75`, append “Name the speaker for each effect.” to `stem`.
- `sources.csv`, add `U6S171`, document, US Department of State, *Foreign Relations of the United States, Japan, 1931–1941*, volume II, document 237, paragraph beginning “The prospects of additional aid from Russia”, [record](https://history.state.gov/historicaldocuments/frus1931-41v02/d237), public domain, day 73, teach, checked 2027-01-01.
- `sources.csv`, add `U6S172`, document, American Memorial Park, *Battle of Tinian*, opening geographic paragraph, [record](https://www.nps.gov/amme/learn/historyculture/battle-of-tinian.htm), paraphrase only, day 73, exit, checked 2027-01-01.
- `source-map.csv:133`, append `U6S171 U6S172` to the section's source list.

For the layer above: `s06.md:76` should add the speaker-attribution direction to the reserved E75 question. Its goal map at line 99 already requires citations. Preserve the existing evidence demand.

For the layers below: Correct the day 73 Charter prompt, day 74 map retry and Midway key, and day 76 repeated leadership model described in the days report.

Checked / not checked:

- Read both SVGs in code, including labels, coastlines, grid crossings, compass direction, island positions and the exit insets.
- Checked landing dates against [American Memorial Park](https://www.nps.gov/amme/learn/historyculture/history.htm) and [Canadian defense history](https://www.canada.ca/en/news/archive/2009/06/backgrounder-day-battle-normandy.html). Checked the [Atlantic Charter](https://avalon.law.yale.edu/wwii/atlantic.asp), [Yalta agreement](https://avalon.law.yale.edu/wwii/yalta.asp), [Tehran history](https://history.state.gov/milestones/1937-1945/tehran-conf) and [Tehran declarations](https://avalon.law.yale.edu/wwii/tehran.asp).
- Checked the occupation records against [Singapore's oral history collection](https://biblioasia.nlb.gov.sg/all-sections/vol-13-issue-1-apr-jun-2017-voices-that-remain/), [Dulrahman's published account](https://www.opendemocracy.net/en/war-2764jsp/), [Kim Hak-sun's encyclopedia entry](https://encykorea.aks.ac.kr/Article/E0079000), [Australian War Memorial](https://www.awm.gov.au/visit/exhibitions/stolenyears/ww2/japan/burmathai) and [Yoshimi's publisher synopsis](https://cup.columbia.edu/book/comfort-women/9780231120333/).
- Browser check remains for the [Imperial War Museums gallery PDF](https://www.iwm.org.uk/sites/default/files/files/2023-10/second_world_war_galleries_large_print.pdf), [Blitz fact sheet](https://www.iwm.org.uk/sites/default/files/press-release/Battle_of_Britain_and_Blitz_Factsheet.pdf), [Britain history](https://www.iwm.org.uk/history/8-things-you-need-to-know-about-the-battle-of-britain), [Stalingrad history](https://www.iwm.org.uk/history/what-you-need-to-know-about-the-battle-of-stalingrad) and [Yun's article](https://www.accesson.kr/jnah/assets/pdf/57171/journal-17-2-153.pdf). Those URLs were inaccessible through the web tool. I checked alternative evidence where available. I could not independently verify Yun's exact passages.
- No finding rests on historical memory alone. The anticipated student errors remain the plan's stated judgments from memory.
- Mechanical checks, timing and hand-offs were outside this reader's assignment. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 21 accompanying pieces, the unit plan, the relevant course rules and ledger rows, and the receiving pages for the section's handoffs. The four planned lesson structures agree with their day pages. The section still loses two unit-plan commitments, and its source and practice materials disagree with the instructions governing their use. It is not ready for final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-1.md:67,88` | FIRM | lost | `s06.md:40` requires the five guided minutes on day 73 to use unit 5's dated timeline and corrected legal examples. The section carries the timeline convention but loses those particular records. `sources-73.md:23-31` starts in 1939 and contains no racial-law example. `materials.csv:188,210` does not carry the earlier legal record or timeline into day 73. | Specify the retained unit 5 timeline and corrected citizenship-law example in the day 73 opening. Use the September 1935 record from `u05-3/e66.md:14` and the August and September 1939 chronology from `u05-4/sources-70.md:30-32`. Name the retained papers in the day header and ledger and use them during the existing five guided minutes. |
| `u06-1.md:111,153-158` | FIRM | handoff | `s06.md:20` assigns the supporting question about how battles and diplomacy shaped victory to day 76. The section co-writes it on day 74. Day 76 never retrieves that question or brings the battle findings into the conference explanation. Its partner task ends with another question about victory. | Keep the day 74 draft. Have students save it with their battle notes, reopen it on day 76 and complete the co-written question with a battle and conference decision. Require a brief supported answer during the common writing time, so the shorter calendar keeps it too. |
| `u06-1.md:89,180,184` | FIRM | content | `source-map.csv:46-47`, `days.csv:74-75,77` and `scope-and-sequence.md:7` assign chapter 13 to days 73, 74 and 76 and specify credit for adaptations. The section promises that sequence. The supplied readings credit museum and diplomatic accounts instead, and all three day headers say `ours`. The chapter 13 records at `sources.csv:466,488` cover other days. | Supply and identify the checked chapter 13 selections for the assigned chronology, battles and conferences. Record the passages, rights, changes and check dates. Carry the prescribed adaptation credit on the affected readings and day pages. Retain the supplementary accounts and reserved exit evidence. |
| `sources-73.md:17-18,37`, `sources-74.md:22`, `sources-75.md:13-29`, `sources-76.md:10-19,34`, `e75.md:12-21` | FIRM | lost | `u06-1.md:184` requires labeled summaries with speaker, date, setting and mediation. `LESSON-DAY.md:441-445` requires a rights line under each primary source. Several readings give only a general institutional description or a collective credit. The three reserved E75 records identify their speakers and circumstances but omit the source-specific rights and publication credits promised by `s06.md:76,79-82`. The five second accounts likewise lack usable source-specific credits. | Add compact source labels and rights lines from the corresponding `sources.csv` records. Identify the individual survey and second-account sources, the interview and historical accounts, the diplomatic documents and the three E75 publications. Distinguish firsthand testimony from summaries and later histories. Keep the reserved material on its own ticket. |
| `sources-76.md:11,22,30` | FIRM | content | The sheet directs students to underline the promised actions. `items.csv:654` and `d076.md:45` ask for one promised action, with a separate check on Japan. The sheet's final question also omits the election-pledge evidence expressly required by `items.csv:656`. A student following the sheet alone can complete a different task. | Print the instructions from `s06-P76a`, `s06-P76b` and `s06-P76c` verbatim in their respective places. Keep the teacher's separate check of the condition on entry against Japan. |
| `u06-1.md:35` | SOFT | content | The quoted E74 question differs from `items.csv:605`. Both versions demand the same opposing changes in capacity and two countries, so the discrepancy does not change the judgment. | Replace the quotation with the exact `s06-X74` stem, retaining the selected constraint on its reverse. |
| `materials.csv:229,261-262` | SOFT | handoff | The same physical conference sheet has three material names. `Sources 76` ends on day 77, while the chart continues to 86 and another row appears to originate on 86. The reuse instructions and `d086.md:18,37` make the intended handoff recoverable. | Use `Sources 76` as the continuing physical sheet with `used_days` set to `76 77 86`. Keep the chart identifiable as the written work on that sheet and remove the implication that another copy is made on 86. |
| `record.md:1-8,31-35` | SOFT | other | The individual record is extensive. `LESSON-DAY.md:244-246` also calls for a quick class record. The generated table defaults to 28 student rows under `scripts/lesson.py:3821`, while this section prepares for 30. The individual copies still provide a place for every student's evidence. | Set `rows: 30` and provide the one-page quick exit record for teachers using the class-list option. |

**Counts:** 5 FIRM, 3 SOFT.

**Data fixes for the lead:**

- `materials.csv:188,210` and the applicable unit 5 chronology row. Add day 73 to the retained evidence actually used in the revised opening.
- `materials.csv:227` and the relevant battle-account row. Add day 76 if the retained battle evidence is carried on those sheets.
- `materials.csv:229,261-262`. Reconcile the physical conference sheet's use through day 86.
- `sources.csv`. Add the verified chapter 13 passage records for days 73, 74 and 76, then reference them in the section's `source-map.csv:133` row. Preserve the existing chapter assignments at rows 46-47.

**For the layer above:** `s05.md:171` requires ten guided minutes after a widespread exit miss. `u05-4.md:133` explicitly acknowledges that E72 receives only five, and `handbacks.csv:102` routes only those five minutes to day 73. Resolve that conflict in the sending plan and ledger by allocating the missing five guided minutes for a widespread E72 miss, with a named place that preserves unit 6's opening and independent work. The receiving page accurately follows the currently recorded five-minute handoff.

**For the layers below:** The days report identifies the missing repeat-repair routes, paper collection, alternative-room instructions, battle research handoffs and promised writing supports. The section findings above also require corresponding changes on the affected days.

**Checked / not checked:**

- Read the section plan and all pieces, including the bilingual note, individual record, all five survey choices and matching slips, source sheets, maps and exit key.
- Traced the unit's question, carried models, practice, exit reservations, error letters, feedback, short calendar and subsequent use of retained work.
- Both `dayshape.py report` runs produced no finding for section 6.1. Eight plan findings elsewhere in the course were excluded.
- `lesson.py check` could not complete because the read-only sandbox had no usable temporary directory. `frame.py check world-history-ii` returned zero failures. The scoped `lesson_course.py world-history-ii 73 76` check with printing disabled returned zero failures, including the pieces.
- This was the assigned promises read. I did not independently verify historical claims against external publications, assess printed pagination or duplicate the timing and blind-question reads. Findings rest on the current repository text, with no historical claims supplied from memory. The plan itself labels its anticipated errors as memory-based.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-ii:6.1": {"courses/world-history-ii/u06-1/account-britain.md": "ea499b26410aec71", "courses/world-history-ii/u06-1/account-iwo-jima.md": "671b6f3c60405c2c", "courses/world-history-ii/u06-1/account-midway.md": "429297be95676780", "courses/world-history-ii/u06-1/account-normandy.md": "301a6488ec49b779", "courses/world-history-ii/u06-1/account-stalingrad.md": "5432917300e75736", "courses/world-history-ii/u06-1/e73.md": "6942c1745d260322", "courses/world-history-ii/u06-1/e74-1.md": "da1806635549d4cd", "courses/world-history-ii/u06-1/e74-2.md": "1990e6a2bd403455", "courses/world-history-ii/u06-1/e74-3.md": "f3ad73b1bf868ec0", "courses/world-history-ii/u06-1/e74-4.md": "0bf314d5c25b172d", "courses/world-history-ii/u06-1/e74-5.md": "21098fd0d364cc57", "courses/world-history-ii/u06-1/e75.md": "3c500c856e400bec", "courses/world-history-ii/u06-1/e76.md": "638a17658bc8da50", "courses/world-history-ii/u06-1/family.md": "00cab37ca467fec6", "courses/world-history-ii/u06-1/key-exits.md": "ae51222ebc831a03", "courses/world-history-ii/u06-1/opener.md": "a0d29eeed00b717b", "courses/world-history-ii/u06-1/record.md": "3472d7bd7d5d56a9", "courses/world-history-ii/u06-1/sources-73.md": "5258959ad1527d7e", "courses/world-history-ii/u06-1/sources-74.md": "6b69a11916bb05f7", "courses/world-history-ii/u06-1/sources-75.md": "285ca59b566eca31", "courses/world-history-ii/u06-1/sources-76.md": "f8f0df9a65c31bd7", "docs/courses/world-history-ii/u06-1.md": "b2680bf05198b931"}} -->
