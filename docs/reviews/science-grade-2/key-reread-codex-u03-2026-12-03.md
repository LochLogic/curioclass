<!-- Added 2026-12-03 by the lead. Codex blind key re-read (keyread.py pack --ids, view and reveal on the owner's PC, worktree of lead/sg2-reread; run science-grade-2-u03-20261202-1). The reader's report follows the lead's calls unchanged. -->

# Science grade 2, unit 3: Codex blind key re-read

## Lead calls

**To record with `keyread.py accept` (10):** X35, E7 to E15. Every blind answer agrees with the key.

**Real, fixed (key only):** X35's wrongs.csv row marked a bare "change to sheet B" as wrong while the key makes the reason optional. The row is gone. A key that changed to agree with the answer is fine.

Small faults (day 37 packet note) are left for the next edit.

## Reader's report

STATUS: DONE
Run: science-grade-2-u03-20261202-1
Course: science-grade-2  Unit: 3

Opened before reveal, in order:

1. `_scratch/keyread/science-grade-2-u03-20261202-1/packet.md`
2. `keyread view` of `courses/science-grade-2/u03-3/packet-day37.md` for s03-E7 through s03-E15
3. `keyread view` of `courses/science-grade-2/u03-3/framed-record-day37.md` for s03-E7 through s03-E15
4. `keyread view` of `courses/science-grade-2/u03-2/cards-exits-32-35.md` for s03-X35
5. `_scratch/keyread/science-grade-2-u03-20261202-1/answers.csv` (read the blank rows, then filled all ten answers and methods)

| item | my answer | key | PASS or FAIL | why |
| --- | --- | --- | --- | --- |
| s03-X35 | Switch to B. The box stayed dry under B and got wet under A. | Choose B. The scoring step makes giving a reason optional. | FAIL | My answer earns credit, but the wrong-answer list also flags a child who chooses B alone. |
| s03-E7 | In X, Y, Z order, water climbed 3, 0, 6 cm and the middles dropped 1, 5, 3 cm. | Water 3, 0, 6 cm. Drop 1, 5, 3 cm. | PASS | All six measurements have the correct material and row. |
| s03-E8 | In press, feel, slope, wrap order, X had no dent, felt rough, held, cracked. Y dented, felt smooth, slipped, wrapped. Z dented, felt rough, held, wrapped. | No dent on X only. X and Z felt rough and held the block. Y felt smooth and slipped. Y and Z wrapped. X cracked. | PASS | All twelve boxes match the card observations. |
| s03-E9 | X dropped only 1 cm. | X, least drop under the same load. | PASS | The other middles dropped 5 and 3 cm. |
| s03-E10 | Y wrapped around the curve. Z also wrapped. | Y or Z, with the chosen material's wrap result. | PASS | Either material meets the wrapper's requirement and earns credit. |
| s03-E11 | X. The stick left no dent. | X, no dent in the press test. | PASS | The stick dented both other materials. |
| s03-E12 | Z held the block still. X also held it. | X or Z, supported by the slope test. | PASS | The key accepts either material when the child points to or describes what the block did. |
| s03-E13 | Z. Water climbed 6 cm. | Z, greatest climb at 6 cm. | PASS | Six is greater than the other climbs of 3 and 0 cm. |
| s03-E14 | X works for the ledge because it dropped only 1 cm. It cracked around a curve, so I chose Y, which wrapped, for the parcel. | The ledge needs little bend. The wrapper needs a material that wraps. X fits the first job and Y or Z fits the second. | PASS | Each choice uses the test that matters for that job. |
| s03-E15 | Copy the bamboo stem's tube shape to make a rail and test how much it bends. | Test a pole or a model rail shaped like it under a load, or link the straight pole to the need for a stiff rail. | PASS | The key accepts copying the shape and testing the rail for bending. |

Blocking faults:

1. **s03-X35.** `data/plans/science-grade-2/items.csv`, line 87, asks what Pip should change and explicitly accepts choosing B without stating a reason. `data/plans/science-grade-2/wrongs.csv`, line 343, classifies that correct response as an error. Use a response that actually misreads the evidence. Replace line 343 with this exact row:

   ```csv
   s03-X35,"Keep sheet A because the box stayed dry under A.",,,x,"Ask the child to point to the wet box and the dry box, then choose a sheet again."
   ```

Small faults:

- `courses/science-grade-2/u03-3/packet-day37.md`, line 11, says children read "only labels, numbers and the key." The material cards on lines 17 to 19 give the observations in sentences, and the packet key is for the teacher. Replace that sentence with "Children read the three material cards and use them to fill in their record."

Adult text seen (no answer):

- Run folder `packet.md`, lines 1 and 3, gives reader directions. The day, check and spoken-path entries for each item (lines 9 to 75) and the page list following line 77 identify materials and delivery.
- `courses/science-grade-2/u03-3/packet-day37.md`, line 11, gives reservation, reading, printing and picture directions. It mentions a key without showing one. Lines 15 and 17 to 19 describe the test records the child receives. Line 31 describes the bamboo picture and gives the child's question.
- `courses/science-grade-2/u03-2/cards-exits-32-35.md`, line 11, gives marking, read-aloud, printing, teacher rotation and illustration directions. Lines 15 to 16, 21 to 22, 27 to 28, 33 to 34 and 39 to 40 describe the pictures and words children see or hear. The last pair identifies Pip's original choice and the two test outcomes. The child decides which sheet to use.

Refused by keyread: none.

Held back: none listed in reveal.md.

Not checked: physical cards, rendered artwork, classroom delivery and items outside these ten.
