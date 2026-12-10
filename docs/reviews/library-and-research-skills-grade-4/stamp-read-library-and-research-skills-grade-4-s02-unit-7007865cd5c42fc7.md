STATUS: FAIL
Line: unit library-and-research-skills-grade-4 2

I read the full Unit 2 plan, its generated facts, the seven ledger rows and the layers above. The day list matches the ledger word for word. As found, the inquiry could use the wrong pair of sources, two assessment keys admitted misleading answers, and the generated standards field put a grade 2 standard in a later grade. The first three faults are fixed. The ownership error remains in the generated field.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:17, rendered field 2 line 18 | FIRM | Standards ownership | The generated entry for ~AASL.VI.B.2 says the full expectation is owned and assessed later. The written plan, frame and g2-credit-line agree that grade 2 already owns and checks it. | In the shared unit-facts generator, use the owning grade to label a carried id. For this entry print “Revisited from grade 2 (g2-credit-line).” |
| s02.md:15 | FIRM | Inquiry source pair | On the stand-alone path, “both chosen sources” could be the two book passages. A child could complete every written step without using a primary source. The ELA path also needed a pair that answered its defense question. | On either path, begin with a firsthand source and find a book passage for the same question. Use the beaver question and packet if the ELA pair is unavailable. |
| s02.md:55 | FIRM | Advertisement key | The call for quiet-hour votes could itself be a campaign advertisement. Without a publication context, the key had no basis for rejecting K solely because it asked for votes. | Make K a walking-club reader's letter recommending a sketchbook. Keep L as the postcard offer. Update item 5 and error I to distinguish the two pages by what they actually say. |
| s02.md:65 | FIRM | Honest-use key | The key accepted a rewrite that kept the credit “Words by Sol.” A child could replace every word, leave that label in place and receive credit for attributing the replacement wording to Sol. | Score a paraphrase when the child credits Sol for the description and makes clear whose wording appears. A direct quotation still needs marks and credit. |
| s02.md:35 | SOFT | Retrieval scoring example | The day 10 key names copying as the miss and gives a successful response, but gives no unsuccessful sample for comparison. | Beside the successful sample, give “Rain filled a tray. By noon the rim was wet.” as an example of copying both sentences. |

Counts: 4 FIRM, 1 SOFT.

For the layer above: Correct the shared generator used by plan_facts.py for field 2. Render ~AASL.VI.B.2 as revisited from grade 2 and distinguish it from the two grade 5 expectations practiced here. The frame, scope, ledger and progression already give the necessary ownership information.

For the layers below: none.

Checked:

- Compared section 2.1, days 7 to 13, the day kinds, goals, skills, codes and retrievals with the ledger. Compared the six standards phrases and followed the grade 3 and grade 5 handoffs, including the grade 2 credit-line owner.
- Solved the retrievals, teaching-day exits and eight assessment items. Checked the day 11 notebook evidence, item owners, scoring examples, skill-card withdrawal on day 11, response groups and the day 14 and day 29 uses of the results.
- Day 11 takes 13 + 4 + 3 + 3 + 4 = 27 working minutes. On day 12 all 30 students work concurrently for 12 + 7 + 8 = 27 of 29 working minutes. Marking is separate at 30 papers × 2 minutes = 60 minutes. Day 13 uses 3 + 10 + 10 + 6 = 29 working minutes.
- Checked the library unit fields, paper materials, bilingual family note, source makers and dates, closed-search and disclosure steps, and private help with copied work. Verified the otter claims in the Overview, Physical Characteristics and Behavior sections of the [federal species account](https://www.fws.gov/species/southern-sea-otter-enhydra-lutris-nereis). The beaver natural-history source is marked for checking. The course has no DEFAULTS.md.
- Before and after edits, unitplan.py printed `PASS docs/courses/library-and-research-skills-grade-4/s02.md`. It printed no Unit 2 section-file lines.

Late leans:

- g4-primary-secondary to e4-firsthand-secondhand stands. Day 8 teaches the comparison from a log and a book before ELA reaches it.
- g4-evidence-notes to e4-research stands. Day 7 models selecting and grouping evidence before ELA begins its project. Day 11 has a complete stand-alone path.
- g4-evidence-notes to s4-energy-resources stands. The science question is optional and may be reused after the science work is complete.
- g4-primary-secondary to ss4-primary-source stands. Day 8 teaches the move on beaver sources before the social studies lesson.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Field 2 now specifies the firsthand source and book for each day 11 question. Field 3 directs children to reuse the search-plan format with the current question.
2. Field 5 now pairs a reader's letter with the postcard advertisement. The item 5 key and field 6 error I match the new letter.
3. The field 5 item 7 key now checks attribution separately for a paraphrase and a quotation.

unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.
<!-- read-hashes {"unit:library-and-research-skills-grade-4:2": {"docs/courses/library-and-research-skills-grade-4/s02.md": "7007865cd5c42fc7"}} -->
