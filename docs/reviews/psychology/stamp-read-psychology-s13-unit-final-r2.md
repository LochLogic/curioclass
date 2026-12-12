STATUS: PASS
Line: unit psychology 13

Trusted final re-check of the fixes made during this unit's final read (diff of s13.md against the text the contributor read passed). Fix 1, s13.md:68 (day 129 at 40 minutes): the sitting no longer squeezes all 8 items into 4 + 13 + 15 + 6 + 2 = 40. Instead it keeps the 50-minute segments for distribute, items 4 and 5, and items 1 to 3 and 8 (5 + 15 + 18 + 2 = 40, which sums correctly) and moves the short items 6 and 7 to the first ten minutes of day 130, before the reteach. This is the scope and sequence's Shorter path wording: "an end-of-unit sitting keeps its full time by moving its short items to the respond day's first ten minutes, before the reteach". The fault is removed. The 50- and 45-minute lines are unchanged. Fix 2, s13.md:128 (day 130 at 40 minutes): items 6 and 7 come first, then 10 + 2 + 12 + 8 + 6 + 2 = 40 (sum checked) with three groups. That is the ten minutes for 6 and 7, then return, teach, revise, retry and collect, in the same order as the 50-minute line. Marking 6 and 7 after class and returning written moves privately matches field 7's privacy rule. Fix 2 holds and is consistent with days.csv rows 129 (Check) and 130 (Respond, counselor told before unit 14, kept). Neither fix touches anything else. US spelling, no em dashes. The rest of the unit was read in full by the final read and is unchanged. unitplan.py check: 0 failures on s13.md.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/psychology/s13.md:196 | SOFT | path detail | On a 40-minute period items 6 and 7 are written on 130 and marked after class, so the 130 retry ("For 6 and 7 correct a guild form...") cannot target them that day. Groups and retry come from items 1 to 5 and 8 only. The plan implies this but does not say it. | Optionally add to line 128: "At 40 the retry draws on items 1 to 5 and 8; 6 and 7 get written moves only." |

Counts: 0 FIRM, 1 SOFT.

For the layer above: none
For the layers below: section plans and items follow the revised text where they copy it.

<!-- read-hashes {"unit:psychology:13": {"docs/courses/psychology/s13.md": "a9ca81b715ddc87b"}} -->
