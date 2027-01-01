STATUS: FAIL
Line: section civics-government-and-civic-life 5.4

I read the complete section plan, all ten non-day pieces, the full Unit 5 plan, the relevant course rules and data rows, and the earlier teaching and receiving pages needed to trace the checks. The assessment covers the unit's eleven standards and the response materials provide all eighteen transfer routes. Two routes reuse earlier situations closely enough to defeat the promised fresh attempt. The section needs a fix before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-4.md:82`, `transfer.md:21`, `follow-up.md:64,80,96,104` | FIRM | content | `LESSON-DAY.md:448-451` requires a fresh situation for a judged exit, and `handbacks.csv:109,137` promises a fresh matching retry. B15 repeats the voting restriction and protected criticism already solved in `items.csv:743`, used on Day 67 through `u05-1/practice-key.md:102,109`. Its subsequent row 48 again asks whether exclusion from federal voting removes speech protection. Row 56 repeats defending criticism at the risk of losing a committee seat from `items.csv:732,778`. The earlier reasoning and evidence answer the supposed fresh attempts without a new decision. | Replace B15 with a record containing two acts that students must distinguish, reverse the inference in retry 48, and give retry 56 a different principle and political consequence. Use the replacement rows below. Update the corresponding private answers, plan table and printed transfer. Keep the existing numbers and routing. |
| `repair.md:34`, `opener.md:45`, `items.csv:736` | SOFT | mechanical | The printed county application says “Trace both jobs to a public purpose.” The item row says “Trace both county jobs to a public purpose.” The preceding sentence supplies the missing context, so the task remains answerable. | Insert “county” before “jobs” on the printed repair sheet. |
| `u05-4.md:90`, `transfer.md:43`, `key.md:58` | SOFT | key | The permit rule guarantees funding for plans with permits. It does not expressly make a permit necessary. The keyed comparison is reasonable, but the rejection cannot be deduced from that sentence alone. | Print “Fund a plan if and only if it has a permit.” Retain the two decisions and accept an explanation comparing eligibility under the same rule. |
| `opener.md:12,24-29,85` | SOFT | handoff | The four groups and first-gap order are clear. A partial response outside the listed misconceptions, such as an inaccurate date with otherwise sound leadership reasoning, has a revision slot but no explicit rule for selecting its parallel case. | Add a sentence directing the teacher to correct that component against its original evidence and choose the closest applicable distinction in its group. Keep the component open if the transfer does not test it. |
| `opener.md:85` | SOFT | other | The classroom guide sends remaining components to “the lead,” a production role the teacher cannot identify. `lessons.txt:75` specifically warns against this. | Replace the final routing instruction with “Record each remaining component by folder number and arrange a separate supervised correction period. Keep it open until the student responds.” |

**Counts: 1 FIRM, 4 SOFT.**

**Data fixes for the lead**

Preserve the existing item IDs, codes, skills, check types and error letters. Raise the changed item versions and synchronize their answers, steps, samples and wrong responses.

