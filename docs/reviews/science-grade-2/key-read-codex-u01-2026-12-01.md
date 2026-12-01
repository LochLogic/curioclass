<!-- Added 2026-12-01 by the lead. Codex overnight blind key read (keyread.py pack, view and reveal on the owner's PC; run science-grade-2-u01-20261201-1). The reader's report follows the lead's calls unchanged. -->

# Science grade 2, unit 1: Codex blind key read

Reader: Codex, new to this unit. It saw only the packet and `keyread view` output before reveal. Exposure: none.

## Lead calls

All 16 to record with `keyread.py accept`: 13 passed as read, and X4, X10 and X10b had only their keys changed to agree
with the reader's blind answers (keyread.py: "A key that changed to agree with the answer is fine").

3 fail, all real (the key asks for more than the task):

- **X4, real.** The card says "Draw this corner" and mark one shared behavior. The key also required a matching mark on
  the tray record. A tray mark is now optional (items.csv answer and samples, the teacher key).
- **X10, real.** Step 1 says "Mark the water places." The duck pond on page 3 is a water place, and marking it liquid is
  correct. The key now accepts it as liquid and no longer scores leaving page 3 out. Day 10's closing note no longer
  says the retry finds error A.
- **X10b, real.** The stem asks for a model of the ridge, hollow and lower stream. Page 1 shows no route from the pool to
  the stream, so the key no longer requires one; the stream must be drawn lower, at the foot of the ridge.

Re-read: none.

## Reader's report

STATUS: DONE
Run: science-grade-2-u01-20261201-1
Course: science-grade-2  Unit: 1

Blind answers and methods for all 16 items were saved and verified nonempty before reveal. No answer was seen before reveal. Curio Class course files were not changed.

Opened before reveal: every file and view, in order

The authorized pack command ran first. Reader openings then followed this order. All views used `python -X utf8 scripts/keyread.py view science-grade-2-u01-20261201-1 <page> --for <ids>`.

1. `_scratch/keyread/science-grade-2-u01-20261201-1/packet.md`. Its embedded pages appeared in this order: `courses/science-grade-2/u01-2/cards-exits-5-7.md`, `courses/science-grade-2/u01-2/d008.md`, `courses/science-grade-2/u01-3/d009.md`, `courses/science-grade-2/u01-3/packet-day9.md`.
2. View `courses/science-grade-2/u01-1/cards-exits-1-4.md`, for `s01-X1,s01-X2,s01-X3,s01-X4`.
3. View `courses/science-grade-2/u01-2/packet-day8.md`, for `s01-E1,s01-E2,s01-E3`.
4. View `courses/science-grade-2/u01-2/chart-day8.md`, for `s01-E2`.
5. View `courses/science-grade-2/u01-3/d010.md`, for `s01-X10,s01-X10b,s01-X10c`.
6. View `courses/science-grade-2/u01-2/cards-exits-5-7.md`, for `s01-X5,s01-X6,s01-X7`.
7. View `courses/science-grade-2/u01-3/packet-day9.md`, for `s01-E4,s01-E5,s01-E6`.
8. View `courses/science-grade-2/u01-3/retry-packet-day10.md`, for `s01-X10,s01-X10b,s01-X10c`.
9. `_scratch/keyread/science-grade-2-u01-20261201-1/answers.csv`, read the blank template.
10. The same `answers.csv`, wrote all 16 answers and methods, then reread to verify completeness.

Only then ran reveal and read `reveal.md`.

| item | my answer | key | PASS or FAIL | why |
| --- | --- | --- | --- | --- |
| s01-X1 | Draw water moving down the wet slope into the hollow, with water gathered there. | Route down the slope into the water-filled hollow. | PASS | Direction and collection agree. |
| s01-X2 | Two hills, valley pool, arrow from hilltop down to pool; key explains arrow and water. | Hills, pool, downhill arrow and filled key box. | PASS | All requirements supplied, including the card's spoken request for a key. |
| s01-X3 | Add a water-filled hollow between hills and overflow across its low edge into the river; keep ocean. | Hollow holding water, route into river, ocean retained. | PASS | Matches the three pictures and preserves the model. |
| s01-X4 | Draw low path and dip; mark collected water in the dip; key explains collection in low ground. | Also requires a matching mark on the tray record. | FAIL | Neither the stem nor the spoken card explicitly asks for a mark on the tray. A correct comparison can be rejected for omitting an unstated duplicate mark. |
| s01-X5 | Rainwater runs down Maple Hill and collects in the meadow hollow. | Downhill arrow to the hollow, water there, surrounding land. | PASS | Drawing on the supplied hill and meadow picture retains the surrounding land. |
| s01-X6 | Mark the pond dot beside the hill on map page 1, using its key and caption. | Map page, pond dot matched to key and caption. | PASS | Correct source, location and symbol. |
| s01-X7 | Claim X; mark brook on P and hail on Q. | Claim X with one water place marked on each page. | PASS | Liquid and solid examples both count as water. |
| s01-X10 | Pool and stream liquid; visible pond ice solid; duck pond liquid. | Pool and stream liquid, ice solid, opinion page unused. | FAIL | The instruction says to mark each water place. The duck pond is a pictured water place; marking it liquid does not endorse the opinion or use it to locate the ridge. |
| s01-X10b | Keyed ridge, hollow pool, lower stream and low pond ice, in their depicted positions. | Also requires a downhill route. | FAIL | The prompt requests a model of places, and the packet shows no pool-to-stream route or overflow. A faithful model without an invented route can fail the steps. |
| s01-X10c | The picture shows the stream at the ridge's foot, below the hollow and pool. | Reason names picture, tray or map showing lower ground. | PASS | Gives specific visual evidence. |
| s01-E1 | A and B; C is Other Cove. | A and B, excluding C. | PASS | Headings distinguish the places. |
| s01-E2 | Ocean A liquid; river A liquid; lake B liquid; pond B liquid; ice A solid; snow B solid. | Same six record and state assignments. | PASS | Matches labels and the shared dot key. |
| s01-E3 | Solid water is higher than liquid water in these Pine Coast records. | Ice and snow high; liquid water lower; local pattern only. | PASS | Evidence is local, with no universal claim. |
| s01-E4 | Two hills, narrow valley, bending river ending in ocean, with symbols explained in key. | Same landforms, arrangement, river mouth and key. | PASS | Both views support the drawing. |
| s01-E5 | Rainwater runs down both hills into valley and river, then ocean, because water moves downhill. | Down into valley and along it toward mouth because valley is lower. | PASS | Route and reason agree; words are accepted. |
| s01-E6 | Another area's map shows that place's own land and water, for example one hill and a lake, with a key. | Own shapes and places rather than copying Willow Bay. | PASS | Transfers the map idea while changing the represented area. |

Blocking faults:

1. **s01-X10: correct classification penalized by an unstated source exclusion.** `courses/science-grade-2/u01-3/retry-packet-day10.md:29` asks children to classify the water places without excluding page 3. Its pond drawing is usable for that task even though its sentence expresses a preference. Keep the task and accept the depicted pond's state.

   Exact replacements in `data/plans/science-grade-2/items.csv:9`, row `s01-X10`:

   - `answer`: "The pool and stream on page 1 are liquid, the ice on the pond on page 2 is solid, and the pond with ducks on page 3 is liquid."
   - `steps`: "marks the pool and stream on page 1 as liquid | marks the ice on the pond on page 2 as solid | marks the pond with ducks on page 3 as liquid"
   - `samples`: "The pool, stream and pond with ducks are liquid. The ice on the pond is solid. | All the water places, including the ice, are marked liquid."

2. **s01-X10b: scoring requires an unsupported route.** `data/plans/science-grade-2/items.csv:10` requires "the route running downhill" although the stem only requests the ridge, hollow, lower stream and key. The picture at `courses/science-grade-2/u01-3/retry-packet-day10.md:17` supplies relative positions, not a drainage connection from the hollow. Remove the extra scoring condition.

   Exact replacements in `data/plans/science-grade-2/items.csv:10`, row `s01-X10b`:

   - `answer`: "A keyed drawing of the ridge, the hollow holding the pool, and the stream on lower ground at the foot of the ridge. A route from the pool to the stream is not required because the packet does not show one."
   - `steps`: "draws the ridge and the hollow, not only the water | places the pool in the hollow and the stream lower down at the foot of the ridge | adds a key for the marks"

   For both day 10 corrections, replace the whole line at `courses/science-grade-2/u01-3/key-retry-packet-day10.md:13` with:

   > Step 1: pool and stream on page 1 liquid; ice on the pond on page 2 solid; pond with ducks on page 3 liquid. Step 2: ridge and hollow with the pool, stream lower down at the foot of the ridge, and a key. A route from the pool to the stream is not required because the packet does not show one. Step 3: I know the stream is low because the picture shows it below the hollow and the ridge.

3. **s01-X4: an unstated second mark is required.** The stem and `courses/science-grade-2/u01-1/cards-exits-1-4.md:35` ask children to draw the corner, mark a shared water behavior and explain the mark in a key. The answer and teacher key additionally require the tray itself to be marked. Accept a correctly explained mark on the child's drawing without requiring duplication.

   Exact replacements in `data/plans/science-grade-2/items.csv:5`, row `s01-X4`:

   - `answer`: "The low path, the dip and water collected in low ground, with a mark explained in a key to show that the water collected in a low place as it did in the tray. A matching mark on the tray record is optional."
   - `samples`: "The path slopes down into the dip with water in it, a mark in the dip, and a key saying the mark means water collected in a low place as in the tray. | The dip and the water are drawn alone, with no path and no key."

   Replace `courses/science-grade-2/u01-1/key-cards-exits-1-4.md:27` with:

   > **Key (teacher):** The path sloping to the dip with water in it, a mark in the dip, and a key explaining that water collected in a low place as it did between the tray hills. A matching mark on the tray record is optional.

Small faults: None beyond the blocking instruction and scoring mismatches above. No additional grade-level vocabulary or number fault identified in the supplied item materials.

Held back: None. Reveal lists no held-back pages.

Not checked: Actual rendered or printed pictures, classroom delivery, other items or units, lesson teaching sequences, external sources, separate wrong-answer ledger entries, automated grading behavior, or course gates. The inspected picture materials are written drawing specifications, not rendered artwork. This report proposes replacements only; no source or key was edited. No git command or keyread close, record, settle or accept command was run.
