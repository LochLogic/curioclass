STATUS: PASS
Line: section social-studies-grade-4 2.4 (trusted final read)

Read the section plan docs/courses/social-studies-grade-4/u02-4.md in full and every piece of courses/social-studies-grade-4/u02-4/ that is not a day file (opener, key-exits, record, trade-sources, printing-chain, factory-farm, practice-30 to practice-33, exit-30 to exit-33, trade-exit.svg). I judged them against s02.md, the days.csv rows for days 30 to 33 and items.csv s02-X30 to X33 and P30 to P33 and their variants. Every day totals 40 minutes. I opened the federal trade tables and they confirm the printed figures: United States and Canada 2024, exports 350,605.6 and imports 411,771.6; United States and Mexico 2025, exports 337,281.7 and imports 534,314.9; millions of nominal dollars, not seasonally adjusted. Group effects are invented and labeled. Losers are named by group and purchase change, never by country. Exits are new cases taught first, and their keys credit the mechanisms. Verdict as found: no FIRM.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u02-4.md:80 | SOFT | agreement | Day 30's retrieval uses poster paper and chalk. s02 field 4's prompt is cocoa and a pencil; the section's stated reason is that grade 3 used cocoa. | See For the layer above. |
| courses/social-studies-grade-4/u02-4/trade-exit.svg:1 | SOFT | picture | The arrowheads are text glyphs (">" and "<") placed at the line ends, which are faint in print. | Draw real arrowhead markers. |

Counts: 0 FIRM, 2 SOFT.

Items whose printed task or key changed: none
For the layer above: in s02.md field 4, day 30, replace the cocoa/pencil prompt with the section's poster paper/chalk case (or record why cocoa stays). The s02 Day list, which is generated from days.csv, still shows the old goals for days 30 and 37. Regenerate it.
For the layers below: none

Checked:
- Minutes and day rows.
- X30 to X33 stems and keys, and the reserved cases.
- Federal table figures (opened 2026-12-08).
- No country blamed and no national total used as proof of a job loss.
- Opportunity cost retrieval.
- unitplan.py, plan.py and gate.py.
Not checked: day files; the Canadian bilateral account page (not reopened).

The read found 0 FIRM. Fixed and re-checked: none
Checks: unitplan.py PASS for u02-4.md. plan.py shows no FAIL for days 30 to 33 (one note on day 30's goal piece). gate.py reports 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:2.4": {"courses/social-studies-grade-4/u02-4/exit-30.md": "a629129b3d8eb591", "courses/social-studies-grade-4/u02-4/exit-31.md": "ff6b7a6fea120a68", "courses/social-studies-grade-4/u02-4/exit-32.md": "4a8c1e26e0634ccf", "courses/social-studies-grade-4/u02-4/exit-33.md": "acaa68270df2f4cd", "courses/social-studies-grade-4/u02-4/factory-farm.md": "7cf46e1fa01dd500", "courses/social-studies-grade-4/u02-4/key-exits.md": "e2fea68810f3e527", "courses/social-studies-grade-4/u02-4/opener.md": "7f165ce8d4c04934", "courses/social-studies-grade-4/u02-4/practice-30.md": "46fc47c1dac7c2df", "courses/social-studies-grade-4/u02-4/practice-31.md": "a8f25a0e9afe83c6", "courses/social-studies-grade-4/u02-4/practice-32.md": "c34a269dc42f5fcf", "courses/social-studies-grade-4/u02-4/practice-33.md": "b340a0ac239bcaa0", "courses/social-studies-grade-4/u02-4/printing-chain.md": "508cdd47f1e40437", "courses/social-studies-grade-4/u02-4/record.md": "b8b96023191201f9", "courses/social-studies-grade-4/u02-4/trade-sources.md": "ad4e5baecb292849", "docs/courses/social-studies-grade-4/u02-4.md": "1892a41129caf2d6"}} -->
