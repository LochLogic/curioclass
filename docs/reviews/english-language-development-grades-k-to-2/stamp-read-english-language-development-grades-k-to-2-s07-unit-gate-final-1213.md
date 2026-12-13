STATUS: PASS
RIPPLE: none

Line read: delta unit:english-language-development-grades-k-to-2:7

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s07.md:167 | SOFT | The cut replaced the day-by-day 20-minute-period schedule (180 to 184, with minutes per day and a small group of 13 for the heard part) with "follow the scope's shorter path for the 30 visits (days 180 to 184)". This matches the scope (scope-and-sequence.md "Shorter path": the two days before, the two Check days and the first ten minutes of Respond). The scope gives the rule but no minutes, so the plan no longer shows how the 20-minute path fits. The plan's 30-minute day minutes, which are the day length frames.csv sets, are all still stated. Most sibling plans (s06 among them) also leave this to the scope, so nothing contradicts and it is not a FIRM. | Optional: restore a one-line count, e.g. "about 5, 8, 5 and 8 visits on 180 to 183 and the last 4 in 184's first 10 minutes; the heard part goes first to each day's group before 182". |
| docs/courses/english-language-development-grades-k-to-2/s07.md:13 | SOFT | The field 2 sentence on who hears the new page on 182 (and the 181 small group), and the line saying each child tells and directs once on 181, 182 or 183, were cut. Field 5 line 50 still says all of this in full, so nothing is lost. | None. |
| docs/courses/english-language-development-grades-k-to-2/s07.md:181 | SOFT | The cut removed "Credit the adapted sentence routine on day 166 as specified in the day record". The same field still says day 166's record credits the 2017 materials (CC BY 4.0), and the day-list row 166 copies the days.csv note "credited on the day". The host title *Tools and work* was also dropped here, but it is still in field 1 (line 3) and field 2 (line 9). | None. |

## Fixed and re-checked
None. No FIRM found.

## For the layer above
None.

## For the layers below
None. Days 181 to 183 already run on the field 5 and field 7 split, which is unchanged in substance.

## Late leans
None of the flagged late leans fall in the changed lines. The lead line, the cut field 2 sentence, the field 7 timing and short-path lines and the field 10 sources line do not touch the g1-la-inform or g1-si-inform leans on ela:e1-main-topic, ela:e1-sentences or ela:e1-describe-present.

## Checked / not checked
- Checked: every hunk of the diff in context (lines 3-5, 9-15, 50-56, 155-167, 179-183). Days.csv rows 179 to 184: codes, assess "end" on 182 and 183, the 181 note on the heard part going to the day-before group in a small group, and 182 and 183 "about ten" each.
- Re-added the minutes the change touched: day 181 is 3+4+20+3=30, day 182 is 6+2+20+2=30 (the 181 group starts its page during the 6), day 183 is 3+20+5+2=30. Visit: 10+35+15+35+25 s = 2 min, ten visits take 20 min.
- "One teacher hears every child once ... no extra listener" was cut from field 7 but still stands in field 5 line 50. Items, ids, keys (heading = "Binder clips", caption = sentence below the drawing, item 6 folder first then beside the tray) and the day-list rows are unchanged. The For the lead wording keeps the same 161-170 / 171-184 split. Parent diff is empty.
- `python -X utf8 scripts/unitplan.py check english-language-development-grades-k-to-2`: `PASS docs/courses/english-language-development-grades-k-to-2/s07.md`.
- Not checked: the parts of the file the diff did not touch (read and passed before).

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:7": {"docs/courses/english-language-development-grades-k-to-2/s07.md": "5a8e6d6e4d22a957"}} -->
