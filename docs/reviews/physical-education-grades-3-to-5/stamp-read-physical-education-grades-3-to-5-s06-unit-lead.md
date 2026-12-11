STATUS: PASS
Line: unit physical-education-grades-3-to-5 6

Lead read of Unit 6, "Strike with tools" (days 55 to 62), with its facts from data, against the frame row and the frame lines naming the unit (safety read, the calm-steps model, the SEL cross-subject row, handoffs), the scope section, the shorter path and the grade 3 year-end check, the 8 days.csv rows, g3-strike-tools and g3-calm with their assumes and hands_on rows, the four named indicators, and the PE APPROACH, lens, UNIT-PLAN and AGENTS rules. I first reviewed the contributor report (2 FIRM). Its fix to field 8 still holds: wall days meet at a suitable wall, and the mark stays pending if wall access is late. Its open FIRM, the generated ~SHAPE.S3.5.4 "begun here" label, is resolved: the facts view now renders "carried here; owned and assessed in unit 1". As found, the plan has no FIRM. The day list matches days.csv word for word, the check fits its minutes, and the checker passes. The verdict as found is PASS, with SOFTs only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:74 | SOFT | Short-path timing | When days 58 and 59 both drop (the 64-session path), day 60 holds 10 minutes of stations, a 12-minute wall closure, the changing-zone game and a 5-minute card. That fits 35 minutes only if the closure rolls during the stations and game, and the plan does not say so. | Add: "Run the rolling wall closure during the stations and game; keep 5 for the card and 8 for warm-up, equipment and cool-down." |
| s06.md:26 | SOFT | Retrieval | Field 2 places SEL's card as retrieval on day 57, but the field 4 table has no day 57 row with a prompt and a response to a miss. | Add a day 57 row: "Show me the four calm-down steps after a pretend miss." For a miss, show SEL's card and rehearse the steps once. |
| s06.md:72 | SOFT | Timing shown | Day 55 gives the 25-minute split but not the 35-minute one. Six 4-minute visits (24) leave 11 minutes for retrieval, the model, warm-up, equipment and cool-down. | State "5 retrieval and warm-up, 2 model, 2 equipment, 2 cool-down and closure, 24 visits". |
| s06.md:52 | SOFT | Exit | Day 55's exit (a self-toss to a new floor mark) is close to the practice task. | Change the toss height as well as the mark. |
| s06.md:41 | SOFT | Item wording | Item 3 reads as two demands ("a demonstration ... with its name") but is one frame task. The ask could be plainer. | "Show me the reset that works best for you and tell me its name." |

Counts: 0 FIRM, 5 SOFT.

For the layer above: none. Generator notes (scripts/unit_skeleton.py, not faults of the unit): (1) the header line renders "the course meets about 2 a week" because `%d` truncates the scope's 2.5 a week (unit_skeleton.py:1735). Suggest `%.1f` or "2 to 3". (2) The "Carried" list calls calm-steps "introduced or first used here: Unit 6", but frame.md line 274 says "Not new" (from K to 2 and SEL). (3) The ~SHAPE.S3.5.4 label is now correct.
For the layers below: none.

Checked:
- All 8 day-list rows against days.csv, compared programmatically: no differences. Section 6.1, kinds (3/2/1/1/1), codes, check day 61 with ~SHAPE.S3.5.4 review, respond day 62, retrievals on days 55 and 56 (no readiness check placed); the handoffs on days 107, 116, 205/206 and 233, the unit 5 close on day 54, and days 63 to 65 carrying the record.
- The frame "Ends" text against items 1 to 4: three of five long-tool contacts with a swing through; the paddle three-hit wall mark carried from the day 60 closure; the method named and shown; conduct. Each has look-fors and Met and Not yet samples. The baseline cue (swing through) is repeated at the check.
- The skill arc: teacher-watched first tries on days 55 and 56, stations on day 58, the target-zone game in threes on day 59, and the cue card away on day 59 before the game.
- The shorter path (58 and 59 dropped; 58 folds into 60) and the shorter-period rule.
- Timing: day 61 in 35 minutes (3+4+24+4; per group 5x35+5x10+15=240 s) and 25 minutes (3+2+18+2; 5x25+5x8+15=180 s); day 60 closure 30x24 s=12 min; day 62 at 35 and 25.
- Safety: swing clearance, one striker per bay, side feeder, retrieval with tools down, the wall venue, heat and wet, small room and no-equipment routes, injury and seated roles. Emotions: resets offered privately and never as punishment, and the counselor is named. Safety and sensitivity sources are named as still to check. `unitplan.py check`: PASS.

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none (the contributor's field 8 wall fix was confirmed to stand; its open generator FIRM is now resolved in the facts view).
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

Lead read: the unit failed its three contributor reads; this full Claude read checked each contributor FIRM and fixed what stood in the unit plan.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:6": {"docs/courses/physical-education-grades-3-to-5/s06.md": "6d2be67e92d2494b"}} -->