| CSV row | Exact proposed change |
|---|---|
| `items.csv:901`, `s05-P76-15` | Stem “A permanent resident without citizenship writes a public letter criticizing Congress and requests a ballot for a federal election. An editor calls both acts forbidden. Correct the report. Explain each conclusion.” Answer “The resident may criticize Congress peacefully. The resident cannot vote in the federal election because federal voting requires citizenship.” Require both decisions and their distinct legal grounds. |
| `wrongs.csv:932`, `s05-P76-15` | Keep B. Use “The resident cannot criticize Congress or vote because both require citizenship.” |
| `items.csv:1155`, `s05-P76-48` | Stem “A campaign cites a noncitizen resident’s public speech against a proposal as proof the speaker may vote for President. Does the evidence establish eligibility? Explain both rights.” Answer “No. Protected speech does not establish citizenship. The speaker may express a view but cannot vote in the presidential election.” Require the reverse inference and both distinctions. |
| `wrongs.csv:1184`, `s05-P76-48` | Keep B. Use “Anyone permitted to speak publicly may vote for President.” |
| `items.csv:1163`, `s05-P76-56` | Stem “A councilor insists on open bidding for a town contract. Allies threaten to withdraw their election support unless a relative receives it. What evidence supports a judgment of political courage?” Answer “The councilor defends fair competition despite a specific threat to election support.” Require the principle and political risk. |
| `wrongs.csv:1192`, `s05-P76-56` | Keep P. Use “Disagreement with allies alone proves courage.” |
| `items.csv:659`, `s05-P76-3` | For the optional clarification above, replace the first sentence with “Published rule: Fund a plan if and only if it has a permit.” Keep the comparison and existing D route. |
| `ledger.csv:2039` | Update the reserved B15 case description to “independent transfer comparing public criticism of Congress with federal ballot eligibility for a permanent resident without citizenship.” |
| `materials.csv:202` | Remove “exceeds the unit allowance by two.” `s05.md:116` already allows eight minutes per writer. Keep the eight-minute allocation and two scheduled marking blocks. |

**For the layer above:** None. The proposed item revisions preserve the unit's assessed distinctions, standards and time allocations.

**For the layers below:** Day 76 inherits the B15 transfer from this section. Correct its source row and sheet once. The receiving pages `u06-1/d077.md:77-81`, `d078.md:71-75` need an explicit home route for the matching retry. `d078.md:49` and `u06-1/readiness.md:20` also need to retain the pending five-minute attempt after a competing Day 77 exit repair, as required by `handbacks.csv:109,137`. These receiving-page issues are outside the present verdict.

**Checked / not checked**

