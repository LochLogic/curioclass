STATUS: PASS
Line: unit english-language-arts-grade-3 04 (trusted final read)

Read s04.md in full (with its merged facts view) against frame row 4 and its seams and sensitivity, the scope and sequence unit 4 section and assessment-evidence table, days.csv days 120 to 156, DEFAULTS and the AGENTS.md read rules. The text set, sequence, retrieval, response days and most check-day minutes agree with the layers above. I checked the federal treatment facts the plan relies on (disinfection in three paragraphs, chemical disinfectant kept at low levels in pipes, UV and ozone, the sediment, germs, chemicals and toxins list) against the live CDC page, and they hold. As found, the read failed on five FIRMs. The stored day list had drifted from days.csv. Day 131's item minutes contradicted check_min. Two portfolios scored codes that days 152 and 154 do not list. The evidence ledger made the end-of-unit products named in days.csv and the scope unscored on days 153, 154 and 156 (the recording, the independent comparison, and the new listening and discussion) and scored earlier artifacts in their place. All five are fixed in s04.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:397,399 | FIRM | mechanical | Day list rows 149 and 151 lack codes that days.csv lists (149: SL.3.1a to d, SL.3.2, SL.3.3; 151: SL.3.4, SL.3.6, L.3.3b, W.3.6) | Rows rewritten from days.csv |
| s04.md:145-149 | FIRM | timing vs days.csv | 131 items total 50 (15+7+8+10+10) with reading 5; check_min is read panels 10, items 40, review 5, exit 5 | Items set to 12+6+6+8+8 = 40; closing line names reading 10 (5 audit P124), items 40, review 5, exit 5 |
| s04.md:95,101-111 | FIRM | contradicts layer above | C137 card scored on 154 for RI.3.3, RI.3.5, RI.3.7, RI.3.8, RL.3.6, L.3.4a to d; none is a 154 code in days.csv or sampled on 154 by the scope | Card and table marked as an unscored practice record ("Record day (unscored)") |
| s04.md:113-126 | FIRM | contradicts layer above | Skills portfolio scored on 152 for RF.3.3c/d, RF.3.4a to c, L.3.2e/f; not 152 codes (days.csv) and not sampled on 152 by the scope | Marked as an unscored practice record |
| s04.md:60,77,88-91,207-210,230,235,505,508 | FIRM | contradicts layer above | Ledger left the 153 recording, the 154 independent comparison and the 156 new listening and discussion unscored and scored 149/151 audio, the 137 comparison and 141/149 records. days.csv notes (153 "End part 2: individual script, recording", 154 "RI.3.9 has direct individual evidence", 156 "New listening/discussion evidence") and the scope end-of-unit split contradict this | Field 5 principle, ledger rows, item rows and U6 rows changed: 153, 154 and 156 score their own day's work, and earlier records become the revision trail. Mid-unit scoring after revision is kept |
| s04.md:26 | SOFT | word list | "slew" in the week 26 tier 2 list is an odd choice for grade 3 | Check it occurs in the excerpt |
| s04.md:70,354 | SOFT | wording | P154B says "exact" words while field 10 says "near-exact" | Pick one |
| s04.md:89 | SOFT | sequence | The RI.3.10 band status for 154 depends on unmeasured P154 forms; the plan says so | Keep the complexity check before use |
| s04.md:512 | SOFT | count | The inventory still counts 13 C137 demands and "fresh unscored checks" in its share | Recount when materials exist |

Counts: 5 FIRM, 4 SOFT.

For the layer above: none required. One owner note: days.csv `shows` for 152 and 154 does not list the portfolio and C137 items, which is consistent with the fix. The 149 and 151 codes added in days.csv now support the earlier rehearsal trail.
For the layers below: section plans u04-5 to u04-9 and items for 152 to 156 should follow the restored end-of-unit scoring (153 recording, 154 P154 responses, 156 listening and discussion scored on the day) and treat C137 and the skills portfolio as unscored records.

Checked:
- Header, sections, kinds and day list against days.csv; frame row 4 (texts, RI.3.9 as the only new row, sensitivity, audio not video, no external contact)
- Scope unit 4 section: mid-unit days 124, 131, 135, 144 to 145; end-of-unit 152 to 156; 156 minutes (42 + 3 + 15 + 30)
- Field 5 items per listed code and minute sums on all nine check days against check_min
- Federal treatment facts (CDC How Water Treatment Works) checked on the web
- Error letters cited exist in field 6; respond-day minutes (90); retrieval on 120
- s03 handoffs (opinion, report, script and delivery) and the L.3.1a/f teaching days

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:
1. Day list rows 149 and 151 regenerated from days.csv.
2. Day 131 item minutes and closing line set to days.csv check_min (items 40).
3. C137 card and table changed to an unscored record (not scored on 154).
4. Skills portfolio changed to an unscored record (not scored on 152).
5. Field 5 principle, evidence ledger (153, 154, 156), item rows 153 and 156, and U6 rows 153 and 156 changed so the end-of-unit products are scored on their own day.
unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-arts-grade-3:4": {"docs/courses/english-language-arts-grade-3/s04.md": "deeb4fd377683e00"}} -->
