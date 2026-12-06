STATUS: PASS
Line: ss english-language-arts-grade-12 (trusted final read)

I read docs/courses/english-language-arts-grade-12/scope-and-sequence.md in full and all 160 rows of data/plans/english-language-arts-grade-12/days.csv (scope columns only). I judged them against frame.md, the course's frames.csv and course-list.csv rows, the 30 grade 12 rows of data/progressions/ela.csv (ela-excluded.csv has no rows), the CCSS 11-12 codes, the grade 11 days.csv for the prerequisite claims, the shared calendar.csv and the local library texts. The structure agrees with the frame: 8 units in the frame's order and names, with spans 15/23/12/18/11/16/18/36 (149 days), three checks at 51 to 53, 83 to 86 and 121 to 124 (11 days), 160 days of 50 minutes, 5 a week. All 30 owned rows are taught and then assessed, nothing outside the course is claimed, every code exists, and no `~` code appears. Six FIRM faults turned up. Two were wrong quantities or facts: the local Hamlet and Gatsby counts did not reproduce, and day 105 misstated the frame. Three were contradictions: between the text record and day 12, between the frame and day 12 on routine supports, and between the load ledger and day 78. One frame safety control was missing from unit 1. All six are fixed in the scope's home. sequence.py and gate.py are clean after the fixes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| scope-and-sequence.md:167, 169 | FIRM | wrong quantity | The "**Local**" Hamlet count (32,608; acts 7,172/6,039/7,749/5,574/6,064) and Gatsby count (49,732; chapters 6,069 ... 5,396) do not reproduce from library/hamlet and library/great-gatsby. The same word-run method reproduces Federalist 10/51 exactly (3,032/1,949) but gives Hamlet 31,804 and Gatsby 48,494. The Hamlet act figures did not even add up to the stated total (32,598). | Hamlet: 31,804 words, I 7,000; II 5,925; III 7,563; IV 5,434; V 5,882; rate "about 47 words/minute". Gatsby: 48,494 words, chapters 5,948; 4,298; 5,773; 5,489; 4,263; 4,059; 8,824; 4,572; 5,268; rate "about 101 words/minute". Both still fit their 672 and 480 minutes. |
| scope-and-sequence.md:124 | FIRM | scope vs days.csv | The text record says Frost returns on day 12, but day 12 is a cold check on unseen texts. | "5; 12/14/15" changed to "5; 14/15". |
| scope-and-sequence.md:201 and days.csv day 1 | FIRM | safety control not carried | The frame's unit 1 control (the teacher reads privately; a disclosure goes to the school's support process) was missing from both the scope and days.csv. | Added the sentence to the unit 1 prose and to the day 1 note. |
| days.csv day 12 | FIRM | contradicts frame | The note said "No routine scaffolds" on day 12. The frame says routine supports fade, with the first cold read without routine supports in check 1 (and scope line 48 says the same). | Note now says routine supports are still available and recorded with the evidence, and that the first cold read without routine supports is check 1, day 51. Access supports are still recorded separately. |
| days.csv day 78 | FIRM | days.csv vs scope ledger | Day 78 said "Read Woolf chapter 3, whole assigned chapter". The scope's unit 5 order (line 175) and day 76 put the chapter 3 halves in the access blocks after 77 and after 78. | Note now reads the first half (77 access block plus class time), with the second half in the access block after 78 per the ledger. The imagined sister passage is read in class if the split falls after it. |
| days.csv day 105 | FIRM | false claim | The note said the whole Federalist essays were read "despite frame summary calling them excerpts". The frame says "Federalist 10 and 51 whole". | Changed to "Whole essays, as the frame and text record set." |
| scope-and-sequence.md:201 | SOFT | precision | Unit 1 prose says grade 11 retrieval is "distributed over days 1 to 5", but the table and day 6 retrieve e11-syntax-effect on day 6. | "days 1 to 6" |
| days.csv day 83 goal | SOFT | precision | The goal says "questions from units 1 to 5"; the note, scope and frame say units 1 to 4 content. | Left alone (the goal is a day-layer anchor). |
| scope-and-sequence.md:116, 112, 168 | SOFT | stale status | These lines say the shared inventory role edits and the word-family filing "await the structure pass", but ela-texts.csv and the e12-word-strategies row already hold them. Line 168 says Austen is "not counted in available files", but library/pride-prejudice exists (chapters 1 to 3 run about 3,437 words, within the 5,000 ceiling). | Update at next edit. |
| scope-and-sequence.md:275 | SOFT | precision | "the three other grade 12 frames on the calendar are history, Government and Economics" is true only of core frames. Calculus, Computer Science and others are also on the calendar. | "the three other core grade 12 frames" |

