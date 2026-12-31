STATUS: FAIL
Line: section civics-government-and-civic-life 6.3

## Reader: clock (its own verdict: pass)

I read the section plan, all 17 non-day pieces, the unit plan, the relevant course rules and the supporting data. The section can run with one adult and 30 students at the level of timing specified in the plan. Two preparation and scheduling details need clarification. The more detailed day pages introduce four timing faults that require correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u06-3.md:70-72 | SOFT | timing | The eight-minute preparation allowance works with copying equipment or existing spare sets. Making the reusable sets by hand is a separate job. Even one page per student would allow only 480 ÷ 30 = 16 seconds per handwritten page. The day 86 index alone contains about 248 words. | State that the reusable class sets must be prepared before the section begins, outside daily preparation, and that the eight-minute estimate assumes those sets already exist or copying equipment is available. |
| u06-3.md:72, opener.md:14 | SOFT | one-adult | Missing slips receive five supervised minutes before feedback, but the ordinary return occupies the first minute. A student arriving at the regular opening cannot finish a 300-second attempt before a return at 60 seconds. The separate supervised session mentioned on the days provides a possible route, but its relationship to feedback is unclear. | Specify a supervised makeup period before the relevant feedback session. Keep the missing student's feedback and worked correction covered until the attempt finishes. State that multiple students owing the same slip may work independently at the same sitting. |

Counts: 0 FIRM, 2 SOFT

Data fixes for the lead: none for the section plan.

For the layer above: none within this reader's scope.

For the layers below: Day 85's guided correction, day 87's reading handout and introduction, day 89's guided correction and day 89's short-path reasoning repair exceed their available minutes. See the days report.

Checked / not checked:

