STATUS: PASS
Line: delta unit:social-and-emotional-learning-grades-k-to-2:11
RIPPLE: none

The change sharpens SA4's "cost of telling" (field 2 now credits the friend's reaction to hearing the truth or a responsibility accepted by telling, not a delay caused by the mishap itself) and brings item 4 and the day 108 and 110 exits in line with it. It also rewrites the day 106 exit (Quinn's groups must be inferred, with a non-group distractor), the day 107 exit (Kai's class symbol shown, greeting given for the group), the day 110 exit and practice (repair and honest account given separately, a stamp-tool case for practice), and the day 112 exit (a tie, then a win, then the move after the win), and puts the DEFAULTS scale in field 7. All fit the frame (SA4 "telling the truth upsets a friend, and what it costs"), the days.csv rows and the game rules in field 8. Section plans u11-1, u11-2 and u11-3 already carry the new exits. Verdict: pass, no hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s11.md:77 | SOFT | Day 107: showing Kai's class symbol lets a child name "Kai's class" by reading the symbol, so the circle half is passable by pointing (an exit, so SOFT). | Optional: show two symbols and let the scene decide. |
| s11.md:77 | SOFT | "Give Kai's greeting on behalf of the arriving group" is stiff for a teacher to read aloud. | "Give Kai's hello from that group" (as u11-1 has). |
| s11.md:80 | SOFT | Day 110: "Both fit" can be read as either answer fits, though both parts are needed; and the sample has the apology before the admission. | "Both together meet it"; put "I used it" first. |
| s11.md:80 | SOFT | Practice line "show the cost of interrupting work after admitting it" and "Reserve tying up promised supplies for the ribbon" are hard to parse. | Plainer wording. |
| s11.md:80 | SOFT | The day 110 exit asks two things in one stem (DEFAULTS "Stems are spoken"); u11-2 splits it into two spoken prompts, so the day is fine. | none needed at this layer |

Counts: 0 FIRM, 5 SOFT.
For the layer above: none
For the lower layers: none (u11-1 E106/E107, u11-2 E108/E110 and u11-3 E112 already match).
Checked:
- SA4 credit rule (line 18) matches the frame's unit 11 group 2 wording and the day 108 days.csv row; the k-sa-tell-truth retrieval sample ("I may have to pick them up") is a responsibility accepted by telling, so it still meets.
- Item 4, day 108 and day 110 samples all name a reaction to hearing the truth; the misses (a lie, "It was never here", "Sorry" alone) still fail.
- Day 112: field 8 rules (jan-ken, replay ties, the winner points up, down, left or right) make a pointing arrow the correct move after a win; "another rock gesture" is a fair miss. This matches how acchi muite hoi is played.
- Day 113: 2 + 5 + 4 + 6 + 3 = 20; nine pairs x 40 s = 6 min. Day 114: 2 + 4 + 12 + 2 = 20; six pairs x 40 s = 4 min; six panels (1, 2, 4, 5, 6, 7) at 2 min. Day 115: 3 + 12 + 5 = 20. 60 min / 30 = 2 min each.
- Scale on line 102 is shown, shown with help, not yet seen (DEFAULTS.md).
Fixed and re-checked: none. unitplan.py check: PASS (s11.md, no edit).

<!-- read-hashes {"unit:social-and-emotional-learning-grades-k-to-2:11": {"docs/courses/social-and-emotional-learning-grades-k-to-2/s11.md": "2bc6258f8bee58e8"}} -->
<!-- read-kind delta -->
