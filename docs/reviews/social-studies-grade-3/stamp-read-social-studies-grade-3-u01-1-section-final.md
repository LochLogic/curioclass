STATUS: PASS
Line: section social-studies-grade-3 1.1 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u01-1.md in full and its 13 pieces (biography-fallback-card, blank-before-action-after, blank-day2-record, cards-draft-questions, cards-exits-1-2, cards-garden-readings, cards-library-volunteer, family, jo-card, key-exits-1-2, opener, readiness, record), against s01.md, days.csv rows 1 and 2, items.csv s01-R1 to R3, E1 to E2c, Q10, Q11, sources.csv 1C to 1E and DEFAULTS.md. Days, codes, readiness, exits and minutes (40 and 40) agree with the unit plan and days.csv. As found, the section had 2 FIRM: two pieces described day 1's biography boxes as before, action and after (the plan's who, where, who cares today, kept deliberately apart from E1's shape), the opener said no error letter is met although the plan meets H, O and J; and the fallback card stated an "Emerald Necklace" fact the ledger's reads of 1C to 1E do not hold, with an Ask line in E1's own shape. Both fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u01-1/opener.md:16, :28; blank-before-action-after.md:16 | FIRM | pieces contradict the plan | Day 1 said to use before, action and after boxes (practice in E1's shape, which plan fields 5 and 6 rule out); opener said no error letter is met on days 1 and 2, but field 4 meets H, O and J | Opener day 1 line now names the who, where, who cares today boxes in plan order; errors line names H, O, J; blank says day 2 only |
| courses/social-studies-grade-3/u01-1/biography-fallback-card.md:12, :14 | FIRM | claim the ledger does not support; shape | "a chain of Boston parks that the National Park Service describes as the Emerald Necklace" is in no ledger read (1C to 1E); Ask "What did he do? What changed?" is E1's shape | Now "one of several Boston parks that Olmsted designed" (1E); Ask matches the plan's three boxes |
| courses/social-studies-grade-3/u01-1/cards-garden-readings.md:13-14 | SOFT | weak exit | The model priority cards read "best" two ways; E2c then asks which word in "the best spot" reads two ways, so the exit word is the modeled word (the day already swaps to "good") | Print the priority cards with "good" (and the plan's day 2 line 73 to match) |
| docs/courses/social-studies-grade-3/u01-1.md:32 | SOFT | spelling, copy | "neighbours"; plan calls the E1 card "Sign Card" and quotes stems that differ from items.csv (Bridge Card) | US spelling; use the items.csv names and stems |
| courses/social-studies-grade-3/u01-1/record.md:15 | SOFT | layer above inconsistent | End looks scored 2/1/0 per look-for; s01 field 5 says present/partial/missing but field 7 and u01-6 say 0 or 1 per component | Settle one scale in s01 (see For the layer above) |
| courses/social-studies-grade-3/u01-1/readiness.md (R1, R3) | SOFT | double judgment | R1 and R3 both ask for an action Jo took (unscored access look) | Make R3 ask what quality the action shows |
| docs/courses/social-studies-grade-3/u01-1.md:58 | SOFT | length | Plan says the biography is about 250 words; the fallback card is about 90 | Say "about 100 to 250 words" |

Counts: 2 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: s01.md field 5 says look-fors are marked present, partial or missing, while field 7 says 0 or 1 per component: choose one scale (record.md uses 2/1/0). s01.md E2 ("a class must pick a good place for a bike rack at the library") differs from items.csv s01-E2 to E2c (school bike rack, "the best spot"); align the unit plan's exit table to items.csv. sources.csv 1E's read could add the Emerald Necklace name if the page holds it.
For the layers below: d002 already writes the garden strips with "good"; d001 timing (3 side-table children at 45 seconds) differs from the plan's 5 at 1 minute.

Checked:
- days, kinds, goals, codes, readiness (R1 to R3), exits E1 to E2c, Q10/Q11 ownership, family note, safety (no home, family or origin disclosure)
- pieces against keys (draft and garden card keys correct), facts on the fallback card against sources.csv 1C to 1E
- minutes: day 1 6+15+5+10+4=40; day 2 10+9+8+9+4=40
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. opener.md and blank-before-action-after.md: day 1 boxes and the error line now match the plan.
2. biography-fallback-card.md: the unsupported Emerald Necklace clause cut and replaced with a 1E fact; the Ask line now follows the plan's boxes.
Checks: unitplan.py PASS for u01-1; plan.py prints no line naming u01-1; printday.py and keypages.py clean; gate.py 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:1.1": {"courses/social-studies-grade-3/u01-1/biography-fallback-card.md": "ded0c5a527d39062", "courses/social-studies-grade-3/u01-1/blank-before-action-after.md": "31627f82c9e7f093", "courses/social-studies-grade-3/u01-1/blank-day2-record.md": "7cb7a162f39babd4", "courses/social-studies-grade-3/u01-1/cards-draft-questions.md": "b26c07f664aa63b2", "courses/social-studies-grade-3/u01-1/cards-exits-1-2.md": "23addeda462d7020", "courses/social-studies-grade-3/u01-1/cards-garden-readings.md": "926ccc595f1d833b", "courses/social-studies-grade-3/u01-1/cards-library-volunteer.md": "a54a84378a99b3e7", "courses/social-studies-grade-3/u01-1/family.md": "47558ede834df969", "courses/social-studies-grade-3/u01-1/jo-card.md": "1b308f0b2c41a80b", "courses/social-studies-grade-3/u01-1/key-exits-1-2.md": "ccd02b4353c94b0b", "courses/social-studies-grade-3/u01-1/opener.md": "10e0260e78049c5d", "courses/social-studies-grade-3/u01-1/readiness.md": "8f40943745cd69d1", "courses/social-studies-grade-3/u01-1/record.md": "f86b37c27794b652", "docs/courses/social-studies-grade-3/u01-1.md": "f72c53600c13c827"}} -->
