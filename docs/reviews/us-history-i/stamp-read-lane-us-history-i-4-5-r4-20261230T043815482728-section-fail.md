STATUS: FAIL
Line: section us-history-i 4.5

## Reader: clock (its own verdict: fail)

I read the complete section plan, all 15 supporting pieces, the unit plan, the relevant course rules and ledger rows, and days 65 through 71. The ordinary classroom schedules total 50 minutes and their shortened versions total 45. Two branches leave at least two minutes without assigned work. The section needs a fix before final reading.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-5.md:291, d067.md:77-78 | FIRM | one-adult | The home exchange schedules three minutes for the student’s review, three for the adult’s review and two for exchanging notes. During the adult’s 180 seconds, the student has no assigned work. The exchange cannot begin until both comments exist. That leaves a three-minute hole in the eight-minute block. | Keep the eight minutes. During the adult’s three-minute review, have the student locate the supporting line in their own source, write what it establishes and identify one limit. Exchange both comments in the final two minutes. Add this direction to both files. |
| u04-5.md:247, d070.md:39-43 | FIRM | timing | The full-period assessment stops everyone together and collects all papers in one minute. When an absence or unfinished assessment prevents showing the answers, the remaining four minutes have no assigned work. The full route then accounts for only 5 + 40 + 1 = 46 minutes. The 45-minute route itself fits at 4 + 40 + 1. | After collection, when the display must remain covered, give four minutes of private process reflection on fresh paper. Have students identify which type of explanation took longest, describe their checking strategy and plan one improvement. Do not discuss questions or answers. Keep the existing shortened route. |
| u04-5.md:112, opener.md:14, d071.md:14-26 | SOFT | one-adult | Every Outcomes reader needs Inquiry b entry 5. Day 61 issued one chosen inquiry per student and one spare of each. A group of ten Outcomes readers who chose other inquiries could need nine additional copies beyond the spare. Day 71 already assigns two new printed items per student. Its two staging minutes also cover the display and all 30 folders. | Put the complete Inquiry b entry 5 beside the Outcomes route on the existing room master. Give the individual version at home and for access. State this substitution in the opener, day and materials row. |
| u04-5.md:239-247, key.md:145-147 | SOFT | timing | Day 70 allows 180 seconds per assessment. The record requires at least 27 component judgments through item 16, including its supplement. That averages 6.7 seconds per judgment before writing the priority comment and route. The grouped factual entries make this possible, but the allowance is tight for the longer regional and source answers. | Budget 210 seconds per assessment, including the priority and route. Allow 105 minutes for checks plus 60 for resistance revisions, totaling 165 minutes paired or 215 history alone. Update the opener and day 70 marking header and text together. |

Counts: 2 FIRM, 2 SOFT.

Data fixes for the lead: In `materials.csv`, row 232, `outcomes pair 4.5`, retain the individual survey B and specify that Inquiry b entry 5 is displayed in full with the Outcomes route, with individual home and accessible copies. No changes to assessment items or instructional minutes.

For the layer above: none.

For the layers below: Apply both FIRM fixes on days 67 and 70 as indicated. Day 71 also needs the independent correction adjustment detailed below.

Checked / not checked:

