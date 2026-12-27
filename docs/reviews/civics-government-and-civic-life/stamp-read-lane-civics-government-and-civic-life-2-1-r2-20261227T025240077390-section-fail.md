STATUS: FAIL  
Line: section civics-government-and-civic-life 2.1

I read the complete section plan, all ten non-day pieces, the unit plan, the relevant course rules and the associated data rows. The section establishes a coherent investigation and protects the reserved assessment passages. One FIRM remains. The planned repair for error Z loses the fresh account required by the unit plan. The section needs a fix before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-1.md:64, sources-19.md:11-21 | FIRM | lost | Unit plan s02.md:118 requires students to explain a social harm of slavery from a **fresh account** for error Z. The section substitutes another credited detail. The supplied account of separation from parents is already read and explained before the repair at d019.md:37-39. No other supplied account establishes a different social harm for students to explain independently. | Reserve a short, separately attributed account of the lack of legal recognition for marriages between enslaved people, supported by existing source 2S27. After the initial contrast, read the reserved account and ask students to explain what protection a family lacked. Give the response its own practice row and check it before moving on. |
| readiness.md:10-14 | SOFT | handoff | The routing instructions are ordinary body text in a `piece: check` file. The key generator at scripts/lesson.py:3816 reads the `## Teacher` section, which is absent. The day pages independently preserve the routing, so the classroom sequence remains possible. | Insert `## Teacher` immediately before the guidance at line 12. Keep the day 15 readiness half as the administration copy. |
| opener.md:8-14 | SOFT | other | LESSON-DAY.md:32-35 describes an opener with the adult explanation, rationale, error register and supplies. This opener gives the question and participation safeguards but leaves the teacher to reconstruct the other information across four pages. | Add a short teacher explanation of justification versus government versus outcome, the reasons for using the causal strip and source markings, the principal misconceptions, and the reusable supplies. |
| review-18.md:15 | SOFT | content | The printed question omits the standing-army context present in `s02-P18-7` at items.csv:117. The preceding sentence supplies the context, so the question remains understandable. | Replace the typed question with `[[s02-P18-7]]` and retain the response blank. Use the corresponding row reference for the day 17 flap too. |
| u02-1.md:176 | SOFT | other | The production list still calls for checking several sources and preparing the bilingual note, although the section now contains the note and checked source records. | Update field 11 to distinguish completed production from outstanding work. Retain the outstanding fresh account for error Z until supplied. |

Counts: 1 FIRM, 4 SOFT

Data fixes for the lead:

- `errors.csv`, stretch 2, letter Z, `if_many` → `Explain one social harm from a fresh account of family life under slavery.`
- Add `items.csv` row `s02-P19-8`, stretch `2`, unit `2.1`, day `19`, check `practice`, n `8`, code `D2.Civ.8.6-8`, part `influence`, judged `teacher`, skill `ss8-declaration`. Use the existing source `2S27`. Suggested stem: “Historical account, paraphrased. Enslaved couples could marry, but the law did not recognize their marriages. What protection did their families lack? Explain one consequence.” Require the missing legal recognition and a supported consequence. Accept equivalent explanations.
- Add the corresponding `wrongs.csv` row for `s02-P19-8`, error `Z`, shown `The only restriction concerned voting.` Add a `ledger.csv` entry identifying the new credited account and its repair use.
- Keep the additional account on the teacher's oral repair path so it does not add another printed item or expose the recheck before the contrast.

For the layer above:

- `days.csv:18-19`, days 17 and 18, and the corresponding unit-plan day list at s02.md:184-185, describe the judges-dependent and standing-armies grievances as reserved for the exits. The actual scored questions in s02.md:206-207 and `s02-X17` and `s02-X18` use court establishment and large districts. Clarify the two notes to say `Reserve the judges-dependent grievance for unscored review after collecting exit 17. Reserve court establishment for the scored exit.` and `Reserve the standing-armies-without-consent grievance for unscored review after collecting exit 18. Reserve the large-districts grievance for the scored exit.` Preserve the current assessment demands.
- `s02.md:38` uses an earlier wording of N1. Synchronize its item text with `items.csv:25` and the day 15 administration copy. The diagnostic demand is unchanged.

