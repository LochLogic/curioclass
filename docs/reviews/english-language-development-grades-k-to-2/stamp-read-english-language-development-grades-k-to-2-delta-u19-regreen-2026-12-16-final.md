STATUS: PASS
Line: delta unit:english-language-development-grades-k-to-2:19
RIPPLE: none

The change moves the end-of-unit talk task (item 3) from two sittings of 15 one-minute turns (450 and 451) to three blocks of about ten two-minute visits (449, 450, 451), with the 449 group taking the heard part and item 1 in a small group first and only item 2 on 450. It also rewords the unit 18 handoff in field 3, aligns the marking scale to "shown, shown with help, not yet seen", corrects several sample answers (item 1 level 5 and 6, exits 432 and 446) so they say only what the reports say, extends the 449 practice shape, rewrites field 7's end-of-unit timing, and carries the new days.csv notes for 449 to 451 into the day list. Every changed line matches the current days.csv rows, the frame's "How a check runs in 30 minutes" and DEFAULTS.md, and each day's minutes add to 30. Verdict: PASS, no FIRM.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s19.md:49 | SOFT | The 449 small group gets about 4 minutes for two readings plus item 1 (record and say), while everyone else gets 8 on 450 (4 + 4). It fits (two 27-word reports read twice take about a minute), but it is tight for levels 1 and 2. | None (days.csv sets "about four minutes"). |
| s19.md:51-63 | SOFT | The item tables list item 3 only on 450 and 451; the 449 sitting of items 1 and 3 is in prose only. | Optional: add "(449 for the first ten)" to the item 1 and item 3 rows. |
| s19.md:65 vs 178 | SOFT | The teacher sheet now says "shown" / "not yet seen" while the day list (days.csv note on 450) still says "seen" or "not yet". The frame (lines 96-97) defines the mapping, so this is not a contradiction. | None in the unit; see the layer above. |
| s19.md:105 | SOFT | The 449 practice shape now carries assessment logistics in a practice cell, and the 449 group misses most of the retell rounds that day. | None. |

Counts: 0 FIRM, 4 SOFT.
For the layer above: days.csv 449 lists only ~WIDA.ELD-SI.K-3.Argue, but under its own note the 449 group is now assessed on item 1 (SS Interpretive) and item 3 (SI Argue and SS Expressive) that day. Consider naming those codes, or noting that they are check evidence, in the 449 row. The days.csv 450 note still says "seen" or "not yet", while DEFAULTS.md says shown, shown with help, not yet seen (the frame's lines 96-97 map the two).
For the lower layers: none (u19-1.md already runs items 1 and 3 on 449 and the three blocks of ten, lines 29-35 and 135; no day pages exist for unit 19).
Checked:
- Visit: 20 + 80 + 20 = 120 seconds; 10 visits take 20 minutes; 3 blocks of about 10 cover 30 children, each heard once.
- Day 449: 3 + 4 + 20 + 3 = 30. Day 450: 4 + 4 + 20 + 2 = 30. Day 451: 3 + 20 + 4 + 3 = 30. One teacher hears one child at a time throughout; the small group (4 minutes) runs before the visits, not during them.
- The 449 group hears the reports and does item 1 before item 3, so the vote is grounded in heard text, as the frame requires ("every student answers the interpretive item at first hearing").
- Oak and Elm reports: both did the hoop roll and the flag walk; Oak has two children on one hoop and bird tracks; Elm has a map and a cone. The new item 1 level 5 and 6 sample ("Both tried the flag walk. Oak mentions tracks, while Elm says they drew a map") is accurate, and its miss ("agree that they found tracks") is correctly A.
- Exit 432 "Both say the band played, but only Steps mentions drums" and exit 446 "only Door mentions seeing a flute" match their texts.
- Field 3: s18.md carries the claim chart through 420 (s18 line 27), and 425 includes a fresh reply (s18 line 125), so "planned only through 420" and "the reply uses a new drawing" are supported.
- Marking scale on line 75 matches DEFAULTS.md line 11; "Leave unobserved cells blank" is consistent.
- Day list rows 449 to 451 match days.csv verbatim (days, kinds, codes, notes).
- Late leans: g2-si-argue leans on ela:e2-opinion (overlap, first taught in week 27). This is (d): it stands, since field 3 already says "We model reasons here even if ELA has yet to teach the opinion piece". The change does not touch it.
Fixed and re-checked: none. unitplan.py check: PASS (s19.md, not edited).

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:19": {"docs/courses/english-language-development-grades-k-to-2/s19.md": "46ee726b3b232fff"}} -->
<!-- read-kind delta -->
