STATUS: PASS
Small-change read of ss:social-studies-grade-4

## ss:social-studies-grade-4 (scope-and-sequence.md, days.csv)

What changed: scope unit 6 end test wording ("as one short prompt each" -> "as a short prompt per part"); days.csv `shows` re-split on days 45, 46, 47, 48, 83, 85, 145, 155, 156 (practice items P145/P155/P156 dropped, item lists split per goal piece); day 93 `retrieves` set to ss3-slavery-colonies.

Verdict: PASS. The changed rows are consistent with the frame, the scope and the s03/s05/s06/s07 units.
- Scope day 131: the new wording matches days.csv day 131 (goal and note) and s06.md lines 76, 77 and 313. Day 131, the 132 response and the code list are unchanged.
- Every item named in the re-split shows exists in items.csv as an exit of that day or as an end item of its unit (s03-A1a/b/d, A5a; s05-E1-1/2, E3-1/2/3; s07-M1, P2-product, X145/X155/X155b/X156).
- Day 93's retrieval matches its note ("retrieval task on grade 3 ss3-slavery-colonies") and its "Return and retrieval 5" part.
- Minutes are untouched.

| file:line | FIRM/SOFT | issue | fix applied |
|---|---|---|---|
| days.csv day 47 | SOFT | After A5a/A5b were dropped, the day's shows names no end-of-unit item (plan.py note). The scope's day 58 end test does not promise the nations' accounts, so this is not a gap. | none |
| days.csv day 85 | SOFT | The pieces "men's", "women's", "Oregon" and "settlement" are now shown only by end items E3-1/2/3, not by the day's exit (plan.py notes). | none |
| days.csv days 145, 155, 156 | SOFT | One goal piece on each day is now shown only by an end/product item (s07-M1, s07-P2-product). | none |

Checks: `unitplan.py check` passes on every file. `plan.py check`: the sequence has 0 failures, but the items check has **8 failures**, all on rows this diff did not touch (see below).

RIPPLE: yes. Unit 7 items/exits for days 142 to 144 need a look (below).

## For the lower layers
- **Biggest open problem:** `plan.py check` fails 8 times on days 142, 143 and 144. Their shows name the practice items s07-P142, s07-P143 and s07-P144, which are neither an exit of the day nor a unit 7 end item. This is the same pattern the data job fixed on days 145, 155 and 156, but these rows were left alone. I did not edit them. Dropping the P items would leave pieces of the goal with no item at all:
  - day 142: Gold Rush, railroads, farms, towns, Exclusion Act of 1882
  - day 143: from the people's own accounts
  - day 144: recent arrivals

  That would make those days test less (AGENTS "Fixes never align down"). The real fix is in u07-2 and items.csv: give the day 142 to 144 exits, or end items C5/M, the pieces the P items carry now. Then re-point the shows. Send this to the unit 7 data job or the lead.
- Day 85: think about having the X85 exits cover the women's reason and Oregon wagon-train life directly (SOFT).

## Fixed and re-checked
none

<!-- read-kind delta -->
<!-- read-hashes {"ss:social-studies-grade-4": {"docs/courses/social-studies-grade-4/scope-and-sequence.md": "8131bc8b65296b6f"}} -->
