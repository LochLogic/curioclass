STATUS: PASS
Line: delta unit:library-and-research-skills-kindergarten:3
RIPPLE: none

The change rewrites the day 15 and 16 timing line in field 5 (s03.md:53). Both days now run 3 settle, 5 retrieval, 6 Teach and Together, 5 On your own, 3 exit retell, 3 put away. The rabbit hook goes inside the tortoise model on day 15, and day 16 guides signals and paired retells on all three passages, with the day 15 exit returned during independent tracking on the replays. The minutes add to the 25-minute day, fit the DEFAULTS explicit shape, and match days.csv rows 15 and 16 and the section plan. No hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s03.md:53 | SOFT | "Return the previous exit during independent tracking on the three replays" comes after the day 16 sentence but doesn't name day 16. A reader could apply it to day 15, which has no three replays. | Could open with "On day 16, return E15 ...". Not edited. |
| s03.md:53 | SOFT | The day 15 "On your own" 5 minutes have no content in the unit plan. The section plan (u03-1.md:76) supplies it. | Optional: name the scrap tracking. |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: The day 17 split in s03.md:53 (3 settle, 2, 4, 10, 3, 3 put away) is not the split in u03-1.md Day 17 (3 warm-up, 3 teach, 13 on your own, 6 exit, no separate settle or clean-up). The change didn't touch it, and both total 25.
Checked:
- Days 15 and 16: 3+5+6+5+3+3 = 25 minutes. The 25-minute day comes from DEFAULTS.md. Teach and Together 6 is within 6 to 9, On your own 5 meets the minimum of 5, and the warm-up of 5 is within 3 to 5.
- Day 17 (unchanged): 3+2+4+10+3+3 = 25.
- Matches days.csv rows 15 and 16 (show-me hook on the rabbit, tortoise model, three plant-eater passages, five-minute retrieval) and u03-1.md Day 15 (3 teach plus 3 together, 5 own, 3 exit) and Day 16 (6, 5 with E15 returned and three passages replayed, 3).
- Day 16 Teach and Together: three passages at 2 minutes each = 6, matching u03-1.md:86.
- The day 15 exit (tell a puppet) runs in 3 minutes through private sketches and paired turns (u03-1.md:24, 77), so the teacher doesn't hear each child in turn.
Fixed and re-checked: none. unitplan.py check: not run (no edit).

<!-- read-hashes {"unit:library-and-research-skills-kindergarten:3": {"docs/courses/library-and-research-skills-kindergarten/s03.md": "65787fbf493d458d"}} -->
<!-- read-kind delta -->
