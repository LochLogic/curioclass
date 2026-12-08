STATUS: PASS
RIPPLE: opener.md of 4.5 only; no item stem, key or picture changed
Line: section social-studies-grade-3 4.5 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u04-5.md in full and its eleven pieces (opener, claim frame, exit cards and key, day 87 review cards and key, day 88 packet and key, redo cards and key, written moves). Checked them against s04.md, the unit's days.csv rows, items.csv and wrongs.csv rows (E86, P86i, E87, Q1 to Q9b, P87b to e, F89a to r), sources.csv rows U4F to U4X and UNIT-PLAN.md. The plan agrees with the unit plan on days, codes, Q8 ownership, the 2, 1, 0 scale and the D1.1 revision rule. The owner's day 88 goal wording and the fixer's two-nations-of-our-region Q1 are carried into the packet and key. Every day adds to 40: 86 is 5+8+10+15+2; 87 is 5+5+28+2, with review 1+4x6+3; 88 is 5+30+5, with Q1 to Q6 at 3 each plus 6 and 6; 89 is 5+25+10, with 4x5+3 = 23 of 25. Packet facts match their source rows (Narragansett pages, the 1854 treaty preamble, Mashpee and Cherokee pages). As found, one FIRM: the opener called Record A "a made-up regional map record", but it is a real nation's map drawn from the tribe's own pages. Fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u04-5/opener.md:18 | FIRM | wrong content | Record A described as "a made-up regional map record"; s04.md:71 and packet page 1 make it the Narragansett map drawn by Curio Class from the tribe's own pages (U4F, U4G) | Fixed: "a Narragansett map of part of our region, drawn by Curio Class from the tribe's own pages, with numbered dots and the Charlestown offices, no border" |
| docs/courses/social-studies-grade-3/u04-5.md:36; courses/.../cards-redo-day89.md:16 | SOFT | redo item | The Q1 redo Pair Card (F89a, F89b) sets the Mashpee Wampanoag beside the Cherokee Nation, outside the region, while Q1 now compares two nations of our region | Item rows: list for the layer above; not changed |
| courses/.../packet-day88.md:79 | SOFT | source | Record D gives "seven treaties" only. s04.md:74 asks for the tribe's actual line about its land base eroding, and the unit plan's Q7 key (s04.md:86, 101) uses land loss. sources.csv U4O records only the seven treaties | Settle above (see below); the packet follows its source row |
| courses/.../cards-exits-86-87.md:39 | SOFT | exit | The E87 legend "[#] = common lands named on the Tribe's page" lets Ask 1 be read off the key | Legend: "[#] = places named on the Tribe's page" (item picture: list, not changed) |
| courses/.../cards-day87-review.md:10, 28 | SOFT | practice | "All cases are new", but round 4 reuses earlier cards (line 34). The Reedham card never says people lived by the marsh, yet key line 16 says so | "Rounds 1 to 3 are new"; add "Reedham stands beside the marsh." |
| courses/.../packet-day88.md:56-58 | SOFT | layout | The Q8 asks are printed on page 2, but Record D is on page 4, and the day runs Q8 last | Move the Q8 asks after page 4 |
| docs/courses/social-studies-grade-3/u04-5.md days 86, 87 | SOFT | gate | plan.py shape-note: the day has an exit but no "Shared shape" note (already in the baseline) | Add a Shared shape note under each day |

Counts: 1 FIRM, 6 SOFT.

Items whose printed task or key changed: none
For the layer above:
- s04.md:132 and :155 (exit 86: a nation-authored map in an invented region; a "made-up nation map") disagree with items.csv s04-E86, E86b and P86i and with the section (a made-up town, no invented nation). Align s04.md to the town.
- s04.md:86 and :101 Q7 key "What did the parties agree to?" contradict key-day88.md:12: the printed preamble does not answer it. s04.md:74 asks for the land-erosion excerpt, but sources.csv U4O and Record D carry only "seven treaties". Pick one and align the unit plan, U4O and Record D.
- items.csv s04-F89a, F89b, F89o, F89p: replace the Cherokee Nation card with a nation of our region (for example the Penobscot Nation from its own pages), so the Q1 redo matches Q1.
For the layers below: day files 86 to 89 not opened; none.

Checked:
- Days, kinds, codes, minutes against days.csv and s04.md; owned item Q8; redo bank against the component table
- Packet records against sources.csv U4F, U4G, U4H, U4O, U4P; redo cards against U4X, U4K; invented cases marked
- Keys against items.csv and wrongs.csv; sensitivity (no invented nation, real nations by their own names, removal plain)
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. opener.md:18, Record A described correctly.
Checks: unitplan.py check PASS for u04-5.md and s04.md; plan.py check prints only the baseline shape-note lines for days 86 and 87; gate.py --course social-studies-grade-3: 0 failing findings, not blocking, no new failing line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-3:4.5": {"courses/social-studies-grade-3/u04-5/cards-day86-frame.md": "8803b89fdedfce09", "courses/social-studies-grade-3/u04-5/cards-day87-review.md": "3fc0481688acac45", "courses/social-studies-grade-3/u04-5/cards-exits-86-87.md": "a20c318d1d822d17", "courses/social-studies-grade-3/u04-5/cards-redo-day89.md": "d2bd39d43d0c8066", "courses/social-studies-grade-3/u04-5/key-day87-review.md": "bc151c72f32753fb", "courses/social-studies-grade-3/u04-5/key-day88.md": "19e88c1a39cf246e", "courses/social-studies-grade-3/u04-5/key-day89.md": "a0617a3023f7360b", "courses/social-studies-grade-3/u04-5/key-exits-86-87.md": "e918b37bdcc360af", "courses/social-studies-grade-3/u04-5/opener.md": "9dd4d9dc2b548215", "courses/social-studies-grade-3/u04-5/packet-day88.md": "089673378c325ad5", "courses/social-studies-grade-3/u04-5/written-moves-day89.md": "78caee503a5530ab", "docs/courses/social-studies-grade-3/u04-5.md": "1760d71f0c9903b5"}} -->
