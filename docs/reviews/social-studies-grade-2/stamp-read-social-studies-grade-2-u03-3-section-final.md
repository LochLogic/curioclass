STATUS: PASS
Line: section social-studies-grade-2 3.3 (trusted final read)

Read cold: the section plan docs/courses/social-studies-grade-2/u03-3.md in full and its twelve pieces (opener, resource strips, Local Resource Card, renewable cards, food chains, goods and services cards, cost chart, learning cards, gardener strip, repair cards, exit cards, exit key), against s03.md, days.csv rows 37 to 41, items.csv and wrongs.csv rows s03-X37 to X41b and the practice rows of days 37 to 41, sources.csv rows 37A to 41B and 38A to 38C, DEFAULTS.md, UNIT-PLAN.md and the lens. As found, the section failed on two FIRMs: the plan quoted X38b and X38c as open asks and said yes or no could not pass, while the items, cards and key ask yes or no with "Say how you know"; and day 37's six answered X37b and X37c on the reserved Fresh Cards before marking X37, which names two of the four workers and leaves the reeds line to elimination. Both are fixed in the plan; the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-3.md:31 | FIRM | copy differs from data | X38b and X38c quoted as "Where did the metal (the fuel) come from?" with the claim "both spoken asks are open, so yes or no cannot pass"; items.csv, cards-exits-37-41.md and the key ask "Did the new bench need new metal dug out of the ground? Say how you know." and "Did the dock make new fuel? Say how you know." | Done: the plan quotes the item stems, answers and wrongs, and says each ask needs a how-you-know reason, so a bare yes or no does not pass |
| u03-3.md:71-72 | FIRM | answer given away before the mark | X37b (sheep wool to the knitter) and X37c (quarry stone to the stonecutter) use the reserved Fresh Cards and are asked of the six in supported work before X37; with two of four workers named, the reeds line is left to basket maker or baker, the elimination plan point (1) set out to remove | Done: each of the six marks X37 at the table first, then is asked |
| u03-3.md:132 | SOFT | sample names the wrong thing | The Meets sample is "knows seedlings need room; seed tray; more seedlings"; Ana invents a planting board (cards-learning-day-41.md:25) | "knows seedlings need room; planting board; more seedlings" |
| u03-3/cards-exits-37-41.md:38 | SOFT | passable by a word | The Beekeeper Card's thought bubble prints "knows that ..."; X41 asks what the beekeeper learned, and X41b, asked first, names the smoker as the thing that helped | Print the bubble as a picture (bees calm in a puff of smoke) with no "knows" |
| u03-3.md:48, 51 (M, I) | SOFT | repair cannot be triggered | Day 40's whole-class repair is M "from X39" and day 41's is H or I "from X40", but M and I arise only in the spoken asks of the six, which the repair rule sends to a small group, never "many" | Route M and I to the small group, as for C |
| wrongs.csv s03-X39, s03-X37 to X37c (key-exits-37-41.md:22, 25, 28, 49) | SOFT | wrong does not fit the item | X39: "The orchard is circled" (M) on a labeling task; X37 to X37c: a wrong worker filed as O, "location has no connection to work" | For the layer above (below) |
| u03-3/cards-strips-day-37.md:15; u03-3.md:82 | SOFT | fact to firm up | Wheat is given as Wide Plain's natural resource (the plain's soil is the resource; wheat is the crop); iron ore is put under "made so slowly", which sources.csv 38A says its page does not cover | Resource: fertile soil (wheat grows); keep iron ore as "dug from the ground" with source to check |

Counts: 2 FIRM, 6 SOFT.

Items whose printed task or key changed: none (both fixes are plan text and timing).
For the layer above: (1) wrongs.csv s03-X39: shown "G is under the pressing plant and B is under the shop.", no letter, note "a maker and a seller taken for the grower and the buyer; no letter". (2) wrongs.csv s03-X37, X37b, X37c: the wrong worker is not O as the register words it ("location has no connection to work"); file with no letter ("a resource joined to the wrong job; no letter"), or add a register letter for it in s03.md field 6. (3) s03.md field 5 exit rows for days 37, 38 and 41 show the replaced exits (four resources, Resource Cycle Card, Cook Card); align to items.csv.
For the layers below: day 37's day file: the six mark X37 at the table before X37b and X37c. Day 38's day file: X38b and X38c are yes or no with "Say how you know".

Checked:
- Days, kinds, goals, codes, minutes (36 each) and item ownership (items 5 to 7) against days.csv and s03.md; six plus small group fit each block.
- Every exit stem, answer and wrong against items.csv, wrongs.csv and the key; shared-shape claims against the practice pieces.
- Renewal, reuse and refilling statements against sources.csv 38A to 38C; no real firm, brand or price; no family job, money or shopping asked; "cost" is the maker's.
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u03-3.md field 3: X38b and X38c quoted from items.csv.
2. u03-3.md day 37: the six mark X37 before X37b and X37c.
Checks: unitplan.py PASS for u03-3.md; plan.py prints only notes for days 37 to 41 (no line names a 3.3 file); printday.py and keypages.py clean; gate.py 0 new failing lines, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:3.3": {"courses/social-studies-grade-2/u03-3/blank-cost-chart.md": "61e68614a0b3614d", "courses/social-studies-grade-2/u03-3/blank-gardener-strip.md": "d10511b7d9520af9", "courses/social-studies-grade-2/u03-3/blank-local-resource-card.md": "0c19fa2c30459714", "courses/social-studies-grade-2/u03-3/cards-exits-37-41.md": "90158b01780b566c", "courses/social-studies-grade-2/u03-3/cards-food-chains-day-39.md": "088829000626dbe6", "courses/social-studies-grade-2/u03-3/cards-goods-services-day-40.md": "2615c20e3993e321", "courses/social-studies-grade-2/u03-3/cards-learning-day-41.md": "e427a1fe00dd0d40", "courses/social-studies-grade-2/u03-3/cards-repairs-37-41.md": "771c36881231c9a6", "courses/social-studies-grade-2/u03-3/cards-resources-day-38.md": "a667d40b0fa08bfa", "courses/social-studies-grade-2/u03-3/cards-strips-day-37.md": "47033d7b31f32832", "courses/social-studies-grade-2/u03-3/key-exits-37-41.md": "b4fef20bb6381368", "courses/social-studies-grade-2/u03-3/opener.md": "4aa9184739a19014", "docs/courses/social-studies-grade-2/u03-3.md": "c7c256a96abcb4b6"}} -->
