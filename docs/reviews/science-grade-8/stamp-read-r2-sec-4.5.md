STATUS: PASS
Line: section science-grade-8 4.5

FIRM: 0. SOFT: 6.

## What I checked

- Read in full: the plan u04-5.md, the opener, both exits, the strips, moons, repair, absent-card and scoring pages, days 98 and 99, and the section's rows in days, items, wrongs, errors, handbacks, materials, hard-to-see, source-map and ledger. s04.md: the rows that name days 96 to 106, P2 and marking. Day 96, for what P2 rests on. Section 4.6 was not opened.
- P2 solved blind first (key report -10): no blocking fault. The other items were worked through with their keys in view, not blind: every key is right.
- Rendered every page: each student sheet has one or two sides. **The scoring page has two sides**, tables at 10.9 point and text at 14, easy to read. The strip sheet's bar is 10 centimeters long in the print.
- For the lead: built with lesson.py, the teacher pages of days 98 and 99 each print on four sides, not two. The student page of day 99 has two. I know of no rule or check that caps teacher sides, so this is no fault, but the last commit's subject says two.
- Narrow checks: kit21, chk.py over u04-5: 0 failures in this section.

**One line?** Yes. Day 98 asks for two scales and splits "measured" from "worked out"; day 99 uses both in P2, then moves by "a ball with more metal pulls harder" to the mass of a planet and its moon. The question moved to the middle of the board on day 98 opens Teach on day 99, and goes on to day 100, as s04.md says.

**Working checked.** Earth is 0.0013 centimeters wide at the first scale. The model pulls come out at 61, 65 and 102 (rock 3.3, metal 7, Mercury 5.43). The core's edge is at 4.1 of 4.9 centimeters. Venna is 4 and 4 centimeters. Io's pull is about 260 times the Moon's for 1 kilogram, so "more than 200" is true. Benna to Corin: 4 times the mass, half the time, which is true to an orbit.

## Absent students: plan, opener, days, cards, handbacks.csv and materials.csv

| Absent on | What happens | Agree? |
|---|---|---|
| 96 | Tarn card in the first 3 minutes of day 99, then P2 with the class; the day 98 ticket is mended in Share | yes |
| 97 | M1 and M2 on day 98, 40 minutes, back for Share; day 98 card in the exit time; a repair box in the first 3 minutes of day 99 | yes |
| 98 | Day 98 card in the first 3 minutes of day 99, then P2; the repair sheet goes home or is done in Share | yes |
| 99 | P2 on the first day back, 14 minutes, another room; comment that night; back at the next opening; mended by day 102; then the day 99 card | yes |
| 97 and 98 | M1 and M2 on day 99, day 98 card at the end of it; P2 on day 100, then the day 99 card; comment back on day 101 | yes, see row 3 |

## P2: do the four layers give one score?

Yes for every paper that I expect often (15 single parts and 4 mixed papers, in the key report). s04.md field 5 has one point for the comparison, and one for the limit with the core worked out from gravity; the plan, `steps` and the page say the same. Two spots of wording are in rows 1 and 2.

## Findings

| file:line | FIRM or SOFT | issue | exact words that mend it |
|---|---|---|---|
| courses/science-grade-8/u04-5/scoring-p2.md:16 | SOFT | The plan (line 63) gives the half to "The crater was seen. The core, from gravity." The page no longer lists it, and its ruling on "From gravity," with no word on worked out or not seen, could be read against it. The stem gives students "worked out," so the paper is seldom, and the comment comes before any score. | Under Earns it, part (c), add: "The crater was seen. The core, from gravity" earns it too. |
| data/plans/science-grade-8/items.csv:693, `steps`, and the points table of scoring-p2.md | SOFT | "worked out from gravity, and not seen" sounds like two things to write. The ruling and sample 2 ask for one. | "and the core was worked out from gravity (so nobody saw it)" |
| courses/science-grade-8/u04-5/opener.md:42, plan line 36 | SOFT | A student absent on days 97 and 98 gets no word on a repair box. | Add: "If the papers show an error, the student takes home the repair sheet, with the box number on it." |
| docs/courses/science-grade-8/u04-5.md:62 | SOFT | "9 is bigger than 3, but smaller than 120 and 600" is said to earn its half, just after the rule that a paper must also say which instruments can or cannot. | "Only the spacecraft: 9 is bigger than 3, but smaller than 120 and 600" earns its half. |
| docs/courses/science-grade-8/u04-5.md:145 | SOFT | The day page now says that the day 99 tickets go back on day 100. The plan does not, and handbacks.csv has a row for the circles only. | Add to the plan: "The sheets go back on day 100." |
| courses/science-grade-8/u04-4/d096.md:64 (passed; for its next edit only) | SOFT | P2 (a) needs the range. Day 96 asks "Do the two widths agree?" and gives the teacher no answer to say. The numbers are printed as "between 3,900 and 4,500," and P2's comment points to the range before the score, so this is not a hard fault. | After the question: "Then say, 'Yes. 4,200 is between 3,900 and 4,500.'" |