Counts: 6 FIRM, 4 SOFT.

For the layer above:
- frame.md, Course-level checks, Check 2 row: "Days 83 to 86, week 17". Day 86 falls in week 18 (the scope states this correctly).
- The e12-figurative-nuance progression row practises near-synonyms "in court opinions and addresses". The frame places L.5b on Swift and Austen, so the scope follows the frame. An owner may want the progression and the frame to agree.

For the layers below:
- s07.md:182 quotes the old day 105 note ("despite frame summary calling them excerpts").
- s01.md:232 quotes the old day 12 "No routine scaffolds".
- s05.md:146 quotes the old day 78 "Read Woolf chapter 3, whole assigned chapter".
- s02.md:261 quotes "about 32,608 words". It is now 31,804.
- The day 1 disclosure route should reach s01.
- Days 149 and 154 are listed as weekly paragraph slots, but their rows name no paragraph work.
- The Du Bois 8,000-word ceiling for chapters 1 and 3 is unverified (no local text, and the outside source was refused by the proxy: browser check). It may be low. Even at about 9,500 words, the 384 minutes still cover the reading at 80 words/minute. Unit planning should count it.

Checked:
- Day numbering is 1..160 with no gaps. Stretch counts are 15/23/12/18/11/16/18/36 plus 11 C days. Kinds are valid. assess is end x27, course x7, mid x1 (day 142, day 18 of 36). school_day is blank throughout and matches line 5.
- Week arithmetic (5 days a week) holds for the unit weeks, check weeks 11/17/25 and all 32 word-family slots. The slot days and family ranges match the scope table and the day notes.
- Every owned row's first assessed day comes after its first taught day, and every newly sampled code on the checks (51, 52, 83, 84, 85, 121, 122) was taught before.
- Seminar pairs per unit, conference rotas (10 x 4 = 40 minutes, 10 x 3 = 30), process closes 14/37/101/119/158, cold essays 52/84/122, and talk capacity (3x4, 4x3, 5x2 talks of 12 minutes; 36/36/30 over 3 days) all check out.
- Shorter-path minute splits all sum to 50, 40 and 35. The fold savings are 500/8,000, 400/6,400 and 350/5,600.
- Load arithmetic: 672, 480, 336/33,600 vs 32,400, 384/30,720/96 spare.
- Anchor counts: 18 = 11 + 7, 61.1 percent; 13/17 is 76.5; 27/46 is 58.7; 24/40 is 60.0. The text record matches all 35 ela-texts.csv rows and roles.
- All 30 grade 11 prerequisite day claims check against the grade 11 days.csv.
- Calendar leans (history, Government, Economics units and days; other checks in weeks 8/15, 23/32 and 8/17/30) match calendar.csv. S-IC.B.6 is grade 11 in math.csv.
- Facts: dates and authors (Twain 1883 ch. 9, Addams 1910 ch. 4, Frost 1916, Swift 1729, Austen 1813, Wilde 1895, Gatsby 1925, McKay 1919, Cullen 1925, Toomer 1923, Du Bois 1903 ch. 1/3 titles, Woolf 1929, Plessy 1896, Brown 1954, Tinker 1969, Mahanoy 2021, Walker 1829, Federalist dates). The Federalist local counts are exact. CCSS part wording was checked against the parts named.
- Content controls carried as the frame places them: suicide and support contacts, the satire limits, 1919 context, Wolfsheim after day 56, slur omissions, housing privacy, Challenger without footage, Plessy and Harlan, Mahanoy profanity, no student accounts with the paper path recorded as unfinished.

Not checked: unit plans, section plans, days, items.

The read found 6 FIRM. Fixed in the scope and re-checked:
1. scope-and-sequence.md lines 167 and 169: local Hamlet and Gatsby counts and their rates corrected to the reproducible repository counts.
2. scope-and-sequence.md line 124: the Frost return list no longer names the cold day 12.
3. scope-and-sequence.md line 201 and days.csv day 1: the frame's private reading and disclosure route added.
4. days.csv day 12: routine supports no longer withdrawn before check 1.
5. days.csv day 78: Woolf chapter 3 reading aligned to the ledger's halves.
6. days.csv day 105: false claim about the frame removed.

SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; frame.py check: 0 failures for this course; gate: 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"ss:english-language-arts-grade-12": {"docs/courses/english-language-arts-grade-12/scope-and-sequence.md": "e7fec49c1162cabe", "data/plans/english-language-arts-grade-12/days.csv": "6229f04dd775b797"}} -->
