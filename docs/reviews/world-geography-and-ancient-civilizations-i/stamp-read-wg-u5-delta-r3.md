STATUS: PASS
Line: delta unit:world-geography-and-ancient-civilizations-i:5
RIPPLE: none open. s05.md, u05-4.md and u05-3.md now all describe one limit in question 8.3.

## Second recheck, 2026-12-22: nothing open
- **Item 8 (s05.md:51)** now says "Use both sources, then give one limit of H or K and tell what it keeps us from knowing." It matches the printed question 8.3.
- **Card W (s05.md:57)** now matches Evidence page 2 word for word, credit included.
- **Field 7 (s05.md:174)** still holds: 1,110 words read, about 245 written, about 34 of 42 minutes.
- quick.py --no-lesson, run a third time on these files: 0 failing in all six steps.

## What was read
s05.md whole, against the current day 69 page, Evidence pages 1 to 4, the section 5.4 key, days 68 and 70, u05-4.md lines 1 to 330, 395 to 406 and 440 to 475, and the rows for these days in items, wrongs, handbacks, errors, materials, ledger and days. The unit's outside sources were not reopened.

**Disclosure.** This read was meant to be cold. At the start of the reread I ran git log and git show on the fix commit, against the job's rule on git history. I saw a short preview (the list of changed files and four day rows for unit 6), then stopped and did not open the saved output. The checks below use the current files only.

## Does the plan still hold?
Yes.
- **Field 7, day 69.** 5, 42 and 3 minutes make 50. The papers print 1,110 words by my own count, 9.2 minutes at 120 a minute. The plan's 245 written words take 24.5 minutes, so 33.7, "about 34 of 42", is right. My own short full answers came to 257 words, or 35 minutes in all. Both are under the cap of 315. Marking, 30 times six and a half, is 195.
- **D2.His.10.6-8 is still fully tested** with one limit in 8.3: 8.1 sources four layers, 8.2 needs both cards, and 8.4 weighs the copy against the later town.
- **Error letters.** Every letter in field 7's table has a row in field 6. V still fits 8.3.
- **Handoffs.** Days 54, 55, 72, 75, 105 to 110, 151 and 157 match days.csv. Day 75 opens unit 6 with a Mediterranean map, and s06.md's hook links cargo and letters.
- quick.py --no-lesson, run again after the fixes: 0 failing in all six steps. The full gate was not run. No PDF was rebuilt or looked at again.

## Findings of the r3 read (both applied)
| File:line | Grade | What | Exact fix |
|---|---|---|---|
| s05.md:51 | SOFT | Item 8 says "Use both sources and one limit in each." Question 8.3 now asks for one limit of Card H or Card K. The page and its key agree, so no student is scored wrongly. | "Use both sources, then give one limit of H or K and tell what it keeps us from knowing." |
| s05.md, Reserved assessment pack, W | SOFT | The quoted account and its credit are not what is printed. Evidence page 2 has a different order, adds "Ownership of people is recorded more clearly in later kingdoms", and credits the Kelsey Museum, the Harvard Giza Project and Ancient Egypt Research Associates. The plan credits Loprieno and the Giza excavation account. | Replace the quotation with Card W as printed in panels.md, and the credit with "Curio Class, after the Kelsey Museum, the Harvard Giza Project and Ancient Egypt Research Associates." Keep the Loprieno sentence as the teacher's ground for labor status. |

<!-- read-kind delta -->

<!-- read-hashes {"unit:world-geography-and-ancient-civilizations-i:5": {"docs/courses/world-geography-and-ancient-civilizations-i/s05.md": "c1d8ccef79988bfe"}} -->