For the layers below:

- Day 17 must explicitly receive the misplaced-start-year group.
- Day 18 needs the fresh natural-rights repair promised for error Q.
- Day 19 needs the fresh social-harm repair above and an accurate instruction for comparing the draft with the final document.

Checked / not checked:

- Read `lessons.txt` first, then checked the required engine, lesson, unit-plan, repository, frame, sequence and course-default rules. Checked the relevant items, errors, wrongs, handbacks, materials, ledger, source, source-map, parts and hard-to-see rows.
- Both `dayshape.py` reports found no fault in section 2.1. Their sole reported exception was unit 10, day 151. `frame.py check civics-government-and-civic-life` and the additional kit 21 check returned zero failures.
- The requested lesson check stopped at the sandbox's unavailable temporary directory. Its nonprinting rerun returned zero failures for all four days before the review concluded. Direct read-only calls to the same day and piece checks, including the additional gates, returned no failures for any of the fourteen files. Printed pagination and slip fit remain unverified.
- The record's five component counts total 42. At 15 seconds per decision, 30 × 42 × 15 seconds = 315 minutes, matching the three 105-minute marking blocks.
- Verified the historical claims against the [Declaration transcript](https://www.archives.gov/founding-docs/declaration-transcript), [Jefferson rough draft](https://www.loc.gov/exhibits/declara/ruffdrft.html), [Treaty of Paris](https://www.archives.gov/milestone-documents/treaty-of-paris), [Oneida Indian Nation account](https://www.oneidaindiannation.org/about-us), [Douglass address excerpt](https://www.loc.gov/exhibits/creating-the-united-states/declaration-legacy.html), [American Revolution](https://www.americanyawp.com/text/05-the-american-revolution/), [Colonial Society](https://www.americanyawp.com/text/04-colonial-society/) and [New Jersey voting history](https://www.amrevmuseum.org/virtualexhibits/when-women-lost-the-vote-a-revolutionary-story). The [recorded petition PDF](https://csac.history.wisc.edu/wp-content/uploads/sites/1026/2025/06/8-PS-Prince-Hall-Petition-13-Jan-1777.pdf) exposed insufficient readable text. Confirmed the petition's substance through the [National Constitution Center transcript](https://constitutioncenter.org/the-constitution/historic-document-library/detail/prince-hall-petition-to-the-massachusetts-legislature).
- No historical verdict rests on memory. The predicted student misconceptions remain the plan writers' stated predictions. Classroom running times are estimates. This was neither a classroom trial nor the separate sensitivity read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:civics-government-and-civic-life:2.1": {"courses/civics-government-and-civic-life/u02-1/family.md": "eb9509492e2093ac", "courses/civics-government-and-civic-life/u02-1/opener.md": "3acbcefbcd795783", "courses/civics-government-and-civic-life/u02-1/readiness.md": "3a8ae192ff2f760e", "courses/civics-government-and-civic-life/u02-1/record.md": "56be6be1f6743f1d", "courses/civics-government-and-civic-life/u02-1/review-17.md": "4c356f415e149270", "courses/civics-government-and-civic-life/u02-1/review-18.md": "7866d9715787136b", "courses/civics-government-and-civic-life/u02-1/sources-16.md": "c135be3fb7f17d9e", "courses/civics-government-and-civic-life/u02-1/sources-17.md": "e6c8a8c2b9b23ae5", "courses/civics-government-and-civic-life/u02-1/sources-18.md": "c302fb17d4d55aa3", "courses/civics-government-and-civic-life/u02-1/sources-19.md": "47e127ac9aab5870", "docs/courses/civics-government-and-civic-life/u02-1.md": "bef9004ecdb18ab7"}} -->
