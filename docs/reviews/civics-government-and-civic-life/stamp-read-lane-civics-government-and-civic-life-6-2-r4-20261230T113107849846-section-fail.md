STATUS: FAIL
Line: section civics-government-and-civic-life 6.2

## Reader: clock (its own verdict: fail)

I read the section plan, all ten non-day pieces, the unit plan, the relevant course rules and data rows, and the earlier materials used for repairs. The four schedules add up on paper. Two timing faults prevent a pass on both classroom schedules. The home schedules fit their 40 minutes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-2.md:79, d081.md:31 | FIRM | one-adult | Day 81 gives the teacher 30 × 5 = 150 seconds to read labels and reasons. Everyone else points to the supporting wording in a 22-word prompt they have already answered. Even allowing 30 seconds to locate and point to the invitation leaves 120 seconds without work. This breaks lessons.txt 25 and 63. | Keep the scan. Have writers underline the invitation, rewrite the notice to impose a duty, then explain how the changed wording changes their classification. Use the existing notebook and verify both versions during the closing cue. |
| u06-2.md:80,147, d081.md:41, d084.md:41-43 | FIRM | timing | The scans budget one glance for multiple things the teacher must distinguish. Day 81 requires two grounds and the age threshold. At three seconds per mark, 30 × 3 × 3 = 270 seconds. The block takes 270 + 60 + 270 + 90 = 690 seconds against 600. Day 84's first scan covers the letter, but the correction also depends on detecting missing links. Checking the letter and evidence link separately takes 30 × 2 × 3 = 180 seconds. Even allowing only ten rechecks at six seconds each, the block takes 150 + 60 + 180 + 30 + 60 + 180 = 660 seconds against 600. The day page's direction to recheck each B arrow is tighter still. | On day 81 use 150 seconds for reading and modeling, 60 for entries, 270 for scanning and 120 for correction and recheck. During the scan have writers annotate both bands with demands, dates and supporting words. On day 84 use 150 for modeling, 60 for marking, 180 for scanning, 30 for correction, 60 for rechecking up to ten misses and 120 for paired comparison. For many misses, guide everyone through checking both marks against the text. Update both day pages. |
| u06-2.md:63, opener.md:14 | SOFT | timing | Five supervised makeup minutes are promised before feedback, but the ordinary opening already uses all 300 seconds. A makeup within that opening would consume 300 + 300 = 600 seconds. The separate school makeup allowance can work, but its placement is unclear. | Specify that the supervised makeup is a separate school sitting before the student's feedback. Keep that student's marked work covered until completion. State where the teacher supervises it. |
| materials.csv:241-244,264, d081.md:14 through d084.md:14 | SOFT | other | All four materials headers require a board and private answer key. Neither has a materials row covering days 81 through 84. The keys are generated from existing item rows, and the board is ordinary classroom equipment, so neither omission establishes that the lessons cannot run. | Add the two room-level rows below. Use the generated day keys and reuse the classroom board. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead:

Add these rows to `data/plans/civics-government-and-civic-life/materials.csv`, in its existing column order.

```csv
room board,81,81 82 83 84,room,room,Display one prompt at a time and clear before each exit.,no
Rights daily answer keys,81,81 82 83 84,teacher folder,room,Use the generated private day keys for days 81 through 84. Keep answers covered until attempts.,no
```

For the layer above: none

For the layers below: The two section FIRMs recur on the named day pages. Days 83 and 84 also leave insufficient independent work during small-group repairs. Days 82 and 83 underestimate single-mark scan time.

Checked / not checked:

