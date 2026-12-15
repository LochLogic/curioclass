# Proof: english-language-arts-grade-1, days 34 to 36 (text + foundations)

Changed: the u02-1.md Day 34 to 36 blocks, and d034, d035, d036. Topic block: Warm-up, Teach, Together, On your own, Share/Partners, Exit ticket. Foundations block: Warm-up 5, Together 20, Rotation 30, Exit ticket: dictation 5.

## Days
- **d034:** The retrieval and the day 33 repair are now the Warm-up. Teach is the words and the read. Together (18 min) is the match, the reread and the arrow model (`Show: fingers, then say together`). On your own (14 min) is the solo record. Talk became the Share. Tomorrow named stale error A strips; it now names E, D, K and M.
- **d035:** The Warm-up is the compare plus the E34 repair. Teach (11 min) is the tale read with say-together pauses. Together is the finger sort, sentence kinds and the arrow model. The pair drawing is now solo. The student page was rebuilt.
- **d036:** The Warm-up holds the words and the E35 repair. Together is the reread plus the story map with finger order checks. Then a solo drawn event, Partners talk, and a Share that places events on the map.

## Checks
dayshape: none of the three days or plan blocks is listed. Gate: exit 0, 0 new failing lines.

## Where the engine fought
1. Foundations: Together at least 30% plus Rotation at its 30-minute cap leaves no minutes for Teach. New-pattern teaching is folded into Together, and the 5-minute record step was dropped (now done in the exit or after class).
2. The dictation exit has no items.csv row, so its evidence is not in data.
3. lesson.py says "a warm-up names an [[id]]", and that fires on every oral K1 warm-up. These pages pass only through its exemption words ("record sheet", "count aloud"), which are true here.
4. The text engine allows Teach "up to 5 words"; day 34 has 8. I kept them.
5. Alone-then-partners puts the grade 1 talk after the drawing.
6. The d036 dictation hand-off to d037 is not picked up there (d037 was out of scope). handbacks.csv row 34 to 35 still says error A and "rain log", which is stale.

## Fit
Teacher prose: 1785, 1796 and 1601 words (14.9, 15.0 and 13.3 a minute). Student pages: 27, 33 and 24 words of 100. Sides were not counted (no Chrome).
