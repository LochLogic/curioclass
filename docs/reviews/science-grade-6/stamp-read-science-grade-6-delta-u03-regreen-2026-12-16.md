STATUS: PASS
Line: delta unit:science-grade-6:3
RIPPLE: none

The change splits readiness, P, EP and RC into labeled parts, adds an equal-mass vapor and doubled-mass comparison to EP's packet and sample, recasts EF's task as revising a certain-rain forecast, changes RC's packet to a matched temperature series with sunlight and salinity data, carves a two-minute unscored card out of day 89's shared ten minutes (eight left for RW and RC revision), rewrites the seven section exits as single decisions and updates the day 76 exit shape. Three FIRMs came with the change, all fixed in the unit plan: EF's new prompt no longer asked for the front mechanism its key scores; RW still said it shared "ten" revision minutes after RC dropped to eight; RC's key still read evidence from a "temperature card" and "salinity card" the new packet no longer supplies. Day 89 still totals 35 assessment and 15 response minutes as days.csv requires. Verdict after the fixes: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| docs/courses/science-grade-6/s03.md:73 | FIRM | EF now only asks to "revise a certain-rain forecast"; the key awards four of its eight points for explaining the front (temperature drop with wind change, high-to-low flow, cold air lifting moist air, condensation), which the prompt no longer asks for. | Prompt now reads "Explain the sudden station changes, then revise a certain-rain forecast using your log and those changes as evidence." |
| docs/courses/science-grade-6/s03.md:72 | FIRM | RW says it shares "RC's ten revision minutes", contradicting RC and the day 89 paragraph (two-minute card, eight revision minutes). | Changed to "eight revision minutes". |
| docs/courses/science-grade-6/s03.md:74 | FIRM | RC's key reads "from the temperature card" and "from the salinity card", which the rewritten packet replaced with a matched temperature series and salinity data. | Changed to "temperature series" and "salinity data". |
| docs/courses/science-grade-6/s03.md:103 | SOFT | Day 67 exit "Correct a proposed direct liquid-to-mist route" does not say who proposes the route. | Add "A student says stream water turns straight into mist." |
| docs/courses/science-grade-6/s03.md:63 | SOFT | P2 "Predict boiling under sufficiently reduced pressure" names the outcome; the scored point is the justification, so it is not gameable, but "Predict the state" would test more. | Optional rewording. |

Counts: 3 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 89: EP 12 + EF 13 + (2 card + 8 RW/RC revision) = 35, plus 15 response = 50; days.csv day 89 says 35 and 15 and names a short unfamiliar-region ice and vegetation prompt.
- Day 74: 8 + 30 + 12 = 50; day 75: 30 + 20; day 83: 3 + 35 + 12 = 50; all match days.csv notes.
- EP physics: at one temperature twice the mass holds more thermal energy; at the boiling point equal-mass vapor holds more than liquid (latent energy); temperature stays steady during freezing as energy leaves. Correct; P's key already taught "temperature alone cannot rank thermal energy across amounts or states".
- Day 89 card: regained reflective ice gives less absorbed sunlight; shrinking plant cover gives less transpiration; opposite ice direction from RC2, so it does not leak RC's answer.
- Day 76 exit shape matches days.csv day 76 (ask how neighboring air masses differ).
- Readiness item matches unit 2's day 51 sheet word for word.
- Point totals unchanged: P 10 + W 8; EP 10 + RW 8 + EF 8 + RC 10 = 36.
Fixed and re-checked:
1. s03.md:73, EF prompt: added "Explain the sudden station changes, then"; re-read against all eight key points.
2. s03.md:72, RW: "ten revision minutes" to "eight revision minutes"; re-read with line 74 and the day 89 card paragraph.
3. s03.md:74, RC key: "temperature card" to "temperature series", "salinity card" to "salinity data"; re-read against the packet sentence.
unitplan.py check: PASS docs/courses/science-grade-6/s03.md.

<!-- read-hashes {"unit:science-grade-6:3": {"docs/courses/science-grade-6/s03.md": "0d5487ec043a523d"}} -->
<!-- read-kind delta -->
