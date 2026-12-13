STATUS: FAIL
Small-change read of unit:english-language-arts-kindergarten:1
## unit:english-language-arts-kindergarten:1
**What changed.** Folio B quote cut to 25 words, with a mask rule added for the 31-word registered copy (s01.md:51). The common battery was retimed by item (s01.md:55) and the day 28 to 31 rows were re-timed to match. Syllables moved from puppet and wagon to napkin and helmet. The day 31 T paragraph was rewritten (s01.md:166) and the T1 to T4 rows re-described: T2 now runs on day 33 and T4 on day 34 (s01.md:174, 176). The register line notes 25 spoken words (s01.md:313).
**Checked and sound.** The battery arithmetic holds. Each child gets 45+45+10+12+24+12+24+24+18+11 = 225 s. Shared time is 4×25 + 20 = 120 s, so 8 children take 32 min. For 7 it is 105 + 7×225 = 1680 s, or 28 min. This matches the scope's "at most four minutes, 32 on the fullest day". The B1 to B14 tags match the items.csv ids s01-B1..B14, with codes in day 28 row order. The per-row times match: RL.K.6 and RI.K.6 at 0.75 min = 45 s, and Book kinds is the shared sort plus 10 s. Napkin and helmet appear in items.csv s01-B11b/c. The 25-word count is correct: 31 minus the 6-word topic sentence. Day 31 topic time: 5×45 s + 15 s = 4 min per group, and 6 groups make 24 min. T1 and T3 keys still match the Folio B wording. unitplan.py check: PASS.
Verdict: FAIL. T2 and T4 have been moved off day 31 onto days the day list and scope do not give them.

| file:line | FIRM/SOFT | issue | fix |
|---|---|---|---|
| s01.md:166, 174, 176 | FIRM | T2 (RI.K.1) is now administered on day 33 and T4 (SL.K.2) on day 34. This conflicts with three sources. (1) days.csv day 31 `shows` lists s01-T2 and s01-T4, day 33 shows "none" with codes W.K.1 only, and day 34 is the Respond day without RI.K.1 or SL.K.2. (2) The scope says day 31 carries the topic/detail questions, "Day 33 retains the day 17/18 opinion without another performance or score", and day 34 is the single closing response. (3) A first score taken on the Respond day leaves no response inside the unit. No block or minutes are named on days 33 and 34. | Hear T2 and T4 on day 31, for example by spending part of the 24 topic minutes on paired T2/T4 turns. Limit days 33 and 34 to missing responses, as before. |
| s01.md:166 | SOFT | "the five groups of six" has no referent anywhere in the plan; day 31 uses six groups of five. | Name the groups and the block they sit in, or drop the line with the fix above. |
| s01.md:51 | SOFT | Headed "whole information text", but the quote leaves out the registered first sentence "This book is about bouncing toys." | Quote all 31 words and mark the masked sentence, or relabel the quote "assessed portion (25 words)". |
| s01.md:55 | SOFT | The battery cites bare B1 to B14 tags without the s01- prefix and with no key in the plan. Teachers must work them out from the day 28 row order. | Write s01-B1 and so on, or add the tag to each day 28 row. |
| s01.md:55 | SOFT | "Reserve five more minutes in day 34 shared reading for missing cells" puts scoring time on the Respond day. | Move it to a check day, or label it retry-only. |

RIPPLE: yes (moving T2 and T4 back to day 31 changes the day 31 timing paragraph and the folio B register line)
## For the layer above
None. The scope and days.csv are consistent with each other; only the plan departs from them.
## For the lower layers
- gk-u1-folio-b.md: "days that read it: 31, then 33 and 34 for missing responses only" disagrees with the plan's full T2/T4 administration on 33 and 34. Its "word count: 31" and "Read once" have no masking note.
- items.csv s01-T2 and s01-T4 have day 31, which agrees with days.csv but not with the plan's moved administration.
## Fixed and re-checked
None.

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-kindergarten:1": {"docs/courses/english-language-arts-kindergarten/s01.md": "7f86e19cceaee8cb"}} -->
