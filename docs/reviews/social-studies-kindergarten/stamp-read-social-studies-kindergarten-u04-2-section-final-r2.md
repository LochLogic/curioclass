STATUS: PASS
Line: section social-studies-kindergarten 4.2 (trusted final read)

Re-read cold after the key-read fixes: the section plan docs/courses/social-studies-kindergarten/u04-2.md in full and its ten pieces (opener, cards-exit-37-38, sheet-drawings-and-stand-in and its key, sheet-then-now-chart and its key, pairs-one-farm-and-today, pairs-page, response-rows, cards-day40). I judged them against s04.md, days.csv rows 37 to 40, the items.csv rows s04-X37a to s04-X40e and s04-E1 to s04-E4, and sources.csv 37D, 38A, 39B and 39C. As found, the read had 2 FIRM. The day 39 plan named the art-display log's last-week event as "a visit". The unit plan, items s04-E2c and response-rows.md all name "getting paper and paints". The chart key gave the clothing pair's shared purpose as "make clothes", which is wrong for the shop picture and differs from the pieces' "get clothes". I fixed both. The rest agrees with the layers above. The minutes add up (20, 20, 22, 20; 15 x 40 s = 10 min; 30 x 10 s + 6 x 10 s = 6 min). The keys credit every right answer, and the photographs are credited to their records. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u04-2.md:81 | FIRM | contradicts layer above and own piece | Day 39 art display log lists "a visit last week". s04.md item 2, s04-E2c and response-rows.md Row 2 make the last-week event "getting paper and paints". | "a visit last week" changed to "getting paper and paints last week" (done) |
| courses/social-studies-kindergarten/u04-2/key-sheet-then-now-chart.md:14 | FIRM | wrong key content | The day 38 shared purpose for clothing reads "make clothes". The now picture is a shop rack, and pairs-one-farm-and-today.md and the chart frame say "both help us get clothes". | "make clothes" changed to "get clothes" (done) |
| courses/social-studies-kindergarten/u04-2/key-sheet-then-now-chart.md:14 | SOFT | clarity | "Day 37 rows as above" points to nothing in this key file. | Write "Day 37 rows: washing, the tool changed and clothes get clean; writing, both are for writing and drawing." |
| docs/courses/social-studies-kindergarten/u04-2.md:62 | SOFT | exit freshness | The rotating six are heard on E37b/E37c with the held-back photograph before the E37a mark. cards-exit-37-38.md says it is kept out of sight until the exit. | Hear the six on E37b/E37c just after E37a's mark, or say the six see it privately at the hearing table. |
| docs/courses/social-studies-kindergarten/u04-2.md:26 | SOFT | stale note | E37a still says "title, place and date to confirm against the record", but field 11 and sources.csv 37D say the Lange record was read. | Change to "record read 2026-11-19; image not yet inspected". |
| courses/social-studies-kindergarten/u04-2/response-rows.md:25 | SOFT | time | The E2b question is added to each of the fifteen 40-second hearings, which leaves little room for items 3 and 4. | Say the E2b answer takes about 5 seconds of the 40. |
| courses/social-studies-kindergarten/u04-2/pairs-one-farm-and-today.md:18 | SOFT | source detail | "corn patch" and "barrel of preserved food" go beyond the 38A notes ("tended crops, gardens ... preserved food"). Plausible, but not quoted. | Mark the drawn details as ours, or check them against 38A. |

Counts: 2 FIRM, 5 SOFT.

Items whose printed task or key changed: none (the chart key is not an item).
For the layer above: items.csv has s04-X40e, but the days.csv day 40 shows column names only s04-X40a to s04-X40d. Add s04-X40e to "and the reason from a photograph" in day 40's shows.
For the layers below: d039.md should name the last-week event "getting paper and paints" if it says otherwise (not opened). The plan's day 37, 38 and 40 lack the "Shared shape" note (plan.py shape-note, baseline, course-wide).

Checked:
- Days, kinds, goals, codes, assessed day 39, and the item and exit ids against days.csv and items.csv.
- Exit stems and answers in the plan against s04-X37a to X38c and the pieces.
- Day 39 items E1 to E4 on response-rows and pairs-page against items.csv, including the calendar placement (Wednesday marker; paper and paints 7 boxes back is last week; drawing is yesterday, this week).
- The keys credit alternatives (E1b's own-arrangement credit; E2b's extra time words; different supported choices).
- Photograph credits against sources.csv 37D, 39B and 39C; 38A paraphrase.
- Sensitivity: no family photos, no appliance or chore surveys, no ranking of eras, nobody described by looks.
- Safety: cardboard stand-in with no sharp edges, demonstrated dry.
- Minutes per part for about 30 children.
- unitplan.py, plan.py and gate.py.

Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. u04-2.md day 39: "a visit last week" changed to "getting paper and paints last week".
2. key-sheet-then-now-chart.md: "make clothes" changed to "get clothes".

Checks: unitplan.py PASS for u04-2.md. plan.py shows only the baseline shape-note lines (days 37, 38, 40). gate.py reports 0 new failing lines against the baseline and no "day changed upstream". Result after fixes: PASS.

Final message to the lead: 4.2 PASS; 2 FIRM found and fixed (day 39 last-week event in the plan; clothing shared purpose in the chart key); 5 SOFT; no item ids changed; layer above: add s04-X40e to the day 40 shows in days.csv.

<!-- read-hashes {"section:social-studies-kindergarten:4.2": {"courses/social-studies-kindergarten/u04-2/cards-day40.md": "07c0a3fba785ee82", "courses/social-studies-kindergarten/u04-2/cards-exit-37-38.md": "9feae9e2c3bc4960", "courses/social-studies-kindergarten/u04-2/key-sheet-drawings-and-stand-in.md": "efd3d6c2cb035591", "courses/social-studies-kindergarten/u04-2/key-sheet-then-now-chart.md": "10dac37fc810421e", "courses/social-studies-kindergarten/u04-2/opener.md": "c6da3227c598e1a5", "courses/social-studies-kindergarten/u04-2/pairs-one-farm-and-today.md": "0330bfeeda491792", "courses/social-studies-kindergarten/u04-2/pairs-page.md": "aeddf994000ab2c3", "courses/social-studies-kindergarten/u04-2/response-rows.md": "d31213130b2bc50d", "courses/social-studies-kindergarten/u04-2/sheet-drawings-and-stand-in.md": "2cce16fba0e508bf", "courses/social-studies-kindergarten/u04-2/sheet-then-now-chart.md": "7eb0029ff76ebc7a", "docs/courses/social-studies-kindergarten/u04-2.md": "f4a12136a6150e8c"}} -->
