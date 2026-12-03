<!-- Added 2026-12-03 by the lead. Codex blind key re-read (keyread.py pack --ids, view and reveal on the owner's PC, worktree of lead/sg2-reread; run science-grade-2-u07-20261202-1). The reader's report follows the lead's calls unchanged. -->

# Science grade 2, unit 7: Codex blind key re-read

## Lead calls

**To record with `keyread.py accept` (12):** X73a, X73b, E1 to E10. Every blind answer agrees with the key.

**Real, fixed (key only):** E2 (the recording step belongs to E3 and E4, not E2), E8 ("none of their animals match" now counts as the difference), E9 (one unmatched kind is enough reason).

**Not real:** E1 (the key already credits water alone for the marsh), E9's sibling cue (E8 asks how they differ; the child still decides and gives the reason).

## Reader's report

STATUS: DONE
Run: science-grade-2-u07-20261202-1
Course: science-grade-2  Unit: 7

## Opened before reveal

1. Ran `python -X utf8 scripts/keyread.py pack science-grade-2 7 --ids s07-X73a,s07-X73b,s07-E1,s07-E2,s07-E3,s07-E4,s07-E5,s07-E6,s07-E7,s07-E8,s07-E9,s07-E10`.
2. Read `_scratch/keyread/science-grade-2-u07-20261202-1/packet.md`.
3. Ran `python -X utf8 scripts/keyread.py view science-grade-2-u07-20261202-1 courses/science-grade-2/u07-2/scenes-day72.md --for s07-E1,s07-E2,s07-E3,s07-E4,s07-E5,s07-E6,s07-E7,s07-E8,s07-E9,s07-E10`.
4. Ran `python -X utf8 scripts/keyread.py view science-grade-2-u07-20261202-1 courses/science-grade-2/u07-2/inventory-and-graph-template-day72.md --for s07-E1,s07-E2,s07-E3,s07-E4,s07-E5,s07-E6,s07-E7,s07-E8,s07-E9,s07-E10`.
5. Ran `python -X utf8 scripts/keyread.py view science-grade-2-u07-20261202-1 courses/science-grade-2/u07-2/cards-exits-70-71-73.md --for s07-X73a,s07-X73b`.
6. Read `_scratch/keyread/science-grade-2-u07-20261202-1/answers.csv`, wrote all twelve answers and methods there, then reopened that CSV to check the rows.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s07-X73a | Two, grass and ants. | Two kinds. | PASS | Repeated grass tufts and ants add individuals. Each kind counts once. |
| s07-X73b | No. The park has grass and ants. The ditch has reeds and frogs. | No. The kinds differ. | PASS | Both pictures have two kinds, but neither park kind appears in the ditch. |
| s07-E1 | Mark the meadow ground, the stream and its bank, and the shallow marsh water. | Meadow land, stream water and banks, marsh water. | FAIL | The marks agree. The stem asks for land in every scene, including the marsh, where the scene description identifies only shallow water among plants. |
| s07-E2 | Scan from one side to the other for plants, then for animals. Draw each new kind once. | Check the whole scene systematically and record each plant and animal kind once. | FAIL | A child can demonstrate a complete search and still miss the separate recording step in the key. The stem asks only how to look. |
| s07-E3 | Meadow grass and clover, stream-edge grass and willow, marsh reeds. | Grass and clover, grass and willow, reed. | PASS | One drawing per distinct plant in each scene gives all five entries. |
| s07-E4 | Meadow butterfly and ant, stream-edge frog and snail, marsh duck and frog. | Butterfly and ant, frog and snail, duck and frog. | PASS | Each animal appears once in each scene where it occurs. |
| s07-E5 | Four. | Four kinds. | PASS | Grass, clover, butterfly and ant account for the meadow total. |
| s07-E6 | One picture per kind, with 4 in the meadow row, 4 at the stream edge and 3 in the marsh. | Meadow 4, stream edge 4, marsh 3. | PASS | The plant and animal inventories give 2 + 2, 2 + 2 and 1 + 2. |
| s07-E7 | The marsh has the fewest, with 3. The other two scenes each have 4. | Marsh, with 3 against 4 and 4. | PASS | The marsh row ends one picture before each of the other rows. |
| s07-E8 | Both show grass and four kinds. Only the meadow has clover, butterflies and ants. Only the stream edge has willow, frogs and snails. | Give one similarity and name one kind unique to either scene. | FAIL | My answer fits. “Both have grass, but none of their animals match” also answers both parts. The second scoring step requires naming a unique kind. |
| s07-E9 | No. Both have grass and four kinds, but the meadow ant has no match at the stream edge. | No. Only grass is shared. Equal counts can describe different kinds. | FAIL | The E8 stem gives the answer away by saying the same pair is “different in their kinds” before E9 asks for a decision. A child still has to supply the reason. The scoring step also omits a single unmatched kind as sufficient proof. |
| s07-E10 | Yes. A turtle could be in another part of the marsh, outside the picture. | Yes, with a reason the picture could miss a kind. | PASS | A kind outside the pictured area explains how the marsh could contain more than the three pictured kinds. |

## Blocking faults

1. **s07-E9, sibling cue and scoring.** In `data/plans/science-grade-2/items.csv`, line 218, the E8 stem tells the child that these two scenes differ in their kinds. This is what the child hears in `packet.md`, line 74, before the yes/no question at line 81. Replace the E8 stem with “Compare the meadow and the stream edge. Check for matches. Check for differences. Tell what you find.” At `data/plans/science-grade-2/items.csv`, line 219, replace the E9 stem with “Look at the two rows. Does every kind in each row have a match in the other row? How can you tell?” Replace its `steps` with “Says no and gives a correct reason. Accept pointing to or naming one kind that has no match in the other row, showing that only grass matches, or explaining that the rows have equal counts but different kinds.”
2. **s07-E2, extra scoring requirement.** At `data/plans/science-grade-2/items.csv`, line 212, a child who says “I look from top to bottom for plants, then do it again for animals” has answered the question. E3 and E4 separately collect the drawings. Replace the E2 `answer` with “One way is to look across the whole scene for plants, then look across it again for animals.” Replace its `steps` with “Shows or tells a way to check the whole of each scene for both plants and animals. Accept an ordered scan, two passes, pointing along a route, or moving counters to keep track.”
3. **s07-E8, valid difference excluded.** At `data/plans/science-grade-2/items.csv`, line 218, replace the `answer` with “Both scenes show grass. None of the animals in one scene appear in the other. Other accurate comparisons also count.” Replace its `steps` with “Gives one accurate similarity in kinds or counts and one accurate difference in the kinds shown. Accept a named kind, a pointed example, or a correct comparison of groups, such as showing that the animals have no matches.”
4. **s07-E1, required mark absent from the scene.** At `data/plans/science-grade-2/items.csv`, line 211, replace the `stem` with “Look at each scene. Mark any land you see. Mark any water you see.” This allows a water-only mark for the marsh drawn from `courses/science-grade-2/u07-2/scenes-day72.md`, line 17.

## Small faults

None.

## Adult text seen (no answer)

Line numbers below refer to the course source files. All three files are in `courses/science-grade-2/u07-2/`.

- `scenes-day72.md`, line 11 gives drawing, read-aloud and caption directions. Line 13 gives release and printing directions, scene titles, and conventions for depicting an invented scene. Lines 15, 16 and 17 describe the three pictures the child receives.
- `inventory-and-graph-template-day72.md`, lines 12 to 21 provide the child's blank name, inventory and graph spaces. Line 22 gives the number of copies, the materials to hand out, the ways a child may respond and the read-aloud direction.
- `cards-exits-70-71-73.md`, line 12 gives illustration and caption directions. Line 14 gives timing, rotation and delivery directions. Lines 16, 22 and 28 label the days. Lines 18 and 19, 24 and 25, 30 and 31, and 33 and 34 describe the pictures, choices and words a child sees or hears. The pre-reveal view showed those picture descriptions and spoken prompts.
- In the run's `packet.md`, lines 1 and 3 identify the run and give reader directions. The day, check and spoken-path labels recur with each item on lines 9 to 89. Lines 91 to 131 give the page and text index.

## Refused by keyread

None.

## Held back

None. The reveal listed no held-back pages.

## Not checked

Rendered or printed artwork, classroom delivery, and items outside the twelve requested. Picture counts and comparisons were checked against the descriptions in the permitted views.