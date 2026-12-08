# Key read: social-studies-grade-3, unit 1 (full read, cold)

- Reader: Claude (cloud), 2026-12-08. I did not write, read, review or fix any part of this unit before this run.
- Run: social-studies-grade-3-u01-20261208-1
- Items: 99. Solved cold: 95. Unsolved: 4 (s01-E14, s01-E14b, s01-E14c, s01-E14d). Exposed: none.
- Result: 5 items with a blocking fault (s01-E8c, s01-E15, s01-E21, s01-Q2e, s01-Q7). Two unsolved items
  (s01-E14, s01-E14b) also have a blocking fault, reported below but kept out of `--bad` because they are unsolved.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: the job file (/tmp/ss-sec/g3-key-u1.md), CLAUDE.md (shown to me by the
harness), packet.md, answers.csv, and these pages through `keyread.py view` with `--for`:
u01-1/jo-card.md, u01-1/cards-exits-1-2.md, u01-3/cards-exits-7-10.md, u01-4/cards-exits-11-15.md,
u01-4/cards-five-regions.md, u01-4/cards-outlines-and-banks.md, u01-4/d012.md, u01-5/cards-exits-16-18.md,
u01-6/packet-day23.md, u01-2/cards-world-grid.md, u01-1/blank-day2-record.md, u01-6/blank-question-record.md,
u01-6/d020.md, u01-1/cards-draft-questions.md, u01-3/blank-school-grounds-frame.md, u01-3/d010.md, u01-6/d022.md.
No picture was named by the packet or by any view.

After reveal: reveal.md, AGENTS.md, u01-4/key-exits-11-15.md (to settle E14 and its drawing notes) and
u01-3/key-exits-7-10.md (to settle E8c).

## Samples used (Sample for checking keys only. Not class data.)

The job file allowed made-up samples for class data and a child's earlier work. I used:
- Our region: Midwest (for E12, Q4 to Q4f, Q5).
- Map L: river bend on the west, an old mill as the historic landmark on the east, north arrow up, mill 3 bars from
  the bend, Riverside Road along the bend on both maps (1890 and 2026), a road bridge only on 2026 (Q1 to Q1c, Q6,
  Q6b, Q8, Q8b).
- Board questions on day 20: the five helpful cards of cards-draft-questions.md (E20, E20b).
- Day 2 record, day 20 record and revised school-grounds map: invented entries (Q10 to Q13, Q2f, Q2g).

The key's own samples (Northeast region, an old bridge on L) differ from mine, but each key says the class overlay
governs, and my answers fit the key's rule. No mismatch comes from the sample choice.

## Blocking faults (in `--bad`)

1. **s01-E8c** (stage: page, cards-exits-7-10.md Day 8). The Reed Pond Card description names a pond, creek, hill
   and gate and the bar distance, but no legend, and the drawing has no notes either. The key answer is "The legend".
   The stem also says "that symbol" with nothing it points to (E8b asks for a feature, not a symbol). A child given
   a card drawn to these words may find no legend to name. Change: add to the Day 8 card "and a legend with a symbol
   for each", and reword the stem to "Which part of the map told you what the pond's symbol stands for?"
2. **s01-E15** (stage: data, item steps). The steps require "says could or might", but the stem does not ask for a
   hedge. "The bridge lets the road cross the river at Hillford" is a right answer the steps would mark wrong. Change:
   move the hedge to a plus ("could or might is a plus, not needed"), keeping error G (a feature taken as proof) as
   the wrong answer; or print "Use could or might" in the stem.
3. **s01-E21** (stage: data, item steps). Same fault: steps require "hedged, such as might, could or think", but the
   stem ("why might the town be there?") asks for no hedge, and "Because the roads cross there and a market opened
   by the crossing" would be marked wrong. Q9, the end-of-unit claim, has no hedge step, so the unit is inconsistent.
   Change: as for E15.
4. **s01-Q2e** (stage: page, packet-day23.md G). The stem asks for "a title that names the place", but the park on
   card G has no name: only the packet heading calls it "a made-up park", and the words children read name no park.
   The key's only right sample is "A Made-up Park"; a child writing "Park Map" or "The Park" is not covered, and a
   teacher could mark it either way. Change: give the park a name in G's printed words (for example "Linden Park")
   and key that name, or key "any title that says it is the park, such as Park Map" with "Map" alone as the wrong one.
5. **s01-Q7** (stage: data, item steps). The key answer includes the history page line "much of the salmon fishing
   was done in the Elwha River" (past), but the steps require "in the present tense". A child who gives that past
   line, which is something the tribe says about salmon, is right by the answer and wrong by the steps. Change:
   replace "in the present tense" with "does not place the tribe only in the past".

## Blocking fault on unsolved items (reported, not in `--bad`)

