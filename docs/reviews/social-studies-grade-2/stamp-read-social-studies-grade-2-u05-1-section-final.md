STATUS: PASS
Line: section social-studies-grade-2 5.1 (trusted final read)

Read in full: the section plan u05-1.md and its ten pieces (blank-chain-strip, cards-anna-arrival, cards-chain-day-59, cards-exits-58-59, cards-five-reasons, cards-repairs-59-60, family, key-exits-58-59, opener, record), judged against s05.md, the days.csv rows for days 58 and 59, the items.csv and wrongs rows for s05-X58 to X59c and s05-P58/P59, DEFAULTS.md, UNIT-PLAN.md and the social studies lens. The plan's field 3 copies match items.csv word for word, the days run 35 minutes each (4+3+3+9+11+3+2; 5+3+8+6+8+3+2), the exits are new cases with fair keys, the invented people are marked, and no child is asked about family or origins. The Anna Arrival card was checked against the National Park Service EI-89 page (18 in 1920, Yugoslavia as the page names it, met by mother and aunt, "We all cry", interview 12 September 1991): it holds. Verdict as found: PASS, no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-2/u05-1.md:67 | SOFT | self-consistency | The day 58 shared-shape note says X58b is "heard on the exit"; line 64 and cards-exits-58-59.md:17 have the six mark X58 first and then answer X58b in the pairs work. | Replace "heard on the exit" with "heard in the pairs work after the six mark X58". |
| docs/courses/social-studies-grade-2/u05-1.md:79 | SOFT | order | The plan hears X59c in the pairs work and X59b at the exit; the exit card (cards-exits-58-59.md:23) orders X59b first, then X59c. With one ask per child (field 3) no answer is given away, but the order differs. | Write "X59; X59b and X59c are heard from the six, one ask each, in the order the exit card gives". |
| docs/courses/social-studies-grade-2/u05-1.md:78 | SOFT | time | The 8-minute day 59 pairs work holds the six (about 4.5 minutes) and a small group for the other repair letter. If the small group takes its 5 minutes, that is 9.5 minutes. | Let the small group take the minutes left after the six (about 3), or move it to day 60 as field 4 already allows for K. |
| courses/social-studies-grade-2/u05-1/record.md:13 | SOFT | cross-section | "Each child says the lines of items 1 to 7 to the teacher by sevenths across the sitting" contradicts u05-4.md field 3, where at most 4 children speak. Either way most day 70 cells stay blank (see the 5.4 report's FIRM). | Bring it into line with whatever the layer above settles for day 70. |
| docs/courses/social-studies-grade-2/u05-1.md:5, :112 | SOFT | sourcing | Every Anna fact is still marked "source to check", but this read matched the card to the EI-89 page. | Record the EI-89 page as checked when sources.csv rows exist. |

Counts: 0 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: s05.md field 5 makes sections 5.1 and 5.2 the owners of items 1, 3 and 4. items.csv gives s05-E1 to E4 to unit 5.4 and s05-E7 to E12 to unit 5.2, and this plan follows the data ("owns none"). Set the s05.md owner cells to "section 5.4" (item 1) and "section 5.2" (items 3 and 4), or change the item rows.
For the layers below: none

Checked:
- days, kinds, codes, retrieval (day 58 continents, grade 1 ordering on day 59) and minutes against days.csv and s05.md
- X58 to X59c: copied word for word, one ask each, new cases, keys credit every right answer, letters from the register
- pieces: story cards invented and labeled; the Anna card checked against its NPS page; the chain strip and repair cards match their uses; the family note is in English and Spanish and asks for no disclosure
- safety and sensitivity: no family story, no status questions, passing allowed
Not checked: day files.

The read found 0 FIRM. Fixed and re-checked: none
Checks: unitplan.py PASS u05-1.md; plan.py reports no line naming u05-1.md; gate.py reports 0 new failing findings (9 new orphan notes, all in other units); printday.py and keypages.py report no FAIL. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:5.1": {"courses/social-studies-grade-2/u05-1/blank-chain-strip.md": "27325618d6b9bdd4", "courses/social-studies-grade-2/u05-1/cards-anna-arrival.md": "5404a0d36a94dc78", "courses/social-studies-grade-2/u05-1/cards-chain-day-59.md": "c2d9867d8a0360b7", "courses/social-studies-grade-2/u05-1/cards-exits-58-59.md": "66a5c0090a125e92", "courses/social-studies-grade-2/u05-1/cards-five-reasons.md": "8a0bbadb733c21b2", "courses/social-studies-grade-2/u05-1/cards-repairs-59-60.md": "b8b187ac774542ac", "courses/social-studies-grade-2/u05-1/family.md": "eba51cc4a6fcf8cd", "courses/social-studies-grade-2/u05-1/key-exits-58-59.md": "ee1b10de35393f32", "courses/social-studies-grade-2/u05-1/opener.md": "11da3ba5311cf8fb", "courses/social-studies-grade-2/u05-1/record.md": "c74edf89929e9737", "docs/courses/social-studies-grade-2/u05-1.md": "bd089a7aae94ef14"}} -->
