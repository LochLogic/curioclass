STATUS: PASS
Line: unit statistics 05

I read the whole Unit 5 plan with its rendered facts, frame, scope and sequence, daily rows, progression links, S-MD standards, defaults and both math and statistics guidance. As found, four faults required changes. Both sittings now use new cases, and the repairs preserve the measured skills and the day allocations.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:23 | FIRM | Units | Day 59 compares face frequencies to 1.5 points per roll. Frequencies have different units. | Use a fair die and compare simulated points per roll to 9/6. |
| s05.md:31,130 | FIRM | Model | Day 74 inspects sums in place of the frame's 4.8 match distribution. That changes the outcomes and leaves out the observed payoff comparison. | Supply frequencies and net payoffs for zero through three matches, compare the two means and judge fairness on paper before the separate draw. |
| s05.md:63,84 | FIRM | Numerical precision | Item 5 calls 0.8159 exact. The binomial sum is 0.8158991913… and its displayed rounding also gives away the requested normal estimate. | Use at most 56 lights, withhold the rounded reference 0.9033 until after the estimate, and key the corrected normal area as 0.9032. |
| s05.md:86,92,109 | FIRM | Transfer | Item 10 repeats day 76's goalie decision despite the unseen-story rule and supplies the two tie probabilities being compared. | Use two soccer corner tactics. Derive the tie probabilities by subtraction, then compare the same indicators and state a limit. |
| s05.md:90,99 | SOFT | Cue | Item 8 gives the block and rejection method, leaving little design work despite the useful proof. | Ask for a fair digit rule before revealing the convention for the common draw. |
| s05.md:131 | SOFT | Exit | Two independent claims compete for day 75's five-minute exit. | Ask for one decision using both error rates and keep the other setting in practice. |

Counts: 4 FIRM, 2 SOFT.

For the layer above: none
For the layers below: none

Checked:
- All 19 day rows matched word for word. Sections 5.1 to 5.3, the two held investigation days, five-minute retrieval, assignments, paired devices, paper paths, kit return and sensitivity controls agree. Checks 2 and 3 preserve the scope's sampling.
- Recomputed both sittings. Chime variance is 2 and both combined spreads are 3. The capped mean is 1.82. Ribbon expectations are 6 and 2.4. The wait has mean 5 and spread about 4.47. Net wheel mean is −1, costs are $200 and $210, the draw selects C, and the conditional counts give 18/116 and 42/110. Checked teacher samples, error letters and exit shapes.
- Checked the historical prize and odds against [Florida rule 53ER18-36](https://flalottery.com/exptkt/pick3gamerules-2018.pdf), paragraphs 1(g)1 and 3(a). The vehicle fields and cap match the frame. No household estimates are printed yet.
- Each sitting allows 38 minutes of simultaneous work plus 5 opening, 5 marking and 2 return. Private marking takes 30 × 4 and 30 × 3 minutes outside class. Day 72 fits 15 + 25 + 5 + 5. Day 78 fits 5 + 10 + 7 + 20 + 5 + 3.
- unitplan.py check before and after printed PASS docs/courses/statistics/s05.md. No section lines for this unit.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Line 23 now compares means in points per roll.
2. Lines 31 and 130 now use the frame's match counts and the two payoff means.
3. Lines 63 and 84 now distinguish the binomial sum 0.903326… from the corrected normal area at z = 1.30, 0.9031995….
4. Lines 86, 92 and 109 now use an unseen tactic with tie probabilities 0.13 and 0.21. Item 10 still tests a recommendation with expected values and a limitation.
unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.
<!-- read-hashes {"unit:statistics:5": {"docs/courses/statistics/s05.md": "d23b3cdaa8bc35e6"}} -->
