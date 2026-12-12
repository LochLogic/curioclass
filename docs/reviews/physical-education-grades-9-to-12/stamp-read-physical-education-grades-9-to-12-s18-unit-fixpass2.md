STATUS: PASS
Line: unit physical-education-grades-9-to-12 18

Lead correction after the trusted re-check of this unit's final-read fixes. The re-check found two faults. (1) Field 4's repair for a missed day 227 readiness check (s18.md:35) took "five minutes of warm-up and the first five of focus on 228", but the warm-up is 4 minutes on both the 45-minute day (line 146: 2+2+3+4+30+2+2 = 45) and the 35-minute day (line 161), and 228's 30 focus minutes are full (six 4-minute watches = 24, plus 6 for demonstration and changes). Line 35 now uses the last instant minute and the four warm-up minutes on 228, as field 7 does (line 79), as a class if more than a third missed, otherwise with that small group; the hook and baseline are kept. (2) The band-row and standing-stretch stations added to field 8 never reached the day plan, so day 229's notes on the health part could still only say endurance. Line 150 (228) now samples the loop and spot stations and says the band and stretch stations open on 229. Line 151 (229) now runs three ten-minute rounds, each through the loop (4 minutes), the band-row station (4) and the standing-stretch station (2), tried alone, then in company, then with a new tap pattern at the loop. I adjusted the re-check's line 151 wording in two ways. Its version could be read as a whole ten-minute round of static stretching, which would drop moderate minutes below line 146's planned 24 (the scope requires at least half moderate to vigorous). With 4 + 4 moving minutes in each round, 3 x 8 = 24 moderate minutes, and 3 x 10 = 30 = focus. The tap pattern is kept at the loop, where taps belong, not at the band or stretch station. unitplan.py check: 0 failures on s18.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s18.md:35 | FIRM (fixed) | minutes | The miss repair took five warm-up minutes and five focus minutes on 228, but the warm-up is 4 and 228's focus is full | "For a miss, use the unit 12 page in the last instant minute and the four warm-up minutes on 228 (as field 7 does), as a class if more than a third missed, otherwise with that small group. Keep the hook and baseline." |
| s18.md:151 (and 150) | FIRM (fixed) | fix incomplete (days.csv 229 goal) | The field 8 band-row and standing-stretch stations were missing from the day plan, so 229's notes could not differ by health part, and 228 still said "both stations" | 151: "Three ten-minute rounds, each through the loop (4 minutes), the band-row station (4) and the standing-stretch station (2), tried alone, then in company, then with a new tap pattern at the loop. Keep picture cues visible, jot a health part and interest for each at rest." 150: "Sample the loop and spot stations; the band and stretch stations open on 229." |

Counts: 2 FIRM (fixed), 0 SOFT.

For the layer above: none
For the layers below: section plans and items follow the revised lines 35, 150 and 151 where they copy them.

<!-- read-hashes {"unit:physical-education-grades-9-to-12:18": {"docs/courses/physical-education-grades-9-to-12/s18.md": "5bfed4428996dfd3"}} -->
