STATUS: PASS
Line: section english-language-arts-grade-1 3.10

I read the section plan docs/courses/english-language-arts-grade-1/u03-10.md in full. I also read the four pieces (opener, cards-exits-116-119, peer-strips-day117, reserved-word-lists-day119) and the four days. I checked them against s03.md, the days.csv rows, the items.csv rows, sources.csv f41, f42 and f44, the text g1-u3-01, DEFAULTS and ENGINES. The plan agrees with the unit plan and days.csv on days, kinds, codes, exits and minutes. It had four FIRM faults, all fixed in place, and it now passes both mechanical checks.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-10.md:40 and cards-exits-116-119.md (Day 119 response) | FIRM | content | The roadrunner retry card says feathers "match nearby plants. This helps the bird hide." sources.csv g1-u3-f44 says the camouflage claim is not stated by the source and was cut. Only "brown feathers with dark streaks" is supported. | Card is now "A roadrunner has brown feathers. The feathers have dark streaks." Heading Feathers, contents "Feathers, 2", glossary "streaks means long thin lines." |
| u03-10.md:28 | FIRM | content | The plan names one ending list (the 116 list) for all cohort days, with 116 examples. items A35 and A38 give different lists for 117 and 118. | Each day's list is now written out as in items.csv. The not-yet-seen example is "an ending dropped". |
| u03-10.md (days 116, 117, 118 Together, day 119 print) | FIRM | engine (I4) | The exit dictation word is also built or spelled in Together. Day 116 decoded and spelled sunset (exit sunset). Day 117 chained and spelled nicer (exit nicer). Day 118 decoded and spelled sunrise (exit sunrise). Day 119 dictated "The kite is up." (exit kite). | Words swapped: 116 spell baked and napkin, no sunset. 117 chain wide, wider, widest and safe, safer, spell safer and napkin. 118 decode hated, widest, napkin, inside, spell skated and widest. 119 dictate "Mike hid a note." |
| u03-10.md:150 (day 119 repair) | FIRM | one-adult | "Return slips privately" to 30 children plus display, sort, model and lead the group in 5 minutes. 30 slips at about 4 s is 2 minutes, which leaves about 3 for everything else. | Slips are laid face down on each desk before class. The plan and the day both say so. |
| u03-10.md (day 117 warm-up, review lines) | SOFT | handoff | The error E repair on 117 had no named place, and the 117 review cited only day 109 for a chain that uses -er/-est. | Added the E repair line to the warm-up and cited day 113 in 117's review. |

Counts: 4 FIRM, 1 SOFT.
Items whose printed task or key changed: none.
Data fixes for the lead:
- items.csv s03-X118bv2: the wrongs are "feathers | green", but "feathers" is the key. Change to "beak | green".
For the layer above:
- s03.md:141: the day 119 roadrunner card says "match nearby plants. This helps the bird hide." sources.csv g1-u3-f44 says the camouflage claim was cut. Change to "A roadrunner has brown feathers. The feathers have dark streaks." with a glossary meaning for streaks, not match. The section now uses this text.
- s03.md:143: the reserved retry list (rests, wishes, jumping, packed, filled, rested, ...) includes packed, which is a day 117 cohort word in items A35. The section uses a different list (lasts, buzzes, biting, ...). Change s03.md to the section's list.
For the layers below: none, all day faults are fixed (see the days report).
Checked / not checked:
- Checked: plan against s03, days.csv and items; the three exit cards and keys; bird facts against sources f41, f42, f44 and g1-u3-01 (Duck at the Pond, Heron by the Water); minutes (days 116 to 118 are 60+60, day 119 is 40+20, 40, 20); that no child page has a key.
- Not checked: art; every blind key (none looked wrong); data files other than rows named.
The read found 4 FIRM. Fixed and re-checked: (1) roadrunner card; (2) ending lists; (3) exit words out of Together; (4) slips laid out before class.
Checks after fixes: clean (daycheck 0 FAIL; dayshape no line for 3.10).

<!-- read-hashes {"section:english-language-arts-grade-1:3.10": {"courses/english-language-arts-grade-1/u03-10/cards-exits-116-119.md": "30f8307bfe827275", "courses/english-language-arts-grade-1/u03-10/opener.md": "722a0e54e3eb02ce", "courses/english-language-arts-grade-1/u03-10/peer-strips-day117.md": "6c4bd6fb35e32f59", "courses/english-language-arts-grade-1/u03-10/reserved-word-lists-day119.md": "882f52e6217587e8", "docs/courses/english-language-arts-grade-1/u03-10.md": "d93e8622b8915e7b"}} -->
