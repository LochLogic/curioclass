STATUS: PASS
Line: unit english-language-arts-grade-12 04 (trusted final read)

Read docs/courses/english-language-arts-grade-12/s04.md in full (The 1920s: the American dream and its price, days 54 to 71) against the frame's unit 4 row, seams, thread ends and hard-content lines, the scope and sequence's unit 4 section, vocabulary weeks 11 to 14, reading-load ledger and end-window ledger, days.csv rows 54 to 71, the progression rows e12-lit-author-choices and e12-lit-american-modern (and e11 assumes), RL.11-12.3/9, ela-texts.csv rows g12-u4-01 to 09, and the library copies of Gatsby, Prufrock, Cane, The Gift of the Magi and The Pasture. Day span, sections, kinds (9/1/5/2/1), codes, end days 68/69, respond day 70, retrieval days 54/55/67, seminars 60/66, paragraph slots, weekly word lists, the Wolfsheim timing (chapter 4 not before day 57) and content controls all match the layers above. Every Gatsby passage behind an exit and every weekly word was found in the named chapter of the local text. The chapter-by-chapter reading route adds up exactly against the recording budgets. As found, the plan had three FIRM faults: (1) it gave two different reading times for the day 69 cold pair, and the U6 figure cannot fit; (2) U6 gave day 61 the wrong kind; (3) the goal map's day 64 exit did not match E64. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:221 (U6 day 69) | FIRM | contradiction / timing | U6 says C1 includes "twelve" minutes of reading, but field 5 and the cold-text record both say 22. The 2,125 words (2,061 + 64) in 12 minutes is about 177 words a minute, well above the course's 120-a-minute default, so the U6 figure cannot run. | "including twelve for reading" changed to "including 22 for reading" (fixed) |
| s04.md:213 (U6 day 61) | FIRM | kind mismatch | U6 labels day 61 "Fluency", but days.csv and the header count both have Application | "Fluency." changed to "Application." (fixed) |
| s04.md:86 (goal map 64) | FIRM | self-contradiction | Goal map row 64 says the exit asks students to recognize a Cane couplet's claim apart from its historical context. E64 actually asks them to explain how Toomer's couplet complicates Cullen's ending. | Row changed to "read / produce / Explains how the reserved Cane couplet's fearless love and sudden beauty complicate Cullen's ending" (fixed; the verb "distinguish" triggered unitplan.py's exit-kind rule, so the row uses days.csv's own verb "read") |
| s04.md:61 | SOFT | cold-text demand | The Gift of the Magi is widely taught in the middle grades, so it may not be unseen for many students or high-band for this course. The plan already flags high-band placement as unverified. | The expert text read should confirm novelty and demand, or substitute another story |
| s04.md:180 | SOFT | exit on invented card | E61 revises invented sentences. The course DEFAULTS say exits avoid invented cards, although it does tie back to chapter 2. | Use a reserved chapter 2 sentence for the recombination |
| s04.md:178 | SOFT | one ask | E59 and several other exits have two parts. This is within the plan's own two-part rule but not the brief's one ask. | Optional split |
| s04.md:221 (U6 day 69) | SOFT | minutes | "Give the content notice" opens a 50-minute day that already holds 40 + 10 | Take the notice from C2's or C1's minutes |
| s04.md:216/230 | SOFT | sequencing | Sugimoto access comes after 63 and Cogewea "if chosen" after 64, but the choice is only formalized on 65 | State that the option is chosen by day 63 |
| s04.md:233 | SOFT | omission note | Wheatley's eight-line poem gets a period-language omission note. "Negros" is period usage, not clearly a slur, and an omission alters a very short poem. | Sensitivity read to confirm |

Counts: 3 FIRM, 6 SOFT.

For the layer above: none.
For the layers below: section plans 4.2/4.3 and 4.5 should carry day 61 as Application and day 69's 22 reading minutes (check against the section files); items for day 64 should follow the E64 shape.

Checked:
- Header, sections, day kinds and codes against days.csv 54 to 71
- Retrieval rows against scope prerequisites (e11-lit-author-choices, e11-lit-american-periods; compel family on grade 11 day 41, verified)
- End items: RL.3 and RL.9 wording, keys, timing (68: 35 + 15; 69: 40 + 10), reuse of the day 68 record on 69
- Each exit's passage located in the local Gatsby, Prufrock, Cane and Pasture text; every week 11 to 14 word located in the stated chapter
- U6 minutes for every day (all 50) and the access-block route against chapter recording budgets
- Sources and dates (Gatsby 1925, McKay 1919, Cullen 1925, Hughes 1926, Prufrock 1915, Cane 1923, Magi 1906, Pasture 1914, Whitman 1860, Wheatley 1773)
- Content controls: Wolfsheim timing, slur and commercial-name omissions (AGENTS.md rule), 1919 context, Native, Japanese American and Mexican American framing, Mena unassigned
- unitplan.py check

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. U6 day 69: C1 reading minutes changed from twelve to 22, matching field 5 and the cold-text record.
2. U6 day 61: kind changed from Fluency to Application, matching days.csv.
3. Goal map day 64: exit kind and shape changed to match E64 (verb "read", produce).
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-12:4": {"docs/courses/english-language-arts-grade-12/s04.md": "71dd5455d15907a2"}} -->
