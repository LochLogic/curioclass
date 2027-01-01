STATUS: FAIL
Line: section chemistry 4.2

I read the complete section plan, opener and four student pieces against the unit plan, course requirements, relevant ledger rows and cited chemistry references. The progression from counted groups to proportional masses is sound, and all four exit calculations are correct. One answer-reuse problem in the day 48 extension needs correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/chemistry/u04-2.md:144,160` | FIRM | key | The four-minute extension asks students to correct the hydrogen mass and complete the ammonia mass for 56 g nitrogen. The preceding group task already supplies both answers, 12 g and 68 g, on the retained Nitrogen record. The incorrect multiplier is a new judgment, but both requested mass entries can be copied directly. This breaks the same-question rule in `AGENTS.md:115-116`. | Use a proposed fivefold row with 140 g N₂, 24 g H₂ and an empty NH₃ cell. Students identify the fourfold hydrogen multiplier, correct it to fivefold and obtain 30 g H₂ and 170 g NH₃. Preserve the four extension minutes. Update the day and item together. |
| `courses/chemistry/u04-2/masses.md:13-21` | SOFT | key | The methane panel asks for absolute contributions and totals without explicitly fixing the scale. `items.csv:430` expects 16 g and 64 g, totaling 80 g. A correctly scaled half-row also satisfies the printed equation. The teacher subsequently establishes the intended scale. | Insert “Use 1 mol CH₄ and 2 mol O₂ for this row.” Add the same scale to `s04-P47-2`. |
| `docs/courses/chemistry/u04-2.md:58` | SOFT | other | The tool-request link opens a file with no mole-and-balance entry. The instrument exists as a request in `data/instruments.csv:81`, and the folded-paper alternative works. `UNIT-PLAN.md:121-126` requires the numbered specification in the linked file. | Add the missing tool-request heading and numbered requirements for the day 44 coefficient frames and day 46 equal-count frames, each key, eight minutes, show why. |
| `docs/courses/chemistry/u04-2.md:80-81` | SOFT | ladder | The section's day 45 outline establishes the count per mole and doubles it, but leaves the inverse operation for E45 implicit. The actual day supplies it at `d045.md:51`. | Add “Divide the entity count by the count per mole to find the amount in moles” to Together, retaining the fractional samples for the exit. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead:

- `data/plans/chemistry/items.csv:463`, `s04-P48-6`. Change the stem to “A proposed fivefold version of the full ammonia row has 140 g N₂, 24 g H₂ and a blank for NH₃. Which multiplier is inconsistent? Correct the mass and complete the row.” Change the answer, required steps and meeting sample to identify the hydrogen multiplier of four instead of five, 30 g H₂ and 170 g NH₃.
- `data/plans/chemistry/wrongs.csv:547`, `s04-P48-6`. Change `shown` to “I added 140 and 24 to get 164 g ammonia.” Retain `x`.
- `data/plans/chemistry/items.csv:430`, `s04-P47-2`. Add the specified one-mole methane scale to the stem if adopting the clarification above.

For the layer above: No change to the unit's required chemistry, assessment or minutes. Complete the missing mole-and-balance request referenced by `s04.md:116` and `u04-2.md:58` in `docs/courses/chemistry/TOOL-ASKS.md`.

For the layers below: Correct the day 45 retry allocation and day 47 sodium retry described in the days report. Carry the revised extension into `d048.md:81`.

Checked / not checked:

- Read `lessons.txt` first, then the section plan, all five pieces, complete unit plan, applicable course rules, engine and lesson requirements, relevant CSV records and surrounding hand-offs.
- Both day-shape reports produced no finding for section 4.2 or days 45-48. Eight section-plan findings concern other units. `frame.py check chemistry` reported zero failures.
- The filtered `lesson.py check` returned zero failures for all nine scoped files. The separate scoped check confirmed that result. Browser printing was disabled to preserve read-only operation. The repository-wide process was still checking unrelated files at the last observation.
- Verified the stated standard and its mathematical emphasis against [HS-PS1-7](https://www.nextgenscience.org/pe/hs-ps1-7-matter-and-its-interactions). The amount and ratio rows in `parts.csv:10-11` support the section's ownership of T2 and T3.
- Verified the rounded counting constant against the [SI mole definition](https://www.bipm.org/en/si-base-units/mole), classroom masses against [abridged atomic weights](https://ciaaw.org/abridged-atomic-weights.htm), and the underlying chemistry against [formula mass and the mole](https://openstax.org/books/chemistry-2e/pages/3-1-formula-mass-and-the-mole-concept), [balancing equations](https://openstax.org/books/chemistry-2e/pages/4-1-writing-and-balancing-chemical-equations) and [reaction stoichiometry](https://openstax.org/books/chemistry-2e/pages/4-3-reaction-stoichiometry).
- Confirmed that both readiness prompts match their original printed and CSV wording. The four section exit stems match their CSV rows after the introductory practice label.
- The anticipated misconceptions are marked from memory in the plan and register. Timing feasibility is a desk calculation using the supplied rates. No classroom trial, rendered-page inspection or live chemical trial was performed.
- No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:chemistry:4.2": {"courses/chemistry/u04-2/conversion.md": "4eb1db5cb8601507", "courses/chemistry/u04-2/groups.md": "dc07c252fde46390", "courses/chemistry/u04-2/masses.md": "49a999d4f52b4b7e", "courses/chemistry/u04-2/nitrogen.md": "101ad130187c85f2", "courses/chemistry/u04-2/opener.md": "5a2435dc39e72dfb", "docs/courses/chemistry/u04-2.md": "0981a601679cac2d"}} -->
