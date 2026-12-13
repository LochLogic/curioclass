STATUS: PASS
RIPPLE: yes (s07.md:167 unit plan copy of s07-X124 and ledger.csv rows 3505 and 5009 still hold the old text; see "For the layer above")

# Page delta read: math-kindergarten unit 7 key fixes (7.1, 7.2, 7.4; day 124)

Read cold from /tmp/mk/keyfix7.diff (all 13 hunks) and /tmp/mk/r/keyfix-7.md. No git run. Pictures checked by
rendering the three changed SVGs (exit-120, exit-123, position-scenes) to PNG and looking at them.

## Findings

| file:line | FIRM/SOFT | what | fix |
|---|---|---|---|
| docs/courses/math-kindergarten/u07-2.md:23 | FIRM (fixed) | E123 card list still read "7 = 2 + 5, 7 = 3 + 4 and 7 = 1 + 6"; items.csv s07-X123 and exit-123 now print 7 = 7 + 0. Section plan contradicted its items. | Now "7 = 7 + 0, 7 = 3 + 4 and 7 = 1 + 6". |
| docs/courses/math-kindergarten/u07-2.md:25 | FIRM (fixed) | E124 still quoted "Rin has five pieces. Rin adds two pieces..." with answer seven and error I "only two arriving". | Stem now word for word items.csv s07-X124; answer nine, six plus three marks /9, shown nine, I "only three arriving pieces". |
| docs/courses/math-kindergarten/s07.md:167 | FIRM (not mine to edit) | Unit plan U3 table row 124 still prints the old X124 stem, key 7 and wrong "arriving two". | For the layer above. |
| data/plans/math-kindergarten/ledger.csv:3505, :5009 | FIRM (not mine to edit) | D124 case still "s07-X124: 7. Five initial pieces and two arriving..."; E123 case still lists "7 = 2 + 5". | For the layer above (rows.py). |
| courses/math-kindergarten/u07-2/exit-124.md:15 (s07-X124) | SOFT | Start number six also starts day 123's repair join (s07-F123-repair-whole, 6 + 2) and day 124's removal rehearsal (six take away two). Pair 6 and 3 and total 9 appear nowhere on days 120 to 124, so no rule 4 reuse; the old 5 + 2 leak (day 122 sign) is gone. | None needed. |
| courses/math-kindergarten/u07-2/exit-123.md:17 (s07-X123) | SOFT | 7 = 7 + 0 is the easiest distractor to reject, so only 1 + 6 is a close foil. Still three true equations for 7 and only 3 + 4 has the build's parts; the item tests the same link-each-part skill. Zero joins taught in unit 4. | None needed. |
| courses/math-kindergarten/u07-1/position-scenes.md:14 (s07-F3s6, s07-F36) | SOFT | Render checked: the wide tent card stands behind an opaque box-like tray, base visible on both sides above the tray's back floor edge, arrow tip on the card face above the rim. Reads as "behind", no longer "on top of". The tray reads a little like a box; names are not required, so the relation still holds. | None needed. |

Checked and right, no finding:
- exit-120 (s07-X120a, X120b): square plus two half-square right triangles (legs 80) exactly fill the dashed 160 by
  80 outline, now set apart on the right; key 3 unchanged; writing box with a numeral line is the "lower panel"
  d120.md:59 reveals for X120b. Matches items.csv, u07-1.md:25 to 28, s07.md:70 and the day 120 goal. Nothing
  given away; nothing tests less (picture only).
- exit-123, teacher-key 7.2:55, items.csv s07-X123: word for word alike. Day 123 goal and s07.md:72 still met.
- exit-124, teacher-key 7.2:111 to 119, items.csv s07-X124, wrongs.csv s07-X124 (I), d124.md:59: all agree,
  6 + 3 = 9 is within 10 (K.OA.A.2), whole unknown, one actor; day 124 goal and s07.md:73 still met.
- F4b3, F4b4 "pair three" / "pair four": match naming-cards-130.md (cards print "Pair three", "Pair four"),
  conference-card.md:16 to 17, teacher-key 7.4:643, 655 and u07-4.md:74. Keys unchanged.
- Both ways: searched courses/math-kindergarten/u07-*/ and u08-*/ for the ids and old numbers (2 + 5, five pieces,
  arriving two, pair 1/2 on naming-cards-130, tray). Remaining "arriving two" hits are other items' own cases
  (s07-F123-repair-whole, s07-K122, unit 8 keys) and stay right. d125.md:28 repair join (four and four) needs no
  change. No unit 8 page names X120, X123, X124, F3s6 or F4b3/F4b4.

## Items whose printed task or key changed

None by me (only section plan text changed). From the fixer's diff, for the blind reread: s07-X120a, s07-X120b
(picture), s07-X123 (card), s07-X124 (stem and key), s07-F3s6 and s07-F36 (picture), s07-F4b3 and s07-F4b4 (steps).

## For the layer above

- docs/courses/math-kindergarten/s07.md:167 (row 124, s07-X124): replace stem with "Rin has six pieces. Rin adds
  three pieces. Show how many pieces Rin has now.", key with "9. Six initial pieces and three arriving pieces make
  nine." and wrong with "Shows only arriving three as the total." (items.csv and wrongs.csv word for word).
- data/plans/math-kindergarten/ledger.csv:3505 (D124 case) and :5009 (E123 case): stale X124 key and "7 = 2 + 5"
  card; rewrite through rows.py to match items.csv.

## Fixed and re-checked

- docs/courses/math-kindergarten/u07-2.md:23 and :25, as in the table; re-read both lines after the edit (LF line
  endings kept).
- `python -X utf8 /tmp/mk/daycheck.py` 7.1, 7.2, 7.4: no FAIL lines. Notes only on d130 and d134, there before.

Node filed: section:math-kindergarten:7.4

<!-- read-kind delta -->
<!-- read-hashes {"section:math-kindergarten:7.4": {"courses/math-kindergarten/u07-4/classification-130.md": "fe5ed6f2dac1f058", "courses/math-kindergarten/u07-4/comparison-130.md": "261fce148c8ca784", "courses/math-kindergarten/u07-4/conference-card.md": "b0801eeb972e9bd3", "courses/math-kindergarten/u07-4/exit-130.md": "e01376f787c998be", "courses/math-kindergarten/u07-4/exit-131.md": "f883af5085d319c4", "courses/math-kindergarten/u07-4/exit-132.md": "3f999b040432674a", "courses/math-kindergarten/u07-4/exit-133.md": "51e4eecba59005c1", "courses/math-kindergarten/u07-4/exit-box-130.md": "17c6cb1874b95c75", "courses/math-kindergarten/u07-4/locations-131.md": "5af0c8e2c9e2aa24", "courses/math-kindergarten/u07-4/naming-cards-130.md": "bdce46f22bb02906", "courses/math-kindergarten/u07-4/opener.md": "ff4f9c27b0f9bf46", "courses/math-kindergarten/u07-4/practice-130.md": "2f0ce587002392cf", "courses/math-kindergarten/u07-4/practice-131.md": "a0470d6642617804", "courses/math-kindergarten/u07-4/practice-132.md": "9ed9445200cb2197", "courses/math-kindergarten/u07-4/practice-133.md": "bed600fbbd59bacb", "courses/math-kindergarten/u07-4/solid-pairs-131.md": "c63ff9632ab15227", "courses/math-kindergarten/u07-4/teacher-key.md": "6d379e5af46d05e0", "docs/courses/math-kindergarten/u07-4.md": "392c34bc581f6b5c"}} -->
