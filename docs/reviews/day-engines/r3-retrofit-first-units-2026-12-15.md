# Retrofit, first units: science K and social studies K units 1-2 (2026-12-15)

The Codex retrofit lanes (KIT-VERSION 20, docs/pipeline/kit/retrofit.txt) rewrote science K and social studies K
units 1 and 2 (days 1-19 each, 11 sections). Then 8 Claude final readers read the section plans, pieces and days
together. Reports are in docs/reviews/<course>/stamp-read-*-retrofit-final.md.

## Result

- All 22 reports PASS after fixes. 44 FIRM were found and fixed: 20 in science, 24 in social studies. 0 items were
  re-keyed. Picture or layout changed on s01-X9b, s02-E4 and s02-E5.
- Every reader judged the retrofit real: Warm-ups retrieve, `Show:` lines have a teacher move behind them, solo
  drawing meets the floor, and the exit is answered by every child. Each reader said it is good enough to run at
  scale.
- Cost: Codex 4.1-4.9M tokens per unit (about 0.13-0.15% of the pool). Claude reads about 0.16M per section
  (1.33M for the 8 readers, 38 days).

## What the retrofit job got wrong (fix in the brief before the lanes go on)

1. **Section pieces left on the old shape.** opener.md, exit cards and keys still described the old parts in 6 of 11
   sections. The brief says plans and days, but it must also say every piece of the section.
2. **"Rotating six heard" exits survived.** These were in DEFAULTS.md and the piece cards, against I4. The brief must
   name it as a fault. science K DEFAULTS.md line 10 still says it (layer above).
3. **Exit and assessment parts over-filled.** Their minutes and the one-adult arithmetic did not fit: four tokens for
   30 children in 6 minutes, 210 spoken answers in 8 minutes, a vote needing 11.5 of 8 minutes. The brief should require
   the arithmetic for exits.
4. **Warm-ups that name a sheet but retrieve nothing.** dayshape's I1 check passes on any mention of "sheet", so a
   reader must judge them.

## Left for the layer above (not changed here)

- science K days.csv exit cells that disagree with items.csv and the plans: day 7 (gentle pull only), days 12 and 14
  (exact rows in stamp-read-sec-science-kindergarten-02-1).
- science K frame.md:120 "cooler mornings" given as a rule. s02 day 17 note stale. Day 19 is short of the respond
  floor.
- social studies K s01: minutes of days 2-8 date from before the retrofit; day 9 pair step about 37 minutes of talk in
  25; day 10 picture step too tight; scope says check "days 8 and 9" where s01 and days.csv say 9 and 10. s02 field 5:
  "record it before resetting" should become a crayon mark on each child's row.
- ENGINES: I4 vs a K spoken exit with a rotating six (DEFAULTS); I1 needs a rule for a course's first day.
