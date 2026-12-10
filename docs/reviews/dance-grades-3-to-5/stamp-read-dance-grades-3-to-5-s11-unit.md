STATUS: PASS
Line: unit dance-grades-3-to-5 11

Read `docs/courses/dance-grades-3-to-5/s11.md` cold against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv` (`da-g5-form`, `da-g5-respond`, and one hop along `assumes`/`hands_on`), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/courses/UNIT-PLAN.md`. The draft matched `days.csv`, time budgets, error mapping, six-style five-region cards, unit 10 fallback, and safety controls, with 3 FIRM issues found and fixed in `s11.md` (unverified 2026 touring claims for Crystal Pite and Les Ballets Africains, contradiction between withdrawing `dance-reason-because` / tools card on day 175 and using "the opinion frame" on day 177 while submitting kept cards, and family note using "your chosen name" and dating Les Ballets Africains' piece as "(1952)" in Spanish instead of the company's founding). After fixes, `unitplan.py check` passes with 0 failures on `s11.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-3-to-5/s11.md:17,18 | FIRM | unverified claim | Claims Crystal Pite is "touring *Assembly Hall* with Kidd Pivot" and Les Ballets Africains is "touring US 2026" without cited 2026 tour schedules. | Change to "living as of December 2026" (Pite) and "dancing today" (Les Ballets Africains) to match `frame.md`. |
| docs/courses/dance-grades-3-to-5/s11.md:23,64 | FIRM | self-contradiction | Field 2 `Carried` withdraws `dance-reason-because` and `choreographic-tools` on day 175 (memory 176 to 177), contradicting day 177's `DA:Re9.1.5a` item ("using the opinion frame") and submission of the student-kept tools card on day 176. | Clarify in Field 2 that step cards (including the opinion-frame card) are withdrawn day 175 while student-kept tools and style cards are submitted days 176 and 177; update day 177 `DA:Re9.1.5a` to "stating an opinion with reasons (from memory, no frame card)". |
| docs/courses/dance-grades-3-to-5/s11.md:121,123 | FIRM | APPROACH agreement / dating | English family note says "your chosen name" instead of "your child's chosen name", and Spanish writes "una pieza escénica de Les Ballets Africains (1952)", dating the piece to 1952 instead of the company's founding. | Update to "your child's chosen name" / "el nombre elegido por su hijo" and "(company founded 1952)" / "(compañía fundada en 1952)". |
| docs/courses/dance-grades-3-to-5/s11.md:18 | SOFT | work link | Les Ballets Africains single staged-piece URL is still "to confirm in sensitivity read". | Confirm single staged-piece URL on company or Guinean cultural body page during sensitivity read. |

Counts: 3 FIRM, 1 SOFT.

For the layer above: none
For the layers below: Confirm the Les Ballets Africains staged-piece URL and author the six-style five-region deck before writing section 11.1 and day pages.

Checked:
- Day list (days 165 to 178) matches `days.csv` word for word; day-kind counts (7/1/3/2/1) match.
- All 6 grade 5 owned standards (`DA:Cr2.1.5a`, `DA:Cr2.1.5b`, `DA:Re7.1.5a`, `DA:Re7.1.5b`, `DA:Re8.1.5a`, `DA:Re9.1.5a`) and every `frame.md` evidence part are assessed on days 176 and 177 (with day 175 kept style card scored with day 177); unseen phrase and description on day 177 are Curio Class originals; error letters A to J map 1-to-1 to single misconceptions.
- Minutes arithmetic fits 40 minutes on day 166 (3+5+10+15+4+3=40), day 176 (3+5+24+5+3=40), day 177 (3+4+15+12+3=37+3 slack=40), and day 178 (3+5+25+4+3=40).
- Field 4 retrieval matches `days.csv` day 166 (`da-g4-form`, `da-g4-respond`) with 10-minute reteach for misses/mixed-grade students.
- Field 8 copies `frame.md` floor rule and standing rules word for word across all moving, check, and respond days; no broken `TOOL-ASKS.md` link.
- Sensitive ground includes >=6 styles from 5 regions beside own culture marked the same, neutral fallback step card on day 172 if unit 10 left out, staged-piece leave-out swap (*Emergence* + style cards), arms-length no-contact swarm spacing, and health's steps (`docs/courses/health/APPROACH.md`).
- House rules: US spelling, no em dashes, "Curio Class" in full, no product/company names, under 1,600 words.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Lines 17 and 18: removed unverified 2026 touring claims for Pite and Les Ballets Africains to match `frame.md`.
2. Lines 23 and 64: separated withdrawn step cards (including the opinion-frame card, withdrawn day 175) from student-kept tools/style cards, and updated day 177 `DA:Re9.1.5a` to specify from memory with no frame card.
3. Lines 121 and 123: fixed "your child's chosen name" in English/Spanish and corrected Spanish dating to "(compañía fundada en 1952)".
unitplan.py check: 0 failures on s11.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-3-to-5:11": {"docs/courses/dance-grades-3-to-5/s11.md": "0c816438df97fe3e"}} -->
