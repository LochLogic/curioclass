STATUS: FAIL
Line: section civics-government-and-civic-life 5.1

## Reader: clock (its own verdict: fail)

I read the section plan, all ten accompanying pieces, the unit plan, the relevant course rules and data rows, and the three lessons. Three timing faults prevent a pass. The Athens repair is eight minutes short, the government-question rounds exceed their allocation, and the promised supervised makeup has no scheduled time before feedback.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-1.md:81 | FIRM | timing | Unit plan `s05.md:35` requires ten replacement work minutes for a modeled Athens comparison followed by a fresh example. The section gives two minutes to the comparison and all 13 remaining minutes to citizenship annotations. The required repair plus the assigned independent work takes 10 + 13 = 23 minutes in a 15-minute part. The 45-minute path retains that same allocation. | Make the first two minutes the comparison model and the next eight minutes an independent fresh comparison embedded in the first two dated files. Require students to identify the governing US authority and explain why ancient eligibility cannot settle each case. Reserve five minutes for the remaining file and verification. This supplies ten repair minutes and 13 independent minutes. Carry the change into `d064.md:59`. |
| u05-1.md:100-102 | FIRM | timing | Four rounds require 4 × 120 = 480 seconds of partner turns. Even treating every displayed answer as a single mark, four scans cost 4 × 30 × 3 = 360 seconds. The day specifies 120 seconds of writing, 120 seconds of clause reading and correction, and 60 seconds of modeling. Total 1,140 seconds against 1,020, before any second check. The two additional rounds similarly require 2 × (30 + 90 + 30 + 120) = 540 seconds against 480. The short path retains the four overloaded rounds and assigns its three recovered minutes to rereading. | Retain the four-minute rounds but have writers prepare the full answer and display one large coded mark. Allocate 25 seconds to answering, 90 to scanning, 25 to reading and correction, and 50 seconds to each speaker. Have students keep revised marks visible during the explanations so the teacher can check them then, including all 30 when everyone signals again. Change the general turn allowance at line 62 for these rounds and revise `d065.md:39,49`. Keep the model and short-path rereading. |
| u05-1.md:62,99,119 | FIRM | timing | A missing exit requires five supervised minutes before feedback. The receiving openings on days 65 and 66 give feedback in minute two. A student starting immediately has at most 60 seconds before that feedback, 240 seconds short. Using the whole opening for the missing slip also loses that student's recall and correction. Both shorter versions retain the same opening. Day 67 repeats the problem for E66. | Specify a conditional makeup opening. Give the first five minutes to the missing exit while peers independently retrieve and justify their answers with feedback concealed. Then allow three minutes for the returning writers' recall, private cues, a single-mark class scan and confirmation. On day 65 fund the three minutes from Partners on the full path and the added rereading on the short path. On day 66 reallocate three minutes from the combined teaching and guided practice, retaining the model and tax check. Give day 67 its own funded version. Keep the regular opening when nobody owes a slip. |

Counts: 3 FIRM, 0 SOFT.

Data fixes for the lead: For the conditional makeup schedule, add the five-minute supervised sitting before feedback to the notes on `handbacks.csv:97-99` for `s05-X64`, `s05-X65` and `s05-X66`. Retain the ordinary two-minute return allocation. Record the conditional teaching-minute change for day 66 in `days.csv:67` and reconcile it with the amended plan.

For the layer above: `scope-and-sequence.md:132-135` folds day 65 into day 64 on the approximately 150-day calendar. `s05.md:197` provides two separate 50-minute lessons and no combined schedule. Even taking both optional partner blocks away leaves 45 + 42 = 87 minutes before the additional short-path rereading. Supply a separate combined lesson allocation, including the government review, assessment evidence and revised return dates, or revise the calendar decision. The section cannot establish that route from the current unit plan.

For the layers below: The three opening scans are underfunded. The section-level faults also reach the corresponding day pages. The materials carryover needs clarification. See the days report.

