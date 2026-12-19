STATUS: PASS
Line: delta unit:english-language-development-grades-k-to-2:14
RIPPLE: yes

The change spreads the talk task (items 3 and 4) over days 336, 337 and 338, about ten children a day, with a 105-second visit budget, as the new days.csv notes ask. It adds a day 336 item table and corrects the item 2 samples to facts the Cedar School card shows ("Books sit on a shelf" in place of the unpictured "Pupils read books"). It also changes the 326 exit sentence so it no longer repeats 325's "sinks", splits the 336 practice into fully specified moves and a separate unclear report, and moves records to the DEFAULTS scale. The timings add up, the keys and samples match their cards, and the plan follows the days.csv notes. Verdict: PASS. RIPPLE yes because section 14.1 days 336 to 338 carry the new visit schedule. u14-1.md already matches it (lines 288 to 320), so its own read should confirm that text.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s14.md:21 | SOFT | The general split "5 model, 10 talk, 10 practice, 5 exit" no longer holds for 336, which field 7 sets as 3/18/6/3. | Add "except 336 (field 7)". |
| s14.md:53 | SOFT | The talk map and item 4 card are used over three days, so children heard first may tell later ones what to ask. The plan keeps the card private and listeners out of earshot only in the section. | Say "keep visited children's sources private and listeners beyond earshot." |
| s14.md:118 | SOFT | The 336 exit asks for a triad relay from all 30 in 6 minutes. The unit does not say who is heard (the section hears one trio). | Name the record of who was heard. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: days.csv 336 lists only ~WIDA.ELD-SI.K-3.Inform, yet its note has the teacher hear the full talk task that day, and the unit's 336 table rightly adds ~WIDA.ELD-LA.2-3.Inform.Expressive (item 3). The 336 codes cell should carry it. The days.csv 337 note still says "seen" or "not yet", against the DEFAULTS scale. The unit follows DEFAULTS.
For the lower layers: u14-1.md day 336's E336 hears one trio of 30. DEFAULTS says a rotating sample never stands in for an exit. This predates the change and is for the section's read.
Checked:
- Visit: 5 + 40 + 40 + 10 + 10 = 105 s (95 without check-back). Item 4: 10 + 15 + 15 = 40 s. 10 visits = 1050 s = 17 min 30 s, inside the 18-minute block.
- 10 + 10 + 10 = 30 children, one teacher, one at a time.
- Day 336: 3 + 18 + 6 + 3 = 30. Day 337: 2 + 6 + 2 + 18 + 2 = 30. Day 338: 2 + 18 + 8 + 2 = 30. The section's day blocks sum the same way.
- days.csv 336 note: the talk task uses the School Library map, not the heard paragraph, so no small-group heard part is needed and the 336 group takes items 1 and 2 on 337. The plan says this.
- Taught before: the topic and three facts are rehearsed on 335 and the help question is modeled on 327 and practiced on 328, both before any day 336 visit.
- Item 2 samples: every fact is on the Cedar School card (books on a shelf, crayons in trays, building towers with blocks). The C sample has no link. The D sample stops without a close.
- 326 exit: "The art room has easels" is a fresh sentence, no longer the 325 "sinks" chunk.
- The marking scale matches DEFAULTS. Unobserved cells are left blank. Response groups come from "shown with help" and "not yet seen".
- Late leans (school_year.py pack): g2-la-inform (e2-main-topic-paragraphs, e2-sentences) and g2-si-inform (e2-tell-and-record) are late for unit 14. The changed lines do not touch them. Answer (d), they stand as written: field 3 tells the ELA teacher that ELD models the forms first, and days.csv 337 notes the record stays in ELA.
Fixed and re-checked: none. unitplan.py check: PASS (s14.md, file not edited).

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:14": {"docs/courses/english-language-development-grades-k-to-2/s14.md": "c541fe9f712e44c6"}} -->
<!-- read-kind delta -->
