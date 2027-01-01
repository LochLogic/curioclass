STATUS: FAIL
Line: section civics-government-and-civic-life 7.4

## Reader: clock (its own verdict: fail)

I read the section plan, all 11 supporting pieces, the unit plan, applicable course rules and relevant ledger rows. The section provides five-minute repair slots and preserves them on shorter days. The local-source route lacks the materials needed to run it for 30 students. The daily schedules also have repeated timing faults, counted separately below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u07-4.md:69–71,88–90,111–113,134–136,181; opener.md:10 | FIRM | lost | The plan requires each reader to hold the relevant source. The printed pieces supply Massachusetts, Washington and Boston examples. For another class state or locality, the actual legislative directory, executive chart, court guide, charter and roster have no prepared replacement pages or copying route. The eight preparation minutes already allocate 300 seconds to copying and 180 to filing and stacking. On the local route, 30 students need those sources during the 900-second independent comparisons, with zero local copies specified. The clean constitutional contents master from section 7.3 does not supply those records. | Add a section-level preparation step before day 108 with an honest time allowance for selecting, checking and preparing the local records. Supply dated replacement panels for work-108, work-109, work-110 and city-charter, with source fields and teacher guidance. Identify which panels replace the examples and which remain for comparison. Specify 30 matched copies in the daily print lines and record the masters in materials.csv. |
| u07-4.md:113; work-109.md:10–17 | SOFT | one-adult | The plan gives students outside the repair group five minutes to locate an index. The printed guide has no index. The day and item P109-4 improve this by asking students to make one, but the plan's instruction alone cannot occupy those 300 seconds. | Replace “Others locate the index to their court guide” with “Others index both guides by court job, compare the first review titles and mark the words making further review conditional. Record each comparison in the notebook.” |
| u07-4.md:71; materials.csv:291–294,351,353 | SOFT | other | The exit materials rows prescribe separate cases and response slips, while all four daily print lines prescribe duplex slips. The board and folded-return rows also stop before the section's last uses. The classroom directions can run with the duplex versions, but someone preparing from the ledger would assemble different materials. | Make the duplex slip the recorded version, extend the room-board row and add the folded-return rows listed below. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead:

- In `materials.csv`, add a teacher master for the dated class-state legislative and executive records, made by day 108, used on day 108. Add a civil court guide master for days 109–110 and a local charter and roster master for day 110. Record the dated replacement panels and their student-copy instructions in the corresponding work-sheet rows.
- In rows 291–294, replace the note with “Print 15 two-up response sheets with matching case backs. Split for 30. Hold until exit. Students add folder numbers. Return folded with a private cue next Warm-up.”
- Extend row 353, `room board`, through days 108–111.
- Add `folded return` rows for E108 through E111, following row 351's pattern, with `made_day` 108, 109, 110 and 111 respectively and `used_days` of `108 109`, `109 110`, `110 111` and `111 112`. Keep each in the numbered folder, one per student, with the corresponding exit id.

For the layer above: none. The own-state teaching requirement and the 50-minute period can stand.

For the layers below: The Warm-up scans, Together checks and desk rounds overrun on days 108–111. The days report gives the arithmetic and fixes.

Checked / not checked:

