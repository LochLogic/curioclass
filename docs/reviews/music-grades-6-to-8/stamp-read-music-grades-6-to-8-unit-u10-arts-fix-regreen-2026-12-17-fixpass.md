STATUS: PASS
Line: delta unit:music-grades-6-to-8:10
RIPPLE: yes (section plans for 10.1 and 10.2 follow the new split)

The change records the section split (10.1 days 147 to 152, 10.2 days 153 to 164), which matches days.csv and scope. The untouched "For the lead" line still said section 10.1 was 18 days and proposed a different split (147 to 155 / 156 to 164), contradicting the new header; fixed. Pass.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s10.md:122 | FIRM | "For the lead" says 10.1 is 18 days and proposes 10.1a/10.1b at 155/156, against the header and days.csv (10.1 147 to 152, 10.2 153 to 164). | Now "none (the sections are split in days.csv: 10.1 days 147 to 152, 10.2 days 153 to 164)." |
| s10.md:55 | SOFT | Owner "section 10.1" for the day 162 item; right as the teaching section (study day 148), though the showing sits in 10.2. | none |

Counts: 1 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: section plans follow 10.1 (147 to 152) and 10.2 (153 to 164).
Checked:
- days.csv unit column: 10.1 = 147 to 152, 10.2 = 153 to 164; scope line 229 agrees.
- All 18 day-list rows equal days.csv.
- Frame unit 10 Words: intent, evidence, program, own criteria, convey; s10 matches.
Fixed and re-checked:
1. s10.md:122 stale split note replaced. unitplan.py check: PASS.

<!-- read-hashes {"unit:music-grades-6-to-8:10": {"docs/courses/music-grades-6-to-8/s10.md": "eb852ed17009a182"}} -->
<!-- read-kind delta -->
