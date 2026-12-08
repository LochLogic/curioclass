STATUS: PASS
RIPPLE: yes (sections 7.1 to 7.5 and their day pages: Q1, Q1b and Q1c move to section 7.2, and Q3, D4.2 and D4.3 move to 7.3; Q4, D4.8, D3.4 and D4.1 move to 7.4; P0a now scores the revised day 142 nation note as R2; Q2 now uses the Springfield note (U7V); every product day from 144 to 157 now has an exit on a new card; the day 158 exit changed, and day 158 no longer folds)

This was a small-change read of s07.md. The parent diff is empty. The changed rows match items.csv for Q1 to Q1c, Q2, Q2b, Q3, R2 to R2c, and the exits E142, E144, E145, E148 and E150 to E157. Owners match the item rows' sections. sources.csv backs the new facts: U7V for Springfield (major river, water power from the streams, the armory in 1794, skilled workers making muskets), U7M for Maine as part of Massachusetts until 1820, U7F for the people forced to make sugar and molasses, U7H for Hayden, and U7S for card C (Latino and Asian families came later, provisional until the audio is checked). Q2's 1784 statement about the District of Maine is correct. The new interim rule (every class takes the Boston edition) still fits the scope and sequence's "sources not seen before", because cards B and C stay reserved. The day 158 note no longer marks the day compressible, which now agrees with "Day 158 does not fold". I found one FIRM fault outside the diff: the exit rows for days 143 and 146 had been left behind when the other exit rows were changed to match items.csv. They contradicted E143/E143b and E146/E146b, and the day 143 row also disagreed with the goal map's "which words say so". I fixed both rows in s07.md.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/s07.md:87 | FIRM (fixed) | The day 143 exit row said "eastern district" and "state", with one question. items.csv E143/E143b says "northern district" and "province", and E143b asks the child to circle the title words. items.csv holds the fact. | Row rewritten to E143 and E143b with their keys and C. |
| docs/courses/social-studies-grade-3/s07.md:90 | FIRM (fixed) | The day 146 exit row was a ferry-before-bridge case. items.csv E146/E146b is the Interview Dates Card (skating, 2015), and the old ferry and bridge story also overlapped the day 148 record's ferry and bridge. | Row rewritten to E146 and E146b with their keys and N. |
| docs/courses/social-studies-grade-3/s07.md:95 | SOFT | E151 files the wrong answer "A, B, C" under E. E is "names or time order alone explain a contribution", which does not describe a misordering. UNIT-PLAN field 6 files a wrong answer only under a letter whose text describes it. | Drop the letter (call it the cards' printed order), or add a sequencing letter to the register and wrongs.csv. |
| docs/courses/social-studies-grade-3/s07.md:81 | SOFT | The text says "each exit is one question", but seven days now have paired exits (E142/b, E143/b, E144/b, E145/b, E146/b, E148/b, E153/b). | Say "one short question or a pair". |
| docs/courses/social-studies-grade-3/s07.md:56 | SOFT | "MA.3.T6.1 is scored from Q2 alone": Q2 now has a part b. | Say "from Q2 and Q2b alone". |
| docs/courses/social-studies-grade-3/s07.md:179 | SOFT | The new Carleton item link (U7C) and the Long Wharf item (U7L) appear without "browser check", although sources.csv records that both item pages refused an automated read. U7B also says no separate Buell item link was opened, yet the line still says "entries and enlarged images opened". | Mark U7C and U7L "browser check", and say what was opened for each map. |
| docs/courses/social-studies-grade-3/s07.md:60, 62-63 | SOFT | The Q1 and Q2 rows now list their parts, but the Q4 and Q5 rows still show one prompt each. items.csv has Q4 to Q4c and Q5 to Q5d. | List the parts in the Q4 and Q5 rows, as Q1 and Q2 now do. |
| docs/courses/social-studies-grade-3/s07.md:74 | SOFT | Under the interim Boston edition, Massachusetts classes take an in-state transfer case, and every class takes a town it used as the worked case on days 141 to 145. The cards stay unseen, but the transfer is weaker. Also, day 153 teaches from U7U (Boston's Underground Railroad), which field 10 lists as a B source for Hayden's assistance. | Keep Hayden off the day 153 strip. Make the regional editions before first use. |

**For the lower layers**

- Sections u07-1 to u07-5 and days 142 to 159: update owners, as items.csv already has them. Check that the section plans and day pages carry the new exits (E142 to E157 as listed) and no longer carry the old ferry and bridge exit on day 146 or an "eastern district" exit on day 143.
- Section 7.1, day 142: the nation note is now scored (R2), so it needs written feedback and a revision slot by day 158.
- Days 143 to 145 must keep U7B, U7V and Springfield out of teaching.

**Fixed and re-checked**

- s07.md:87 (day 143 exit row) and s07.md:90 (day 146 exit row) are rewritten to match items.csv E143/E143b and E146/E146b. I read both rows again after the edit, against the item rows and the goal map, and they now agree.
- `python -X utf8 scripts/unitplan.py check social-studies-grade-3`: every file PASS, exit 0.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-3:7": {"docs/courses/social-studies-grade-3/s07.md": "82dc1ce19467e9ff"}} -->
