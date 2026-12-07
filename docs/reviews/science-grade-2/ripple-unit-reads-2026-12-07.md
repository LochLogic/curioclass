# Science grade 2: ripple check after the layer-above fix, 2026-12-07

- Day 43: in the days.csv exit, "butter stick to melted to cooled" became "coconut-oil jar to melted to cooled". This stops the exit from giving away day 46's assessed butter case. FIXED in the pieces that carry the case:
  - courses/science-grade-2/u04-2/cards-exits-43-44.md: Series B picture and key are now the coconut oil.
  - data/plans/science-grade-2/items.csv s04-X43: stem, answer, steps and samples now name the coconut oil. The exit renders from this item, so the day would still have taught butter without this change.
  - docs/courses/science-grade-2/u04-2.md line 70: "corn and butter" became "corn and coconut oil".
  - d043.md itself needed no text change: it renders [[s04-X43]].
  Re-read: PASS. The exit is one ask and gives nothing away (day 46 still holds butter alone). The key is right (coconut oil returns to solid, popcorn stays popped). The pictures are not handled, so there is no new safety need. Mark restamped (2026-12-07, stage "read" kept).

Gate: `python -X utf8 scripts/gate.py --course science-grade-2`: 0 failing findings, 1 new note line (word count of the cards), 0 new orphans, no changed-upstream line for day 43. The 2 baseline "and use the same" lines are unchanged. Days 60 and 64 still show as changed upstream from before this job; that is baseline, not touched.
