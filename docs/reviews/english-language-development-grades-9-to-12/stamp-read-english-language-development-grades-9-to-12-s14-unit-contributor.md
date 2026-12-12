STATUS: FAIL
Line: unit english-language-development-grades-9-to-12 14

I read the full Unit 14 plan with its rendered facts, the frame and scope passages, all 18 day rows, the relevant progression rows and handoffs, and the three named standards. As found, the unit fails on one source requirement in the day 228 goal. The plan distinguishes the play from the teacher's commentary accurately, but the required search in the host text has no answer.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv:229, s14.md:12,144,158 | FIRM | Source and goal | Day 228 requires students to find both words in the host text. Antony uses “must” for the need to pause. Neither [Julius Caesar 3.2](https://shakespeare.mit.edu/julius_caesar/julius_caesar.3.2.html) nor the cited [Life of Brutus](https://penelope.uchicago.edu/Thayer/E/Roman/Texts/Plutarch/Lives/Brutus%2A.html) contains “clearly.” Only the commentary models both forms as claim strengtheners. | Change the day 228 goal as given below and refresh the copied row. Keep the two source labels in field 2. |
| s14.md:9 | SOFT | Return of argue | The opening names the ELA use but leaves the planned social studies comparison implicit (scope line 345). | Add “In Unit 18 we will also argue from sources in social studies.” |
| s14.md:79-81 | SOFT | Seminar scoring | The shared reason in the short samples makes the two speakers' contributions hard to distinguish when scoring S. | Model the two contributions explicitly, for example “Most want a lesson. One says we already have games. Another says there is no time to learn.” Use those two reasons in the sample discussion. |
| s14.md:108 | SOFT | Exit focus | The day 237 exit combines revision and naming the marker's job after students have already explained its job in the self-check. | Keep the explanation in the self-check and ask only “Revise a fresh inference so its strength fits the evidence.” |
| s14.md:138-147 | SOFT | Alternate text | The family note offers a different text but the supply list leaves the teacher to find it. | Name a nonviolent pair of speeches with two objections and a second account in field 10 and include it in the sensitivity read. Keep the fair passages unseen. |

Counts: 1 FIRM, 4 SOFT.

For the layer above: In data/plans/english-language-development-grades-9-to-12/days.csv:229, replace “Find the adverb clearly and the modal verb must in the host text and try each aloud” with “Find must in Antony’s pause line. In the teacher’s commentary on the speech, find the adverb clearly and the modal verb must and try each aloud to strengthen a claim”. Keep the rest of the goal, codes and timing. Refresh s14.md:158 from the corrected row. No progression change.

For the layers below: none

Late leans

- g10-la-argue → ela:e10-ri-argument-evaluate (d) stands as written. Day 224 models testing the crown example against the charge of ambition after grade 9 retrieval. ELA unit 4 supplies the speeches and argument writing. Week 28 evaluation is unnecessary.

Checked:
- Compared every day-list cell word for word to days.csv. Section 14.1 covers 223 to 240, school days 63 to 80, with 5 Understanding, 3 Fluency, 7 Application, 2 Check and 1 Respond. Verified skills, codes, assessment flags, retrieval on 224 and 230, no readiness check, unscored carry at mid-year, year-end sampling and Unit 22 retrieval on 370.
- Checked unit fields against the ELD approach, lens, rubric, defaults and unit template. Followed the model through joint and independent paragraphs, seminar, program note and revision. Checked card withdrawal on 234, frame withdrawal on 230 and 237, retained bank, accommodations, home languages, private participation, no reenactment and adult choice.
- Reviewed the 15 exit shapes, four check prompts, ownership, look-fors and paired examples at three entry points, error letters and response groups. Verified the rebuttal and fair purposes in a [second transcript of Lincoln’s address](https://www.civilwarcauses.org/Lincoln-wisky.htm) because the linked copy was inaccessible. The plan still requires a reuse check before inserting excerpts.
- For 30 students, day 238 takes 8 + 6 × 6 + 1 = 45 minutes. Day 239 takes 2 + 4 × 6 + 18 + 1 = 45. All ten triads are heard, with 18 writing minutes even for the last. Day 240 takes 5 + 4 × 7 + 9 + 3 = 45. Marking outside class takes 30 × 2 = 60 minutes.
- Both unitplan.py runs returned PASS docs/courses/english-language-development-grades-9-to-12/s14.md. No u14 section lines appeared.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked: none. The required correction belongs in days.csv. The copied day list and unit plan remain unchanged.
unitplan.py check: 0 failures on s14.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:english-language-development-grades-9-to-12:14": {"docs/courses/english-language-development-grades-9-to-12/s14.md": "eeb713ac6b9b7a6e"}} -->
