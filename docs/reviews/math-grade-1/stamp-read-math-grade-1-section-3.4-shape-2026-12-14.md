STATUS: PASS
Line: section math-grade-1 3.4

Read cold: the section plan docs/courses/math-grade-1/u03-4.md in full and its twelve pieces (opener, key-exits, train-story-cards, three-group-sheet, p54-slip, p55-slip, split-and-trace, exit-54, exit-55, exit-56, make-ten-slip, matching-cards), judged against s03.md, days.csv rows 54 to 57, items.csv, wrongs.csv, handbacks.csv and materials.csv rows used, DEFAULTS.md, UNIT-PLAN.md, LESSON-DAY.md "The day shape". The math of every printed picture, count and key is right, and no child's page prints a key. As found the plan had five FIRM faults: stale practice triple on day 55, three repair slots that contradicted its own day blocks and handbacks.csv, and a 35-minute home path against DEFAULTS. One piece had a FIRM fault: the exit 56 picture did not match its item. All six are fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/math-grade-1/u03-4.md:86 | FIRM | content | Day 55 On your own named 1 + 7 + 9 (key 17). items.csv s03-P55-4 and d055 use 2 + 5 + 8 (key 15), and the item note says 1 + 7 + 9 was dropped for holding E40b's 7 + 1. | "9 + 2 + 1, 2 + 5 + 8 ... (keys 12, 15)". |
| u03-4.md:19 | FIRM | handoff | E53 handed to "small group (On your own)". The day 54 block (lines 69, 72), handbacks.csv 53 to 54 (Warm-up) and d054 put it in the warm-up. | "E53 (warm-up)". |
| u03-4.md:48 | FIRM | other | Row D, if many: "Day 55 small group (On your own)". The day 55 block (line 83) and handbacks.csv 54 to 55 put a whole-class D repair in the warm-up. | "Day 55 warm-up, 5 minutes: ...". |
| u03-4.md:50 | FIRM | handoff | Row C, if many: "Day 58 small group (On your own) ... retry on 8 + 3". handbacks.csv 56 to 58 says Warm-up, error C. Also 8 + 3 is day 56's Together case. | "Day 58 warm-up, 5 minutes: move one piece, circle what stayed, then a fresh retry." |
| u03-4.md:144 | FIRM | other | "Use the 35-minute path in s03.md U10." DEFAULTS.md sets At home at 15 to 30 minutes, and the days give 20 to 24. | "Use each day's At home block, 15 to 30 minutes (DEFAULTS.md)." |
| courses/math-grade-1/u03-4/exit-56.md:11 | FIRM | content | It printed one frame. The s03-X56 setup (items.csv, plan line 41, key-exits) says "A double frame: nine dots in the first frame". | Add an empty second 2 by 5 frame before the seven loose dots, as on make-ten-slip. |
| u03-4.md:49 | SOFT | other | Row E said "day 56 Compare", but day 56 has no Compare part. | Fixed: "day 56 Partners". |
| train-story-cards.md:7 | SOFT | other | The teacher note said "Pairs snap", but day 54 has each child working. | Fixed: "Each child snaps the ten first, counts on and writes the total in the box." |
| u03-4.md:33,35,41 | SOFT | other | The M2, E54a and E56 keys are close paraphrases of items.csv, not word for word. Nothing conflicts. | Optional: copy the answers verbatim. |
| u03-4.md:72 | SOFT | timing | "one minute each" vs the days.csv note "about 70 seconds each". d054 uses 60 s + 10 s changeover = 70 s; 15 x 70 s = 17.5 min, which fits 18 min. | Optional: "about 70 seconds each, changeover included". |

Counts: 6 FIRM, 4 SOFT.
Items whose printed task or key changed: s03-X56 (picture only: an empty second frame added to match its setup; the stem and key are unchanged).
Data fixes for the lead:
- items.csv s03-Match57-3 answer: "one piece moves from the six to the four side" is backwards (that makes 5 + 5). Change to "Yes, both are 10: one piece moves from the four to the six side."
- handbacks.csv 53,54,s03-X53 note: "otherwise a small group at the side table". Day 54's side table is M1 for the whole of On your own (plan line 72), so there is no small group that day. Add "on day 54 the other letter waits for day 55's small group", or accept that it gets only the warm-up.
For the layer above:
- s03.md field 5, T53 rows (1.NBT.B.2a and 2b): "revise day 54 for two minutes" disagrees with handbacks.csv 53,54 T53 own 4 and with plan and day (4 minutes). Change it to "four minutes".
- s03.md U10: "thirty-five-minute path" goes past DEFAULTS.md At home (15 to 30 minutes). Change it to "a 15 to 30 minute path (DEFAULTS.md)".
- s03.md goal map, day 56 exit shape: "Draws a new addend split so one part completes ten". E56 writes one number in 10 + □. Change it to "Writes the part left after a new addend is split to fill ten".
For the layers below: d058 (section 3.5) must name "day 57's assessment" where it hands back M2 (its mid-unit response, line 42), or daycheck's d057 gate stays open. No day faults in 3.4 needed a plan change beyond the above.
Checked / not checked:
- Checked: plan against s03 field 5, the error register, days.csv kinds, goals, codes, parts, exits and notes, items and wrongs, handbacks, materials; every piece's picture counts and keys; rule 4 shapes; safety lines.
- Not checked: the blind solve of every item (left to the key read); other sections' pieces beyond the hand-offs named.
The read found 6 FIRM. Fixed and re-checked:
1. u03-4.md line 86: day 55 triple set to 2 + 5 + 8, key 15.
2. u03-4.md line 19: E53 goes to the warm-up.
3. u03-4.md line 48: row D goes to the day 55 warm-up.
4. u03-4.md line 50: row C goes to the day 58 warm-up, with a fresh retry.
5. u03-4.md line 144: one child uses the At home blocks, 15 to 30 minutes.
6. exit-56.md: the double frame now prints.
daycheck.py after fixes: no FAIL line. It still prints one day check line for d057 ("day 58 never hands back day 57's assessment"); only d058 in section 3.5 can fix it. There is also a NOTE (the "20" is assessment minutes, which is correct).

<!-- read-hashes {"section:math-grade-1:3.4": {"courses/math-grade-1/u03-4/exit-54.md": "23ece9db5649601d", "courses/math-grade-1/u03-4/exit-55.md": "76ca8591d11dad55", "courses/math-grade-1/u03-4/exit-56.md": "b5ec04bd1eb628cc", "courses/math-grade-1/u03-4/key-exits.md": "e97f9be658057053", "courses/math-grade-1/u03-4/make-ten-slip.md": "1e4f6839de8748f4", "courses/math-grade-1/u03-4/matching-cards.md": "4f21823fb85169d2", "courses/math-grade-1/u03-4/opener.md": "b9372c5a72ffbe44", "courses/math-grade-1/u03-4/p54-slip.md": "e45836ded655feee", "courses/math-grade-1/u03-4/p55-slip.md": "3da79cf0a0e8085f", "courses/math-grade-1/u03-4/split-and-trace.md": "4084dade15138e26", "courses/math-grade-1/u03-4/three-group-sheet.md": "d8b3b9c1b3f0b601", "courses/math-grade-1/u03-4/train-story-cards.md": "d5a5d26909e861f3", "docs/courses/math-grade-1/u03-4.md": "3c0b4078c793908b"}} -->
