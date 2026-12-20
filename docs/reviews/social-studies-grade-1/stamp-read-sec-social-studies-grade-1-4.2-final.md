STATUS: PASS
Line: section social-studies-grade-1 4.2

Read in full: docs/courses/social-studies-grade-1/u04-2.md and the 11 pieces in courses/social-studies-grade-1/u04-2/ (opener, three card pieces, key, two stories, read-aloud, drawing sheet, exit cards), against s04.md, the days.csv rows 35-37, items, wrongs, handbacks and materials rows, DEFAULTS, ENGINES and the lens. Days, kinds, goals, codes, minutes (30 each, parts sum to 30), exits and owned items agree with the data; the exit cases, wrong answers and keys match word for word. Pieces exist, are read aloud for grade 1, and no child page prints a key. One ladder gap (E9, captain versus government, taught nowhere) and one plan-level claim that fed a false review were found and fixed in the plan and day files.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u04-2.md:78 (day 36 Teach) | FIRM | ladder | End item s04-E9 ("show why a team captain is different from a government") is listed on days.csv row 35, but day 35 never mentions government and day 36 never contrasts it with the captain; nothing teaches it | Added "Contrast a team captain, who leads a team, with a government." to the day 36 Teach part (and the same idea to d036 Teach) |
| courses/social-studies-grade-1/u04-2/key-cards-offices-and-helpers.md | SOFT | key | Key gives no good/service key for the day 36 sort cards; the fire station is a building (good) and firefighters' work a service | Fixed in d036 (see days report); story-town-card-and-jar.md already says it |
| u04-2.md:81 (day 36 exit) and cards-exits-35-37.md | SOFT | other | Day 36 exit choice picture (many coins into one jar) is the same picture taught on day 36, so it can be chosen by matching the picture | Leave; the pool case is new |
| u04-2.md:106 (day 37 practice) | SOFT | other | Handbacks.csv has no row for error S (day 36 to 37), though day 37 re-sorts for S | Data note below |

Counts: 1 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: handbacks.csv: add `36,37,s04-X36,own,2,S,re-sort two cards, shop or government` (day 37 re-sorts for S in the small group; no row now). days.csv row 35 maps "a team captain = s04-E9" but the government contrast is on day 36: optionally move that mapping to row 36.
For the layer above: none
For the layers below: day 37 "Review citizen from unit 3" was false (citizen is new in unit 4, s04 field 2); fixed in d037. Day 36 fire station signal key and materials/print mismatches fixed (see days report).
Checked / not checked:
- Checked: plan vs data, vs unit plan limits (offices not people, belonging versus voting, Navajo present tense, no term length), facts (Article II four-year term and duty, governor, mayors elected in many cities, Navajo offices per s04).
- Not checked: the sensitivity read itself (a gate the plan names), local state office facts, source pages online.
The read found 1 FIRM. Fixed and re-checked: 1. u04-2.md day 36 Teach now contrasts captain and government (E9).
Checks after fixes: clean

<!-- read-hashes {"section:social-studies-grade-1:4.2": {"courses/social-studies-grade-1/u04-2/cards-exits-35-37.md": "6719f0ee876d4516", "courses/social-studies-grade-1/u04-2/cards-offices-and-helpers.md": "7c2f6531b811d41a", "courses/social-studies-grade-1/u04-2/cards-repairs.md": "4e155840ef89f96e", "courses/social-studies-grade-1/u04-2/key-cards-offices-and-helpers.md": "ab417b8ec8d080cb", "courses/social-studies-grade-1/u04-2/opener.md": "c47b3bbe666c7e27", "courses/social-studies-grade-1/u04-2/readaloud-navajo-nation.md": "f87ef1d64de6ed2f", "courses/social-studies-grade-1/u04-2/sheet-draw-everyone-uses.md": "8e154f066c431c7d", "courses/social-studies-grade-1/u04-2/story-term-strip-and-citizens.md": "d31b45dec9262c9b", "courses/social-studies-grade-1/u04-2/story-town-card-and-jar.md": "b9b0239404698bd6", "docs/courses/social-studies-grade-1/u04-2.md": "320c6bd022dfb604"}} -->
