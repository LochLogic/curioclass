STATUS: PASS

# Final read, section 9.3 days 124 to 127 (grade 6), commit 2496187f9, fixes confirmed at e02697b86

No open FIRM finding. The one FIRM fault below is mended. 3 SOFT. Every other change on the day pages is right.

## FIRM, mended

1. **FIRM, d127, Exit ticket: the teacher's words contradict the slip.** X127 now says "On the front, write the missing link in the chain." The teacher page still says "Students write on the back." The missing link then has two places, and the slip's empty box under Question 1 invites the wrong one. My first read gave the new stem without this line.
   - Replace "Students write on the back." with "Students write the link in the chain on the front and answer the second question on the back."
   - **Mended at e02697b86.** The sentence is in place as written above. Days 125 and 126 also say it rightly for their own exits: the map on the front, writing on the back.

## SOFT

2. **SOFT, d126 and d127, small group step 2: no answer is given for a student with no letter.**
   - d126, add: "With no letter, look for teaching, praying or marrying."
   - d127, add: "With no letter, local chiefs ruled the goldfields, and the king taxed the trade."
3. **SOFT, d124, mark_min: 9.** The exit sort is also about 20 seconds a slip, so 30 slips take 10 minutes. Use "mark_min: 10", as on the other three days. My first read missed day 124.
4. **SOFT, exit slips, days 125 to 127.** The empty box under Question 1 can still tempt a student who does not listen. On days 125 and 126 the stem and the teacher both name the map, so this does not stop the exit. Removing the box in lesson.py is the real cure.

## Exits solved again from the new slips

| Item | Says where | My answer | Key fits |
|---|---|---|---|
| X125 | Yes, on the map | Northeast to India, April to August. Southwest home, November to January. | Yes |
| X126 | Yes, on the map | South of the Sahara and north of the gold, near the Mauritania and Mali border | Yes, in key.md and items.csv |
| X127 | Yes, on the front, in the slip and the teacher page | People meet the merchants, trust them and learn about their faith | Yes |

## Changes checked

- Look-back days 64 and 100 are the days that taught the work.
- The no-letter tasks are in place. Day 127's is answered from the sheet it names. Day 126's is answered from what the teacher said on day 125, since the Kilwa sheet does not state it, so the answer line in item 2 helps the teacher.
- Day 126 Together no longer gives away X126b. Al-Bakri's tax in Teach still teaches it.
- Error R now says where Timbuktu is.
- "The king's town had a mosque too" matches al-Bakri and the towns sheet.
- Losing "in large letters" does no harm.
- Each day still totals 50 minutes.

## Not checked

The full gate, lesson checks, a real class and a copier.

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-i:124": {"courses/world-geography-and-ancient-civilizations-i/u09-3/d124.md": "b46089797d863ef1"}, "day:world-geography-and-ancient-civilizations-i:125": {"courses/world-geography-and-ancient-civilizations-i/u09-3/d125.md": "da5bddc55fae74e6"}, "day:world-geography-and-ancient-civilizations-i:126": {"courses/world-geography-and-ancient-civilizations-i/u09-3/d126.md": "e22d172e0c7ef1a9"}, "day:world-geography-and-ancient-civilizations-i:127": {"courses/world-geography-and-ancient-civilizations-i/u09-3/d127.md": "4b48293e92ef7c6f"}} -->

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-i:124": {"courses/world-geography-and-ancient-civilizations-i/u09-3/d124.md": "b46089797d863ef1"}, "day:world-geography-and-ancient-civilizations-i:125": {"courses/world-geography-and-ancient-civilizations-i/u09-3/d125.md": "da5bddc55fae74e6"}, "day:world-geography-and-ancient-civilizations-i:126": {"courses/world-geography-and-ancient-civilizations-i/u09-3/d126.md": "e22d172e0c7ef1a9"}, "day:world-geography-and-ancient-civilizations-i:127": {"courses/world-geography-and-ancient-civilizations-i/u09-3/d127.md": "4b48293e92ef7c6f"}} -->