- Read `lessons.txt` first, followed by the specified plans, pieces, rules, course defaults and targeted CSV records. No previous review reports, build output or Git history were used.
- Both verbose day-shape reports identify only the unrelated Day 151 plan. The filtered lesson check encountered the sandbox's unavailable temporary directory. The nonprinting run reported zero failures for Days 74–76, and direct text and additional gate checks returned no findings for all ten pieces. The fallback frame check reported zero failures. Printed pagination was not verified.
- The component record has 76 spaces, summing to 5 + 6 + 4 + 9 + 9 + 4 + 9 + 13 + 3 + 7 + 7. The assessment allocation is 5 + 26 + 19 = 50 minutes. The marking calculation is (380 + 70 + 30) × 30 = 14,400 seconds, or 240 minutes. The record and unit agree.
- Using `lesson.words`, the assessment packet has 225 words and the second sheet 192. Removing the 35-word context read aloud gives 382 independent words. I checked the assigned Day 76 reading paths and the separate checks, including the 76-word guided/check/transfer combination for row 18. The print layouts, writing speed and proposed preparation times have not been classroom-tested.
- Historical and civic source checks support the substantive claims. The petition clause is in the [Bill of Rights](https://www.archives.gov/founding-docs/bill-of-rights-transcript). The court account supports the two [Tinker positions](https://www.uscourts.gov/about-federal-courts/educational-resources/educational-activities/first-amendment-activities/tinker-v-des-moines/facts-and-case-summary-tinker-v-des-moines). Smith's selections and context agree with the [speech](https://www.senate.gov/artandhistory/history/resources/pdf/SmithDeclaration.pdf) and [Senate history](https://www.senate.gov/about/powers-procedures/investigations/mccarthy-hearings/a-declaration-of-conscience.htm).
- The recital, authority language, first two paragraphs and implementation context agree with the [National Archives transcript of Executive Order 9981](https://www.archives.gov/milestone-documents/executive-order-9981). Randolph's correspondence is listed by the [Truman Library](https://www.trumanlibrary.gov/library/online-collections/desegregation-of-armed-forces). The cited museum transcript did not open directly. The [Air Force account of Freeman Field](https://www.afrc.af.mil/News/Article/158595/reserve-honors-tuskegee-airmen-at-activation-ceremony/) corroborates the service members' opposition to segregation.
- The following evidence map checks each assessment item against earlier instruction and the material available during the sitting. Day 74 and Day 75 are supporting evidence here, outside the requested individual day verdict.

| Check | Teaching evidence | Answer exposure checked |
|---|---|---|
| X74 | `d070.md:48,54,64`, `d074.md:41-43` | `sources-74.md:18-38`, `exit-74.md:13-15`. The payroll example supplies a method. The bus case still needs two applications. |
| E1 | `d064.md:41,47`, `sources-64.md:27-31` | `guide.md:12-16`, `packet.md:22-35`. No complete route or process supplied. |
| E2 | `d066.md:39-41,53`, `sources-66.md:23-33` | `guide.md:18-24`, `packet.md:39-42`. Comparison and qualifications remain independent. |
| E3 | `d067.md:37,45-49`, `sources-67.md:24-28` | `guide.md:26-30`. Activities are given, classifications and overlap remain open. |
| E4 | `d066.md:41`, `d067.md:59-61`, `sources-67.md:34-44` | `guide.md:32-41`, `packet.md:52-63`. Panel labels do not supply all seven contributions or qualifications. |
| E5 | `d068.md:39-41,61` | `guide.md:43-52`, `packet.md:30,65-68`. Q supplies evidence without labeling the six definitions or three links. |
| E6 | `d069.md:37,47-55` | `guide.md:54-58`, `packet.md:24,72-74`. P gives the dispute, leaving three analyses and a remedy. |
| E7 | `d070.md:48-64,96`, `sources-70.md:31-35,47-59`, `sources-74.md:38` | `guide.md:60-69`, P and the blank grid. No eight-cell solution supplied. |
| E8 | `d071.md:35-55`, `sources-71.md:54-64`, `d073.md:52-56` | `guide.md:71-93`, `packet.md:26-28`, `order.md:21-29`. The document supplies its own attribution and date. The authority, chronology, audience evidence, committee function and judgments still require interpretation. |
| E9 | `d072.md:35`, `sources-73.md:48-50` | `guide.md:95-97` and P. No worked cooperation or guaranteed outcome. |
| E10 | `d072.md:37-41,61`, `sources-72.md:31-45` | `guide.md:99-105`, `order.md:49-56`. The printed careers still require functions and separate opportunities. |
| E11 | `d073.md:36,52-56`, `sources-73.md:35-44`, `d074.md:51` | `guide.md:107-113`, P and N. Evidence is supplied. Representative fit, rights limits, courage and uncertainty remain independent judgments. |

- The section's predicted misconceptions are explicitly identified as memory-based in `u05-4.md:224` and `s05.md:109`. I found no observed-frequency evidence and made no classroom-performance assumption.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:5.4": {"courses/civics-government-and-civic-life/u05-4/exit-74.md": "fa2f49fe6d60bfa3", "courses/civics-government-and-civic-life/u05-4/follow-up.md": "49df51b5ab7cc14d", "courses/civics-government-and-civic-life/u05-4/guide.md": "56af348114b83918", "courses/civics-government-and-civic-life/u05-4/key.md": "755350d1c01a966d", "courses/civics-government-and-civic-life/u05-4/opener.md": "224758df0b598995", "courses/civics-government-and-civic-life/u05-4/order.md": "1cea6c6bd18bce8b", "courses/civics-government-and-civic-life/u05-4/packet.md": "d213fe25d299d0c5", "courses/civics-government-and-civic-life/u05-4/readiness.md": "4a3fead0eaa5add0", "courses/civics-government-and-civic-life/u05-4/repair.md": "74d4ec75dec03b9b", "courses/civics-government-and-civic-life/u05-4/sources-74.md": "a3346e86ac5c64f2", "courses/civics-government-and-civic-life/u05-4/transfer.md": "be4333a44c0efa00", "docs/courses/civics-government-and-civic-life/u05-4.md": "27c8b267e0b20261"}} -->