- Checked all section pieces, the full unit plan, applicable frame and scope lines, course defaults, engine guidance, relevant data rows and the `dayshape.py shape` output.
- Checked preparation, distribution, repair branches, independent work, collection and marking for 30 students. The section's ten-minute sorting estimate equals 30 × 20 seconds, including cues and folding.
- Checked the 50-minute, 45-minute and home routes. The course has no once-a-week route.
- No unsafe handling identified. Mechanical reports, independent question solving, factual source verification and broader hand-off review were outside this reader's assignment. No outside sources or memory-based factual claims were used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all eleven supporting pieces, the four days, the unit plan and the relevant course records. I independently solved the questions before comparing them with their keys. Three FIRM findings originate in the section materials. The independent court exercise repeats the guided case, the local-government exit supplies one of its required classifications, and the procedure materials give away two practice answers. The section needs another round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `work-109.md:10-17`, `u07-4.md:112-113`, `items.csv:1132` | FIRM | key | P109-5 requires the Washington Superior Court witness and March 2 transcript already used in Together. P109-2 has students mark that very date. At home, `d109.md:78` explicitly supplies the court and has the child find the date immediately before P109-5. The only dated testimony record on the sheet is the guided one. This breaks `lessons.txt:60`, which requires a new independent case. | Retain the contract record for Together. Add a separate invented civil injury record with a Washington Superior Court trial transcript dated May 6 and a Court of Appeals filing dated June 12. Use the second record for the independent testimony claim. Update the section plan, P109-5 and its key to identify May 6. Preserve the comparison with Massachusetts and conditional further review. |
| `e110.md:12`, `items.csv:1044`, `u07-4.md:46` | FIRM | key | E110 asks students to label five nodes by duty and jurisdiction. Node C already says the school committee sets **district attendance policy**. Writing “district policy” copies the complete keyed classification for that node. The unit plan at `s07.md:251` supplies attendance policy without giving its jurisdiction label. This breaks `lessons.txt:54`. | Change C to “C ___ school committee sets attendance rules for the schools it serves.” Retain the district-policy requirement in the key. Keep the other offices and city translation. |
| `work-111.md:10`, `u07-4.md:158-159`, `d111.md:43-47,51,76`, `items.csv:1141,1143` | FIRM | key | P111-2 asks who commits the cycling group to dues, immediately after the teacher says only cycling members vote on dues. The printed record supplies the same answer. P111-4 then awards credit for the four actor-action pairs the teacher has just read out, including the committee's exact limit. A student can reproduce the list without deciding which participation is binding. This breaks `lessons.txt:54,69`. | Give the cycling record distinct roles, such as visitors proposing a fee, officers announcing it and members casting the deciding ballots. Ask which group's approval is necessary before the fee takes effect. Delay the explicit answer until marks are in. For P111-4 give four proposed actions to check against the records, including at least one action exceeding its actor's authority. Require a decision and correction for each overreach. Use the same revised question at home. |
| `e108.md:12`, `items.csv:1042`, `u07-4.md:12` | SOFT | content | The key describes the invented labeling agency as being under the governor. The record establishes that it is a state agency but leaves its reporting relationship unspecified. The plan itself warns against assuming that every office answers directly to the governor. | Key the governor's executive leadership and the agency's implementation separately. If direct supervision matters, establish that relationship in the invented case. |
| `work-111.md:21-25` | SOFT | content | The source log asks for a date, but the evidence panel gives no date for the Natural Resources account. The earlier `work-104.md:12,18` distinguishes a check date from an unknown publication date. | Print “Natural Resources account checked December 25, 2026. Publication date unavailable.” Accept that distinction in the source log. |

**Counts:** 3 FIRM, 2 SOFT.

**Data fixes for the lead:**

- `items.csv`, `s07-P109-5`, change the stem to “Compare the ordinary civil routes. Use the injury record to identify the court and date of the witness testimony. Explain which further review is conditional.” Replace the March 2 contract reference in `answer`, `steps` and `samples` with the May 6 injury testimony. Update `wrongs.csv:1161` to match.
- `items.csv`, `s07-P111-2`, change the stem to “Whose approval is necessary before the proposed dues take effect?” Retain membership voting as the required answer.
- `items.csv`, `s07-P111-4`, replace the copying task with “Can visitors set dues, petitioners set access hours, state voters decide the referendum and the investigating committee enact a law alone? Correct each overreach.” Key no, no, yes, no, with the applicable authority for each correction. Update `answer`, `steps`, `samples` and `wrongs.csv:1172`.
- `items.csv`, `s07-X108`, distinguish executive leadership from direct supervision in `answer`, `steps` and `samples`. No change to the three required branch functions.
- Raise the versions of changed items and their days. Preserve the existing item IDs.

**For the layer above:** none. The unit plan permits the corrections above.

**For the layers below:** The days report identifies additional question and key faults. Carry the section corrections through the corresponding classroom and home directions. The three FIRMs above are counted here only.

**Checked / not checked:**

