STATUS: PASS
Line: delta unit:english-language-arts-grade-5:2
RIPPLE: none (section 2.3's u02-3.md line 25 and the day 52 page already print the same stems, and they match the data)

Since the last read (r/s6d/unit_english-language-arts-grade-5_2.md, PASS), the only change in s02.md is the day 52 row, line 105. The X52c stem is now "Which heading would you use to find out whether frogs are declining?" The X52d stem is now "Besides ground coquí, which kind of coquí do the survey results name as declining?" Neither prints "possible" or "possibly" any more, so the answer to X52e ("Which word tells how certain the decline is?") is no longer given away. I checked the new stems against these sources:
- items.csv rows s02-X52c and X52d match word for word, and so does wrongs.csv (Welcome for G, the parrot guess for AJ).
- In handbacks.csv, X52c (G) and X52d and X52e (AJ) return on day 53.
- The u02-3.md day 52 exit block (line 25) prints the same five stems, and its key agrees.
- The day 52 page (u02-3/d052.md) pulls X52 to X52e from items, and record.md lists them.
- The texts support the keys. g5-u2-02 has the heading "Coquí frogs, page 18": "a decline in ground coquí and a possible decline in tree-hole coquí". The held paragraph in g5-u2-03 says the same, so "Tree-hole coquí" is right, and "Possible" is still the certainty word X52e needs.

The key cell is unchanged. The row has no em dashes and no product names, and the spelling is US. `scripts/unitplan.py check english-language-arts-grade-5` passes every file. Verdict: PASS, with no FIRM faults and no edits.

| File:line | Severity | What | Fix |
|---|---|---|---|
| docs/courses/english-language-arts-grade-5/s02.md:105 | SOFT | X52d says the results "name" tree-hole coquí "as declining", but the source reports only a "possible decline". This is acceptable because X52e then asks how certain the decline is, but "name as possibly declining" would be more exact. Rewording it would bring back the leak the change removed, so leave it. | not fixed (SOFT) |

For the layer above: none

Data fixes for the lead: none

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-grade-5:2": {"docs/courses/english-language-arts-grade-5/s02.md": "89d5fa4309defdbe"}} -->
