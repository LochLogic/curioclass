STATUS: FAIL
Line: section civics-government-and-civic-life 5.1

## Reader: clock (its own verdict: fail)

I read the section plan, all ten accompanying pieces, the unit plan, the relevant course rules and ledger rows, and the three day pages. I traced the classroom, shortened, makeup and home schedules for one adult and 30 students. The ordinary schedules balance. Two problems in the shared makeup arrangements prevent a pass. The separate 150-day calendar also needs a decision above this section.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-1.md:66,103,123; practice-key.md:72; d065.md:33-35; d066.md:33-35 | FIRM | one-adult | During a missing-card sitting, classmates have five minutes to retrieve and justify one short answer, followed by another minute to refine it. The ordinary opening allows 60 seconds to answer and 90 to justify. Even allowing that full 150 seconds again, the makeup version gives them 360 seconds for the same work, leaving 210 seconds without another task. Day 65 asks for a branch and purpose. Day 66 asks for a freedom. The teacher is occupied supervising the original cards. The guide repeats this arrangement for day 67. Both classroom calendars carry it. This breaks lessons.txt 25 and 59. | Give classmates a five-minute notebook task before the common recall. On day 65, spend two minutes identifying three branch jobs, two matching them to constitutional purposes and one defending a match. On day 66, spend two minutes recalling speech, press and petition, two giving a distinct example of each and one explaining a difference. For day 67, have peers classify and justify three additional duty or expectation examples before the common recall. Supply the prompts and private answers, withhold feedback, then retain the three-minute recall and correction. Update the plan, guide and day pages together. |
| practice-key.md:74 | FIRM | timing | The short day 67 replacement supplied by this section budgets 30 seconds to mark, 60 to scan 30 counts and 30 to retrace. At three seconds per displayed count, the scan alone needs 30 × 3 = 90 seconds. The replacement needs at least 30 + 90 + 30 = 150 seconds in a 120-second part. The short makeup day consequently takes at least 45 minutes 30 seconds. | On the short makeup route use eight minutes for opening, four for Teach, three for Together, 25 for On your own and five for the exit. In Together give 30 seconds to mark, 90 to scan and 60 to trace and correct. Preserve the appointment model in Teach and omit the repeated review of the other contributions. Carry this replacement into the receiving section. |
| u05-1.md:60,64,82; materials.csv:140,148-149,195-199 | SOFT | other | The opening depends on retained participation corrections and the reflection on the transfer sheet. The corresponding unit 4 materials stop at day 63. The notebook and display supplies named on all three day pages also lack matching use entries for these days. The earlier sheets and guide exist, and numbered continuation paper provides a workable writing surface, so I can run the activity with the retained materials. | Extend the retained materials through day 64 and explicitly inventory the notebook, display board and folded response paper for days 64 to 66. Identify the reflection as the exit on the retained transfer sheet. |

Counts: 2 FIRM, 1 SOFT.

**Data fixes for the lead:** In `materials.csv`, extend `used_days` through 64 on the day 52 `pencil and notebook` row and the day 63 `repair key` and `transfer sheet` rows. Add days 65 and 66 to notebook availability as well. Add a room board for days 64 to 66 and specify folded response paper in the day 64 `pencil and numbered continuation paper` row. Add the new makeup practice prompts and keys to `items.csv` and `wrongs.csv` when written. Update the notes on `handbacks.csv` rows 64→65, 65→66 and 66→67 to name the extended peer work.

**For the layer above:** `scope-and-sequence.md:132-135` folds day 65 into day 64 on the approximately 150-day calendar. `s05.md:197` allocates all 50 minutes of day 64 and separately allocates 25 minutes of government practice on day 65. Even dropping day 64 Partners leaves 45 + 25 = 70 minutes before accommodating a separate day 65 exit, feedback or route comparison. The scope itself says this calendar has not been shown to fit. Retain day 65 as a separate meeting on that calendar until the unit plan supplies a timed consolidation and reroutes both exits and repairs. The lead should settle the displaced calendar day. This is an upstream scheduling issue, excluded from the section counts.

**For the layers below:** Correct the shared makeup peer-work issue on days 65 and 66. Apply the corrected short makeup schedule to day 67. Day 64 has a separate partner-work finding below.

**Checked / not checked:**

