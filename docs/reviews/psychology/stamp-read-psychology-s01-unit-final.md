STATUS: FAIL
Line: unit psychology 1

I read docs/courses/psychology/s01.md in full, with its facts from data (plan_facts.py), and checked it against the psychology frame (unit 1 row, Seams, Models carried, Cross-subject, safety and research-ethics notes), the scope and sequence (unit 1 section, readiness table, writing thread, course-level checks), days.csv days 1 to 14, and the progression rows psy-science-of-mind, psy-research-methods and psy-data-analysis, with one hop to us1-news-reading, us1-research-inquiry and us1-argument-writing. I also read the context: STANDARD.md, the social studies lens, APPROACH-SOCIAL-STUDIES.md, UNIT-PLAN.md, DEFAULTS.md, the AGENTS.md read bullets and the APA22 lines. The plan is sound and agrees with the layers above. Its day span, kinds, codes, assessed days, retrieval days, readiness handoff, seams and safety controls all match. The day list matches days.csv word for word. Every teaching day has a transfer exit. Both assessment parts fit their 50 minutes. The facts I checked hold: the replication-project figures, Oppezzo and Schwartz, the 2026 walking review, Urry and colleagues' word counts, standard deviations and sample, and the arithmetic of every invented data set. I found one FIRM. The plan's copy of unit 2's readiness key for item 5 (bio-sources-of-variation) had drifted from the key in that check's home, s02.md field 4, so a teacher marking from s01 would mark a right answer wrong. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/psychology/s01.md:76 | FIRM | contradiction (same layer) | The handoff readiness key for bio-sources-of-variation reads only "A mutation passed to offspring." s02.md field 4, the home of that check, also accepts a variant brought in by outside pollen. The two plans mark the same answer differently. | Append "Also accept an existing variant introduced by pollen from outside the family." (done) |
| docs/courses/psychology/s01.md:132 | SOFT | item gives away its answer | The S2 stem names the three kinds of support the student is asked to classify ("appeal to intuition, authority and its escape from contradictory evidence"). | Ask "What supports A's claim, and could any result count against it? What makes C different?" |
| docs/courses/psychology/s01.md:51 | SOFT | readiness item gives away its answer | The center-spread item says the other set has "a larger standard deviation", then asks which set has more spread. | Give two small sets with the same mean and ask which spreads more. |
| docs/courses/psychology/s01.md:209 | SOFT | marking time | Five minutes to score a sitting of about 25 components, including an argument, is optimistic. | Budget about 8 minutes a paper (240 minutes for 30). |
| docs/courses/psychology/s01.md:62-63, U6 day 7 | SOFT | tight minutes | Day 7's 8-minute opening holds two retrieval prompts, one of them drawing a histogram and a box plot, before a full teaching day. | Move the significance prompt into the model minutes, or pre-draw the axes. |
| docs/courses/psychology/s01.md:63 | SOFT | plausibility | A 0.2-point gain among 20,000 readers meets a significance cutoff only at a very low base rate, and the prompt gives no rate. | Add "a rare outcome (about 1 in 1,000 readers)" or raise the sample. |
| docs/courses/psychology/s01.md:225 | SOFT | tools field | "Tools: None", though the frame names three unit 1 tools (claim sorter, study-design planner, study-graph reader). They are used as print with their jobs in U5, but have no mark or verdict, and the course has no TOOL-ASKS.md. This is the course-wide pattern. | Name each as "(light), print, job", or leave it to the lead's course decision. |
| docs/courses/psychology/s01.md:243 | SOFT | wording | Calkins founded her Wellesley laboratory (1891) before the Harvard refusal (1895), so "subsequent laboratory work" misorders the events. | Say "and her laboratory work". |
| docs/courses/psychology/s01.md:231-235 | SOFT | field shape | Field 9 holds the full English and Spanish notes rather than a one- or two-sentence summary (UNIT-PLAN field 9). | Keep the notes for family.md and summarize here. |

Counts: 1 FIRM, 8 SOFT.

For the layer above: none.
For the layers below:
- data/plans/psychology/ has no sources.csv. APPROACH-SOCIAL-STUDIES puts every source's rights, difficulty and reason there, so field 10's sources need rows when the data is built.
- scripts/plan_facts.py renders every APA22 code as "code not found": it does not read data/standards/apa-hs-psych-2022.txt, where the codes exist. This is a tooling gap, not a plan fault.
- No section plan exists yet (one-section unit, merged document).

Checked:
- Header counts, weeks and kinds against days.csv. The day list is word for word (scripted comparison).
- All 18 owned codes against the frame and the progression, with their parts by verb, and owner 1.1.
- The compelling question, the supporting questions with their days, the closing answer from unseen sources (day 13, S10) and the held-back packet labeled A to E.
- Grade 11 start-of-year check on day 1 and grade 12 retrieval on days 2, 5, 7 and 10, as the scope table and frame Seams and Cross-subject set them. The unit 2 handoff check on day 14, with stations on days 16 and 21.
- Proposal drafted on day 11, given written feedback, revised and scored on day 12 (no same-day scoring). The sitting on day 13 has 2+5+10+8+11+12+2 = 50. The respond day has 3+24+10+3+10 = 50. Every U6 day sums to 50.
- Every teacher-judged item has look-fors with a meets and a miss sample. The goal map covers days 1 to 12, and practice shapes differ from exit shapes. Exits are new cases. Nothing is assessed before it is taught.
- Error register, one idea per letter, and the component-to-move table.
- Facts and arithmetic. Open Science Collaboration 2015: 97 positive originals, 35 of 97 replications at 36%, effect sizes 0.403 and 0.197. Oppezzo and Schwartz 2014: 81% and 23%. Thabane and colleagues 2026, PLOS ONE: 23 studies, 1,036 people, verified online. Urry and colleagues 2021: 142 analyzed, 2 sets of notes missing, means 230.69 and 136.16, SDs 133.87 and 66.26, p < .001 on page 332, verified online. The day 7 fallback set: means 3, population SD 1.63, r = 0.875. Day 7 exit: mean 17, SD 5.35. E's mean is 90. The box plot is consistent with its histogram.
- Safety and sensitivity: the paper-strip task is minimal-risk and optional. Tuskegee and Willowbrook are named plainly, without images. No disclosure or role play. The counselor is told before the course opens. Paper path only. No company names in the prose.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s01.md field 4, the unit 2 handoff table, bio-sources-of-variation key: the alternative key accepted in s02.md field 4 was added, so both plans mark item 5 the same way.

unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:psychology:1": {"docs/courses/psychology/s01.md": "d0eae8bf6bb5c178"}} -->
