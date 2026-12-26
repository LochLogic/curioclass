STATUS: PASS
Line: delta unit:english-language-arts-grade-4:4
RIPPLE: none

What changed in s04.md:
- X132 now gives installment 10 from "Inside the tin" through "Questions" and asks for a brief neutral summary of the problem with the note and Maya's decision. The new key covers the uncertainty about the chairs, the date comparison and filing the note under Questions.
- On day 152, the SL.4.3 row now has H3 notes jotted during the assigned peer's speech, with any last line finished in H2 waiting time.
- The day 152 timing row now has each child listen to the assigned peer in the speaking round and reread with a partner in any three nonperforming rounds.
- The H1 and H2 paragraph changed to match.

What I checked:
- The X132 key matches the source. texts/g4-u4-01.md has the undated chairs note, the birthday possibility, the two dated letters and Maya moving the note to Questions.
- items.csv s04-X132 carries the same prompt and key.
- d132 holds the episode from "Inside the tin" and opens it whole at the exit: two minutes to read and three to write. That fits the 5-minute exit.
- For day 152, d152 assigns each child one peer for the written H3 evidence and says to finish while waiting for the informal turn. It gives each group its partner rereading in three of the six rounds (groups 1 and 2 in rounds 3 to 5, and so on). The days.csv day 152 row ("Pair rereading uses waiting time") and check_min (5, 30, 25, 15; 10, 5) agree.
- Minutes are unchanged: the lesson is 75 minutes and the skills block 15.
- Sections 4.3 and 4.6 (days 132 and 152) were just re-read and agree with the changed lines.
- The parent days.csv rows for unit 4 match s04's fields and items: day 125's X125-adverb, day 128's reserved ending, day 129's five C1 parts totaling 35 minutes, days 134 and 135's written spelling lines, and day 140's X140-precision.
- unitplan.py check: s04.md PASS.

No FIRM.

| File:line | Severity | What | Fix |
|---|---|---|---|
| docs/courses/english-language-arts-grade-4/s04.md:534-570 (Day list) | SOFT (mechanical) | The generated Day list notes now trail days.csv on 21 rows. | not fixed: generated table; regenerate with unit_skeleton.py --day-lists |

For the layer above: none

Data fixes for the lead: none for this node. The Day list regeneration is in the ss report.

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-grade-4:4": {"docs/courses/english-language-arts-grade-4/s04.md": "24a9df75b231725a"}} -->