- Read all section pieces, including the private guide's replacement schedules for days 67 and 68. Checked the receiving activities and the preceding reflection materials where needed to establish timing and availability.
- Checked full and short classroom budgets, preparation, returns, concurrent work, repairs, collection and marking. The stated ordinary marking allowance is 30 × 20 seconds = 10 minutes. Thirty additional late originals bring that day's marking to 20 minutes.
- Checked the course shape with `dayshape.py shape`. No once-a-week route is specified.
- Mechanical reports, question quality, content verification and independent handoff review were assigned to the other readers. No external sources or remembered factual claims were needed for this timing review. Timing estimates are desk estimates, not classroom measurements.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all ten non-day pieces, the unit plan, the relevant course rules and data rows, and the teaching and assessment materials supporting the questions. Four FIRM findings remain. The short version of day 65 reuses answered questions for independent work, two day 66 chart entries compromise the evidence students produce, and one reserved repair key needs a more specific source.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-1.md:105`, `d065.md:43–45,53`, `practice-key.md:37–42` | FIRM | key | The short path assigns fuller defenses of questions 1 through 4 as independent work immediately after students have answered, corrected and discussed those same questions with the matching constitutional extracts and explanations. They can reproduce the answers already supplied. This breaks `lessons.txt:43`, which requires a new case for independent work. | Keep questions 5 and 6 for the independent five minutes on both paths. On the short path omit the partner exchange and check the two written responses after students commit their answers. Change both the plan and day directions. |
| `sources-66.md:27,31,37`, `items.csv:685` | FIRM | key | The third notice says the permanent resident **owes tax**. `s05-P66-5` asks students to identify the type of obligation and support a shared duty using the rule and case facts. The notice has already decided the obligation for that particular resident. This breaks `lessons.txt:37,49`. | Replace notice 3 with “A permanent resident has $900 in taxable income under the same classroom rule and cannot vote.” Leave the determination of liability and its justification to the student. |
| `sources-66.md:21,33,37`, `items.csv:685`, `practice-key.md:14` | FIRM | key | Notice 5 presents a recruit asking about language requirements. Neither the recruit’s citizenship or residence category nor a language rule appears in the notice. The key instead expects conditional enlistment by permanent residents. A student answering the actual language inquiry lacks the necessary rule. A student copying line 21 can supply the keyed response without applying it to the recruit. This breaks `lessons.txt:52–53,56`. | Replace notice 5 with “A lawful permanent resident who is not a citizen wants to volunteer for military service. The other qualifications have not been checked.” Require possible enlistment, further qualifications and the defense purpose. The existing [enlistment source](https://www.usa.gov/military-requirements) and [10 USC 504](https://www.law.cornell.edu/uscode/text/10/504) support that case. |
| `practice-key.md:97–99`, `items.csv:746`, `sources.csv:175–176` | FIRM | content | The reserved `s05-P66-12` B key specifies notice and a chance to reply to a city property penalty. The cited [Fifth Amendment](https://www.archives.gov/founding-docs/bill-of-rights-transcript) and [Fourteenth Amendment](https://www.archives.gov/founding-docs/amendments-11-27) establish due process but do not state those procedural details. No matching source row supplies them. The answer is defensible, but its supporting claim exceeds the recorded sources under `lessons.txt:71`. | Add the congressional [Constitution Annotated explanation of meaningful hearings](https://www.law.cornell.edu/constitution-conan/amendment-14/opportunity-for-meaningful-hearing) to the source ledger. Explain that notice and a meaningful opportunity to respond are the relevant protections, with the form and timing depending on circumstances. Keep the existing acceptance of equivalent fair procedures. |

**Counts:** 4 FIRM, 0 SOFT.

**Data fixes for the lead:** Add `sources.csv` row `68U47`, kind `public record`, title `Opportunity for Meaningful Hearing`, author `Congressional Research Service`, citation `Constitution Annotated, Amdt14.S1.5.4.4`, [source URL](https://www.law.cornell.edu/constitution-conan/amendment-14/opportunity-for-meaningful-hearing), rights `public domain. US government text only.`, difficulty `Teacher background`, why `Notice and meaningful opportunity to be heard, with procedure and timing dependent on circumstances`, days `66 68`, use `background`, status `checked: 2026-12-29`. Retain the existing chart item ID and assessment requirements.

**For the layer above:** none.

**For the layers below:** Apply the short-path correction to `d065.md:53`. The days report identifies three additional question findings.

**Checked / not checked:**

- Checked the section’s practice questions, exits, private guide, family puzzle, record sheet and reserved repair prompts against the corresponding item and wrong-answer rows.
- Verified assembly participation against [Schreiner University Library](https://library.schreiner.edu/c.php?g=300183&p=2288254), constitutional powers against the [National Archives transcript](https://www.archives.gov/founding-docs/constitution-transcript), and Senate age at oath-taking against the [Senate account](https://www.senate.gov/about/chronology/1789-1819/youngest-senator-elected.htm).
- Verified citizenship acquisition against [8 USC 1401](https://www.law.cornell.edu/uscode/text/8/1401), [1409](https://www.law.cornell.edu/uscode/text/8/1409), [1431](https://www.law.cornell.edu/uscode/text/8/1431), [1427](https://www.law.cornell.edu/uscode/text/8/1427), [1423](https://www.law.cornell.edu/uscode/text/8/1423), [1446](https://www.law.cornell.edu/uscode/text/8/1446) and [1448](https://www.law.cornell.edu/uscode/text/8/1448).
- Checked the [naturalization overview](https://www.usa.gov/naturalization), [communication aids](https://www.law.cornell.edu/cfr/text/6/15.60), [screening and examination](https://www.law.cornell.edu/cfr/text/8/335.2) and [effective date of naturalization](https://www.law.cornell.edu/cfr/text/8/337.9).
- Verified voting against [eligibility guidance](https://www.usa.gov/who-can-vote), [voluntary voting guidance](https://www.usa.gov/voting-laws) and [18 USC 611](https://www.law.cornell.edu/uscode/text/18/611). Checked [juror qualifications](https://www.uscourts.gov/court-programs/jury-service/juror-qualifications-exemptions-and-excuses), [summons obligations](https://www.law.cornell.edu/uscode/text/28/1866) and [trial jury functions](https://www.uscourts.gov/court-programs/jury-service/types-juries).
- Checked [resident taxation](https://www.irs.gov/publications/p519), [filing conditions](https://www.irs.gov/individuals/check-if-you-need-to-file-a-tax-return), [resident speech protections](https://www.law.cornell.edu/supremecourt/text/326/135) and [voluntary military service](https://www.usa.gov/register-selective-service). The classroom tax thresholds are explicitly invented.
- No question uses a drawing or figure. No factual finding rests on memory. Anticipated student errors are identified as memory-based predictions in the plans.
- Mechanical checks, timing and broader hand-off review were excluded by the assigned reader split. No unsafe question was found.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan and all ten pieces against the unit plan, relevant course rules, item and materials records, and the sending and receiving pages. The ordinary exit returns and the two-stage repair for E64 are accounted for. Three promises remain incomplete, including a second attempt for an E65 misconception and the return of late originals. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-1.md:43,56,126`; `practice-key.md:78-89,93-99` | FIRM | handoff | The plan explicitly includes missed chart conditions even after a complete exit. The guide routes only B, I, S and T. `items.csv:685` requires distinguishing a summons from trial selection, and `wrongs.csv:684` explicitly predicts a student confusing them. A writer who makes only that mistake has no assigned comparison. The House-age repair cannot correct it. The later compulsory-role comparison does not test selection either. | Add a distinct summons-versus-selection case to the day 67 comparison and a fresh second case on day 68. Identify that chart flag separately, including on the home path. Give each assigned case its own time, preserving the fifteen-minute calendar and ten-minute value chart. |
| `u05-1.md:56,126`; `practice-key.md:56-68` | FIRM | handoff | `wrongs.csv:618` assigns A to the E65 inference that adding the Senate proves eligibility. Day 66 gives its first repair through P66-13. A writer who still makes that inference has no second place. The subsequent guide carries only the E66 comparison flags. This breaks `lessons.txt:26`, which requires a named second attempt after a failed repair. The earlier E64 adult-route retry addresses a different mistake. | Carry an unresolved E65 knowledge-versus-eligibility flag separately into day 67. Add a fresh government-answer case requiring the writer to identify what remains unproved. Reserve an explicit minute for the case and a feedback point within the revised comparison block, including when E66 also needs repair. |
| `u05-1.md:66`; `practice-key.md:50`; `handbacks.csv:97-99` | FIRM | handoff | Late originals are collected for marking after the receiving lesson. The guide promises a personal note in the next folder. Neither the plan nor the materials records schedules return of those marked originals. `materials.csv:173-175` ends each card's use on its ordinary return day. The following openings name only the newest exit. This breaks the collected-paper return rule in `lessons.txt:67`. | Schedule the late E64, E65 and E66 originals with their individual notes for days 66, 67 and 68 respectively. Name their delivery and time to read the correction in the receiving openings. Preserve the ordinary exit correction and the missing-card branch. Update the three materials and handback records accordingly. |
| `record.md:15`; `u05-4.md:175`; `d075.md:68` | SOFT | other | The component record says to circle the first gap. The marking directions specify the first gap **in each affected row**. The record still provides every component space, but its shorter instruction can produce inconsistent marking. | Say to circle the first gap in each affected row, then identify the first overall gap for the day 76 group and write one next move. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead:

