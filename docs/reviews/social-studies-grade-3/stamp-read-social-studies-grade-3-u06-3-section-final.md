STATUS: PASS
Line: section social-studies-grade-3 6.3 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-3/u06-3.md and its six pieces (opener, cards-day130, cards-day131, cards-day132, cards-exits-130-132, key-exits-130-132). I judged them against s06.md, the days.csv rows for days 130 to 132, the s06 rows of items.csv and wrongs.csv, and the ss3-founding-ideas progression row. The facts check out: New Jersey's 1776 "all inhabitants... fifty pounds... twelve months" and the 1807 limit to white male taxpaying citizens; Freeman and Brom's 1781 jury verdict; the Liberty Bell ordered in 1751 and named in 1835; the Statue dedicated in 1886 with its broken shackle and the Black press view; the anthem's 1814 origin; the 14 June 1777 flag resolution wording. The sensitivity controls hold: plain naming, present tense for Native nations, no role play, no required patriotic act, the stop card. Each day adds up to 40 minutes. As found, there were 3 FIRM: one exit stem did not match its item, the plan's day 132 record part contradicted its own shape note, and the opener's claim about packet C contradicted the plans above. All three are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u06-3/cards-exits-130-132.md:36 | FIRM | copy of data not word for word | The printed E132b dropped "then" from the item stem ("...treated equally then?"), which changes the time the question asks about. | "then" restored to match items.csv. (done) |
| docs/courses/social-studies-grade-3/u06-3.md:91 | FIRM | plan contradicts itself and the item | The day 132 Record part said "why it was made and one idea it stands for" on a five-row card. The plan's own shape note (line 85), the piece and item s06-P132a (and the unit plan goal map) order the five Pine Ford captions by year. | Part rewritten: order the five Pine Ford captions by year (P132a); the six heard each say why one was made and what it stands for. (done) |
| courses/social-studies-grade-3/u06-3/opener.md:38 | FIRM | piece contradicts plans above | "Packet C has no invented persons" contradicts s06.md field 5 C (cases including a free woman, a free Black man, an enslaved person and a Native nation), the days.csv day 135 note ("the Native nation case") and this plan's line 27 ("packet C's persons"). | Line now names packet C's own cases and says they differ from teaching. The cases were added to packet C in 6.4. (done) |
| courses/social-studies-grade-3/u06-3/cards-exits-130-132.md:24 | SOFT | exit copyable | The Reza card adds "and is a citizen of it" (the plan's card does not), so "still a citizen?" can be copied. A child with error D can still miss it. | Use the plan's wording ("born in that state; owns none"). |
| courses/social-studies-grade-3/u06-3/cards-exits-130-132.md:14 | SOFT | weak exit | The Oneida card says nothing about voting, so "no" is a default answer. The unit plan's ask ("does a nation's decision prove every member could vote") is stronger. | See For the layer above. |
| courses/social-studies-grade-3/u06-3/cards-day131.md:18-20 | SOFT | grammar | "A 1802", "A 1801", "A 1803". | "An 1802", "An 1801", "An 1803". |
| courses/social-studies-grade-3/u06-3/cards-day131.md:21 | SOFT | not fresh | The sort's Oneida card repeats day 130's teaching sentence word for word, though the plan calls the sort's cases fresh (it does except this card). | Use a second sentence from the nation's page. |
| docs/courses/social-studies-grade-3/u06-3.md:110 | SOFT | stale support | Access names a word bank for the symbol card; the card is now a year ordering. | Drop or repoint the word bank. |

Counts: 3 FIRM, 5 SOFT.

Items whose printed task or key changed: s06-E132b (printed stem restored to the item's wording, adding "then").
For the layer above:
- s06.md field 5, "Day 132 practice record" paragraph: it asks for why-made and idea rows on the five real symbols; its goal map and items s06-P132a order five Pine Ford captions. Rewrite the paragraph to the goal map.
- items.csv s06-E130: consider the unit plan's stronger stem ("Does the nation's decision prove every member could vote in a state?").
For the layers below: re-check day 132's day file against the revised record part and day 132's printed E132b (the gate showed no "changed upstream" line).

Checked:
- The plan against s06.md, days.csv 130 to 132, items and wrongs rows (E130 to P132a, Q2d, Q2e, Q3, Q3b, R3)
- Every exit stem, word for word
- Facts against the NPS, New Jersey and Journals summaries, from knowledge
- Sensitivity (Native nations, enslavement, women, Barnette); minutes; error routing to days 131 to 133
Not checked: day files; the Oneida and NPS pages were not re-opened.

The read found 3 FIRM. Fixed and re-checked:
1. cards-exits-130-132.md: the E132b stem now matches items.csv.
2. u06-3.md: the day 132 record part now matches the shape note, P132a and the piece.
3. opener.md: packet C's cases are described, matching the plans.
Checks: unitplan.py PASS for u06-3.md. plan.py: only the baseline course-wide FAIL shape-note lines for days 130 and 131. printday.py and keypages.py report no FAIL. gate.py reports 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:6.3": {"courses/social-studies-grade-3/u06-3/cards-day130.md": "fbc0b40deb658e2a", "courses/social-studies-grade-3/u06-3/cards-day131.md": "61ef91c37abe7fa1", "courses/social-studies-grade-3/u06-3/cards-day132.md": "f5a1c3a76121ec77", "courses/social-studies-grade-3/u06-3/cards-exits-130-132.md": "a80dc4a2eac18248", "courses/social-studies-grade-3/u06-3/key-exits-130-132.md": "ac3bffef45244835", "courses/social-studies-grade-3/u06-3/opener.md": "82d693695da9062e", "docs/courses/social-studies-grade-3/u06-3.md": "0ed485d08eaf0a9e"}} -->
