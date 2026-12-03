<!-- Added 2026-12-03 by the lead. Round 2 blind key re-read by a fresh Claude reader (no prior context; keyread.py pack --ids, view and reveal on lead/sg2-reread at 34bb0609). Codex was at its weekly limit; the owner chose a fresh Claude reader. The reader's report follows unchanged. -->

# Science grade 2, unit 2: blind key re-read, round 2

## Lead calls

Every item passed; record them all with `keyread.py accept`. Small faults are left for the next edit.

## Reader's report

STATUS: DONE
Run: science-grade-2-u02-20261203-1
Course: science-grade-2  Unit: 2
Opened before reveal: every file and view, in order
1. python -X utf8 scripts/keyread.py pack science-grade-2 2 --ids s02-X18,s02-E7,s02-E8,s02-E10
2. _scratch/keyread/science-grade-2-u02-20261203-1/packet.md
3. _scratch/keyread/science-grade-2-u02-20261203-1/answers.csv (blank)
4. view courses/science-grade-2/u02-3/packet-day25.md --for s02-E7,s02-E8,s02-E10
5. view courses/science-grade-2/u02-2/cards-exits-16-20.md --for s02-X18
Then answers.csv was written and reveal run; reveal.md read after.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s02-X18 | Fill the gaps at the bottom of the brush pile; point to the tray picture with water arrows running through the gaps | Fill or close the gaps at the bottom, because the picture shows water running through them | PASS | The card picture (water arrows through gaps at the bottom of the pile) supports exactly one change; key matches |
| s02-E7 | P lost only 1 cm in the first run, less than Q's 4 and under the limit of 5 | P loses very little in the first run, 1 cm, less than Q | PASS | Bars in packet-day25 give P 1, Q 4; key matches |
| s02-E8 | P lost 7 cm in the second run, more than the limit of 5 | In the second run P lost 7, more than the limit of 5 | PASS | Packet gives P second run 7 and limit at most 5; key matches |
| s02-E10 | Q lost 4 in the first run while P lost 1, so Q let 3 more go | Q lost 4, more than P's 1; also right: 3 more than P, still under the limit | PASS | Packet bars support it; key accepts both forms |

Blocking faults: none.

Small faults:
- courses/science-grade-2/u02-2/cards-exits-16-20.md, heading "## Day 18 exit card: wood chips": the card is about a brush pile of sticks, not wood chips. Replace with "## Day 18 exit card: brush pile".
- s02-E8 and s02-E10 wrong answer D rows in items.csv end with an empty explanation "()". Suggested for E8: "(the child sees only the first run; point to the second-run bar and the limit line)". For E10: "(a chosen design can still have a weakness; compare Q's first-run bar with P's)".
- s02-X18 day goal in reveal names grass mats and seedlings, while the exit is about a brush pile; not wrong for the item, but the exit tests revising a design from a record rather than grass mats.

Adult text seen (no answer):
- courses/science-grade-2/u02-3/packet-day25.md, intro line: "A reserved packet printed only on day 25. Read the directions once. Children read only labels and the key. Print "invented for practice" on each record. No people in any picture." (printing and reservation directions; "key" here means the graph key.)
- courses/science-grade-2/u02-2/cards-exits-16-20.md, intro paragraph and "Drawing style" line (printing, invented-for-practice note, rotating-six hearing note, drawing directions). The **Picture:** and **Say:** lines are what the child sees and hears.

Refused by keyread: none.

Held back: none listed in reveal.md.

Not checked: the other unit pages (day plans d016 to d026, other cards and packets) were not opened; items.csv rows were taken from reveal.md and not opened directly; the rendered drawings themselves (only their text descriptions) were not checked.
