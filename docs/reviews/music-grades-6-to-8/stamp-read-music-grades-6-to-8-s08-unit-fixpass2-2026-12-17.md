STATUS: PASS
Line: unit music-grades-6-to-8 08 (trusted final re-check of the fixed text)

Full cold read (drift 18 percent). The first reader named the samul nori item (National Gugak Center ensemble on Google Arts and Culture, 2015, rights holder the Center), named a linked Clara Schumann recording (Ioudenitch and Gutman, 2017, not openly licensed, played from its page), gave "Mango Walk" its rights line, re-dated the parts to days.csv, added the day 119 "Mango Walk" retrieval row, error E for the Cr3.2.7a item, the day 125 group-size arithmetic and the day 126 split, and rewrote safe use. Two FIRMs found in the changed text and fixed: the samul nori instrument count was wrong, and the day 125 four-minute slot could not hold a three-pair group plus "Mango Walk", which the closing claim and the Meets sample allow. Verdict after fixes: PASS.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| s08.md:22 | FIRM (fixed) | "the staged four-drum and gong form": samul nori is four instruments, two drums (janggu, buk) and two gongs (kkwaenggwari, jing), per the Center's own page | "the staged form for two drums and two gongs" |
| s08.md:66 | FIRM (fixed) | Day 125 slot is 4 min a group; a three-pair group is 3 pieces x about 1 min + spoken item, so adding "Mango Walk" (allowed by the closing claim, played in the Meets sample) gives more than 4 min. Also "group of five holds two or three pairs" (six students) | "Each group of about five holds two or three pairs (or solo composers): ... fit its four minutes; only a two-pair group adds "Mango Walk" (one verse and chorus: 2 + 1 + spoken item = 4)." |
| s08.md:26 | SOFT | Frame's word list includes `context`; the plan's discipline words leave it out | Add `context` beside `venue` |
| s08.md:113 | SOFT | SamulNori's 1978 founding is cited to "a Korea Times interview (2020)" with no link | Add the article URL, or cite the Center's page, which also gives 1978 |
| s08.md:18 | SOFT | Pr6.1.7a lists study 119, fluency 120, check 125; days.csv also codes it on 121, 122, 126 | Add "making days 121, 122" |

Counts: 2 FIRM, 3 SOFT (both FIRMs fixed).
For the layer above: the frame's unit 8 row says "a four-drum and gong form", which reads as four drums; the lead may want "four instruments, two drums and two gongs" there (frame not edited).
For the layers below: none
Checked:
- Google Arts and Culture item: title "Samulnori", creator and rights holder National Gugak Center, dated 25 April 2015, no piece title; janggu, buk, kkwaenggwari, jing; from 1978, Kim Duk-soo's group; adapted from pungmul (matches, except the four-drum wording, fixed).
- classicalconnect.com/music/12606: Three Romances Op. 22, Maria Ioudenitch and Renana Gutman, recorded 2017, no open license (matches).
- IMSLP 3 Romances Op. 22: public domain score.
- "Mango Walk": traditional Jamaican tune; Benjamin's 1938 Jamaican pieces; matches s05.
- Day list word for word against days.csv (script); parts days; check day 125, respond day 126; arithmetic 3+24+5+3 = 35 and 3+4+22+8+3 = 40.
Fixed and re-checked:
1. s08.md:22 samul nori instruments corrected (one word trimmed in the same line to stay under the 1,600-word cap).
2. s08.md:66 day 125 slot arithmetic made to fit.
unitplan.py check: 0 failures.

Filed by the lead as the fix-pass read of the fixed text: every FIRM above was fixed and re-checked by this reader; an independent cold final re-check follows.

<!-- read-hashes {"unit:music-grades-6-to-8:8": {"docs/courses/music-grades-6-to-8/s08.md": "aaaa6d2294ad6013"}} -->