- Checked all classroom schedules, shortened schedules, home schedules, concurrent teacher duties, repair intervals, paper circulation, preparation and marking budgets.
- Checked the relevant `days.csv`, `handbacks.csv`, `materials.csv`, item, error and supporting ledger rows. Verified that referenced pages exist.
- Ran `python -X utf8 scripts/dayshape.py shape --course us-history-i`. The course has 50-minute blocks and a 13-minute independent-work floor. No separate once-a-week route applies.
- The narrower assignment reserves mechanical gates, historical verification, question quality and hand-off judgments for the other readers. No outside sources or memory-derived historical claims were needed.
- Timing estimates are desk calculations, untested in a classroom.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all 15 non-day pieces, the unit plan, the applicable course rules and the supporting records. The section needs revision before the final read. Four FIRM findings concern what the scoring criteria require, what the historical evidence supports and what students can copy or repeat during correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/us-history-i/u04-5/key.md:157` | FIRM | content | The resistance key says the manager reported Caesar reading to others. Source `U4ESCAPEAD0` says he “frequently reads or preaches to the blacks.” The student file `u04-4/research-e.md:12` preserves the alternative. The key removes it and treats public reading as established. This exceeds the source under kit lesson 13. [Anderson’s 1798 notice](https://encyclopediavirginia.org/primary-documents/advertisement-for-the-capture-of-caesar-columbian-mirror-and-alexandria-gazette-april-14-1798/) | Replace the example with “Douglass describes teaching others. Anderson attributes literacy to Caesar and reports reading or preaching to others. The notice establishes neither which activity occurred on a particular occasion nor Caesar’s purpose.” Accept that distinction in the corroboration judgment. |
| `docs/courses/us-history-i/u04-5.md:27`; `key.md:25`; `items.csv:534` | FIRM | key | E67 asks for a revision of the identical-goals claim and an explanation. The required steps additionally demand that students deny proof of contact and transfer and discuss unknown wider aims. A student can correctly explain that shared membership does not establish identical aims because the minutes document different objectives without making all three further judgments. Kit lessons 41 and 57 prohibit requiring those unasked points. | Keep the intended reasoning and add “What does the overlap establish about contact or the transfer of methods? What remains unknown about wider aims?” to the ticket question. State the corresponding criteria separately in the key. |
| `courses/us-history-i/u04-5/sources-71.md:58-60`; `key.md:188`; `u04-4/reform-b.md:18` | FIRM | key | The Outcomes route sends students directly to a paragraph that supplies the demand, the convention’s result and its failure to grant voting rights. These are the three elements of `s04-P71-5`. The key can be satisfied by copying that paragraph without comparing the records. This breaks the same-question rule in kit lessons 1 and 4. | Retain the declaration and historical account, but give a new inference to test, such as “A historian uses the declaration as proof that women could vote in the next election. Which record bears on that conclusion, why, and what additional record would settle actual eligibility?” Require a reason for the source choice and a relevant independent check. |
| `courses/us-history-i/u04-5/sources-71.md:70-71`; `key.md:188` | FIRM | ladder | The B and X corrections send students back to precisely the earnings and employment passages assessed in E16, asking the same two scored judgments. `LESSON-DAY.md:448-451` requires a parallel case or second source for respond-day practice. The returned assessment is already available under `d071.md:32`. | Give these two routes a fresh, explicitly invented wage record with a different occupation, a documented right to earnings and a separate restriction on hiring. Ask students to distinguish the two dimensions and explain why one does not establish the other. Retain the returned insert for feedback only. |
| `courses/us-history-i/u04-5/key.md:99`; `items.csv:546` | SOFT | key | The bank example compares interest with losses but omits lending expenses. Day 59 explicitly distinguishes both expenses and unrecovered debts. The omission makes the bank example less precise than the adjacent insurance example. | Write “Interest on credit to cotton producers could exceed lending expenses and unrecovered debts.” Keep the distinction between the Northern financing account and the separate Southern mortgage evidence. |

Counts: **4 FIRM, 1 SOFT**

Data fixes for the lead:

- `items.csv`, `s04-X67`, row 534. Extend `stem` as specified above. Rewrite `steps` as the individual required judgments, retaining supported alternatives.
- `items.csv`, `s04-P71-5`, row 721. Replace `stem`, `answer`, `steps` and the passing `samples` entry with the new inference and evidence test. Update `wrongs.csv`, row 746, to match.
- `items.csv`, `s04-E9`, row 546. Include lending expenses and unrecovered debts in `answer`, `steps` and the passing sample.
- For the replacement B and X cases, add the corresponding practice rows, wrong answers and invented-record entries in `ledger.csv`. Retain the existing assessment IDs.

For the layer above: none. The unit plan permits all four corrections without reducing its requirements.

For the layers below: Days 65, 68, 70 and 71 have additional question-level findings in the days report. Apply the section corrections to the corresponding classroom and home paths.

Checked / not checked:

- Checked the complete section and unit plans, every section piece, referenced research and survey files, the assessment record, relevant CSV rows, defaults and applicable course rules.
- Checked the day 65 quotations and historical contrasts against [Douglass’s Rochester address](https://www.lib.rochester.edu/IN/RBSCP/Frederick_Douglass/ATTACHMENTS/Douglass_Fifth_of_July_Speech.pdf#page=16), [Douglass’s letter to Weed](https://macmillan.yale.edu/glc/letter-thurlow-weed-december-1-1845), [Robinson’s account of Truth](https://voicesofdemocracy.umd.edu/truth-address-at-the-womans-rights-convention-speech-text/), [Library of Congress speech comparison](https://blogs.loc.gov/headlinesandheroes/2021/04/sojourner-truths-most-famous-speech/), [House gag rule history](https://history.house.gov/HistoricalHighlight/Detail/35837), [Lowell history](https://www.nps.gov/lowe/learn/historyculture/southern-ties-northern-gospels.htm), [Boston society history](https://www.nps.gov/articles/000/the-boston-female-anti-slavery-society.htm) and [Kentucky newspaper history](https://libraries.uky.edu/news/dedicated-universal-liberty-abolitionist-newspapers-kentucky).
- Checked the [Boston handbill](https://tile.loc.gov/storage-services/public/gdcmassbookdig/romanticdaysinol00crawa/romanticdaysinol00crawa_bw.pdf#page=155) and [Cuba census history](https://www2.census.gov/library/publications/decennial/island-areas/1899/1899-census-cuba.pdf#page=108) through indexed text. Direct PDF retrieval was unavailable.
- Checked the selected resistance evidence against [Bull’s report](https://learninglab.si.edu/cabinet/file/80e1e3f9-ebcf-4a58-beb0-7319fc03d4fb/RCS1_GovenorBull.pdf#page=1), [Stephens’s journal](https://slaverebellion.info/index.php?page=journal-report-of-the-stone-rebellion), [Haitian history](https://sites.duke.edu/blackintranslation/the-haitian-revolution-and-its-declaration/), [Leclerc’s proposal](https://synapse.ucsf.edu/articles/2021/09/20/upholding-haitian-dignity-briefly-contextualizing-ongoing-crisis-haiti-part-two), [Southampton court proceedings](https://www.natturnerproject.org/southampton-ot--full-trial-transcripts), [Brown’s narrative and letter](https://web.english.upenn.edu/~cavitch/pdf-library/Brown_Narrative_1851_edition.pdf#page=10), Anderson’s notice and [Douglass’s Narrative](https://www.gutenberg.org/cache/epub/23/pg23-images.html).
- Inspected the earlier regional map’s drawing code and the retained diagrams and tables. No new section illustration requires a separate visual judgment.
- Mechanical gates, timing and handoff review were excluded by the assigned reader specialization. No finding rests on memory alone.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 15 non-day pieces, the unit plan, the relevant course rules and ledger rows, and the receiving pages for the promised handoffs. Three FIRM findings remain. The assessment changes a promised prompt, two repair instructions address different mistakes from those assigned, and the last reform-paper retry has no subsequent opportunity for a student who misses again. The section needs another contributor read after correction.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u04-5.md:36,49`; `items.csv:552` | FIRM | lost | `s04.md:86` supplies six named themes in item 5e. The section explicitly removes the list, and `s04-E15` asks students to recall a theme independently. A teacher following the two plans administers different questions. | Restore the six themes in the section instructions and item stem while retaining justification. Remove the redundant five-word paper direction at `d070.md:90`, already covered by the teacher and home directions, to accommodate the revised stem. |
| `u04-5.md:76,79`; `sources-71.md:47,70`; `key.md:187-188` | FIRM | handoff | The repair guide gives H only a speaker-versus-reporter exercise. The assessment's H errors include treating one account as representative and treating one official as speaking for everyone (`wrongs.csv:573-574`). Its B exercise compares control of earnings, although the plan explicitly promises locating who could legally leave. Neither assigned move requires its promised distinction. | Split H by originating item. Keep the Robinson exercise for X65. For E16 and E17 require identifying whose experience or position the account establishes, whose it cannot establish and why. For B use the returned agreement alongside the enslavement comparison to establish who could legally leave. Retain the earnings comparison as supporting evidence. Update the private guide and route sheet together. |
| `u04-5.md:226,269-270`; `opener.md:12`; `handbacks.csv:182` | FIRM | handoff | X69's V repair occurs during the final five independent minutes of day 71. A student who still cannot connect evidence to the reform link has no subsequent named retry. The earlier group turns precede this repair. The day 72 editor correction addresses AD, a different mistake. This breaks `lessons.txt` rule 44. | Reserve a separate follow-up for unresolved X69 writers on day 72. Give them a different cited detail from their inquiry and require its effect on the reform connection. Name the minute, return method and private check on both pages and in the ledger. Preserve the separate AD correction and paper-result return. |
| `u04-5.md:283`; `ledger.csv:553,1304` | SOFT | other | The earlier sections are described as planned only although their day files exist. The day 68 ledger also combines the dock-cost retrieval with the boundary-key task actually assigned on day 71. The classroom tasks themselves are identifiable. | Remove the stale planning qualification. Keep unequal costs on the day 68 ledger row and the boundary inference on day 71. |

