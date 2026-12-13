STATUS: PASS
Small-change read of unit:english-language-arts-kindergarten:4
## unit:english-language-arts-kindergarten:4
**What changed.** The F6 RF.K.3d pair moved from pig/pit to yak/yap with the matching key and AQ example (s04.md:181, 268). The day 122 exit key now reads "neutral portrait of Tomas" and "opening books on the roots" (s04.md:349). The day 134 card is now a quoted neighbor with three separate asks (s04.md:358). Day 139 moved from 02b page 7 (mulch and bark) to 02b page 3 (wide hole), keeping the bark pages for day 147 (s04.md:362).
**Checked and sound.** In yak/yap, k /k/ changes to p /p/. Both are taught short-a CVC words, and the AQ example agrees. gk-u4-01-b.md page 7 supports day 122: Tomas peeks around the trunk, the children sit on the roots, and "All three opened their books". gk-u4-02-b.md page 3 says "Because the hole is wide, the roots have room to spread out", which supports the day 139 key. Page 3 was heard in the day 131 whole reading, so "held after the whole hearing on 131" is accurate. Day 147 still uses 02a page 2 and 02b page 7 on bark, so moving day 139 removes a reuse. Day 139 is a Respond day in days.csv, and a familiar-text author-reason ask fits that. The day 134 key is unchanged and still fits the new asks. unitplan.py check: PASS.
Verdict: PASS. No hard fault was found in the changed parts.

| file:line | FIRM/SOFT | issue | fix |
|---|---|---|---|
| s04.md:358 | SOFT | The day 134 key is one merged line while the ask says "Give separately". There is no separate answer for "Who says they plant the trees?" | Key it as: neighbors; beside the school; a clarifying question. |
| s04.md:362 | SOFT | "A liking is C, a contradiction is Y" is shorthand unlike the neighbors' "C, Y as in the error register". | Use the register phrasing. |

RIPPLE: none
## For the layer above
None.
## For the lower layers
None checked; the day pages and items.csv rows for days 122, 134, 139 and 150 were not compared in this pass.
## Fixed and re-checked
None.

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-kindergarten:4": {"docs/courses/english-language-arts-kindergarten/s04.md": "72e0a7b1d96f532c"}} -->
