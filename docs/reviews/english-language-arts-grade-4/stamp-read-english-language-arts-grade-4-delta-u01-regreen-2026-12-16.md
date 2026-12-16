STATUS: PASS
Line: delta unit:english-language-arts-grade-4:1
RIPPLE: none

One line changed: the inferable claim in the day 18 X18-2 note now reads "Rossetti wanted young readers to enjoy her poems." in place of "Rossetti probably wanted children to read her poems." The stated claim (the later book contained poems for children) still comes straight from the reserved paragraph 2 sentence, and the new claim is still unstated but supported by that sentence. So the stated/inferred key holds, and the item still asks for classification only. It matches the reserved sentences and key in section 1.5, and it does not touch the separate day 19 X18-1 inference. Nothing in frame, scope or days.csv rows 18 and 19 (code s01-X18-2, Exit 10) conflicts. Verdict: PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s01.md:491 | SOFT | Dropping "probably" makes the inference read as firmer than the source can support. The key still labels it inferred, so the item stays correct. | Optional: "Rossetti likely wanted young readers to enjoy her poems." |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none (u01-5.md:33 already carries the same claim and key)
Checked:
- days.csv day 18 reports s01-X18-2 as the exit and day 19 reports s01-X18-1 in the final three Partner rereading minutes. The unit plan's line 464 note matches.
- The reserved sentences (paragraph 2, "A later book, Sing-Song, contained poems for children") support the stated claim and do not state the wish, so the key "first stated, second inferred" is correct.
- The change does not overlap the day 19 motive inference (why she continued writing).
Fixed and re-checked: none. unitplan.py check: PASS docs/courses/english-language-arts-grade-4/s01.md.

<!-- read-hashes {"unit:english-language-arts-grade-4:1": {"docs/courses/english-language-arts-grade-4/s01.md": "8834d96818876da3"}} -->
<!-- read-kind delta -->
