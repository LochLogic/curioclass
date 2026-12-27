STATUS: FAIL  
Line: days world-history-i 61-63

I read all three days in order, the complete section and unit plans, all 19 supporting pieces, the relevant course rules and CSV rows, and the earlier teaching and later plans needed to check the assessment and hand-offs. The days have workable overall structures, and the assessment covers the intended historical content. Three FIRM findings remain. The assessment reuses reserved map grids, the scoring instructions conflict across layers, and two day 63 retries reproduce decisions students have just completed. The days need a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-4/coast-3.md:10`, `coast-6.md:10`, `d062.md:105-109,129` | FIRM | content | Section plan `u04-4.md:43,53-55` expressly reserves the A3 grid and requires a fresh A6 coast and grid. Unit plan `s04.md:104,122` separates teaching and assessment forms. All 13 coast and grid paths on A3 are identical to paths on `d057.md:129`. All 21 on A6 are identical to paths on `d053.md:132`. Removing the dots and changing the question's label order leaves the same grids students studied. | Replace the two assessment masters with independently framed coastlines and different grid origins or intervals. Preserve north, usable coordinates, the historical regions, the existing site tolerances and the rotated label order. Verify the seven locations against the new grids. Leave the teaching forms alone. |
| `days.csv:63`, `d062.md:41` | FIRM | content | The day 62 note orders scoring both the earlier comparison and the closing claim after revision. The day explicitly excludes yesterday's draft. `s04.md:24,102,120,284`, `u04-4.md:19` and item A9 all require only the revised day 56 comparison to be scored. The live CSV and the unit plan's copy disagree about what counts toward assessment. | Correct the day 62 CSV note to the wording at `s04.md:284`. Retain the unscored day 61 draft and transfer the six revised day 56 judgments once. This is a lead data correction. |
| `u04-4/retry-63-1.md:33`, `retry-63-4.md:33`, `d063.md:38-52` | FIRM | key | Section plan `u04-4.md:69,172,175` requires unused evidence withheld during both guided rounds. `LESSON-DAY.md:448-451` requires a parallel case. Strip 6 first has students match each invasion year to its outcome using `d052.md:125`, then asks for those same two dates and outcomes with the withdrawal and scattered ships repeated. Strip 24 explicitly prints the correct site-function pairing on the left and asks students to make that pairing on the right. Its two answers remain in students' hands. | Keep the guided contrasts. For strip 6, give a genuinely new dated piece of invented evidence about continuing Japanese government after the expeditions and require students to use it alongside both dates to challenge a conquest claim. For strip 24, give new evidence about administrative orders and seasonal royal use, ask students to correct a proposed reversal and justify both corrections from the new details. Remove the completed site-function pairing from the visible guided directions. Update the corresponding practice rows and both entries in `key-routes-63.md`. |
| `u04-4/d061.md:49,53,121-127` | SOFT | other | The fixed reading load is 340 words, leaving 110 under the course cap before a student reads a partner's draft and feedback. The draft has no suggested length. A fully responsive three-region argument could exceed that allowance. The actual overage depends on student writing. | Give a concise target of about 80 to 90 words for the draft and ask for brief feedback marks and one short question. Retain every required element. |
| `u04-4/d062.md:39-41,59,67` | SOFT | timing | The five collection minutes include transferring 30 × 6 = 180 judgments. Even with no collection or roster check, that allows 300 ÷ 180 = 1.67 seconds per entry. The short route moves the count after class but does not explicitly move the transfer. The earlier record already holds these judgments, so copying may be avoidable. | State that the teacher carries forward the existing six entries on the individual record without recopying them. If a separate transfer is necessary, place it in the stated after-class marking period on both routes. |
| `u04-4/retry-63-2.md:32`, `key-routes-63.md:29` | SOFT | key | Strip 11 places camp at 89.4° W, between the two true longitudes. The keyed directions are geographically correct, but the one-degree tolerance allows a reasonable plotted point to cross the camp's meridian. For example, 17.22° N, 89.3° W is within tolerance for Tikal and lies northeast of camp. The key does not distinguish approximate plotting from the actual geographic relationship. | Either move camp to 16° N, 87.5° W and update both directions, or explicitly accept a correctly described approximate mark within tolerance while teaching the actual relationship separately. Synchronize `s04-P63r11` and the route key. |
| `u04-4/retry-63-5.md:25`, `d063.md:13,38-42` | SOFT | handoff | Strip 27 directs students to a day 54 farmland example and notes. The recurring-rent explanation is teacher speech at `d054.md:39`. The retained student reading at `d054.md:104-108` contains the estate definitions and a question. The explicit gift and tenant-payment evidence is on `card-54.md:10`, returned on day 55. The guided contrast itself supplies enough direction to attempt the repair, but its evidence is difficult to locate. | Identify the returned E54 evidence card as the guided source, list it for day 63 and have students trace its gift and tenant-payment details. Keep the three-sack example concealed until independent work. |

**Counts: 3 FIRM, 4 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 61 | 0 | 1 |
| 62 | 2 | 1 |
| 63 | 1 | 2 |

### Data fixes for the lead

- `data/plans/world-history-i/days.csv`, day 62, `note` = `unseen source (bar item 7); E50 and the day 61 claim are unscored practice; score the earlier day 56 comparison only after written feedback and revision`
- `items.csv:520`, `s04-P63r06`. Replace the stem with “Date both invasions. How does the later record help you judge the claim that the Mongols conquered Japan?” Supply the new invented record on strip 6. Require both failed expeditions and an inference from continuing local government in `answer`, `steps` and the meeting sample.
- `items.csv:535`, `s04-P63r24`. Replace the stem with “A catalog has reversed the two places. Correct both entries and explain which new detail supports each correction.” Supply the proposed reversal and new evidence on strip 24. Require each named place, its function and the new supporting evidence in `answer`, `steps` and the meeting sample.
- `items.csv:524`, `s04-P63r11`. If moving camp to 87.5° W, change the answer and meeting sample to Tikal northwest and Copan southwest. Preserve the coordinate tolerance and swap rejection.
- `materials.csv:124`, `card E54`, change `used_days` to `54 63` and append `Reuse the returned evidence card for guided repair 27.`

### For the layer above

Resolve the day 62 scoring conflict at `days.csv:63` using the replacement above. The unit plan, section plan, individual record and A9 agree on the six scored comparison judgments. Adding a score for the closing claim would change the assessment.

### Checked / not checked

- **Mechanical checks.** Both requested `dayshape.py report` runs completed with no finding naming section 4.4 or days 61-63. `frame.py check world-history-i` returned zero failures.
- **Lesson check.** The repository-wide `lesson.py check` exited 1, with zero FAIL lines in the requested folder. All three days and all 19 pieces reported zero failures. Browser rendering was disabled for read-only operation, so printed side counts and slip fit were not verified.
- **Engine invariants.** Day 61 retrieves a counterclaim at lines 31-33, checks every timeline mark and corrects a collapsed date at 37-41, names the E60 group at 45-47, preserves twenty independent drafting minutes and ends with the fresh E61 case. Day 62 follows the Check exception. Day 63 returns and sorts privately, retrieves origin, scans responses, runs two repair rounds and preserves fourteen independent minutes before readiness. Its display and sorting serve the Respond engine's check.
- **Classroom minutes.** Day 61 totals 5 + 5 + 25 + 5 + 5 + 5 = 50. Fifteen simultaneous pairs use two minutes for the opening exchange, leaving one minute for returns and two for objections. The short route drops five partner minutes. Day 62 totals 4 + 7 + 4 + 4 + 4 + 6 + 8 + 8 = 45, plus five for collection. Day 63 totals 5 + 16 + 5 + 14 + 10 = 50. Each guided round uses 2 + 2 + 3 + 1 = 8. Dropping the additional example leaves 45. The two readiness periods each preserve 270 seconds of student work. Sorting 15 strips × 12 seconds = 180 seconds within each period, leaving 90 seconds for supervision. These are paper calculations, not classroom trials.
- **Reading load.** Using `lesson.words()` and expanded question text, day 61 has 304 + 17 + 19 = 340 fixed words. Day 62 has 331 + 17 + 20 + 24 + 53 = 445 including the four inserts. Day 63 has 228 + 82 for the longest assigned strip + 100 permitted earlier words = 410. The older five-case sheet and duplicate readiness master are expressly withheld.
- **Hand-offs.** Checked E60 and the revised chart into day 61, E61 held through day 62, assessment and E61 returned on day 63, and the revision and readiness returns in `handbacks.csv:144-154`. Unit 5's plan at `s05.md:43-46` and section plan at `u05-1.md:63-66,79,95` carry the intended readiness work. Days 64-66 do not yet exist as lesson pages. Their receipt and execution remain unverified.
- **Safety and access.** The opener and days preserve private work, avoid personal disclosure and religious enactment, identify compelled obligations, and provide enlarged, tactile or neutral-reading options. No unsafe student activity found. I checked figure content and coordinates without judging drawing quality.

### Question-by-question teaching and answer check

Locations below are in the named course day files. I checked each prompt against the student page, teacher speech, issued inserts and relevant retained material.

| Item | Where taught | Answer exposure or result |
|---|---|---|
| E61 | `d058:38-50,113-117`, `d060:37-55`, `d061:31-49` | The new court praise and community demand appear on the separate card after folders close. The challenge and limit must be inferred. |
| A1a | `d050:42,125`, `d051:31-33` | Exam route and unequal preparation taught. No answer supplied. |
| A1b | `d051:39-45,106-108` | Both arts taught through objects and interpretation. No worked response visible. |
| A1c | `d051:41,110`, `d052:33` | Shared concepts and disagreement taught independently. |
| A2a | `d052:39,123`, `d056:150` | Court and military authority taught. |
| A2b | `d052:39,125`, `d053:31` | Both failed invasions taught. The supplied axis is blank. |
| A2c | `d052:41-43,129` | Devotion and the limit on assigning a Buddhist school taught. |
| A2d | `d052:43,57,137-139` | The sermon and regulations establish a use for Zen writing. |
| A2e | `d052:41,129-131` | Rebuilding, worship and sculptural work taught. The question requires the connection. |
| A3a | `d057:35,121,129-131` | Both locations taught. Reserved-grid fault above. No answer dots remain. |
| A3b | `d057:37,121-123` | Classic period and later bands taught. The new axis supplies the later reference bands only. |
| A3c | `d057:37-45,51,135-143` | Organized construction and uses of all three goods taught. |
| A4a | `d058:38-46,113-117` | Conquest, tribute and public expression of authority taught. |
| A4b | `d058:38,113` | Loss of resources and control taught. |
| A4c | `d058:40,115`, `d059:31` | Religious interpretation, authority and missing testimony taught. |
| A5a | `d059:39-41,55-59,110-114`, `d060:31` | State demands, construction, roads and recorded quantities taught. |
| A5b | `d059:41,110`, `d060:31` | Capital and probable estate functions taught. |
| A6a | `d053:37,43,116-118,132-134` | Five historical regions taught. Reserved-grid fault above. |
| A6b | `d053:37-39,57,116-118` | Divided jurisdictions taught. The student must supply a historical reason. |
| A7a | `d054:39`, `d055:31` | Donation and recurring income taught. |
| A7b | `d054:39,110-114,118-128` | Internal reform and the separate appointment conflict taught. |
| A7c | `d053:39,114`, `d056:40` | The protection gap and local service bargain taught. |
| A7d | `d054:37,104`, `d055:31` | Mounted service and prescribed conduct distinguished. |
| A7e | `d055:37,104-108`, `d061:115` | Specific royal restraints taught. No charter sheet remains. |
| A7f | `d055:39,110`, `d056:32` | Selected participation taught. |
| A8a | `d060:37-49`, `d062:63`, `source-s.md:10-14` | Maker, reader and source roles taught. Identifying the two authorities is reading the unseen record itself. |
| A8b | `d050:32-36`, `d060:37-55`, `d061:31-49` | Purpose, missing perspectives and textual support taught. The source does not supply the generalization judgment. |
| A8c | `d050:58,133-147`, `d060:49-55` | Independent corroboration taught. The student must propose a separate record. |
| A9 | `d056:38-54,107-154`, `d057:49`, `d058:66,123` | Six previously taught, revised judgments transferred. No new response requested. |
| X63 | `d063:32-52`, `key-routes-63.md:19-60` and all seven retry masters | Checked all 42 alternatives against their named earlier readings. Strips 6 and 24 fail the independent-retry requirement. The remaining qualifications are listed above. |
| R1 | `d023:37-44`, `d050:40`, `s05.md:43` | Prior carrier and uptake reasoning is being diagnosed. The journey and barrier labels identify the decisions without giving a particular answer. |
| R2 | `d023:37-44`, `d050:40`, `d060:49-55`, `s05.md:44` | The dated maps supply distributions. Connecting evidence and the limit remain for the student. |

### Outside sources and limits

- The day 61 loan summaries agree with [Wang Anshi's memorial](https://afe.easia.columbia.edu/main_pop/ps/ps_china-wang-anshi-crop-loans.htm) and [Cheng Hao's remonstrance](https://afe.easia.columbia.edu/main_pop/ps/ps_china-chenghao-remonstrance.htm). The English selections agree with [Magna Carta, clauses 28 and 41](https://sourcebooks.fordham.edu/source/magnacarta.asp) and [Knights of the shire](https://www.parliament.uk/about/living-heritage/evolutionofparliament/originsofparliament/birthofparliament/overview/knights/).
- The land allocation on Poma page 336 [338] is supported by [Fernández Peychaux, p. 116](https://revistas.uncu.edu.ar/ojs3/index.php/anuariocuyo/article/download/7131/5838/32483#page=26). The [Spanish transcription](https://es.wikisource.org/wiki/Nueva_cor%C3%B3nica_y_buen_gobierno/El_cap%C3%ADtulo_de_los_bienes_del_Ynga) did not open. The storage wording rests on the course source record.
- **Browser check:** [Codex Mendoza, folio 37r, registered edition](https://calmecacanahuac.com/amoxtin/CodexMendoza.pdf#page=89) returned a browser challenge. The [UNAM tribute concordance](https://tlachia.iib.unam.mx/matricula-de-tributo/MT_09r) appeared in search results but did not open. I could not independently inspect that folio.
- The reserved petition's actors and timber demands agree with the [Japanese transcription, PDF page 21](https://toin.ac.jp/univ/wp-content/uploads/sites/10/2026/04/0207_chireki_ippan_R8.pdf#page=21). The excerpt stops before the threats. The [Ategawa petition reference](https://kotobank.jp/word/%E9%98%BF%E6%B0%90%E6%B2%B3%E8%8D%98%E7%99%BE%E5%A7%93%E7%94%B3%E7%8A%B6-3132085) supports the date and recipient.
- The factual retry details are supported by [Song examination competition](https://afe.easia.columbia.edu/songdynasty-module/confucian-scholar.html), [Todai-ji's hall history](https://www.todaiji.or.jp/en/information/daibutsuden/), [Copan's archaeological sequence](https://whc.unesco.org/en/list/129/) and [the Andean road system](https://whc.unesco.org/en/list/1459/).
- The readiness dates are supported by [Mauryan India and Ashoka's Buddhist edicts](https://www.metmuseum.org/essays/mauryan-empire-ca-323-185-b-c) and [Chinese Buddhism on the Silk Roads](https://idp.bl.uk/learn/buddhism-on-the-silk-roads/articles/chinese-buddhism-on-the-silk-roads/).
- **From memory:** No FIRM finding rests on historical facts recalled from memory. Anticipated student errors and actual classroom pace remain untested. I did not independently reopen every background source for the earlier teaching days.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-i:61": {"courses/world-history-i/u04-4/d061.md": "3abe5fa41c4ce891"}, "day:world-history-i:62": {"courses/world-history-i/u04-4/d062.md": "f620ec9e202299a6"}, "day:world-history-i:63": {"courses/world-history-i/u04-4/d063.md": "16d9b1bd22973542"}} -->