6. **s01-E14, s01-E14b** (stage: page, cards-exits-11-15.md Day 14 and the drawing notes in key-exits-11-15.md).
   The stems say "Use the key", and the answers say "as the key shows", but the drawing notes give the panel's key
   only two entries: brown triangles are mountains, a wavy blue line is a river. Nothing in the panel's key names a
   cape or a bay, so for A and B the child must use the day 14 page definitions, not the key. The student card page
   also says the key "names the shapes of land and water in words", which does not match the notes. Change: add
   "cape: land that sticks out into water; bay: water that curves into the land" to the panel's key in the drawing
   notes, so card page, notes and key agree. Also, wrong answer "It is the green one" names a color the panel does not
   have (small).

## Small faults (logged, not in `--bad`)

- **s01-R1 and s01-R3** (data): both accept the same actions (asked the gardeners, organized the signs), so R3 adds
  nothing R1 does not see. Readiness, no score. Suggest: R3 asks what the action shows about Jo.
- **s01-Q2f** (data): the answer says "with direction and about how far", but the steps check direction only.
  Suggest: either add distance to the steps (the day 10 page asks for one distance) or drop it from the answer.
- **s01-Q2g** (data): the steps accept a bar "in paces or meters", while E10d, E7c, E8, E22 and Q2d use "steps" as
  error D. Paces are fine on the school grounds, but say so: "paces the class measured, not a bar counted as steps".
- **s01-Q6** (data): the stem asks for a "waterside road", but the key's sample circles "the bridge" and the answer
  says "crossing or road by water". Suggest: match the stem to the key ("the road or crossing by the water") or the
  key to the stem.
- **s01-Q8b** (data): the steps require both map dates, but the right sample "The stream stayed on both maps" gives
  none. Suggest: "The stream is on both maps, 1890 and 2026" (with the overlay's dates).
- **s01-Q8d** (data): the steps require both the long-ago and the today lines, but the right sample "Salmon still
  matter to the tribe" shows only one. Suggest a sample that uses both.
- **s01-Q1b** (data): wrong answer "Up is north" is labeled error C, but the key's own sample has the arrow pointing
  up, where up is north. Suggest: "North, because north is always the top of the page."
- **s01-Q9b** (data): wrong answer "P1 only" carries the note "two sources named but evidence from one", which does
  not describe it. Suggest: "(one source named where two are asked)".
- **s01-Q4e** (data): Q4d and Q4f offer "no coast", but Q4e has no fallback when the class's map labels no range.
  Every region of the key has some labeled upland, so a child can answer if R labels it; say in the key that the
  teacher checks R labels one range for the class's region.
- **s01-Q2f, s01-Q2g, s01-Q10 to s01-Q13** (page): not printed on d023. The keys for Q2f say "judged from the day
  10 map revised on day 22"; Q10 to Q13 do not say they are judged from the kept day 2 and day 20 records. Suggest
  the same line in each.
- **s01-E9b** (data): no wrong answer row; the n value is 1148, out of the unit's run of numbers.
- **s01-Q9 with s01-Q9c and s01-Q9d**: Q9 requires one accurate detail from P1 or P2, and Q9c and Q9d each score a
  detail again. Overlap of related steps, small by the owner's rule.

## Matches

Every other item matched its key: R1 to R3, E1 to E7c, E8, E8b, E9, E9b, E10 to E13, E16 to E20b, E21b, E22, E24,
Q1 to Q2d, Q2f, Q2g, Q3 to Q6b, Q7b to Q13. The two direction items with a turned arrow (E7b, E24) key "west", as
I found. Q3d keys D2, as I found from the World Grid Card's grid.

The "pages shown though they print an answer as a choice" (cards-exits-1-2.md for E1, cards-exits-19-22.md for
E19b) are the source cards the child reads; the answer is in the story by design. Not a fault.

## Step 6 checks (full read)

- Rule 4 reuse: `ledger.py show social-studies --before social-studies-grade-3 --term "Elwha"` printed "the
  social-studies ledger is empty so far". With an empty ledger no earlier case can be reused; I ran no further terms.
- Sources: I opened no source rows or source pages. Facts I judged only from my own knowledge: Elwha dam removal
  began September 2011 and Glines Canyon Dam came down in 2014; the tribe's salmon quotation (not checked against
  the tribe's page: browser check); Dakar about 15 N, 17 W; Maputo about 26 S, 33 E; the five-region key lists.
- Held passages: reveal held back no page. I did not search day pages for an early print of packet-day23 content.

## Unsolved and why

- s01-E14, E14b, E14c, E14d: where places A to D sit on the Fenmark Panel is only in the drawing notes in the teacher
  key file. The card page gives no picture and no placement, so I could not tell which place is which.

## What I did not check

Source rows and source pages; earlier prints of held content on day pages; pictures (none were named); the
practice cards for days 3 to 6, 13, 15, 17 and 18 beyond what the items needed; whether d022's cue (s01-P22) really
asks children to revise the day 2, day 10 and day 20 work that Q2f, Q2g and Q10 to Q13 score.

## Rules I broke

At the start I read the job file with `cat` instead of the Read tool. No other rule was broken: answers.csv was
filled with the Edit tool before reveal and not changed afterwards; I edited nothing in courses/, data/ or scripts/.
