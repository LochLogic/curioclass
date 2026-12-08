STATUS: PASS
RIPPLE: yes (section 5.8: s05-Q7 in items.csv and the day 120 packet and key must follow the fixed Q7 and dossier A diagram; sections 5.1, 5.2, 5.4 and 5.7 for the changed exits on days 90, 96, 98, 99, 101, 107 and 108, and the items already match)

Small-change read of s05.md's diff. The parent diff touches only units 4 and 7. The owner's answer is applied: day 96's worked crop is the 1635 printing of Smith's map (U5AK). The rest checks against the layers above. Day 120's minutes match days.csv (3 + 30 [8 + 2 + 14 + 6] + 5 + 2 = 40). The added b parts (Q1b, Q2b, Q5b, Q6b) and S1 to S8 match day 120's shows. Q8's passages are on file (U5R8, U5R9), and day 118's Winslow account is on file (U5Y). Mourt's 1621 terms are cut, with the reason (U5U). Days 104 and 119 are no longer compressible. The read failed as found on one FIRM, fixed below. The days.csv goal for day 120 asks "how fishing, shipbuilding, barter and sea trade (the Triangular Trade named) built the colonial economy", and shows maps "the Triangular Trade named = s05-Q7". The new Q7 was a fully made-up Port M, N and O network that does not name the Triangular Trade or place a leg on the Atlantic or in the Caribbean. That tests less than the goal and part b ("Atlantic and Caribbean trade, the Triangular Trade").

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/s05.md:83, 97 | FIRM | Q7 and dossier A's diagram dropped the Triangular Trade, Africa and the Caribbean. The plan had been aligned down to the made-up items. | The diagram is now titled "The Triangular Trade, a simplified network". The port names stay made up so it is unseen, with Port M in New England, Port N on Africa's west coast and Port O on a Caribbean island. Key: enslaved Africans carried by force across the Atlantic and sold at Port O in the Caribbean (done). |
| docs/courses/social-studies-grade-3/s05.md:64 | SOFT | The 22 minutes are tight: reading two dossiers and a diagram in two minutes, then Q1 and Q1b, Q2 and Q2b, Q5 and Q5b, Q6 and Q6b at two minutes each for grade 3 writers. The page's "shorten dossier text" fallback covers it. | Watch at the day layer. |
| docs/courses/social-studies-grade-3/s05.md:88 | SOFT | D1.1 is judged on day 120 (R1, R1b) but is not a day 120 code in days.csv. Same pattern as before. | See the ss report. |

Fixed and re-checked:
- s05.md:83 (Q7) and :97 (dossier A diagram); the days.csv goal is quoted above, and the item now tests what it asks. unitplan.py check: no change. gate.py --course social-studies-grade-3: 0 new failing lines.

For the lower layers: s05-Q7 (items.csv), packet-day120.md and key-day120.md still use the untitled Port M, N and O network.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-3:5": {"docs/courses/social-studies-grade-3/s05.md": "86a2c4d738ec6582"}} -->
