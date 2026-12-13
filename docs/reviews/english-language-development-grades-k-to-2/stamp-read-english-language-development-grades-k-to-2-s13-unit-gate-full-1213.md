STATUS: PASS
Line: unit english-language-development-grades-k-to-2 13

Read cold in full: docs/courses/english-language-development-grades-k-to-2/s13.md (with plan_facts.py), against the frame (unit 13 row, seams, models carried, course-level checks, "Weeks" and "How a check runs in 30 minutes" with the new 2026-12-13 talk-task rule), scope-and-sequence.md (unit 13 section, the "How every unit runs" paragraph, the course-level check table and the "owned codes no check samples" paragraph), days.csv days 299 to 320, eld.csv rows g1-ma-inform, k-ma-inform and g1-si-argue (one hop to g2-ma-explain and g2-ma-argue via the scope), APPROACH.md unit fields, DEFAULTS.md, the ELD lens, UNIT-PLAN.md fields and caps, and the three WIDA glosses. Verdict as found: no FIRM. The new check-time rule is carried correctly: about ten children heard on 317 (the last day before the check, others rehearsing in pairs), about ten on 318 and about ten on 319, each visit up to 1 minute 50 seconds (10 + 30 + 30 + 30 + 10 = 110 s; ten visits = 18 min 20 s inside a 20-minute block), and each day's minutes sum to 30 (317: 3 + 20 + 5 + 2; 318: 5 + 2 + 20 + 3; 319: 2 + 20 + 6 + 2; 320: 3 + 4 x 5 + 5 + 2). The plan correctly rules that the small-group heard part does not apply: the talk task reports a fresh vote chart shown at the visit, not item 1's heard clue, so every child still meets item 1 at first hearing on 318. The day list matches days.csv word for word (22 rows, checked by script); kinds count 5/6/8/2/1; retrieval days 300 (k-ma-inform) and 307 (g1-si-argue) match the retrieves column; withdrawal days match the progression rows and the scope's "MA Inform after band day 303".

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:54-55 | SOFT | layer tension | Item 4 (~WIDA.ELD-SI.K-3.Argue) is heard on 317 as the rule requires, but days.csv day 317 codes list only the two MA Inform codes. The plan follows the frame rule; the gap is in the row above. | None in the plan; see "For the layer above". |
| s13.md:62 | SOFT | weaker check | Item 2's stem ("how many more votes kites got than drums") names both groups and the direction, so the levels 3 and 4 look-for "name both groups in the label" is partly supplied by the stem. | Optional: "Add a label that tells a reader how the kites and drums rows compare." |
| s13.md:61 | SOFT | wording | "a little shape beside a big one in each" does not say which shape of each pair is big; only the key implies the second. | "...in each, the first little and the second big: ..." |
| s13.md:57 | SOFT | wording | "then rehearse on an old card" can read as the practice cards that line 22 puts away after 317. | "then rehearse on an earlier day's chart." |
| s13.md:128, 66 | SOFT | wording | Day 318 collects the sheets ("3 to finish and collect"); day 319 has students finish their labels without saying the sheets are handed back. | Day 319: "2 to hand back sheets and restart". |
| s13.md:109 | SOFT | wording | 313 exit: "a fresh description ... Tell what your use of 'least' did" leaves unclear whether the child first gives the description. | "Describe a fresh tower chart (9, 5 and 2 blocks), then use the kept self-check: tell what your 'least' did or what to fix." |

Counts: 0 FIRM, 6 SOFT.

For the layer above: data/plans/english-language-development-grades-k-to-2/days.csv day 317, codes: add "~WIDA.ELD-SI.K-3.Argue" (the 317 note now places the check's talk task, which includes the Argue reply, on that day). Optional, since the plan already follows the frame rule.
For the layers below: u13-1.md (section 13.1) must carry the three talk cards (317, 318, 319), the 317 talk visits inside the fluency day with its 5-minute exit, and the 110-second visit budget; not opened.

Late leans: none for unit 13 in the pack (the listed leans fall in units 1, 2, 3, 4, 5, 7 to 12, 14, 16, 18 and 19).

Checked:
- Day list vs days.csv, word for word (script), and header counts, section ownership (13.1), codes per day.
- New check-time rule: frame "How a check runs in 30 minutes", scope "How every unit runs", days.csv 317 to 319 notes; arithmetic per day and per visit.
- Retrieval (300, 307), no readiness day (scope says none), year-end check ending band day 298, record to grade 2 (units 15 day 341 and 18 day 404 per scope).
- Frames and withdrawal per entry point against eld.csv rows and the scope's withdrawal line.
- Every item key and sample answer against its chart counts (items 1 to 4 on all three cards; all 19 goal-map exits).
- Error register reasons and remedies; APPROACH unit fields 2 to 10; sensitivity (fictional votes, home languages welcomed, no personal story); family note in both languages; sources line (frame line 126 supports "Curio Class pages" for math hosts); no em dashes, US spelling.
- unitplan.py check: PASS on s13.md (word cap included).

Not checked: section plans, days, items.

The read found 0 FIRM. Fixed in the unit plan and re-checked: none.
unitplan.py check: 0 failures on s13.md. Result after fixes: PASS.


<!-- read-hashes {"unit:english-language-development-grades-k-to-2:13": {"docs/courses/english-language-development-grades-k-to-2/s13.md": "1772cf5b17816811"}} -->