- `materials.csv:173-175` — extend `used_days` for exit cards 64, 65 and 66 to `64 65 66`, `65 66 67` and `66 67 68` respectively. Specify that the last day applies to late originals.
- `handbacks.csv:97-99` — retain the ordinary two-minute returns. Add the named late-original return and correction arrangements for days 66, 67 and 68, with the minutes matching the revised receiving pages.
- `handbacks.csv:98` — add the day 67 second attempt for unresolved E65 eligibility reasoning.
- `handbacks.csv:99` — add the summons-versus-selection chart flag and its day 67 and 68 repair locations.
- Add corresponding unscored practice and wrong-answer rows in `items.csv` and `wrongs.csv` for the new cases. Keep the existing item IDs and distinguish the new cases from the age and compulsory-role repairs.

For the layer above:

- `scope-and-sequence.md:132-135` explicitly assigns the approximately 150-day route to unit planning and folds day 65 into day 64. `s05.md:197,201-203` still gives separate full lessons, without a merged route. Supply the combined calendar plan, including which government questions remain, where E65 is taken and how its correction reaches the next teaching day. Resolve the handback sequence before asking the section to implement this route.

For the layers below:

- Day 64 needs the transfer-sheet correction and the promised date question identified in the days report.
- `d067.md:31,55,73-76` still runs the ordinary opening and the age-only retry that `practice-key.md:72-89,103` expressly replaces. Carry the eight-minute missing-card opening, the full flagged comparison, feedback and unresolved flags onto that page.
- `d068.md:53,77-78` assigns the second five minutes to the day 67 role comparison or annotations without carrying the separate day 66 flags. Implement `practice-key.md:93-103` on both classroom calendars and at home. These receiving-page conflicts are outside the three days being scored here.

