STATUS: PASS
Line: unit dance-grades-3-to-5 10

Read `docs/courses/dance-grades-3-to-5/s10.md` cold against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv` (`da-g5-ideas`, `da-g5-connect`, and one hop along `assumes`/`hands_on`), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/courses/UNIT-PLAN.md`. The draft matched `days.csv`, time budgets, error mapping, science bridge, and safety controls, with 4 FIRM issues found and fixed in `s10.md` (unverified 2026 active/touring claim for Lin Hwai-min, missing health's steps reference in sensitive ground, `Carried` withdrawing student-kept cards on day 158 when `research-notes` is completed on day 158 and kept cards are submitted on day 160, and family note using "Content note:" and "your chosen name" instead of plain "Note:" and "your child's chosen name"). After fixes and tightening prose to stay under the 1,600-word cap, `unitplan.py check` passes with 0 failures on `s10.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-3-to-5/s10.md:19 | FIRM | unverified claim | Claims "Lin born 1947, living/active as of December 2026; touring 2026" without a cited 2026 tour schedule (Lin retired as Cloud Gate artistic director in 2019). | Change to "Lin born 1947, living as of December 2026; company active". |
| docs/courses/dance-grades-3-to-5/s10.md:25 | FIRM | frame agreement | Sensitive ground omits `frame.md`'s requirement that each section carries health's steps (`docs/courses/health/APPROACH.md`) on its teacher page. | Add `Health's steps (docs/courses/health/APPROACH.md).` to Sensitive ground. |
| docs/courses/dance-grades-3-to-5/s10.md:27 | FIRM | self-contradiction | Field 2 `Carried` lists `inspiration-list`, `movement-challenge`, and `research-notes` as withdrawn on day 158, contradicting day 158 (when students write comparison lines on `research-notes`) and day 160 (when those kept cards are submitted). | Distinguish teacher step cards withdrawn day 158 from student-kept cards submitted day 160, and note the feeling card stays available on day 161 (`DA:Cn10.1.5a`). |
| docs/courses/dance-grades-3-to-5/s10.md:127,129 | FIRM | APPROACH agreement | Family note labels *Hard Time Blues* "Content note:" (contradicting line 25 and `APPROACH.md`'s rule that hard history without violence/killing/sexual violence/drug use is named plainly with no content note) and writes "your chosen name" instead of "your child's chosen name". | Change to "Note: no content note is needed;" / "Nota: sin nota de contenido;" and "your child's chosen name" / "el nombre elegido por su hijo". |
| docs/courses/dance-grades-3-to-5/s10.md:20 | SOFT | work link | *Hard Time Blues* archive/museum URL is still "to confirm". | Confirm archive/museum page URL during sensitivity read before lesson writing. |

Counts: 4 FIRM, 1 SOFT.

For the layer above: none
For the layers below: Confirm the *Hard Time Blues* archive/museum URL before writing section 10.1/10.2 and day pages; include health's steps (`docs/courses/health/APPROACH.md`) on the teacher page.

Checked:
- Day list (days 146 to 162) matches `days.csv` word for word; day-kind counts (6/3/5/2/1) match.
- All 5 grade 5 owned standards (`DA:Cr1.1.5a`, `DA:Cr1.1.5b`, `DA:Cn10.1.5a`, `DA:Cn10.1.5b`, `DA:Cn11.1.5a`) and every `frame.md` evidence part are assessed on days 160 and 161; unseen dances and style card on day 161 are Curio Class originals read aloud; error letters A to J map 1-to-1 to single misconceptions.
- Minutes arithmetic fits 40 minutes on day 147 (3+5+10+15+4+3=40), day 160 (3+5+24+5+3=40), day 161 (3+4+15+12+3=37+3 slack=40), and day 162 (3+5+25+4+3=40).
- Field 4 retrieval matches `days.csv` day 147 (`da-g4-ideas`, `da-g4-connect`) with 10-minute reteach for misses/mixed-grade students.
- Field 8 copies `frame.md` floor rule and standing rules word for word across all moving, check, and respond days; no broken `TOOL-ASKS.md` link.
- Sensitive ground covers *Hard Time Blues* (one plain sentence, watched/described only, feeling card), Lindy hop (aerials watched only, side-by-side moves), *Cursive* (Taiwan named as company does, water/air only, no ink), no-harm news cards, and Cn10 invented option.
- House rules: US spelling ("Theatre" kept only inside proper company name), no em dashes, "Curio Class" in full, no product/company names, under 1,600 words.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Line 19: replaced unverified "living/active as of December 2026; touring 2026" with "living as of December 2026; company active".
2. Line 25: added health's steps (`docs/courses/health/APPROACH.md`) to Sensitive ground.
3. Line 27: separated step cards withdrawn day 158 from student-kept cards submitted day 160 and noted the feeling card remains available on day 161.
4. Lines 127 and 129: updated English and Spanish family notes to plain "Note: no content note is needed;" and "your child's chosen name" / "el nombre elegido por su hijo", and tightened prose in Fields 2, 7, and 10 to stay under 1,600 words.
unitplan.py check: 0 failures on s10.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-3-to-5:10": {"docs/courses/dance-grades-3-to-5/s10.md": "fc09dc5ee06ffe40"}} -->