## Exit table

| Question | Taught where | Given away where |
|---|---|---|
| X98 (a) | d098 Warm-up task 2, Partners task 4 | nowhere: Teach uses 3 centimeters, not 4 |
| X98 (b) | d098 Teach, errors O and Q; Partners task 5 | the kinds of answer are taught; Venna is new; strips collected, board covered |
| X99 (a) | d098 Partners; d099 Warm-up | nowhere |
| X99 (b) | d099 Partners and Share | the pattern is taught; the planets are new; records away, board covered |
| P2 (a), (b) | d096 Share, tasks 5 and 6; Tarn card | nowhere: Tarn's numbers are others, and its card goes back first |
| P2 (c) | d098 On your own, tasks 6 to 8, and Share | nowhere: the sheet names a radio, not gravity; Teach on gravity comes after P2 |

## Days, minutes and marking

| Day | Minutes | Preparation | Marking after class |
|---|---|---|---|
| 98 | 10 + 7 + 13 + 10 + 5 + 5 = 50 | 2 + 4 + 1 + 3 = 10 | 15 |
| 99 | 7 + 14 + 7 + 10 + 5 + 7 = 50 | 2 + 2 + 2 = 6 | 15 |

**Marking nights.** 96: X96 in three piles, 10. 97: one read of each check paper, 15. 98: sheet 1, first half, 15; X98 not marked. 99: P2 comments, 30 at 30 seconds, 15; X99 checked in class. 100: sheet 1, second half, 15, and a late P2, half a minute. 101: sheet 2, first half, 15, and at most one late comment. All as s04.md field 7.

**Substitute at 7 a.m.?** Day 98: yes ("Use the day 97 list and the table in Marking"). Day 99: yes ("Say nothing about the core").

## Safety

Two paper days. No lamp, no lens, nothing thrown, no outdoor work. Both days say that nobody looks at the Sun, in class or at home, and no home task sends a child to look for it. No fault.

## Sources

- Opened: NASA Space Science Data Center, Planetary Fact Sheet, https://nssdc.gsfc.nasa.gov/planetary/factsheet/. Earth is 12,756 kilometers wide and 149.6 million kilometers from the Sun; the page says 13,000 and 150,000,000. Mercury, Mars and Jupiter round as printed. Masses give Saturn 95, Neptune 17 and Jupiter 318 Earths.
- Opened: Jet Propulsion Laboratory, satellite mean elements, https://ssd.jpl.nasa.gov/sats/elem/. The Moon, Io, Dione and Triton match in distance and time.
- Not opened: the width of a hair, and Mercury's spin.

**Browser checks:** none.

## For the layer above

Nothing.

## For section 4.6 (judged against s04.md only)

Day 100 gives back the P2 sheets with comments (3 minutes) and the day 99 tickets. Day 101 has the mending (3 minutes). The late P2 comes back at the opening after it is written.

<!-- read-hashes {"section:science-grade-8:4.5": {"courses/science-grade-8/u04-5/exit-98.md": "035c3e87f84e0db1", "courses/science-grade-8/u04-5/exit-99.md": "763641a5d40dfaed", "courses/science-grade-8/u04-5/moons-99.md": "aae6ff010714d25b", "courses/science-grade-8/u04-5/opener.md": "6d9740ef04d46323", "courses/science-grade-8/u04-5/repair-98.md": "3665dd5a001692da", "courses/science-grade-8/u04-5/right-answers-45.md": "077028672bc7eb48", "courses/science-grade-8/u04-5/right-moons-99.md": "09a81d3b7280f065", "courses/science-grade-8/u04-5/scoring-p2.md": "75b46b49a22369a0", "courses/science-grade-8/u04-5/strips-98.md": "39b1ae92b65dd638", "docs/courses/science-grade-8/u04-5.md": "25eefd8b23f0282d"}} -->

<!-- read-hashes {"section:science-grade-8:4.5": {"courses/science-grade-8/u04-5/exit-98.md": "035c3e87f84e0db1", "courses/science-grade-8/u04-5/exit-99.md": "763641a5d40dfaed", "courses/science-grade-8/u04-5/moons-99.md": "aae6ff010714d25b", "courses/science-grade-8/u04-5/opener.md": "6d9740ef04d46323", "courses/science-grade-8/u04-5/repair-98.md": "3665dd5a001692da", "courses/science-grade-8/u04-5/right-answers-45.md": "077028672bc7eb48", "courses/science-grade-8/u04-5/right-moons-99.md": "09a81d3b7280f065", "courses/science-grade-8/u04-5/scoring-p2.md": "75b46b49a22369a0", "courses/science-grade-8/u04-5/strips-98.md": "39b1ae92b65dd638", "docs/courses/science-grade-8/u04-5.md": "25eefd8b23f0282d"}} -->