**Counts:** 3 FIRM, 1 SOFT.

**Data fixes for the lead:**

- `items.csv:552`, `s04-E15`, replace `stem` with “Justify linking Emerson, Thoreau or Fuller to liberty, nature, self-reliance, civil disobedience, materialism or abolition.” Retain the reasoning criterion and accepted alternatives. With the direction removed as above, the assessment and insert total 450 words under `lesson.words()`.
- Add `handbacks.csv` row `71,72,s04-X69 follow-up,Together,1,V` with the distinct changed-detail retry and private check. Coordinate its receiving slot with the day findings below.
- `ledger.csv:553` should describe assessing unequal costs from the displaced stalls. Keep the boundary-key review at row 1304.
- Add day 71 to `materials.csv:160` for the returned agreement if using it for the B repair, and list the corresponding ticket on day 71.

**For the layer above:**

- Resolve the shared-paper requirements across courses. `us-history-i/s04.md:112-122` offers five strands and approximately 1,000 words. `english-language-arts-grade-11/s04.md:22-25,183-189` restricts the project to its five-source abolition set and assigns 1,500 words. The shared submission is required by the history scope and sequence, lines 11 and 69. Publish one compatible paired-course brief specifying available choices, the common source requirements and the length expected at each milestone. Preserve the history-only route. The section follows the history plan here, so this is an upstream decision.
- Reconcile `s05.md:52` and `u05-1/key.md:25`, which specify a whole-class readiness repair above eight misses, with `UNIT-PLAN.md:109-114`, which defines many as more than a third. Day 71 reproduces the existing unit 5 rule. Settle the threshold and resulting group capacity in unit 5 before changing the sending page.

