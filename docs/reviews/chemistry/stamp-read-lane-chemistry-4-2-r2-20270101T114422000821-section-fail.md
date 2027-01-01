STATUS: FAIL
Line: section chemistry 4.2

I read `u04-2.md` in full, all five section pieces, the unit plan, the relevant course rules and data rows, and the receiving and preceding lesson passages. The four-day sequence develops a coherent connection between entity counts, moles, masses and conserved atoms. The section fails because it replaces two independent checks specified by the unit plan. Both replacements are chemically sound, but the section and its data no longer implement the agreed checks.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u04-2.md:31-35` | FIRM | content | Unit plan `s04.md:155,164-165,189-190` specifies the actual U3 checks and directs both days to collect them. E47 replaces hydrogen and oxygen forming water with sulfur dioxide oxidation. E48 replaces the 9 g carbon and 24 g oxygen report with a four-substance water-gas shift report. The original cases remain reserved in `ledger.csv:686,689`, while different cases appear at lines 1792 and 1794. This breaks upward alignment. | Restore E47 and E48 from `s04.md:164-165` in field 3, including the reaction, supplied masses, question, key and error J. Update both shape descriptions and the corresponding item, wrong-answer, ledger and source rows. Keep the existing practice cases. |
| `courses/chemistry/u04-2/opener.md:11-15` | SOFT | lost | `LESSON-DAY.md:32-33` assigns the opener an adult explanation, the error register in plain words and the supply list. This opener gives useful pacing and return directions but leaves much of the chemistry, the particular error distinctions and the supplies to other pages. | Add the distinction between count, amount and mass, explain why a coefficient needs its own molar mass, summarize B, C and E through J, and list the retained and new materials by day. |
| `docs/courses/chemistry/u04-2.md:89-91` | SOFT | engine | Day 46 correctly uses the investigation's explicit explain phase, but the reason for the engine choice is implicit. `DEFAULTS.md:6` and `ENGINES.md:21-23` ask for a reason when naming another engine. | Add “Use explicit teaching because students need to see unit cancellation modeled from the class table before calculating independently.” |
| `docs/courses/chemistry/u04-2.md:160` | SOFT | other | The section promises a solo-reading limit of 260 words without identifying the complete passages read aloud on each day. The day 45 discrepancy is counted in the days report. | Identify the read-aloud portions by piece and day, retaining the 260-word limit and the separate 450-word ceiling. |

**Counts: 1 FIRM, 3 SOFT.**

**Data fixes for the lead:**

- `items.csv:380`, `s04-X47`. Restore the paper reaction 2H₂ + O₂ → 2H₂O with molar masses 2, 32 and 18 g/mol. Ask for the reacting mass ratio and why coefficients alone cannot give it. Set the answer and meeting sample to 4 g, 32 g and 36 g, or an equivalent ordered ratio, with the mole-to-mass explanation. Retain the two existing look-fors and the 2:1:2 gram misconception.
- `items.csv:381`, `s04-X48`. Restore C + O₂ → CO₂, with 12, 32 and 44 g/mol and the report 9 g + 24 g → 33 g. Require the verdict, atom inventory and proportional-mass evidence. Set the answer and meeting sample to one C and two O on each side, 0.75 mol in each position, and agreement of both total masses. Change the failing sample to refer to three equal coefficients.
- `wrongs.csv:453`, `s04-X48`. Change “all four coefficients” to “all three coefficients.” Keep error J. The E47 wrong answer at line 452 still applies.
- `ledger.csv:686,689,1792,1794`. Through the ledger script, mark the reserved water and carbon cases written on days 47 and 48 respectively and remove the conflicting section-exit assignments for the sulfur oxide and water-gas shift cases.
- `sources.csv:88-89`, C4S10 and C4S11. Remove their day 47 and 48 assignments when the substituted reactions are removed. Retain the applicable atomic-weight, equation and proportional-quantity references.

**For the layer above:** None. The prescribed checks remain usable. Day 44 traces hydrogen through decomposition of water without calculating the forward reacting masses. Section 1.3 uses excess oxygen to identify a product without supplying or auditing the 9 g, 24 g and 33 g record. Neither gives students the prescribed exit answer.

**For the layers below:** Days 45, 47 and 48 need their timed instructions reconciled with their allocated minutes. Day 45 also needs its reading load reduced. Day 47 needs a retry that requires a calculation. Details are in the days report.

**Checked / not checked:**

- Checked all eleven section fields, the five pieces, both owned assessment parts, all four daily exits, the two readiness repairs, apparatus restrictions, materials, handbacks and retained evidence.
- Checked the rounded counting constant against the [SI mole definition](https://www.bipm.org/en/si-base-units/mole) and the classroom masses against the [abridged standard atomic weights](https://ciaaw.org/abridged-atomic-weights.htm).
- Checked formula units, molecular equations and proportional conversions against [Formula Mass and the Mole Concept](https://openstax.org/books/chemistry-2e/pages/3-1-formula-mass-and-the-mole-concept), [Writing and Balancing Chemical Equations](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations) and [Reaction Stoichiometry](https://openstax.org/books/chemistry-2e/pages/4-3-reaction-stoichiometry).
- Verified the substituted reactions against [Chapter 6, formation of sulfur trioxide](https://homepages.gac.edu/~anienow/CHE-102/Lectures/Chapter%206.pdf#page=26) and [Hydrogen Production, Natural Gas Reforming](https://www.energy.gov/cmei/fuels/hydrogen-production-natural-gas-reforming). Checked the standard against [HS-PS1-7](https://www.nextgenscience.org/pe/hs-ps1-7-matter-and-its-interactions).
- Both requested dayshape reports ran. Neither names section 4.2 or its days as faulty. Eight findings concern other section plans. `frame.py check chemistry` returned zero failures.
- The anticipated misconceptions are identified as from memory in the curriculum. Classroom pacing remains untested. No prior review, repository history or excluded work directory was opened.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:4.2": {"courses/chemistry/u04-2/conversion.md": "4eb1db5cb8601507", "courses/chemistry/u04-2/groups.md": "dc07c252fde46390", "courses/chemistry/u04-2/masses.md": "49a999d4f52b4b7e", "courses/chemistry/u04-2/nitrogen.md": "101ad130187c85f2", "courses/chemistry/u04-2/opener.md": "5a2435dc39e72dfb", "docs/courses/chemistry/u04-2.md": "85dfc5a2c3af69aa"}} -->
