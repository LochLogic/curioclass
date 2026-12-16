STATUS: PASS
Line: delta unit:science-grade-6:1
RIPPLE: none

The change narrows the day 1 readiness item (draw one sound-to-turning sequence labeling trigger, receptor, signal and brain), notes that grade 4 documents only sense-organ input and brain processing so receptor and signal labels are an unscored probe, supplies the two words on the day 3 cards, splits end-of-unit item 1 into parts 1a to 1d, rewords items 2 and 3, and rewrites the day 15 exit shape. One FIRM came in with the change: item 1's new part 1b asks about "the sleeve lamp" and a glare route, but the rewritten layout no longer supplied a visitor-side lamp or sleeve, so the key's sleeve route (and its point) could not be derived from the item as the plan states it. A one-sentence addition to the layout fixed it. Everything else agrees with days.csv days 1, 3, 13, 15 to 17 and with the scope; the parent diff touches only unit 6's narrative and does not reach this unit. Verdict after the fix: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/science-grade-6/s01.md:66 | FIRM | Item 1b ("brightening the sleeve lamp ... labeled glare route") refers to a lamp and sleeve the supplied layout no longer contains; the key's sleeve-to-port-to-eye route and its point were not answerable from the item. | Added to the layout: "A second lamp on the visitor side lights a sleeve beside the eye positions." (matches section 1.4's sheet 1, which prints both lamp positions and the sleeve). |
| docs/courses/science-grade-6/s01.md:73 | SOFT | Item 3's "change direction, if anywhere" hints that one beam may not turn (error G point). | Consider "label each point where a beam changes direction". |
| docs/courses/science-grade-6/s01.md:40 | SOFT | "In the copied day list, grade 4 dates the sensory skill only" is hard to parse. | Say "The day 1 note dates the row to grade 4; grade 4 taught sense-organ input and brain processing, not receptors." |
| docs/courses/science-grade-6/s01.md:46 | SOFT | "including the calendar note for day 1" reads as a gloss on days.csv; harmless since the check still runs on day 1's last ten minutes on s4-senses-brain. | none needed |

Counts: 1 FIRM, 3 SOFT.
For the layer above: none (the days.csv day 1 note says "receptors, signals, brain; last used grade 4"; the grade 4 progression row's boundary excludes how receptors work, which the unit now handles as an unscored probe, not a contradiction).
For the lower layers: none (u01-4.md already prints the second lamp and sleeve on sheet 1).
Checked:
- Readiness: 2 + 6 + 2 = 10 minutes in day 1's last ten; day 3 repair 3 + 3 + 2 + 2 = 10, leaving 40; unchanged and consistent with the days.csv day 1 and 13 notes.
- Grade 4 progression row s4-senses-brain: boundary "not how sense receptors work"; grade 4 ledger: "no receptor mechanism". So the new statement that receptor and signal labels are new is supported.
- Item 1 key physics: lamp to target to upper 45-degree mirror to lower mirror to port (transmission) to the aligned eye; sleeve light reflecting at the port adds glare; shifted mirror sends light past the lower mirror. Correct. Points 1 + 3 + 3 + 3 = 10 total stated "All 10 points"; item minutes 15 + 10 + 10 = 35 on day 16 and on day 17, matching field 5.
- Item 2 and 3 rewordings still ask for every keyed feature (absorption vs transmission, energy in material, missing rear image; straight segments, turn toward perpendicular, no turn at perpendicular entry).
- Day 15 exit shape agrees with days.csv day 15 goal (ray paths and relative light inputs).
Fixed and re-checked:
1. s01.md:66, item 1 layout: added the visitor-side lamp and sleeve sentence; re-read 1a to 1d against the key and the section 1.4 sheet. unitplan.py check: PASS docs/courses/science-grade-6/s01.md.

<!-- read-hashes {"unit:science-grade-6:1": {"docs/courses/science-grade-6/s01.md": "a5dd2fad1806546b"}} -->
<!-- read-kind delta -->
