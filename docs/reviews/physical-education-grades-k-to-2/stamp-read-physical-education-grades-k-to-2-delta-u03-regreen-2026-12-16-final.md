STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:3
RIPPLE: none

The change switches the scale (Marking, day 34 and the day 32 and 33 day-list notes). It also carries lane edits: the cloth-covered balloon wording (Carried, day 26 safety), item 3 split into a show ask and a separate "How does that help?" ask with access modes, a rebuilt day 32 and 33 timing with simultaneous screened responses and speech-turn reserves, and a tools line on reserving an indoor lane and a rebound ball. The arithmetic holds, the balloon rule matches frame.md (cloth cover, latex check), and the day list matches days.csv. Verdict: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s03.md:52 | SOFT | Item 3's evidence is split across the 30-second in-block slot, the 45-second reserve and closure. That is hard to follow in one long paragraph. | Split into the main path and the speech-only path. |
| s03.md:43 | SOFT | The Meets cell quotes a spoken answer while the prompt accepts signs or mime. | Add "or shows it". |
| s03.md:100 | SOFT | "children handle only a fully cloth-covered balloon" can read as handling nothing else on day 26, which also has bounce catches. | "the only balloon children handle is fully cloth-covered". |
| s03.md:96 | SOFT | "reschedule the affected sessions intact" has no low-equipment path for the bounce catch if no rebound ball is ever available. | Say what happens to the day 31 bounce task then. |

Counts: 0 FIRM, 4 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Days 32 and 33: 2+3+4+16+2+2+1 = 30 minutes. Per group: 30 (rolls) + 30 (collect) + 75 (15 tosses) + 15 (ready hands) + 30 (reasons) = 180 seconds. Three groups = 540; plus 150 + 3 x 90 = 420; total 960 = 16 minutes.
- Each 90-second reserve splits 45 + 45. The speech path is 15 + 5 x 12 + 15 = 90 seconds, and one adult hears one child at a time.
- Item 3 now asks one thing per stem and records each part separately (DEFAULTS.md "Stems are spoken").
- Balloon: cloth cover only, latex check, latex-free soft ball instead (frame.md "Space, weather and equipment").
- The scale matches DEFAULTS.md, and the day list (days 24 to 34) matches days.csv.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:3": {"docs/courses/physical-education-grades-k-to-2/s03.md": "fe37320fe02071c4"}} -->
<!-- read-kind delta -->