- Checked all four 50-minute schedules, 45-minute cuts, 40-minute home routes, repair branches, retry substitutions, seated partner turns, paper distribution, collection and marking.
- Checked the listed readings, exit masters, saved diagrams, timeline, readiness sheet and both private guides. All 61 dependency references across the four day headers resolve to existing files.
- Checked the course shape with `dayshape.py shape`. The course meets daily. The shortened-year route retains all four days.
- Mechanical reports, question quality, legal-source verification and cross-page promises were assigned to the other readers. No outside sources or remembered factual claims were needed for this timing review.
- Timing estimates are desk estimates under the brief's stated assumptions. No classroom trial or rendered-page inspection was performed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all ten non-day pieces, the unit plan, the relevant course rules and ledger rows, and the questions and keys used on days 81 through 84. The four exits use fresh situations. Two faults stand in the section materials. The day 82 reading makes a distinction its designated source passage does not establish, and the day 83 exit requires an explanation of enactment that its question does not explicitly request.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `sources-82.md:22-24`, `sources.csv:235` | FIRM | content | The reading attributes the Title II and Title VII distinctions to `82V20`, which expressly limits use to the historical introduction. The [National Archives introduction](https://www.archives.gov/milestone-documents/civil-rights-act) describes restaurant segregation and employment discrimination, but never identifies Title II. Its discussion of Title VII lists protections enforced by the commission today, including grounds added after 1964. The statutory transcript establishes the distinction, but `s06.md:74` reserves the operative provisions for assessment. This breaks lessons.txt point 13 and the named-passage restriction. | Retain the accurate distinction. Add teaching references for [Title II coverage](https://www.justice.gov/crt/title-ii-civil-rights-act-public-accommodations) and the [original Title VII protections](https://www.eeoc.gov/youth/timeline-important-eeoc-events). Credit those accounts under the reading. Keep the reserved excerpts out of instruction. |
| `u06-2.md:37`, `exit-83.md:13-15`, `items.csv:789` | FIRM | key | E83 asks for the maker and legal job of each result. A student can correctly identify Congress's accessible-ballot statute and the court's constitutional invalidation of the licensing rule, satisfying `s06.md:201`, yet miss the separate required explanation that the signature completed enactment. The card gives the signature as a fact but does not ask what it accomplished. This breaks lessons.txt points 41 and 57. | Change the question to “Distinguish the maker and legal job of each result. Explain how the bill became law in this case.” Keep the signature criterion and the fresh cases. Synchronize the plan, card and item stem. |
| `sources-82.md:14-16`, `items.csv:880` | SOFT | content | The account compresses the boycott's evolving demands into its eventual objective. The [initial resolution](https://kinginstitute.stanford.edu/king-papers/documents/commissioners-city-montgomery) sought fairer seating while retaining separate starting points. [King's subsequent account](https://kinginstitute.stanford.edu/king-papers/documents/joffre-stewart) confirms the later demand for complete desegregation. The eventual objective is accurate, but the question leaves the period of the demand unclear. | Write “Black residents boycotted Montgomery buses. Organizers first sought fairer seating and later demanded desegregation.” Ask what riders **eventually** demanded. Accept a correctly explained account of the change. Add the two dated accounts to the source ledger if this distinction is taught. |
| `sources-84.md:18-20`, `sources.csv:234` | SOFT | content | C credits Congress's enacted law, while the day 84 teaching row `79V19` identifies the Archives historical introduction. That introduction supports the summary, but the credit obscures which passage supplied it. The distinction matters when students compare the grounds for knowing in A, B and C. | Identify the nonreserved enforcement provision used for C in a teaching row, such as section 6 of the [1965 Act](https://www.archives.gov/milestone-documents/voting-rights-act), and retain the congressional credit. Keep section 2 reserved. |

Counts: 2 FIRM, 2 SOFT

**Data fixes for the lead:**

- `sources.csv` add `82V-TII` and `82V-TVII`, both `days=82`, `use=teach`, `rights=paraphrase only`, with the Justice Department and employment commission links above. Use the coverage discussion and 1964 entry respectively. Preserve `94V32` as reserved.
- `items.csv` `s06-X83`, replace `stem` with “Use exit card 83. Distinguish the maker and legal job of each result. Explain how the bill became law in this case.” Retain the existing answer and required steps.
- For the optional Montgomery clarification, add the two linked participant records and revise `s06-P82-4` part (a) to “What did Montgomery riders do and eventually demand?” Retain the fare-pressure and court-outcome requirements.
- For C, add `84V-ENFORCE`, `days=84`, `use=teach`, public-domain enacted text, Voting Rights Act of 1965 section 6, using the Archives transcript above. Preserve `94V33` as reserved.

**For the layer above:** none. The unit's assessment boundaries permit these corrections.

**For the layers below:** The day 81 second partner question repeats an answer just supplied. Day 84's independent registration explanation can reproduce the saved day 82 answer and the guided link. See the days report for the separate findings.

**Checked / not checked:**

- Checked all exit stems, invented cases, answer requirements, wrong-answer rows, source sheets, private retry questions and credits against the unit's goals and reserved material.
- Verified voting history against the [constitutional amendments](https://www.archives.gov/founding-docs/amendments-11-27), [suffrage history](https://www.archives.gov/exhibits/featured-documents/amendment-19), [Black women's organizing](https://www.nps.gov/articles/black-women-and-the-fight-for-voting-rights.htm) and [youth voting campaign](https://prologue.blogs.archives.gov/2013/11/13/records-of-rights-vote-old-enough-to-fight-old-enough-to-vote/).
- Verified movement evidence against the [Montgomery history](https://www.nps.gov/articles/montgomery-bus-boycott.htm), [Birmingham history](https://www.nps.gov/articles/ag-gaston-motel-birmingham-civil-rights-monument.htm), [SNCC voting history](https://snccdigital.org/resources/themes/voting-rights/), [Voting Rights Act history](https://www.archives.gov/milestone-documents/voting-rights-act) and [Selma chronology](https://www.archives.gov/legislative/features/voting-rights-1965).
- Verified the legal and disability material against [Brown](https://www.govinfo.gov/content/pkg/USREPORTS-347/pdf/USREPORTS-347-483.pdf), [the 504 protest and Cone's account](https://www.nps.gov/articles/000/504-protest-disability-community-and-civil-rights.htm), [disability organizing in 1990](https://www.nps.gov/articles/disabilityhistoryrightsmovement.htm), [federal disability guidance](https://www.ada.gov/topics/intro-to-ada/) and [Obergefell](https://www.govinfo.gov/content/pkg/USREPORTS-576/pdf/USREPORTS-576-644.pdf).
- No question depends on a drawing. The printed chart and timeline contain blank response fields.
- Mechanical checks, timing, handoffs and independent verification of the opener's teacher-only current-law updates were outside this reader's assignment. No factual finding rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all ten pieces, the unit plan, relevant course rules and ledger rows, and traced the promises into days 81 through 84 and the adjoining sections. Two FIRM findings remain. The day 83 assessment differs materially from the unit's specified assessment, and the day 84 practice record lacks the evidence needed for its promised contrast with continuing disagreement.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-2.md:37-39`, `exit-83.md:13-15`, `items.csv:789` | FIRM | content | `s06.md:201` specifies an enacted ballot statute and a court ruling about barber licensing, with credit for distinguishing the makers and legal jobs. The section replaces the latter with piano tuner licensing and makes explaining the President's signature an additional requirement for full credit. The unit's own answer can therefore miss a required component of the section key. `ledger.csv:952,2034` retains both versions. | Reconcile E83 with the unit's barber licensing case throughout the section plan, card, item and ledger. Preserve the statute-versus-constitutional-holding distinction. Refer the additional signature requirement to the lead before changing what earns full credit. |
| `u06-2.md:55,148,157`, `sources-84.md:14-20` | FIRM | lost | `s06.md:119,234` and `errors.csv:116` require comparing dated evidence of change with continued disagreement. The chart's records show resistance before the 1965 enactment and then the enactment itself. `items.csv:895` and `d084.md:51` explicitly acknowledge the absence of later evidence. Students can establish uncertainty about agreement, but cannot document continuing disagreement with the new law as promised. | Add a short, credited record of opposition after enactment to the chart reading. For example, South Carolina sought to prevent enforcement of provisions of the Act, documented in [South Carolina v. Katzenbach, 1966, opinion page 307](https://www.govinfo.gov/content/pkg/USREPORTS-383/pdf/USREPORTS-383-301.pdf#page=7). Have students distinguish that documented opposition from unknown private beliefs. Update the chart directions, P84-5, its key and both teaching routes together. |
| `u06-2.md:57`, `retries.md:26-40` | SOFT | handoff | The section and `handbacks.csv:140-142` specify the exact two-minute substitutions on days 85 and 86. The receiving plan `u06-3.md:91,114` gives the relevant work blocks but does not identify either substitution. The private guide supplies the missing directions. | Carry the two substitutions explicitly into the receiving day pages when written, including the single-retry priority for I over D. |
| `items.csv:938-942`, `retries.md:14-38` | SOFT | handoff | All five private retry rows have day 84 and the generic instruction to check in class. Their actual administration spans days 83 through 86. The guide and handback rows resolve the ambiguity, but the item rows alone do not distinguish reserved retries from ordinary day 84 practice. | Keep the stable IDs. Replace the generic `practice` descriptions with the actual administration day, triggering exit, error letter and private-use restriction, following the precedent at `items.csv:929-931`. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead:

- `ledger.csv:952,2034` and `items.csv:789`, reconcile E83 as described above. Keep `wrongs.csv:791` and the corresponding printed key synchronized with the final decision.
- Add a checked day 84 `teach` source row for the proposed post-enactment record, with public-domain rights for the original judicial opinion. Update `s06-P84-5` (`items.csv:895`), its wrong-answer explanation (`wrongs.csv:926`) and the day 84 evidence entry (`ledger.csv:947`) to distinguish documented opposition from unknown individual beliefs.
- `items.csv:938-942`, specify respectively E81 B on day 83, E82 D on day 84, E83 C on day 85, E84 I on day 86 and E84 D on day 86. The last two are alternatives for an individual student.

For the layer above:

- Resolve whether presidential completion of enactment is required evidence for E83. `s06.md:95,201` identifies maker and legal job as the assessed distinction. The section's current full-credit requirement adds the signature. A lower-layer fix should preserve the intended assessment demand.
- Correct the evidence trace in `days.csv:84`. It attributes the entire day 83 ADA and marriage goal to `s06-X83`, whose two invented actions require neither historical protection. `s06-E12` supplies the ADA coverage evidence and `s06-E2b` supplies the marriage evidence for students choosing that report area. Retain the daily legal-authority distinction and identify evidence of the historical goal that applies to every student. `data/plans/README.md:64-76` requires an asserted evidence link to represent what the item actually asks.

For the layers below:

- Carry the corrected day 84 contrast into `d084.md:49-51,77-78` and its associated practice key. The day-level observations below are counted separately only where they originate on a day page.

Checked / not checked:

- Checked all four planned day blocks, question references, paper transfers, error letters, retry priorities, calendar cuts, source and organizer dependencies, and the return of the chart on day 93.
- Both verbose `dayshape.py` reports found no fault in section 6.2. The only reported plan exception was day 151 in section 10.1.
- `frame.py check civics-government-and-civic-life` returned zero failures.
- The full filtered `lesson.py check` stopped because the sandbox supplied no writable temporary directory. The equivalent course-scoped check with print rendering disabled returned zero failures for all four days and ten pieces.
- Verified the background date requested at `s06.md:25` against the [Supreme Court docket for Davis v. Ermold](https://www.supremecourt.gov/docket/docketfiles/html/public/25-125.html). The petition was denied November 10, 2025.
- The proposed opposition record was checked against the linked judicial opinion. No finding rests on memory. Independent blind solving, full historical source validation, classroom timing and rendered print inspection were outside this assigned read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:6.2": {"courses/civics-government-and-civic-life/u06-2/exit-81.md": "5a80c6a73ed92fb6", "courses/civics-government-and-civic-life/u06-2/exit-82.md": "4f9a21011ed0f8af", "courses/civics-government-and-civic-life/u06-2/exit-83.md": "17c097bd14581f27", "courses/civics-government-and-civic-life/u06-2/exit-84.md": "1e4fe3b92a4955db", "courses/civics-government-and-civic-life/u06-2/opener.md": "e551922d5181d619", "courses/civics-government-and-civic-life/u06-2/retries.md": "e952cb18f4102c9b", "courses/civics-government-and-civic-life/u06-2/sources-81.md": "b17afe3092d88b12", "courses/civics-government-and-civic-life/u06-2/sources-82.md": "fc6480a4d3b7ec1d", "courses/civics-government-and-civic-life/u06-2/sources-83.md": "64fcf242bbc0c443", "courses/civics-government-and-civic-life/u06-2/sources-84.md": "4d5add87bdc78b1a", "docs/courses/civics-government-and-civic-life/u06-2.md": "110658524c72690e"}} -->
