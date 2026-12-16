STATUS: PASS
Line: delta unit:english-language-development-grades-k-to-2:10
RIPPLE: none

The change spreads the one-at-a-time talk task (items 3a and 3b) over 242, 243 and 244, about ten children a day. The ten heard on 242 take the heard part (items 1a to 1d) in a small group first. It also adds a "Trial requirements" index of the records the exits still need. It recasts 3a, the 234 exit and keys 1a to 1c from "which stayed louder" to "which was still sounding at a common later mark", and it moves the marking words to the DEFAULTS scale (shown, shown with help, not yet seen). The day list matches days.csv rows 227 to 245 exactly, every new timing adds to 30, and the physics (a free drum top keeps vibrating and sounding, a held top stops) is correct. No hard fault, and no edit made.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s10.md:55, 57 | SOFT | On 242 the small group gets about 4 minutes to hear the records twice and do items 1a to 1d. The same work gets 8 minutes on 243. The 4 minutes are tight but are what days.csv sets. | Optionally trim to one reading of the light records in the small group. |
| s10.md:53 | SOFT | The "Trial requirements" paragraph is about exit records (E229 to E238, R245) but sits in field 5, the end-of-unit assessment. | Move it to field 10 beside the open trial index. |
| s10.md:164 | SOFT | "Open trial index (field 5). Band E229 ... Strip R245 A/C, B/G." is shorthand a teacher cannot read. | Spell out the codes once. |
| s10.md:106 | SOFT | The 234 exit cell holds a teacher note ("Reserve an audible and a silent trial") and asks two things at once. | Move the reserve note to the records paragraph. |
| s10.md:64 | SOFT | The 243 table row says 3a is "for the ten heard on 242 and about ten more today". Read on a 243 table, it seems to put the 242 ten on 243. | "3a (heard on 242, 243 or 244)". |
| s10.md:63 to 65 vs days.csv 242 codes | SOFT | Item 3b (~WIDA.ELD-SI.K-3.Explain) is now heard on 242, a day whose days.csv codes list only SC Explain. The days.csv note itself orders the talk tasks onto 242, so this is not a contradiction. | See "For the layer above". |

Counts: 0 FIRM, 6 SOFT.
For the layer above: (advisory, not a fault) days.csv 242 could carry ~WIDA.ELD-SI.K-3.Explain beside its SC codes, since its note now places the check's talk tasks on that day. The frame row for unit 10 still says "End-of-unit assessment (two days)" while days.csv spreads the talk across 242 to 244. That gap lies between frame and days.csv, not in this unit.
For the lower layers: none (u10-1.md already carries the ten-a-day visits and the later-mark wording; no days written yet for this unit).
Checked:
- The day list (227 to 245) matches days.csv kind, goal, codes and note on every row (script compare, 0 mismatches).
- One 3a+3b visit: 5 + 25 + 5 + 25 + 15 + 5 + 40 = 120 s. Ten visits are 20 min, and 3 days x about 10 children covers about 30.
- Day 242 is 2 + 4 + 20 + 4 = 30, day 243 is 1 + 8 + 20 + 1 = 30 and day 244 is 3 + 2 + 20 + 5 = 30. One teacher hears one child at a time in each 20-minute block.
- The ten heard on 242 take item 1 before their drum talk, so the talk on the new records is never unheard. On 243 they do only item 2. The other twenty take item 1 with the class on 243 before their visits on 243 or 244.
- The key for 1a, 1b, 1c and 3a now matches the record rule (free top still audible, held top silent at a common later instant), and the wrong answers still map to error letters A to G.
- The marking scale in field 7 and the key headings ("shown", "shown with help", "not yet seen") match DEFAULTS.md. The frame maps "seen" and "not yet" onto it, so the days.csv wording does not conflict.
- The trial index counts 6 band slots + 2 strip pairs = 8, which matches "All eight slots".
Fixed and re-checked: none. unitplan.py check: PASS (s10.md unchanged; current line "PASS docs/courses/english-language-development-grades-k-to-2/s10.md").

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:10": {"docs/courses/english-language-development-grades-k-to-2/s10.md": "bc6afe4b204a7059"}} -->
<!-- read-kind delta -->