- Checked the section's four exit specifications against `s07.md:249-252`, the relevant standards and day rows, the practice records, answer cues and teacher-only key.
- Checked the constitutional references against [Massachusetts Constitution, Part II](https://malegislature.gov/Laws/Constitution), [Washington Constitution, Articles II and III](https://leg.wa.gov/media/bciphbdi/statecon.pdf) and [Nebraska Legislature's unicameralism account](https://nebraskalegislature.gov/about/ou_facts.php), corresponding to U7-0, U7-1 and U7-77.
- Checked the court routes against [Washington Courts' guide](https://www.courts.wa.gov/newsinfo/content/pdf/citguide.pdf), [Massachusetts Appeals Court](https://www.mass.gov/orgs/appeals-court), [Supreme Judicial Court](https://www.mass.gov/info-details/about-the-supreme-judicial-court) and [28 USC 1257](https://www.law.cornell.edu/uscode/text/28/1257), corresponding to U7-47, U7-85, U7-22 and U7-67.
- Checked local authority against the [Massachusetts town finance guide](https://www.mass.gov/doc/a-guide-to-financial-management-for-town-officials/download), [Boston City Charter](https://content.boston.gov/sites/default/files/file/2025/07/City%20Charter%20PDF%20Update.pdf), [City Council](https://www.boston.gov/departments/city-council), [Mayor's Office](https://www.boston.gov/departments/mayors-office), [chapter 71, section 37](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXII/Chapter71/Section37) and [chapter 37, section 24](https://malegislature.gov/Laws/GeneralLaws/PartI/TitleVI/Chapter37/Section24), corresponding to U7-46, U7-94, U7-64, U7-91, U7-86 and U7-66.
- Checked the shoreline evidence against the [US Constitution](https://www.archives.gov/founding-docs/constitution-transcript), [Medicine Creek Treaty, Article 3](https://goia.wa.gov/resources/treaties/treaty-medicine-creek-1854) and [Squaxin Island Tribe's Natural Resources account](https://squaxinisland.org/government/departments/natural-resources/), corresponding to U7-9, U7-4 and U7-36.
- The source checks support the substantive claims reviewed. I did not independently establish historical snapshot dates or verify unspecified local replacements. The error predictions are marked from memory in the plan. No factual finding here rests on memory.
- Read the Markdown tables and linear diagrams. No separate drawing files occur in this section. Mechanical checks, timing and handoffs belong to the other readers under the narrowed brief.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 11 supporting pieces, the unit plan, the relevant course rules and ledger rows, and the incoming and outgoing promises. The four exit questions preserve the unit plan's wording. The section is not ready for the final read. The largest gaps concern the two distinct E110 repairs, the local version of the course, and the instructions for handling and retaining papers.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `work-111.md:31-33`, `u07-4.md:46,56,63`, `wrongs.csv:1065-1066` | FIRM | handoff | E110 diagnoses K, confusing authorization of spending with administration, and T, assigning a state court to the town because of its address. The market repair distinguishes an advisory committee from a council setting hours. It supplies neither a spending decision and its implementation nor a locally situated institution belonging to another government. The key for P111-3 recognizes only advice versus decision. Both promised corrections are lost. | Replace the market record with a market appropriation voted by a council, implementation by an executive office and a nearby court identified on a state roster. Give K and T separate marks on the same map, both marks for both errors, and a separate final-minute verification for each distinction. Update P111-3, its key, wrong answers and day 111 together. |
| `opener.md:10`, `work-108.md:10-12`, `work-109.md:10,14-17`, `key-offices.md:10-14` | FIRM | lost | `frame.md:29-32`, `s07.md:282-284` and `u07-4.md:69,181,185` require the student's own state and community, printed records in hand and same-jurisdiction replacements. The opener substitutes Boston when records are unavailable. Day 108 substitutes Washington. The supplied state sheets provide Washington and Massachusetts only, with no class-state insertion or replacement instructions for those sheets. Day 109's map has only the two fixed rows. A teacher outside those jurisdictions can complete the supplied route without the promised local comparison. | Add a dated class-state master and matching private key for chambers, executive offices, trial and review courts, plus a local charter and roster master. Specify where to insert the entries or add a row, how to reproduce them for each reader, and how to use a saved same-jurisdiction backup. Retain Washington and Boston as worked examples. Leave unsupported local duties unknown. |
| `u07-4.md:89,135,137`, `s07.md:109,111,282,284` | FIRM | lost | The unit plan gives pairs the work of tracing the governor, agencies and actual chambers on day 108 and contrasting the named municipal, district, county and court bodies on day 110. The section assigns one office per reader on 108 and one municipal duty and one difference on 110. There is no instruction distributing the full set across pairs or having each pair trace the required contrasts. The day pages reproduce this narrower assignment. | On 108 assign one reader the governor and implementing agency and the other the legislative membership and chambers, then compare functions. On 110 give pairs an explicit comparison across the two municipal forms and a check of school, sheriff and court jurisdiction using the map. Put the essential comparisons in the retained part of the 45-minute path. |
| `materials.csv:291-294,313-314,353`, `u07-4.md:16,71`, `u07-5.md:15,45,73` | FIRM | handoff | All four exit-material rows direct the teacher to give the case separately. All four days print it on the reverse of the response slip. The rows end on the issuing day and there are no corresponding folded-return rows after E107. The local authority map and procedure grid also lack their day 112 use in `used_days`. The room board named on every day ends at 107. These are conflicting preparation and reuse instructions. | Adopt the duplex half-slip instructions on all four material rows and record their next-day returns. Add day 112 to the map and grid rows, and extend the room-board row through 111. Give the procedure grid a named later retrieval when its unit 10 use is scheduled. |
| `work-108.md:10-12`, `work-109.md:10`, `work-110.md:10-12`, `city-charter.md:10-14`, `work-111.md:21` | FIRM | lost | `frame.md:65-66` and `LESSON-DAY.md:441-445` require the source rights lines on the printed source pieces. These sheets have source summaries and an overall `credit: ours`, but no rights lines distinguishing the legal texts from the paraphrased government and Tribal accounts. The distinctions exist in `sources.csv` and do not reach the sheets. | Print concise source-specific rights lines drawn from the existing source rows. Identify public-domain legal text summarized by Curio Class and separately identify the attributed original paraphrases. Preserve the restriction on the reserved Tribal passage. |
| `u07-4.md:16`, `u10-1.md:102-105`, `u10-2.md:97-99,116-118` | SOFT | handoff | The procedure comparison is saved for unit 10. Its plans revisit procedures and decision authority but do not explicitly request the saved grid. The future day pages are unwritten. | Name the day 111 grid as a retrieval aid in a specific unit 10 opening, then record that day in its material row. |

Counts: 5 FIRM, 1 SOFT

Data fixes for the lead:

- `materials.csv:291-294` change `used_days` respectively to `108 109`, `109 110`, `110 111`, `111 112`. Replace the separate-case note with “Print 15 two-up sheets with matching cases on the reverse. Split for 30. Hold until exit. Return folded with a private cue in the first minute of the next Warm-up.”
- `materials.csv:313` change `work-110.md` to `used_days=110 112`. At row 314 change `work-111.md` to `used_days=111 112 117 119`. At row 353 extend `room board` to `105 106 107 108 109 110 111`.
- Add the local master and replacement records to `materials.csv` for their actual days of use, with one printed extract per student and a separate teacher key.
- `items.csv:1142`, `s07-P111-3` should ask students to distinguish the body authorizing market spending, its administrator and the government responsible for the nearby court. Require all three links in `answer`, `steps` and the meeting sample. Retain K and add a T row in `wrongs.csv` for assigning the court to the town. Increment the item version.
- `handbacks.csv:161-165` needs no change to the scheduled return days or minutes.

For the layer above: none.

For the layers below: Carry the revised market repair, local records, paired assignments and paper instructions into the corresponding days. The additional day-only faults are in the days report.

Checked / not checked:

- Checked the section against `s07.md` in full, relevant frame and scope lines, `DEFAULTS.md`, the engine and lesson rules, and the applicable course CSV rows.
- Checked the incoming branch diagram, constitutional contents, rights claim and treaty notes. Traced the outgoing map, procedure grid, draft and E111 to the available receiving plans.
- Both `dayshape.py report` runs found no fault in section 7.4. The sole reported plan exception was day 151 in section 10.1. `frame.py check` returned zero failures.
- The full `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. The scoped, nonprinting `lesson_course.py` check returned zero failures for the four days and their pieces.
- The receiving day pages for 112, 117, 119 and unit 10 are not yet written. Their eventual execution and printed layouts were not checked.
- This was a promises and handoffs read. No independent outside factual research was required for the findings, and none rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:7.4": {"courses/civics-government-and-civic-life/u07-4/city-charter.md": "a759ba625caf7c65", "courses/civics-government-and-civic-life/u07-4/e108.md": "3264fbc85cab3f8f", "courses/civics-government-and-civic-life/u07-4/e109.md": "f1ac20b949f37327", "courses/civics-government-and-civic-life/u07-4/e110.md": "9056c05de17660ba", "courses/civics-government-and-civic-life/u07-4/e111.md": "47a19af812dce72d", "courses/civics-government-and-civic-life/u07-4/key-offices.md": "c77d7854142f3afc", "courses/civics-government-and-civic-life/u07-4/opener.md": "51958e757115117f", "courses/civics-government-and-civic-life/u07-4/work-108.md": "355c7d2a7b4a8ccb", "courses/civics-government-and-civic-life/u07-4/work-109.md": "b627ed0577c4fbde", "courses/civics-government-and-civic-life/u07-4/work-110.md": "343f4216b3bcad9b", "courses/civics-government-and-civic-life/u07-4/work-111.md": "2d79979690097b37", "docs/courses/civics-government-and-civic-life/u07-4.md": "7551c303d14a4b45"}} -->