**For the layers below:** The day report identifies the missing printed support, paired-draft access problem, omitted home cue and unfulfilled receiving-page commitments.

**Checked / not checked:**

- Checked section promises against all seven day blocks, assessment components, paper schedules, error assignments, source and ticket titles, readiness routes and shorter paths.
- Checked both verbose day-shape reports. Neither names section 4.5 or days 65 to 71. Both report unrelated problems in unit 5.
- The full lesson check stopped because the sandbox has no usable temporary directory. The frame check returned zero failures. The focused lesson check with print checks disabled returned zero failures for all seven days and 15 pieces.
- Did not independently judge overall pacing, solve every question, verify historical sources externally or inspect rendered print pages. Those checks are outside this reader's narrowed assignment. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:us-history-i:4.5": {"courses/us-history-i/u04-5/insert-70.md": "dd63aba86206cc47", "courses/us-history-i/u04-5/key.md": "1a7165d261b5582d", "courses/us-history-i/u04-5/opener.md": "67c34d13317d70ed", "courses/us-history-i/u04-5/sources-65.md": "2326023d782b9dde", "courses/us-history-i/u04-5/sources-66.md": "d0c82a661658af63", "courses/us-history-i/u04-5/sources-67.md": "bf62b9f66bb81c90", "courses/us-history-i/u04-5/sources-68.md": "5a5024a42c923925", "courses/us-history-i/u04-5/sources-69.md": "d1c631f9db71f47f", "courses/us-history-i/u04-5/sources-71.md": "59236a8db52779e9", "courses/us-history-i/u04-5/ticket-65.md": "8237a2e8c04d6f22", "courses/us-history-i/u04-5/ticket-66.md": "58f288f71ab70634", "courses/us-history-i/u04-5/ticket-67.md": "5889ad50670df13e", "courses/us-history-i/u04-5/ticket-68.md": "48d493798dce2348", "courses/us-history-i/u04-5/ticket-69.md": "f5655d867ba5b61c", "courses/us-history-i/u04-5/ticket-71.md": "6f7e7f0a6b5ba850", "docs/courses/us-history-i/u04-5.md": "74eb37f2e346a30a"}} -->
