STATUS: PASS
Line: frame computer-science-grade-12 (trusted final read)

I read docs/courses/computer-science-grade-12/frame.md in full. I judged it against its frames.csv and course-list.csv rows (5 units, 64 days, 45 minutes, 2 a week, 32 weeks, year; rows grade:12), all eleven grade 12 rows of data/progressions/computer-science.csv, the ten grade 11 rows and three grade 9 rows they assume (one hop), the computer science STANDARD.md and APPROACH.md, CALENDAR.md rule 4, frame-write.md rules 16, 19 and 32, and the AGENTS.md rules. I also checked the one-hop cross-subject anchors: the English language arts grade 12 and US Government and Politics frames. As found, the frame was sound in its structure, arithmetic, placement, seams, standards, safety and facts. It had one FIRM: a count in For the lead 6 ("the 0.7 left under bar C1") contradicted the frame's own bar C1 count. Ten percent of 52 teaching days is 5.2, and the frame counts about 4.77 S1 day-equivalents, so about 0.43 is left. That is fixed below. The SOFTs are matters of precision only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/computer-science-grade-12/frame.md:343 | FIRM | internal contradiction (quantity) | "the 0.7 left under bar C1" conflicts with lines 94 to 95 (about 4.77 of 52 teaching days, so 5.2 less 4.77 is about 0.43 left). | "from the about 0.4 left under bar C1 (5.2 less 4.77)" (done) |
| docs/courses/computer-science-grade-12/frame.md:274 | SOFT | precision | Unit 1's concept area reads "algorithms and design (machine learning)", but HS-ALG-PS-05 is ALG-PS (algorithmic problem solving) and the unit owns no ALG-ML id. | "algorithms and design (algorithmic problem solving, on the output of machine-learning systems)" |
| docs/courses/computer-science-grade-12/frame.md:276 | SOFT | precision | Unit 3's concept area names "testing", but the unit owns no PRO-TR id. | "programming (program development; testing practiced)" |
| docs/courses/computer-science-grade-12/frame.md:136-140, 277 | SOFT | rule 19 wording | Unit 4's refinement product is scored on day 7 with no teacher's written feedback day before the score. The day 54 sitting scores unit 4 in full, so the unit's evidence still holds. | Name the user-round notes (days 4 and 6) as the product's written feedback and days 5 and 7 as its revision, or add a teacher's written note on the record at the end of day 6. |
| docs/courses/computer-science-grade-12/frame.md:121-122, 278 | SOFT | consistency of tags | Day kinds calls unit 5 day 4 "HS-SOC-CE-46's first day", but the Units table tags CE-46 only on day 5. | Add "(HS-SOC-CE-46)" after unit 5 day 4's field research. |
| docs/courses/computer-science-grade-12/frame.md:275, 330 | SOFT | source detail | The ADA Title II extension is real: Federal Register, April 20, 2026, one year. The url ada.gov/title-ii-web-rule/ is unconfirmed. | Name the extension "(extended one year, Federal Register, April 20, 2026)" and check the ada.gov path at source. |
| docs/courses/computer-science-grade-12/frame.md:48-50, 278 | SOFT | wording | Line 48 says "If seniors leave before week 31" and line 278 says "seniors who leave in weeks 31 and 32". Both mean the same thing, but they read differently. | Use "seniors who leave after week 30" in both places. |
| docs/courses/computer-science-grade-12/frame.md:349 | SOFT | stale history | "the mid-year check is days 23 and 24 with respond day 25 (was 23 and 24)" names no real change. | Drop the "(was 23 and 24)" clause. |

Counts: 1 FIRM, 7 SOFT.

For the layer above: none.
For the layers below:
- The scope and sequence's Shorter-path count gives about 3.9 S1 day-equivalents of 42. The frame repeats that figure. Two half lessons taken from 4.77 would give about 3.8, so the scope's own read should confirm which split it counts.

Checked:
- Units 11 + 11 + 21 + 7 + 8 = 58, plus 4 check days and 2 respond days = 64, which matches frames.csv and frame.py.
- Teaching days are 9 + 11 + 19 + 7 + 6 = 52, and 64 less 12 (3 end-of-unit days, 4 check days, 5 respond days) = 52.
- Course-day ranges and weeks: unit 1 is days 1 to 11; unit 2 is days 12 to 22 (weeks 6 to 11); check 1 is days 23 and 24 (week 12), with respond day 25 in week 13; unit 3 is days 26 to 46 (weeks 13 to 23); unit 4 is days 47 to 53 (weeks 24 to 27); check 2 is days 54 and 55 (weeks 27 and 28), with respond day 56 in week 28; unit 5 is days 57 to 64 (weeks 29 to 32). Week 32 is a finals week and holds no check (CALENDAR rule 4).
- Readiness days 11, 22, 25, 46 and 56 match the unit days.
- Every Cross-subject course day and week reference is right, as are ELA unit 1 (days 1 to 15), ELA unit 6 (days 87 to 102) and Government unit 8 (gov-policy-debates, 8 days).
- Minutes: a device lesson has 33 teaching minutes and a paper lesson 38. The check items add to 35, 32, 35 and 30 minutes. The unit 5 short-form days add to 37 and 37.
- Bar C1: 4.5 S1 day-equivalents plus 10 minutes gives about 4.77, or 9.2 percent of 52.
- Devices: about 18 device days. Costs add to $26.
- All 11 grade 12 rows are placed in exactly one unit. The 10 HS ids and 4 S1 ids are claimed. The ~HS-PRO-PD-12 and ~HS-ALG-PS-01 partials are not claimed. Every assumes row appears in Seams, with the right grade 11 unit (checked against the grade 11 frame). No hands_on is filled. The one in-grade order (CE-45 needs unit 3's log) holds.
- Model first and last grades match the progression.
- All 16 codes exist, and their statements fit the content.
- The practices list across the year matches the Units table.
- Facts:
  - NIST AI 600-1 (July 2024, doi)
  - Copyright Office Part 2 (January 2025)
  - Thaler v. Perlmutter (D.C. Circuit, March 2025)
  - The ADA Title II rule (April 2024) and its one-year extension (April 2026, by web search)
  - FERPA and COPPA scope
  - The Section 1201 rule (October 2024)
  - The 2020 Census disclosure avoidance case
  - The CARE Principles, the Indigenous Protocol and AI position paper (2020), the NCDJ guide and the W3C involving-users page
  - Hopper's July 1968 NMAH oral history (a browser check, as the frame states) and Johnson's West Area Computing group
  - The BLS OOH url
- Safety, privacy and AI-tool controls match the rows and STANDARD.md: no live generated-text tool, no accounts, nothing sent off the device, and no grade 12 id on the device-only list.
- No em dashes, no UK spellings, and "Curio Class" is written in full.
- `python -X utf8 scripts/frame.py check` reports computer-science-grade-12: 0 failures.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. The For the lead 6 count, at frame.md line 343, now reads: "adding a small model build would take a day from the about 0.4 left under bar C1 (5.2 less 4.77) and the row's notes keep building out."

`frame.py check`: 0 failures. Status flipped to PASS.

<!-- read-hashes {"frame:computer-science-grade-12": {"docs/courses/computer-science-grade-12/frame.md": "abfbeace9cb6e379"}} -->
