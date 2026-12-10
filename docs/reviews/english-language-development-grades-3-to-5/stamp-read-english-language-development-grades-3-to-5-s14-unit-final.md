STATUS: PASS
Line: unit english-language-development-grades-3-to-5 14

Read cold: s14.md in full with its plan_facts view, the frame row for unit 14 and every frame line naming it, the scope's unit 14 section, grade 4 year map, retrieval table and year-end check, days.csv rows 253 to 269 (and 289, 296, 303, 304, 427 named in field 3), progression rows g4-la-argue and g4-si-argue with one hop (g3-si-argue, g3-la-inform), the ELD approach, lens, UNIT-PLAN fields, AGENTS read rules, and the ids in wida-2020-words.txt. The host was confirmed in ELA grade 4 (frame unit 3; ela-texts.csv names the 1816 New York memorial). Verdict as found: PASS with no FIRM. The bridge text is new, both parts of each carried LA Argue id are itemized, every teacher-judged item has look-fors and a meets / not-yet sample at each entry point, the exit tickets have prompts and two samples, the minutes add up on 254, 267, 268 and 269, and the withdrawal days match days.csv (5 and 6 after 257, 3 and 4 from 264, 1 and 2 lose the cloze before 267).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s14.md:62 | SOFT | item | In the bridge text each detail sits right after its reason, so item 1's pairing can be done by position | In a later revision, place the six-block detail after the cart sentence, or add a third detail that fits neither reason |
| s14.md:132-136 | SOFT | source | Error reasons A, B and D are teacher conjecture; the Source cell says "Teacher-made contrast" but not "from memory" (rule 16) | Append "; from memory" to the Source cells of A, B and D |
| s14.md:3 | SOFT | wording | "school days 93 to 109" for grade 4 days next to a day list whose school_day runs 253 to 269 | Say "grade 4 days 93 to 109" as unit 13 does |

Counts: 0 FIRM, 3 SOFT.

For the layer above:
- days.csv row 253 note and scope-and-sequence.md unit 14 "Sensitive ground": the list "the Oneida, Onondaga, Cayuga or Seneca Nations" drops the Mohawk Nation that the frame row 14 names; change to "the Mohawk, Oneida, Onondaga, Cayuga or Seneca Nations". (The unit plan names all five.)
- scope-and-sequence.md grade 4 year map, unit 14 row: "SI.4-12.Argue (owned)" contradicts the frame (Owned: None) and days.csv (review, owned in unit 9); change to "SI.4-12.Argue (review, owned in unit 9)". Units 15 and 16 have the same slip for SI Inform and SI Narrate.

For the layers below: none (no u14-*.md file exists).

Late leans:
- g4-la-argue leans on ela:e4-opinion (ELA grade 4 unit 3, week 21; the unit starts week 19): (c) the "Just in time" teach is already there. Day 253 reads a memorial paragraph aloud "just in time for students new to opinion writing" and names the claim, the grouped reasons and the close. It stands.

Checked:
- Day span, kinds (4/3/7/2/1), section, codes per day, assess days, retrieval on 254 and retrieval through use on 257, day list against days.csv (unitplan.py PASS).
- Carried LA ids marked ~; SI Argue as review with no SI item, matching frame and days.csv.
- Items 1 to 3: one ask, new case, key, error letters, samples at all three entry points; exit tickets 253 to 266 new cases apart from the host and the bridge.
- Minutes: 254 (2+10+13+3+2), 267 (2+4+5+18+1), 268 (2+3+23+2), 269 (3+20+5+2); marking 30 minutes a paper day.
- APPROACH fields: host-teacher note, change of audience 263, self-check 264, error reasons and remedies, family note in English and Spanish, sensitive ground for Haudenosaunee lands, newcomer, conversationally fluent (long-term) learner and disability notes, the language-or-disability line, entry point moves, logic model line.
- Field 3 links (289 to 296, 303 and 304, 427) against days.csv.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none
unitplan.py check: 0 failures on s14.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-development-grades-3-to-5:14": {"docs/courses/english-language-development-grades-3-to-5/s14.md": "db1141269236ae09"}} -->
