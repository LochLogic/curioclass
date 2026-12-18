STATUS: PASS
Line: delta ss:math-grade-1
RIPPLE: yes (s03.md focus line still says 1,525 of 1,525 unit 3 instructional minutes and its generated day rows 66 to 68 still carry the old M3 split; units 1 to 8 plans should be checked against the new day-shape wording in the notes: warm-up retrieval before the hook in Teach, rotating six heard in Partners, response in the warm-up and On your own small group)

Only days.csv changed (scope columns `note` on 79 rows and `retrieves` on 34 rows; scope-and-sequence.md was unchanged since its read). Most note edits remove a doubled boilerplate block and move the 2026-12-14 day shape into the notes (Warm-up, Teach, Partners, On your own). The retrieves edits all name rows taught earlier (grade 1 rows checked against the first day each appears in `skills`; K rows are assumed). Two edits left the scope-and-sequence contradicting its own days.csv: the retrieval-before-hook order and the new M1/M3 observation minutes. I fixed both in scope-and-sequence.md. The DEFAULTS day shape already supports the warm-up order. Verdict: PASS after the fixes.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| scope-and-sequence.md:13 vs days.csv days 1, 17, 40 notes | FIRM | Scope said retrieval comes "after its hook where it opens a unit". The new notes put the retrieval in the warm-up and the hook in Teach afterward, which matches the DEFAULTS day shape (each block opens with a Warm-up). | Scope now says: "Retrieval happens inside the named day, in its warm-up (day shape, 2026-12-14), without a separate assessment day." Fixed. |
| scope-and-sequence.md:105 and :66 vs days.csv days 53, 54, 66, 67, 68 notes | FIRM | Scope said days 66 to 67 each reserve 15 minutes for 15 children, and it counted days 53 and 54 at 15 minutes. The notes now give M1 as about 70 seconds times 15 children, the first 18 minutes, on each of days 53 and 54. They give M3 as 15 children on day 66, 12 on day 67 and 3 in day 68's first minutes. | Unit 3 paragraph now gives the 15/12/3 split and "days 66 to 68". The observation list is now 53 and 54 at 18 each and 67 at 12, total 414 (was 411). Focus is 7,008 / 8,111 = 86.40 percent (still 86.4). Unit 3 row is 1,522 / 1,522. Fixed. |
| days.csv day 70 retrieves | SOFT | mk-count-sequence is retrieved on day 70, but the scope's earlier-grade table names only day 118 for it, and day 70's `skills` does not carry it. Days 41, 45, 83 and 114 already follow this pattern. | None (lead: add "Day 70 and" to the table row, or add the row to day 70's skills). |
| scope-and-sequence.md "center time" response wording; frame.md:21 | SOFT | Days 69 and 70 now place the unit 3 response in the warm-up and the On your own small group. The scope and frame still say "centers", wording from before the day shape. The minutes are unchanged in substance. | None. |
| days.csv day 96 note (untouched) | SOFT | "In the five-minute Retrieval slot use the two readiness papers after the hook" predates the day shape and uses the word "readiness", which the scope rules out. This line was not changed and the change does not depend on it. | None (lead: align it with the warm-up wording when day 96 is next edited). |
| days.csv days 152 to 157 retrieves | SOFT | These use "; " separators where other rows use ";". sequence.py accepts both. | None. |

Counts: 2 FIRM (both fixed), 4 SOFT.
For the layer above: frame.md:21 still says response runs in "the next two lessons' centers". The day shape now calls that slot the On your own small group. This is a wording update for the frame's next edit, not a fault.
For the lower layers: s03.md line 20 focus figure (1,525 should be 1,522); s03.md generated day rows 66 to 68 still show the old M3 wording (regenerate with plan.py tables); u03-6.md already matches the new notes (15/12/3, day 68 Settle three minutes).
Data fixes for the lead: none required. Optional: day 70 `skills` add "mk-count-sequence" (or the scope table edit above); day 96 note, replace "In the five-minute Retrieval slot use the two readiness papers after the hook" with "In the warm-up use the two retrieval papers".
Checked:
- Every changed `retrieves` grade 1 row is taught earlier: m1-unknown-in-equation day 19 (retrieved days 44, 65); m1-fluency-within-10 day 40 (days 72 to 91, 152 to 157); m1-ten-as-unit day 47 (days 72, 90, 101, 153, 155); m1-ten-more-less day 71 (day 105); m1-add-take-problems day 17 (day 152); m1-count-to-120 day 118 (day 156); m1-compare-problems day 27 (day 157). K rows such as mk-count-sequence on day 70 are assumed rows.
- Day 53: 15 children times about 70 s is 17.5 min, which fits the stated 18 minutes. Day 54 is the same.
- Day 66: 15 times 1 min = 15. Day 67: 12 times 1 min = 12 (7 page minutes plus 5 Partners, per u03-6). Day 68: 3 min in Settle.
- Day 67: the teacher scribes S67-story in the first 12 minutes, before M3 starts (u03-6.md:132), so one adult never hears two children at once. Day 68: about 25 owed story turns at 45 s is about 19 min, which fits the 25-minute Familiar puzzles.
- Observation minutes: 9 days times 15 = 135; 2 times 18 = 36; 12; 60; 94; 32; 45. Total 414. Instructional minutes: 144 times 60 = 8,640, minus 414, minus 115 = 8,111. Major minutes 7,011 minus 3 = 7,008. 7,008 / 8,111 = 86.40 percent, above 75.
- Unit 3: 27 teaching days times 60 = 1,620, minus 63 observation minutes, minus 35 response minutes = 1,522.
- Rotating six heard in Partners: 6 times 45 s = 4.5 min, within DEFAULTS' "Partners at most 9". The warm-up holds one repair, matching the DEFAULTS repair rule.
- Days 1 to 16 notes: only the duplicated boilerplate was removed, and "Synthesis" became "Partners". No fact was lost.
Fixed and re-checked:
1. scope-and-sequence.md line 13: retrieval sits in the warm-up (was after the hook).
2. scope-and-sequence.md line 52: 411 became 414, and 7,011 / 8,114 became 7,008 / 8,111.
3. scope-and-sequence.md lines 58 and 64: unit 3 row is 1,522 / 1,522; total row is 7,008 / 8,111.
4. scope-and-sequence.md line 66: the observation-minute list now gives 53 and 54 at 18 each and 67 at 12.
5. scope-and-sequence.md line 105: the M3 split is 15/12/3 over days 66 to 68, and "days 66 to 68 supply mental fluency".
sequence.py check math-grade-1: 0 failure(s), PASS.

<!-- read-hashes {"ss:math-grade-1": {"data/plans/math-grade-1/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "9523fd032f943c04", "docs/courses/math-grade-1/scope-and-sequence.md": "321f18228f4a6500"}} -->
<!-- read-kind delta -->
