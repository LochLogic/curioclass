# Job: key-read context delta for math-grade-1 unit {unit}

Repository /home/user/curioclass. Never run git. You are a fresh reader who did not write or read this unit.
`python -X utf8 scripts/keyread.py ctx list math-grade-1 {unit}` lists each day page that changed around check items
already blind-read and passed, with the diff since that read. For each listed page and each context item it names:
decide from the diff, the item's row in data/plans/math-grade-1/items.csv (stem, answer, steps) and the page as it
stands now whether the change (a) prints or says the item's answer or a giveaway before the child answers, (b) changes
what the child is shown or told for that item, or (c) leaves the item exactly as read. Only (c) settles.
Write one report, docs/reviews/math-grade-1/answer-key-math-grade-1-u{uu}-ctx-2026-12-14.md: per page, the context
items, what changed, your verdict (a/b/c) with the line that shows it. Then for each page whose items are all (c), run
`python -X utf8 scripts/keyread.py ctx settle math-grade-1 {unit} --page <page> --report <that report>` (try --dry-run
first). Leave any (a) or (b) page unsettled and name its items. Last message under 60 words: pages settled, pages left
with item ids.
