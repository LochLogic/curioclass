STATUS: PASS
RIPPLE: none
Nodes read: day:english-language-arts-grade-3:9, day:english-language-arts-grade-3:13, day:english-language-arts-grade-3:21, section:english-language-arts-grade-3:1.2, section:english-language-arts-grade-3:1.3, unit:english-language-arts-grade-3:1
Nodes failed: day:english-language-arts-grade-3:25, section:english-language-arts-grade-3:1.5

STATUS: PASS covers only the six nodes on the "Nodes read" line. Day 25 and section 1.5 do not pass. The goldfish exit (s01-X25b) marks a fair answer wrong as printed on the exit card and in the section plan. The six passing nodes hold on their page text; the blind read (run english-language-arts-grade-3-u01-20261222-7) also found a blocking fault in the item row of s01-A73 (day 9), which needs a CSV change and no page change.

Paths are under courses/english-language-arts-grade-3/ or docs/courses/english-language-arts-grade-3/.

| Place | FIRM or SOFT | What | Exact fix |
|---|---|---|---|
| s01-X25b: u01-5/cards-exits-20-25.md day 25 back, u01-5.md E25 line, items.csv | FIRM | The note says only that the last sentence "is about another topic". C, "Fin is a fish.", fixes that and earns the reason "stays on the topic", but the key marks C wrong. | In all three, after "Your last sentence is about another topic." add "Close with what your facts show." Step 2: "says it stays on Fin, or says it tells what the facts show (his food and his bowl)". |
| u01-5/d025.md exit and u01-5.md day 25 exit line | FIRM, same fault | "chooses B and explains how it stays on topic" is the reason C also earns. | "chooses B and says it stays on Fin or tells what the facts show". |
| s01-X25: items.csv | FIRM | Step 1 needs labels on the two numbers. The question asks only for the two numbers, so "6 - 2 = 4" loses a step. | Step 1: "shows the two numbers used, 6 and 2 (labels are welcome, not required)". Answer, add "Also right: 6 - 2 = 4.", also on the E25 line of u01-5.md. |
| s01-A73: items.csv | FIRM | A partner may fairly ask what the page does not tell. The key has no credit for the child who says so. | Answer, add: "Also right, when the page does not tell: says so and gives the closest detail, such as: The page does not say which day. It says she wrote the next date on a card." Step 1: "answers the partner's question, or says the page does not tell". |
| u01-2/d009.md and u01-2.md, day 9 group windows | SOFT | Each child gets "one linked question for a peer, 15 seconds", but s01-A3 and s01-A5 each ask for a question. Two short ones fit in 15 seconds. | "two short questions, one linked to a peer's words and one about the speaker's detail, 15 seconds". Not made: d009.md is linked to day 9 items just marked read. |
| u01-3.md, day 13 exit | SOFT | The day page says there is no exit card and the question is asked aloud. The plan does not. | Start the line with "There is no exit card today: ask the question aloud." |
| s01.md, "U3. Daily exit questions", rows 9, 21 and 25 | SOFT, older than this diff | They still name earlier strips (bird book, route, lent books), not the strips of s01-X9, s01-X21 and s01-X25. | Copy the present strip, question and answer into each row. |
| s01.md, day 35 paragraph | SOFT, fixed | A full stop inside a running sentence. | Now: Then say, "Read the sentence again," and note decoding |
| u01-2.md, error U | SOFT, fixed | "the next return date" is not what the page says Lia wrote. | Now: "the next date." |

Counts: 4 FIRM (3 items; X25b also stands in the day 25 scoring line), 5 SOFT.

CSV changes for the lead: s01-A73, s01-X25, s01-X25b. They are ready as JSON lines in S:/CurioClass/_scratch/push-2026-12-22/ela/out/keydelta-english-language-arts-grade-3-u1-last-fixes.jsonl; each old text was found exactly once in its cell. The card, plan and day 25 changes above are not in that file. I left them unmade so page and key change together.

Fixed and re-checked: the two marked "fixed" above.

Checked: every changed line in the diff; days 9, 13, 21 and 25 in full; the three section openers; the exit lines of the section plans; the changed s01.md rows for days 1, 5, 8, 9, 13, 15, 18, 28, 35, 37 and 38 against their items; the day 38 quotation against the tale; the minutes (days 9, 13, 21 and 25 each add to 90; day 9 windows: 5 children at 80 seconds, plus 20 seconds to change, is 7 minutes). No fix in the diff made a question easier than its goal. The look-fors on the day 24 audit card now sit under a heading the page builder treats as teacher-only. No em dash in s01.md, u01-2.md, u01-3.md or u01-5.md.

Not checked: built pages or printouts; how any figure looks; web sources; unchanged parts of s01.md and of the section plans; days outside the node list beyond their changed lines.

<!-- read-kind delta -->
<!-- read-hashes {"day:english-language-arts-grade-3:9": {"courses/english-language-arts-grade-3/u01-2/d009.md": "6d5196139207ec8f"}, "day:english-language-arts-grade-3:13": {"courses/english-language-arts-grade-3/u01-3/d013.md": "8e9fe67e9dca6ee8"}, "day:english-language-arts-grade-3:21": {"courses/english-language-arts-grade-3/u01-5/d021.md": "02a903c22247484e"}, "section:english-language-arts-grade-3:1.2": {"courses/english-language-arts-grade-3/u01-2/cards-exits-5-9.md": "88f5e86e23ae686f", "courses/english-language-arts-grade-3/u01-2/cause-result-cards.md": "0b1123ebe9dd8ebb", "courses/english-language-arts-grade-3/u01-2/dictionary-page-day-7.md": "8e01a1552c5afb8a", "courses/english-language-arts-grade-3/u01-2/opener.md": "007636694d92a0be", "courses/english-language-arts-grade-3/u01-2/phrase-cards.md": "ac2222c55d1e5658", "courses/english-language-arts-grade-3/u01-2/story-map-sheet.md": "ffcf75dc7b9ec154", "docs/courses/english-language-arts-grade-3/u01-2.md": "66110c889a78bae6"}, "section:english-language-arts-grade-3:1.3": {"courses/english-language-arts-grade-3/u01-3/bus-event-cards.md": "7055bb3a817dd438", "courses/english-language-arts-grade-3/u01-3/crow-picture-art-spec.md": "ca1d1e618de73fb3", "courses/english-language-arts-grade-3/u01-3/dictionary-page-day-11.md": "fd3bf46a7a52719d", "courses/english-language-arts-grade-3/u01-3/opener.md": "f103c8d397f8b324", "courses/english-language-arts-grade-3/u01-3/recount-map-sheet.md": "3c6a1c9c51862a39", "docs/courses/english-language-arts-grade-3/u01-3.md": "f712739790c01398"}, "unit:english-language-arts-grade-3:1": {"docs/courses/english-language-arts-grade-3/s01.md": "1c80cada8b3f0cfc"}} -->
