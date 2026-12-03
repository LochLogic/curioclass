<!-- Added 2026-12-03 by the lead. Round 2 blind key re-read by a fresh Claude reader (no prior context; keyread.py pack --ids, view and reveal on lead/sg2-reread at 34bb0609). Codex was at its weekly limit; the owner chose a fresh Claude reader. The reader's report follows unchanged. -->

# Science grade 2, unit 6: blind key re-read, round 2

## Lead calls

Every item passed; record them all with `keyread.py accept`. Small faults are left for the next edit.

## Reader's report

STATUS: DONE
Run: science-grade-2-u06-20261203-1
Course: science-grade-2  Unit: 6

Opened before reveal: every file and view, in order
1. keyread pack science-grade-2 6 --ids s06-E3,s06-E11,s06-E12 (output)
2. _scratch/keyread/science-grade-2-u06-20261203-1/packet.md
3. _scratch/keyread/science-grade-2-u06-20261203-1/answers.csv (blank template)
4. keyread view ... courses/science-grade-2/u06-1/jay-card-days-63-64.md --for s06-E3,s06-E11
5. keyread view ... courses/science-grade-2/u06-1/retrieval-card-day63.md --for s06-E11,s06-E12
6. keyread view ... courses/science-grade-2/u06-1/model-record-days-63-64.md --for s06-E3
After reveal: reveal.md; a grep of courses/science-grade-2/u06-1/d063.md for "acorn" (to confirm the child is handed a large card acorn); a grep for the items.csv rows (no file matched at the paths tried).

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s06-E3 | Shows the acorn piece the model carries; it stands for the acorn, a seed (the gripping part stands for the jay's beak) | The large card acorn; it stands for the acorn, which is a seed | PASS | d063 materials (line 6) hand each child "a large card acorn" in the jay set, and the jay card plus model record name the acorn as a real part, so a child can answer. Key credits "seed" without requiring it. |
| s06-E11 | One arrow from the yellow dots at the left flower's middle, over the felt body, ending at the right flower's patch with two dots | One arrow from the first flower through the felt body to the second flower's patch | PASS | The retrieval card picture shows exactly where dots start, the carrier, and where two dots are left; the answer follows from the card. |
| s06-E12 | Circle the brown large seed shape; box the yellow small round dot | Brown piece, large seed shape, is the seed; yellow piece, small round dot, is the pollen; shape counts as well as color | PASS | Card describes both loose pieces with distinct shapes; key accepts shape or color. Unscored practice, said in the stem. |

Blocking faults: none.

Small faults:
- courses/science-grade-2/u06-1/retrieval-card-day63.md, drawing style line ("plain black line drawing on white ... no shading") conflicts with the card's "yellow dots", "brown seed piece" and "yellow dot piece". If printed in black line only, the colors vanish and the child must rely on shape. The key already credits shape, so no item fails, but suggest: "plain black line drawing on white, thick lines, no shading, except the seed piece printed brown and the pollen dots printed yellow."
- s06-E11 and s06-E12 stems are spoken but the retrieval card's Say line merges them into one sentence; fine, but the "This is unscored practice" in the E12 stem is adult framing read to the child. Wording only.

Adult text seen (no answer):
- jay-card-days-63-64.md (view), line 3: drawing style and "invented for practice" printing direction.
- jay-card-days-63-64.md (view), line 5: release direction ("Withheld from teaching: first shown on day 63"), "Captions give places and parts only", and "The teacher says aloud that the acorn is a seed" (what the child hears: child's evidence).
- jay-card-days-63-64.md (view), lines 7 to 10: picture descriptions and the read-once task (what the child sees and hears).
- retrieval-card-day63.md (view), line 3: drawing style direction.
- retrieval-card-day63.md (view), line 5: "One card for each child, read neutrally with no hints" plus the picture description (what the child sees).
- retrieval-card-day63.md (view), line 6: the Say line (what the child hears).
- model-record-days-63-64.md (view), last line: teacher keeping direction ("one record for each child ... A child may point, draw or dictate to a scribe").

Refused by keyread: none.

Held back: none (reveal.md lists no held-back pages).

Not checked: the d063 day plan beyond the acorn lines; the other unit pages (d060 to d065, other cards); the items.csv rows themselves (not found at the paths tried; keys read from reveal.md only); whether the printed retrieval card actually renders color.
