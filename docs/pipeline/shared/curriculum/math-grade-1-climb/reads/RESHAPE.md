# Job: reshape the days of math-grade-1 section {sec} (days {days}) to the new day shape

Repository /home/user/curioclass (cloud, Linux, `python -X utf8`). Never run git. Helper scripts only in
/tmp/g1/reshape-{sec}/. Other agents reshape other sections at the same time: edit only your own days and pieces
(courses/math-grade-1/u{uu}-{m}/), and CSV rows only through scripts/rows.py and scripts/ledger.py.

Why: Lemay settled a new lesson day shape on 2026-12-14 (docs/courses/LESSON-DAY.md, "The day shape": read it in full
first). The section plan docs/courses/math-grade-1/u{uu}-{m}.md was re-timed to it today: each `## Day N` block now runs
Warm-up, Teach, Together, On your own, Partners, Exit ticket (check and respond days keep their own shape). days.csv
`check_min`, `opens`, `opens_min` and handbacks.csv `where` were synced to it. Your days were written before, in the old
shape, and now disagree with their plan blocks. Rebuild each day to its block.

For each day file courses/math-grade-1/u{uu}-{m}/dNNN.md, in order:
1. Read its section plan block, its days.csv row (all columns), its items, and the day file as it stands. Rebuild the
   day's teacher page "The day" parts to the block's parts, names, order and minutes exactly (`#### N min. Name`
   headings as the course's days already use). Keep what still fits: the cases, models, items, exit, pieces, At home,
   Tomorrow, credit, header fields. Rewrite what the new slots need:
   - **Together:** the teacher works problems with the class; every child answers each on a whiteboard (DEFAULTS.md
     lists them; paper path: a sheet held up); say what the teacher checks and what happens when many boards are wrong.
   - **On your own:** every child works alone on the student page (or its named piece); the student page must hold
     that work, with each ask read aloud once (grade 1 children read very little). Name the small group the teacher
     pulls (from the last exit's sign, as the block says) and what the rest do meanwhile.
   - **Partners:** compare and explain, or the block's short game.
   - Repairs only in the Warm-up (one, at most 5 minutes) or the On your own small group.
2. One adult, about 30 grade 1 children, 60 minutes: do the arithmetic for every part (turns times seconds plus
   hand-out, set-up and collection). Rule 4: no Together or On your own problem may use an exit's or check item's
   numbers, case or picture (check data/plans/math-grade-1/items.csv with a script). New practice questions get
   items.csv rows with their wrongs (rows.py upsert, answered cold), and a changed day keeps its ledger rows; add a
   ledger row only for something new the day now teaches.
3. At home stays 15 to 30 minutes (DEFAULTS.md); no choking-size objects at home. Teacher prose at most 900 words.
   No em dashes, US spelling, "Curio Class" in full, no product names.
4. Never change an exit or check item's printed stem, picture or key; never make a day test less. If the plan block
   itself is impossible (cannot fit its minutes, contradicts its data), keep to it as closely as you can and list it.

After all days: `python -X utf8 /tmp/m1/daycheck.py {sec}` (every FAIL line naming your days or pieces is yours to fix),
`python -X utf8 scripts/dayshape.py report --course math-grade-1 --days --verbose` (your days must not be listed), and
`python -X utf8 scripts/gate.py --course math-grade-1` (report new lines naming your days).

Last message under 150 words: per day, the parts and minutes now; items rows added; anything in the plan block you
could not follow; daycheck and dayshape results.