Checked / not checked:
- Checked the 50-minute and 45-minute paths, the proposed combined calendar, group and whole-class repairs, paired turns, preparation, marking, paper movement and safety.
- Confirmed the course meets five days a week. No once-a-week route is specified.
- Ran `python -X utf8 scripts/dayshape.py shape --course civics-government-and-civic-life`. Mechanical reports and question and handoff judgments were assigned to the other readers.
- Timing estimates use the brief's allowances and the printed actions. No classroom trial, external factual review or memory-based evidence was used.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all ten section pieces, the unit plan, the relevant course rules and data rows, and the teaching that precedes the questions. I independently solved the questions and checked their factual support. The three exit cards preserve their intended comparisons. The section is not ready for final reading because a key misstates the Senate age restriction, a citizenship summary overstates the statute, and three practice prompts disclose answers.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `sources-66.md:29`, `practice-key.md:14`, `items.csv:685` | FIRM | key | **s05-P66-5.** The notice says a 28-year-old seeks a Senate seat. The key says age blocks the bid. Article I sets a qualification for serving. The [Senate's account of Rush Holt's election](https://www.senate.gov/about/chronology/1789-1819/youngest-senator-elected.htm) explicitly distinguishes taking the oath from running or winning. A student who makes that distinction has the stronger answer. | Change the notice to “A citizen aged 28 asks to take the Senate oath today.” Key the inability to take office at 28 because service requires age 30. Accept the distinction between candidacy and service. |
| `sources-64.md:19` | FIRM | content | The statement that the child **must** live in the United States makes the ordinary residence condition universal. Source 64U4, [8 USC 1431(c)](https://www.law.cornell.edu/uscode/text/8/1431), expressly treats that condition as satisfied for certain children living abroad with qualifying federal or military families. The brief prohibits a claim stronger than its source. | Begin the second sentence “Under the general rule used in these cases, the child must live in the United States…” Retain the custody, admission and age conditions. No additional eligibility exercise is needed. |
| `sources-64.md:27`, `items.csv:672` | FIRM | key | **s05-P64-6.** The partner question asks what could confirm the date and how the document relates to it. The supplied March case already says that September paperwork confirms it. That is the full relationship in the keyed answer. Lessons 1 and 29 prohibit an answer printed in the same case. | Give Partners a separate, undiagnosed record. For example, a dated birth record issued months afterward lists both the birth date and issue date. Ask which entry supports the effective date and why. Key the distinction between those two entries. |
| `sources-66.md:27`, `items.csv:683` | FIRM | key | **s05-P66-3.** The instruction asks students to underline the trigger. The notice explicitly says “taxable income triggered liability.” Matching the word *trigger* identifies the keyed phrase without distinguishing any competing conditions. This breaks lesson 55. | Supply a fictional rule and a notice with separate relevant and irrelevant facts. For example, the rule makes a stated classroom tax due above a supplied taxable-income threshold. Give a worker's income above that threshold and an unrelated voting fact. Ask which fact activates the rule and why. Label the numerical rule invented for practice. |
| `sources-65.md:18`, `items.csv:680` | FIRM | key | **s05-P65-8.** The only required answer is establishing justice. The question supplies “justice,” and the same purpose has already been restored during the day's opening. The home opening explicitly supplies the entire answer. This is a repeated answer to the same question, not an application to a fresh example. | Retain the Preamble purpose required by section field 11. Present a new example of impartial treatment in a court and ask which Preamble purpose it illustrates and what detail supports the link. Require the connection in the key. |
| `sources-66.md:21,25,29`, `practice-key.md:14` | SOFT | content | The recruit asks about language requirements, but the student's rule mentions only unspecified additional requirements. The key accepts conditional enlistment, so the missing detail does not prevent the keyed answer. It does leave the recruit's particular question unanswered. | Either state the English requirement supported by [66U11](https://www.usa.gov/military-requirements), or change the notice to ask whether permanent residence guarantees acceptance. |
| `sources-64.md:33–37`, `items.csv:672` | SOFT | key | The partner prompt permits any marked date, while the example answer and look-for identify March alone. The general allowance for equivalent reasoning offers some protection, but the August case deserves an explicit alternative. | Include a dated residence and custody record supporting August as another acceptable example if the original partner format is retained. |

**Counts: 5 FIRM, 2 SOFT.**

**Data fixes for the lead:**

- `items.csv`, `s05-P66-5`, fields `answer`, `steps`, `samples`, and `wrongs.csv` for the same item, field `note`. Replace “Age blocks the Senate bid” with “At 28 the person cannot yet take the Senate oath. The minimum age for service is 30.” Retain the other six actions and the influence question.
- `items.csv`, `s05-P64-6`. Replace `stem`, `answer`, `steps` and `samples` with the fresh document comparison. Update its `wrongs.csv` row to distinguish the record's issue date from the event date.
- `items.csv`, `s05-P66-3`. Replace the trigger-only stem and answer with the rule application and reason. Update `steps`, `samples` and the corresponding `wrongs.csv` note. Retain error S.
- `items.csv`, `s05-P65-8`. Replace the stem with the new court example and require a supported link to establishing justice in `answer`, `steps` and `samples`. Update the corresponding `wrongs.csv` note.
- `sources.csv`. Add teaching references for days 64 and 65 to [8 CFR 335.2(b)](https://www.law.cornell.edu/cfr/text/8/335.2) for the ordinary background-check sequence and [8 CFR 337.9(a)](https://www.law.cornell.edu/cfr/text/8/337.9) for the effective oath date. Add a day 66 reference to [USAGov's explanation of voluntary military service](https://www.usa.gov/register-selective-service). The existing rows support investigation, the oath requirement and enlistment qualifications, but do not directly state all three distinctions.

**For the layer above:** None. The unit's ordinary citizenship cases and office-qualification goals can be preserved with the corrections above.

**For the layers below:** The days report identifies premature answers in the citizenship, constitutional and presidential-qualification practice, and repetition of modeled work in the independent chart.

**Checked / not checked:**

- Checked all section pieces, including the English and Spanish family question, practice guide, record, source sheets and exit cards. No drawing or figure code occurs in these questions.
- Checked the constitutional claims against [64U0, Constitution](https://www.archives.gov/founding-docs/constitution-transcript), [64U1, Bill of Rights](https://www.archives.gov/founding-docs/bill-of-rights-transcript) and [64U2, later amendments](https://www.archives.gov/founding-docs/amendments-11-27). Checked the assembly exclusions against [64U30, The Athenian Government](https://library.schreiner.edu/c.php?g=300183&p=2288254).
- Checked citizenship against [64U3, birth](https://www.law.cornell.edu/uscode/text/8/1401), [64U24, additional birth conditions](https://www.law.cornell.edu/uscode/text/8/1409), [64U4, child acquisition](https://www.law.cornell.edu/uscode/text/8/1431), [64U5, adult requirements](https://www.law.cornell.edu/uscode/text/8/1427), [64U6, language and civics](https://www.law.cornell.edu/uscode/text/8/1423), [64U7, examination](https://www.law.cornell.edu/uscode/text/8/1446), [64U8, oath](https://www.law.cornell.edu/uscode/text/8/1448), [64U9, naturalization](https://www.usa.gov/naturalization) and [64U40, communication aids](https://www.law.cornell.edu/cfr/text/6/15.60).
- Checked voting against [66U10](https://www.usa.gov/who-can-vote), [66U12](https://www.usa.gov/voting-laws) and [66U26](https://www.law.cornell.edu/uscode/text/18/611). Checked enlistment against [66U11](https://www.usa.gov/military-requirements) and [66U25](https://www.law.cornell.edu/uscode/text/10/504).
- Checked jury service against [66U13](https://www.law.cornell.edu/uscode/text/28/1866), [66U14](https://www.uscourts.gov/court-programs/jury-service/juror-qualifications-exemptions-and-excuses) and [66U33](https://www.uscourts.gov/court-programs/jury-service/types-juries). Checked taxes against [66U15](https://www.irs.gov/publications/p519) and [66U27](https://www.irs.gov/individuals/check-if-you-need-to-file-a-tax-return), and resident speech against [66U32, Bridges v. Wixon](https://www.law.cornell.edu/supremecourt/text/326/135).
- The plan labels its anticipated errors as predictions from memory. No factual finding here rests solely on memory.
- Mechanical checks, timing and handoffs were excluded by the assigned reader scope. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all ten pieces, the unit plan, the applicable course rules and ledger rows, and the surrounding handoffs. The section is not ready for final reading. The principal gaps are the shortened Athens repair, missing follow-up after unsuccessful repairs, and differences between the promised source work and the supplied materials. The three exit card questions match their section-plan and item rows.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u05-1.md:81` | FIRM | handoff | `s05.md:35` requires ten replacement work minutes for a missed Athens retrieval, with a modeled comparison followed by a fresh example. The section gives two minutes and then sends everyone to citizenship annotations. It supplies no fresh Athens versus US authority example. | Reserve ten minutes of the existing 15-minute part for affected students. Use two guided minutes and eight independent minutes applying the comparison to a fresh example and the first timeline entries. Keep the remaining five independent minutes. Supply the example, key and feedback step. |
| `u05-1.md:43-52,101,122` | FIRM | handoff | The repair table provides first destinations for A, H, B, I, S and T but no destination for students who miss those repairs again. `lessons.txt:26` requires a second place on a named day with minutes. The next timeline on day 66 is assigned from E65, so a student who still misses H on day 65 but passes E65 has no assigned follow-up. The same problem follows the day 67 repairs. | Add a follow-up route for each unresolved distinction, with a named later part, minutes, fresh task and feedback. Carry unresolved A/H into day 66 and unresolved B/I/S/T into day 68, explicitly separating these from the new exit groups. Preserve the single-retry limit within each day and specify what each returning student leaves out. |
| `u05-1.md:100,102,136`; `sources-65.md:11-22`; `practice-key.md:34-46` | FIRM | lost | The plan requires reading the relevant clauses aloud, written glosses and checking explanations against the clauses. The student sheet lists six questions and a citation. The private guide supplies six answer summaries, with directions to read only the matching line afterward. Neither piece supplies the clauses students are directed to use. This also loses the short-excerpt requirement in `frame.md:65-66`. | Supply the relevant short constitutional excerpts and plain-language glosses, organized by question. Identify when each extract is available for verification after the initial response. Give the corresponding paper and home directions and preserve the six original questions. |
| `u05-1.md:100-102` | FIRM | content | `s05.md:197` assigns day 65 five opening minutes, 25 for government questions, ten for comparing routes, five for discussion and five for the exit. The section assigns 17 + 8 to the government questions and 15 to independent route work. The separate five-minute discussion disappears. | Restore five identifiable discussion minutes. One allocation within the existing headings is 12 minutes of government practice and five of discussion in Together, ten minutes of route comparison and five of independent preparation for the remaining government questions in On your own, then eight minutes of paired government work. Preserve the required individual-work floor and make the day page agree. |
| `exit-64.md:9-17`; `exit-65.md:9-17`; `exit-66.md:9-17` | FIRM | handoff | The three masters have no name or owner-number line. Each day requires collecting named slips, returning them privately and giving an individual written cue. `lessons.txt:28,57` requires identification on returned papers. The blank-piece renderer prints these masters as supplied (`scripts/lesson.py:3722-3728`). | Add a name or private folder-number line to each master. Specify how the two half slips are imposed on one sheet for the single stack cut, and retain the full invented case on each copy. |
| `u05-1.md:29`; `s05.md:176` | SOFT | content | E65's section wording explicitly asks for both corrections, while the unit wording asks for correction of the account. The card and item row follow the section, and both unit and section keys require both corrections. The scored demand survives. | Retain the explicit two-part question and synchronize the unit's U3 wording at the next authorized unit-plan update. |

Counts: 5 FIRM, 1 SOFT

Data fixes for the lead:

- `materials.csv:149`, material `transfer sheet`, made day 63, change `used_days` from `63` to `63 64`. Add that the marked reflection remains in the private folder for day 64's opening.
- `materials.csv:173-175`, add the private owner identifier and two-per-sheet printing instruction to the exit card notes.
- Add the new Athens comparison and follow-up tasks to `items.csv` with matching `wrongs.csv` rows. Record the eventual repair destinations and minutes in the corresponding handback notes.
- `ledger.csv:766` attributes the Preamble to day 66. The Preamble work is on day 65. Split the entry so the Preamble is recorded on day 65 and the day 66 record names its actual constitutional readings.

For the layer above:

- `scope-and-sequence.md:132-135` folds day 65 into day 64 on the approximately 150-day calendar. `s05.md:197,201-203` supplies only separate full days. Neither the combined lesson nor an alternative destination for E64 feedback, E65 and its repair is specified. Supply a tested combined-day allocation and corresponding return schedule at unit level before representing that calendar as available. Preserve both exit goals and day 63's six-minute handoff.
- `days.csv:67` assigns the entire citizens' and non-citizens' rights-and-duties comparison to `s05-X66`. That item asks only about due process and enlistment. `items.csv:647,649` contain the wider comparison and role evidence. Change the `shows` mapping to include `s05-E2 s05-E4` alongside `s05-X66`, retaining the existing goal.
- `s05.md:28,149` still describes the preceding day and course defaults as unavailable. Both now exist. Refresh those factual statements when the unit plan is next opened.

For the layers below:

- Days 64 to 66 need the missing-slip arrangements, instructional contrasts and supports identified in the days report.
- The receiving day 67 needs separate, complete repair instructions for the distinctions promised by section 5.1. The planned enlistment comparison is particularly important.
- Day 74 correctly withdraws completed examples, and days 75 and 76 provide the assessment record and its return.

Checked / not checked:

- Checked all section pieces, including the bilingual note, private guide, record sheet, source sheets and exit masters.
- Checked all three day blocks against the unit plan, course defaults, relevant CSV rows, engine requirements, preceding day and following section.
- Both day-shape reports identified only day 151 in section 10.1, outside this read. `frame.py check` returned zero failures.
- The normal lesson check stopped because the sandbox provides no writable temporary directory. The scoped no-print check returned zero failures for all three days and ten pieces. The repository-wide no-print retry had not finished.
- Print dimensions and rendered pagination were not checked. Independent timing and question-quality judgments belong to the other readers. No outside factual claim or memory-based finding was used in this handoff review.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:5.1": {"courses/civics-government-and-civic-life/u05-1/exit-64.md": "d8d8952ba4984f31", "courses/civics-government-and-civic-life/u05-1/exit-65.md": "acb0425c3a90d96f", "courses/civics-government-and-civic-life/u05-1/exit-66.md": "e4bd767958ff1e16", "courses/civics-government-and-civic-life/u05-1/family.md": "785cedb8bde9cca2", "courses/civics-government-and-civic-life/u05-1/opener.md": "d05a1bfad67b7906", "courses/civics-government-and-civic-life/u05-1/practice-key.md": "d0a895ebba1f14d3", "courses/civics-government-and-civic-life/u05-1/record.md": "c64a2cfcbe4070f9", "courses/civics-government-and-civic-life/u05-1/sources-64.md": "7ee5fda6aa96d847", "courses/civics-government-and-civic-life/u05-1/sources-65.md": "8625af8ca2fa1475", "courses/civics-government-and-civic-life/u05-1/sources-66.md": "5086e97ad9310991", "docs/courses/civics-government-and-civic-life/u05-1.md": "02938c8f41373be9"}} -->
