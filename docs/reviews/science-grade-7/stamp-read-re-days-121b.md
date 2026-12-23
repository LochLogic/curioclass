STATUS: PASS
Line: delta day:science-grade-7:121
RIPPLE: none

FIRM: none. SOFT: 1.

| file:line | FIRM or SOFT | issue | exact fix |
| --- | --- | --- | --- |
| courses/science-grade-7/u05-5/d121.md:44 | SOFT | Grade 4 does teach pollination, but its ledger row calls it review of grade 3 day 27, so students first met it there, as an activity (science-grade-3/ledger.csv:1051). The added words also split the sentence before "and people get squash". | `That work is pollination, which you met in grades 3 and 4. Because of it, people get squash."` |

What I checked (the whole of courses/science-grade-7/u05-5/d121.md, its seven items and its slip):

- **The change.** Line 44 adds "which you learned in grade 4". Nothing else on the page changed.
- **It is true enough to stand.** science-grade-4/ledger.csv:1249 has "pollination as pollen transfer" on day 108, at stage written, as review of grade 3.
- **It gives nothing new away.** X121 (a) asks for the name of the service. The page taught the word here before the change. The board is wiped, the wall chart is turned around and the pages are in the folders before the slip. The midge and the cacao trees are not on the page.
- **The rest.** Minutes add to 50. I solved the items and the slip, and they agree with their keys. The student page is 2 sides and the slip is 1, and both print whole. chk.py, lesson.check_day and kit21 show 0 failures.

<!-- read-kind delta -->
<!-- read-hashes {"day:science-grade-7:121": {"courses/science-grade-7/u05-5/d121.md": "fcb1cd21ef25fbd4"}} -->