Checked / not checked:

- Read `lessons.txt` first, the complete section and unit plans, every section piece, the three day pages, the relevant CSV records, course rules and adjacent handoffs.
- Matched all 31 section practice and exit IDs to their data rows, including the prompts reserved for days 67 and 68. Checked the assessment component counts and routing against the later packet and record directions.
- Both verbose day-shape reports found no in-scope fault. The reported plan exception concerns day 151. The frame check returned zero failures.
- The standard lesson check stopped because the sandbox supplied no usable temporary directory. The scoped lesson check with printing disabled returned zero failures for all three days and ten pieces. The repository-wide text-only rerun had not finished. Printed fit was not checked.
- This was the assigned handoff read. Independent timing and question-quality judgments were left to the other readers. No outside factual claims were required for these findings, and none rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:5.1": {"courses/civics-government-and-civic-life/u05-1/exit-64.md": "2f4c2f48a54cb46e", "courses/civics-government-and-civic-life/u05-1/exit-65.md": "81d93c86125f8ffa", "courses/civics-government-and-civic-life/u05-1/exit-66.md": "97bc2cfc4abd4471", "courses/civics-government-and-civic-life/u05-1/family.md": "785cedb8bde9cca2", "courses/civics-government-and-civic-life/u05-1/opener.md": "d05a1bfad67b7906", "courses/civics-government-and-civic-life/u05-1/practice-key.md": "ff1cafe56fe5ab9e", "courses/civics-government-and-civic-life/u05-1/record.md": "c64a2cfcbe4070f9", "courses/civics-government-and-civic-life/u05-1/sources-64.md": "30327c7b2cbc0139", "courses/civics-government-and-civic-life/u05-1/sources-65.md": "5c895818ad235ece", "courses/civics-government-and-civic-life/u05-1/sources-66.md": "3ce5df65df37ff5a", "docs/courses/civics-government-and-civic-life/u05-1.md": "c92004f01d97ca0d"}} -->