- Checked all five planned schedules, the five-minute repair allocations, printing and preparation, handbacks, the two research conference rounds, individual materials and the home arrangements.
- Checked the protected research days on the shorter-year route. No once-a-week route is specified.
- Checked the course shape with `python -X utf8 scripts/dayshape.py shape --course civics-government-and-civic-life`.
- Mechanical gates, independent question review, source verification and general handoff review belong to the other readers. No outside factual claims or memory-based findings were needed for this timing review.
- Timing estimates are desk estimates, not classroom observations.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all 17 non-day pieces, the unit plan, the relevant course rules and data rows, and the five day files. I checked the research choices, source passages, practice questions and exits against the evidence students receive. Five FIRM findings stand. The most consequential is that all three research briefs supply the question students are supposed to formulate independently.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| brief-a.md:10,16; brief-b.md:10,16; brief-c.md:10,16 | FIRM | key | `s06-P85-4` requires students to write their own comparison question. Each brief prints a complete, acceptable question immediately above “My question.” The questions are also the eventual report stems in items.csv:803-805. A student can copy one without learning to formulate a question. This defeats days.csv:86 and u06-3.md:91. | Give students an area description, case names and report requirements on day 85. Remove the complete interrogative from each research copy. Present the formal report question after students have independently recorded their own question and justification. Preserve the report requirements and case assignments. |
| u06-3.md:114,118; index.md:10-22 | FIRM | content | `s06-P86-4` asks students to record a passage for each source. The index supplies starting pages for the decisions and expressly directs readers to the reading sheet for the judge and passage. The plan withholds that sheet until day 87. A starting page identifies a decision but does not locate the selected majority or dissent passage. The same gap affects all three investigations. | Add the selected judges, opinion roles and passage page references to each judicial index entry, leaving the excerpts for day 87. Use the existing locators from opinions-a.md:12-20, opinions-b.md:14-24 and opinions-c.md:12-20. Identify the court as maker and its public explanatory purpose in the common introduction. |
| opinions-c.md:16-18; u06-3.md:137-138 | FIRM | key | The supplied context states that the Court overruled Gobitis. `s06-P87-6` asks students to establish whether there was express rejection, but the judicial quotation supplied below that statement concerns prescribed belief. The editorial sentence supplies the answer while the actual words establishing express overruling are absent. This defeats the distinction students must investigate under s06.md:237. | Remove the editorial conclusion from line 16. Include the operative language expressly overruling Gobitis from [Barnette, 319 U.S. 642](https://www.govinfo.gov/content/pkg/USREPORTS-319/pdf/USREPORTS-319-624.pdf#page=19) in Jackson's selection. Have students identify the words and explain what they do to the earlier decision. Keep the passage within the section's excerpt limit. |
| u06-3.md:45; exit-88.md:11-13 | FIRM | key | E88's key concludes that the refusal rules out uniform compliance. The decision merely protects expression. Nothing states that it requires these permits to be restored or that the third town refused one on a prohibited ground. A student can reasonably distinguish unequal practical outcomes from proven legal noncompliance. The invented record does not establish the stronger key claim in items.csv:796. | Make the decision expressly require restoration of permits revoked solely for the protected expression. State that all three towns had revoked the performers' permits on that ground and that the third still refuses restoration. Retain the mixed outcomes and the existing synthesis question. Align the plan's case description with that record. |
| extension.md:10-14; u06-3.md:95 | FIRM | content | The extension asks students to compare the public interests weighed in both cases. The Parrish summary identifies exploitation, but the Lochner summary supplies only the hours restriction and the contractual liberty the majority protected. The public interest offered to justify that restriction is missing. Students cannot complete the first side of the comparison from the card. | Add that New York defended the hours restriction as a health measure and that the majority found insufficient grounds for it as such. The [Lochner majority, 198 U.S. 58](https://www.govinfo.gov/content/pkg/USREPORTS-198/pdf/USREPORTS-198-45.pdf#page=14) supplies that reasoning. Keep the inquiry about why the justifications received different treatment. |
| u06-3.md:187 | SOFT | content | The shape note describes an unused remedy. E89 establishes continuing exclusions but says nothing about whether applicants used the appeal procedure. The actual exit key correctly leaves outcomes unknown. | Replace “an unused remedy” with “a new remedy whose use and outcomes are unknown.” |

**Counts: 5 FIRM, 1 SOFT**

**Data fixes for the lead:** None required if the E88 scenario is strengthened as specified and the other corrections are made in the pieces. Preserve the existing report stems and assessment criteria. The proposed E88 correction supplies the missing evidence for the existing key.

**For the layer above:** None. The unit plan permits all five corrections without changing the research goal, case assignments or assessment demands.

**For the layers below:** Days 86 to 89 have additional question and key faults detailed in the days report. The day 85 research question, day 86 passage access, day 87 express-overruling evidence and day 88 permit problem are counted here only.

**Checked / not checked:**

- Checked all three investigation routes against s06.md:62-66,77-81, the corresponding assessment rows and the teaching and reserved cases. Checked every exit version against the proposed answer and the student-facing record.
- Checked source rows 79V03, 79V11 and 79V12 against the [Bill of Rights](https://www.archives.gov/founding-docs/bill-of-rights-transcript), [Fourteenth Amendment](https://www.archives.gov/milestone-documents/14th-amendment) and [Dred Scott record](https://www.archives.gov/milestone-documents/dred-scott-v-sandford). The supplied chronology and citizenship background are supported.
- Checked rows 80V36, 85V37 and 86V25 against [Tinker](https://www.govinfo.gov/content/pkg/USREPORTS-393/pdf/USREPORTS-393-503.pdf), [Hazelwood](https://supreme.justia.com/cases/federal/us/484/260/) and the [student journalism panel account](https://www.archives.gov/news/articles/student-journalists-advocate-press-freedom). The selected opinions and account support the stated school-expression comparison and the panelists' objections.
- Checked rows 85V38, 82V39, 83V40 and 82V26 against [Plessy](https://www.govinfo.gov/content/pkg/USREPORTS-163/pdf/USREPORTS-163-537.pdf), [Brown](https://www.govinfo.gov/content/pkg/USREPORTS-347/pdf/USREPORTS-347-483.pdf), [Obergefell](https://www.govinfo.gov/content/pkg/USREPORTS-576/pdf/USREPORTS-576-644.pdf) and the [National Archives history of Brown](https://www.archives.gov/milestone-documents/brown-v-board-of-education). The Kansas reasoning, unanimity, resistance and marriage duties are supported.
- Checked rows 85V41, 85V42 and 86V27 against [Gobitis](https://www.govinfo.gov/content/pkg/USREPORTS-310/pdf/USREPORTS-310-586.pdf), [Barnette](https://www.govinfo.gov/content/pkg/USREPORTS-319/pdf/USREPORTS-319-624.pdf) and the [Gobitas family remembrance](https://www.jw.org/en/news/region/united-states/lillian-gobitas-klose-dies/). The spelling distinction, expulsion, lawsuit and judicial positions are supported.
- Checked rows 85V43 and 85V44 against [Lochner](https://www.govinfo.gov/content/pkg/USREPORTS-198/pdf/USREPORTS-198-45.pdf) and [West Coast Hotel v. Parrish](https://supreme.justia.com/cases/federal/us/300/379/). The recorded government PDF URLs for Hazelwood and Parrish were inaccessible through the web tool. I used the linked alternative opinion texts.
- No finding rests on memory. The plan labels its anticipated student errors as memory-derived predictions. No illustration or drawing code appears in the section pieces.
- Mechanical checks, timing and handoffs were outside this reader's narrowed assignment. No files were changed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all 18 accompanying pieces, the unit plan, the relevant course rules and data, and the receiving and sending pages. The research sequence carries the three investigations into drafting, but the repair sequence ends too early, the shorter calendar loses promised peer work, and the source and conference arrangements fall short of the unit plan. The section needs a fix round before final reading.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u06-3.md:55-66,114,137,160,181-182` | FIRM | handoff | The first repairs are present, but `lessons.txt:40,107` requires a named second attempt for a student who still misses. There is none for E85 N, E86 F or O, E87 J or E, E88 O, or E89 G. The later O and G groups take different exits. Only K has a separate follow-up question, P89-5. `handbacks.csv:140-142` stops with the preceding section's retries. | Continue the private retry routine through day 91. Reserve two minutes within individual work on days 87, 88, 89, 90 and 91 respectively. Supply fresh, letter-specific cases, a check after the attempt, the setup or checking step each replaces, and the corresponding short and home directions. Give one retry per writer and a written correction for a second persistent gap. Preserve P89-5 for K. |
| `u06-3.md:84,107,130,153` | FIRM | lost | `scope-and-sequence.md:134` explicitly keeps sharing with one partner in the 45-minute research lessons. Dropping Partners entirely on days 85–88 removes the only partner exchange on each of those days. Day 89 already has a pair exchange in Together. | Retain a two-minute exchange with one partner on days 85–88. Drop the three-minute second comparison and identify two minutes of setup or repeated modeling to remove on each day. Update `drop_first` and the corresponding shorter-day directions together. Preserve the individual checks and repairs. |
| `u06-3.md:114,118`; `opener.md:10`; `index.md:10-26` | FIRM | lost | `s06.md:98,236` requires selection from printed opinions and contextual accounts on day 86. The opener supplies opinion sheets only on day 87. The index supplies case titles and starting pages, with the judge and passage explicitly left to the reading sheet. P86-4 nevertheless requests each maker and passage. | Supply the selected judicial sheet on day 86 alongside the index, using it for locating and recording passages. Retain it for the full comparison on day 87. Revise the distribution, print, materials and home instructions together. |
| `u06-3.md:160,181` | FIRM | lost | `s06.md:238` promises that teacher conferences test each inferential link. The section calls for three evidence links but specifies checking one per writer. The remaining conferences on day 89 test the reply without completing the other link checks. | Have writers prepare three compact evidence-and-reason entries before conferencing. Check all three against the claim during each writer's conference across days 88 and 89, retaining the objection check on day 89. Record which links still need a correction. |
| `u06-3.md:41`; `items.csv:795,956-961` | SOFT | other | The plan and day row give all three area codes for day 87, while the common exit key prints only MA.8.T5.6a, and the practice rows pair that code with `research`. The student task remains common across the three investigations. | Identify the common protest exit as the expression example in the section plan, distinguish it from the three area-specific grid tasks, and align the practice part labels with `parts.csv:41-44`. |
| `u06-3.md:49,187` | SOFT | content | The final shape calls the remedy unused. The exit only establishes continuing exclusion. It supplies no information about whether anyone used the appeal. | Replace “an unused remedy” with “a new remedy whose results are unknown.” |

**Counts:** 4 FIRM, 2 SOFT.

**Data fixes for the lead:**

- Add `handbacks.csv` rows with `where=own`, `minutes=2` for `86→87 E85 retry N`, `87→88 E86 retry F/O`, `88→89 E87 retry J/E`, `89→90 E88 retry O` and `90→91 E89 retry G`. Use separate alternative rows for each letter, following rows 141–142. Name the new item and displaced step in each note. Add the corresponding practice, wrong-answer and ledger rows.
- In `materials.csv:247`, change Judicial readings `made_day` to `86` and `used_days` to `86 87 88 89 90 91 92 93`. Add the private follow-up material and its actual use days.
- For `items.csv:956-961`, use the appropriate registered code and part for the common research practice or the selected investigation. Keep the observed student demands intact.

**For the layer above:** none. The scope and sequence and unit plan supply the requirements needed to resolve these findings.

**For the layers below:** Carry the revised retry, shortened-calendar, judicial-sheet and conference arrangements into the relevant days, including the receiving pages in section 6.4. Additional day-specific findings follow.

**Checked / not checked:**

- Checked the section's day blocks, materials, all seven exit cards, three report briefs, source index, reading sheets, grid, extension, and the handoffs through days 90–93.
- Verified the day 84 chart returns for revision on day 93 and missing investigation areas have neutral accounts there.
- Both day-shape reports returned no finding for section 6.3. Their only reported engine discrepancy was outside scope, day 151.
- `lesson.py check` stopped because no temporary directory was writable. `frame.py check civics-government-and-civic-life` passed with zero failures. In-memory lesson and piece checks found no local FAIL.
- This was the assigned promises read. Independent timing, blind solving, outside factual verification and rendered print inspection were not performed. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:6.3": {"courses/civics-government-and-civic-life/u06-3/brief-a.md": "bdd6cc743e59d0ed", "courses/civics-government-and-civic-life/u06-3/brief-b.md": "b7499d53040e1a25", "courses/civics-government-and-civic-life/u06-3/brief-c.md": "a847ad86796aa610", "courses/civics-government-and-civic-life/u06-3/exit-85a.md": "4510c4b151535e84", "courses/civics-government-and-civic-life/u06-3/exit-85b.md": "208fb4949d8c8c96", "courses/civics-government-and-civic-life/u06-3/exit-85c.md": "47371d11fe2b3ea1", "courses/civics-government-and-civic-life/u06-3/exit-86.md": "f63f5eeca622eebc", "courses/civics-government-and-civic-life/u06-3/exit-87.md": "a04185b50ed369e6", "courses/civics-government-and-civic-life/u06-3/exit-88.md": "9e2d1dd44026ed5a", "courses/civics-government-and-civic-life/u06-3/exit-89.md": "c26222452de8d8e3", "courses/civics-government-and-civic-life/u06-3/extension.md": "09ae6093d08eee21", "courses/civics-government-and-civic-life/u06-3/guide.md": "9b8bf2eb500d684e", "courses/civics-government-and-civic-life/u06-3/index.md": "4a6edd6112a9391c", "courses/civics-government-and-civic-life/u06-3/notes.md": "3ebdb6c7a0c0d388", "courses/civics-government-and-civic-life/u06-3/opener.md": "3a7e07b26ca59319", "courses/civics-government-and-civic-life/u06-3/opinions-a.md": "7efcdc5dbca9c0fd", "courses/civics-government-and-civic-life/u06-3/opinions-b.md": "bc23915717f47a15", "courses/civics-government-and-civic-life/u06-3/opinions-c.md": "c5afebd6ff8170a9", "docs/courses/civics-government-and-civic-life/u06-3.md": "5a267a29da4fa51b"}} -->
