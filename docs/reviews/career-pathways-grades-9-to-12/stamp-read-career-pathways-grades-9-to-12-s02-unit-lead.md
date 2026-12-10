STATUS: PASS
Line: unit career-pathways-grades-9-to-12 2

Lead read of Unit 2 (Three clusters, broad to narrow), after three contributor reads that each failed. I read s02.md in full with its rendered facts, the frame row and every frame line naming unit 2, the scope's unit 2 section, slot table, readiness and retrieval tables and short path, the days.csv rows 12 to 43, the progression rows it places with the g8 handoffs (one hop), APPROACH.md, the lens, UNIT-PLAN.md and AGENTS.md's read rules. Every FIRM the contributor reads fixed in s02.md still stands fixed (short-path credit, grade 9 retrieval of R3, R1's dated budget line, error H's separate case, the per-swap route questions, the P5 budget on day 15, the P2 one-cluster sample, the hourly staffing keys D10 and D52, the counted quantities in D54, D60 and D69, and the E/G/H repairs). I recomputed all 72 bank keys, the 12 leave-out keys, R1 to R4 and the P-sample arithmetic: all correct. The one FIRM that remains is the one every contributor read found: Education's session 1 cannot run in 45 minutes, and the scope's slot table, not the unit plan, fixes that slot. The read stays FAIL on it.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:515; scope-and-sequence.md:139 (Education slot row); cte.csv:137 | FIRM | Time | The progression row has each student plan and teach a 15-minute lesson to a small group, with checks before and after, compare them and revise. 30 students in ten trios need 3 turns x 15 = 45 minutes for the turns alone. Day 14 also gives flagged students a 10-minute reteach, and every field day keeps 5 minutes to collect: 45 - 5 = 40 minutes at most, before planning, the checks, the comparison and revision. The same applies on day 23 and, for an Education packet, on day 32, where classmates are running their own packets and are not free to be the audience. The scope gives teaching one session. The frame's own rule ("one with four or five [sub-clusters] gives its longest tasks two sessions") points at teaching, but the scope gave the doubled sessions to early childhood and learner support. | Layer above (see below). Not fixable in s02.md without contradicting the scope's slot table and days.csv. Open. |
| rendered field 2 (scripts/unit_skeleton.py:1772) | Note, home outside s02.md | Ownership | The generated gloss calls ~CD4.K3/A3, ~CD1.K4, ~ALL1.K2/A2, ~ALL1.K4/A4 and ~CD1.R3 "begun here; the full expectation is owned and assessed later". The progression owns all of them in grade 8, as s02.md:18 says. | Renderer change, listed for the layer above. s02.md already states the grade 8 ownership. |
| rendered field 5 time lines | Note, home outside s02.md | Time | The generated line reads the day notes' "about three minutes each" as a three-minute budget for all the items. s02.md:163 budgets 18 minutes for six readings at three minutes each, which fits. | Renderer change, listed for the layer above. |
| s02.md:496 | SOFT | Error register | E's wrong example ("reports a total when the question asks for an amount per hour") is narrower than the misses filed under E (reversed ratios, a part for the rest, months read as years). Its "what it shows" column covers them. | Reword E's example: "Answers with a different quantity from the one asked (a total for a rate, a part for the rest, a reversed ratio)." |
| s02.md:37 | SOFT | Readiness item | R2 can be met by copying the card's heading and figure. | Ask whether the card supports an invented town's starting offer, with the reason from the heading. |
| s02.md:154 | SOFT | Labels | The P2 sample shortens the federal table's labels (teaching assistants, except postsecondary; preschool teachers, except special education). | Use the table's full occupation labels. |
| rendered field 4 table | SOFT | Readiness label | Its last column marks the taught-in-context rows "readiness check, day 12" because the day 12 note names them. s02.md:43 correctly says they are taught again in context. | Renderer wording, for the layer above. |

Counts: 1 FIRM, 4 SOFT (plus two renderer notes whose home is outside s02.md).

For the layer above:
1. scope-and-sequence.md, Education row of the unit 2 slot table: change "| Education | teaching | education leadership | early childhood | early childhood | learner support | learner support |" to "| Education | teaching | teaching | education leadership | early childhood | learner support | learner support |". Then align days.csv: Education's slot-2 skills, codes and notes on days 15, 24 and 33 become Teaching, Training & Facilitation (the lesson turns continued, with the before and after checks compared and the lesson revised). Education Administration & Leadership moves to days 16, 25 and 34. Early Childhood Development moves to days 17, 26 and 35 and keeps practice 8 there. The failed-first-try task on days 16, 25 and 34 then falls on the leadership task. Add to the scope a line for an Education packet: its lesson is taught to two classmates during a check-in day's last 15 minutes, or to the teacher and one peer. This follows the frame's own rule that a cluster with four sub-clusters gives its longest task two sessions. The owner may prefer another split. The progression's 15-minute lesson stays as written.
2. Shared renderer (scripts/unit_skeleton.py:1772 to 1777): for a ~ learner-goal code whose progression owner is an earlier grade, print "owned in grade 8; carried at higher demand here", not "begun here; owned and assessed later". For a day note that gives "about N minutes each", render per-item minutes times the item count (here 4 to 6 items x 3 = 12 to 18 minutes). Do not render it as a total. In the readiness table, label rows the note sends to "taught again in context" with their teaching day, not "readiness check".

For the layers below: none.

Checked:
- Header, sections and days by kind against days.csv (3 understanding, 22 application, 3 check, 1 respond). unitplan.py checks the day list word for word, and it passes.
- Readiness: four items on day 12, matching the scope (map, wage against training cost, the APPROACH percent and dated figure) at 4 x 2 + 2 = 10 minutes. The reteach takes 4 x 2 + 2 = 10. The retrieval days match the retrieves column (13/22/31, 14/23, 15/16/24/25, 20/29/39).
- Assessment: 30 minutes (3 + 18 + 9), then 5 to mark and 10 to log and collect = 45. The check-ins are 15 x 90 s = 22.5 minutes. The respond day is 5 + 15 + 20 + 5 = 45. All 72 D keys, 12 swap keys, R keys and P sample figures were recomputed. P1 to P9 each have look-fors and two samples. Feedback and revision come before scoring.
- Safety and sensitivity: paper paths, scissors and coins counted, no tasting, the six leave-outs with same-cluster swaps, the bilingual note, the 18+ choice, and a family's work status never asked.
- All ten APPROACH fields are present. There is no course DEFAULTS.md, and s02.md claims none. The BLS 2024 figures were checked by the contributor reads. I spent no web fetch on them.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked: none (the FIRM's home is the scope slot table and days.csv).
unitplan.py check: 0 failures on s02.md. Result after fixes: FAIL.

After the lead: the time FIRM is fixed upward. The scope slot table and days.csv now give Education's teaching task two sessions (slots 1 and 2), leadership slot 3, early childhood slot 4 (stamp-read-career-pathways-grades-9-to-12-above-fixpass.md); s02.md recopies the six Day list rows and field 8 shows the lesson turns over 45 + 45 minutes. The renderer ownership label is fixed in scripts/unit_skeleton.py. Result: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:career-pathways-grades-9-to-12:2": {"docs/courses/career-pathways-grades-9-to-12/s02.md": "28de5fb46adba123"}} -->
