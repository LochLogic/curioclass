STATUS: PASS
Line: section social-studies-grade-3 1.4 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u01-4.md in full and its 13 pieces (blank-feature-card, blank-our-town-card, blank-region-card, cards-exits-11-15, cards-five-regions, cards-gull-cove, cards-land-water-pictures, cards-outlines-and-banks, cards-saddle-notch, cards-state-cards, key-exits-11-15, opener, overlay-answer-sample), against s01.md (field 5 R), days.csv rows 11 to 15, items.csv s01-E11 to E15, P15 and Q4 to Q6b, and sources.csv 12A to 14E. The five-region key sums to 50 and matches the unit plan's convention. Exits and keys agree, and minutes are 40 a day. As found, the section had 2 FIRM. The day 13 state cards said "not the states used on day 11" but held Oregon and Ohio, day 11's models. The day 13 outline card named the Midwest (or Northeast) as the other region, where the plan says the Southeast (or the Midwest). Separately, the opener said day 12 places only the states touching ours, while E12 checks every state of the region. All fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u01-4/cards-state-cards.md:10; key-exits-11-15.md:71 | FIRM | piece contradicts itself and plan | Oregon and Ohio are day 11's models | Oregon to Idaho (West), Ohio to Indiana (Midwest); practice key line updated (outside the built block) |
| courses/social-studies-grade-3/u01-4/cards-outlines-and-banks.md:12; opener.md:12 | FIRM | pieces contradict plan | Day 13's second region differs from plan day 13; opener's day 12 teaches only touching states, while E12 asks every state | Outline card: "the Southeast, or the Midwest if ours is the Southeast; never the Southwest"; opener day 12 now places every state of our region |
| courses/social-studies-grade-3/u01-4/cards-exits-11-15.md:10 | SOFT | labeling | "invented for practice" is to be printed on every card, including the real US maps for days 11 to 13 | Print it on the Fenmark and Hillford cards only |
| courses/social-studies-grade-3/u01-4/cards-exits-11-15.md:22 | SOFT | piece short of plan | The Southwest-class alternative (the West outline with six states labeled) is not printed | Add the West variant card |
| docs/courses/social-studies-grade-3/u01-4.md:46-48, 55 | SOFT | spelling | "colours", "neighbours", "labelled", "neighbour" | US spelling |
| courses/social-studies-grade-3/u01-4/opener.md:8 | SOFT | title | "Section 4 opener" | "Section 1.4 opener" |

Counts: 2 FIRM, 4 SOFT.

Items whose printed task or key changed: none
For the layer above: s01.md field 4 sets the day 11 retrieval miss at ten minutes; the section fits it in 7 inside existing time (fine, or reword the unit plan).
For the layers below: d013 should use the new state cards (Idaho and Indiana in place of Oregon and Ohio) and the Southeast as the second region.
Checked:
- days, kinds, codes, exits E11 to E15, Q4 to Q6 ownership, L and R never taught
- region lists, E13 bank, Fenmark key, Northeast overlay facts against 14A to 14E
- minutes: 40 on each of days 11 to 15
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. cards-state-cards.md and key-exits-11-15.md (practice key only): six fresh states not used on day 11.
2. cards-outlines-and-banks.md and opener.md: the day 13 region and the day 12 scope now match the plan.
Checks: unitplan.py PASS for u01-4; plan.py prints no line naming u01-4; printday.py and keypages.py clean; gate.py 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:1.4": {"courses/social-studies-grade-3/u01-4/blank-feature-card.md": "aea4a6556d0b9e50", "courses/social-studies-grade-3/u01-4/blank-our-town-card.md": "3ad9b62db398e2f0", "courses/social-studies-grade-3/u01-4/blank-region-card.md": "2c53abd29c1293d1", "courses/social-studies-grade-3/u01-4/cards-exits-11-15.md": "2e4b6a46affdb721", "courses/social-studies-grade-3/u01-4/cards-five-regions.md": "e6ece1cb00003532", "courses/social-studies-grade-3/u01-4/cards-gull-cove.md": "5fb626892640baac", "courses/social-studies-grade-3/u01-4/cards-land-water-pictures.md": "fd5c0b445e85f460", "courses/social-studies-grade-3/u01-4/cards-outlines-and-banks.md": "493ded67aae1eb16", "courses/social-studies-grade-3/u01-4/cards-saddle-notch.md": "b239f4c84ac63391", "courses/social-studies-grade-3/u01-4/cards-state-cards.md": "4cc6329168afd40e", "courses/social-studies-grade-3/u01-4/key-exits-11-15.md": "ba25f8f6b629ccf1", "courses/social-studies-grade-3/u01-4/opener.md": "f811557ef8342d67", "courses/social-studies-grade-3/u01-4/overlay-answer-sample.md": "65ec9bd7b32b8f92", "docs/courses/social-studies-grade-3/u01-4.md": "85525ff21720381b"}} -->
