STATUS: PASS
Line: unit dance-grades-3-to-5 9

Read `docs/courses/dance-grades-3-to-5/s09.md` cold against `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv` (`da-g5-technique`, `da-g5-elements`, and one hop along `assumes`/`hands_on`), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and `docs/courses/UNIT-PLAN.md`. The draft matched `days.csv`, time budgets, error mapping, safety floor/standing rules, and invented-dancer nutrition controls, with 4 FIRM issues found and fixed in `s09.md` (unverified 2026 touring claim for *Stomp*, missing health's steps reference in sensitive ground, `rehearsal-goals` withdrawal contradicting day 143 goal-card submission, and family note saying "your chosen name" instead of "your child's chosen name"). After fixes and trimming to stay under the 1,600-word cap, `unitplan.py check` passes with 0 failures on `s09.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/dance-grades-3-to-5/s09.md:21 | FIRM | unverified claim | Claims *Stomp* is "touring as of December 2026" without a cited 2026 tour schedule. | Change to "performed today as of December 2026" to match `frame.md`. |
| docs/courses/dance-grades-3-to-5/s09.md:24 | FIRM | frame agreement | Sensitive ground omits `frame.md`'s requirement that each section carries health's steps (`docs/courses/health/APPROACH.md`) on its teacher page. | Add `Health's steps (docs/courses/health/APPROACH.md).` to Sensitive ground. |
| docs/courses/dance-grades-3-to-5/s09.md:26 | FIRM | self-contradiction | Field 2 `Carried` lists `rehearsal-goals` as withdrawn on day 142, contradicting day 143's check where students submit the kept goal card. | Separate teacher step cards (withdrawn day 142, memory 142 to 144) from student-kept `rehearsal-goals` (submitted day 143). |
| docs/courses/dance-grades-3-to-5/s09.md:133,135 | FIRM | APPROACH agreement | Family note says "your chosen name" (addressing the parent) instead of the student's chosen name (`APPROACH.md` "Rights"). | Change to "your child's chosen name" in English and "el nombre elegido por su hijo" in Spanish. |
| docs/courses/dance-grades-3-to-5/s09.md:19,20 | SOFT | work links | Samoan *sasa* names no specific group and links the Te Papa homepage; *Water Study* links Britannica rather than an archive page (both flagged for confirmation). | Confirm named Samoan group page and archive URL during sensitivity read before section/lesson writing. |

Counts: 4 FIRM, 1 SOFT.

For the layer above: none
For the layers below: Confirm the named Samoan *sasa* group page and *Water Study* archive URL before writing section 9.1/9.2 and day pages; include health's steps (`docs/courses/health/APPROACH.md`) on the teacher page.

Checked:
- Day list (days 129 to 145) matches `days.csv` word for word; day-kind counts (8/2/4/2/1) match.
- All 6 grade 5 owned standards (`DA:Pr5.1.5a`, `DA:Pr5.1.5b`, `DA:Pr5.1.5c`, `DA:Pr4.1.5a`, `DA:Pr4.1.5b`, `DA:Pr4.1.5c`) and every `frame.md` evidence part are assessed on days 143 and 144; unseen phrase on day 144 is a Curio Class original danced live; error letters A to N map 1-to-1 to single misconceptions.
- Minutes arithmetic fits 40 minutes on day 130 (3+5+10+15+4+3=40), day 143 (3+5+24+5+3=40), day 144 (3+4+15+12+3=37+3 slack=40), and day 145 (3+5+25+4+3=40).
- Field 4 retrieval matches `days.csv` day 130 (`da-g4-technique`, `da-g4-elements`) with 10-minute reteach for misses/mixed-grade students.
- Field 8 copies `frame.md` floor rule and standing rules word for word across all moving, check, and respond days; no broken `TOOL-ASKS.md` link.
- Sensitive ground keeps nutrition strictly on the invented dancer; *sasa* has no costume and gentle slaps; found-sound kit excludes metal/glass and is flagged for item-by-item safety check.
- House rules: US spelling, no em dashes, "Curio Class" in full, no product/company names, under 1,600 words.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Line 21: replaced unverified "touring as of December 2026" with "performed today as of December 2026".
2. Line 24: added health's steps (`docs/courses/health/APPROACH.md`) to Sensitive ground.
3. Line 26: separated step cards withdrawn day 142 from student-kept `rehearsal-goals` submitted day 143.
4. Lines 133 and 135: updated English and Spanish family notes to "your child's chosen name" / "el nombre elegido por su hijo" and trimmed minor wording in Fields 2 and 10 to stay under the 1,600-word cap.
unitplan.py check: 0 failures on s09.md. Result after fixes: PASS.

<!-- read-hashes {"unit:dance-grades-3-to-5:9": {"docs/courses/dance-grades-3-to-5/s09.md": "519f9a660736f85c"}} -->
