STATUS: PASS
Line: unit dance-grades-9-to-12 13

**This is a small-change read, and not a cold one.** The reader wrote the version these fixes were made to (tmp/r2-fix-dance13), but did not write the fixes. Read: the live file against `tmp/r2-read-dance13/before-fix.md` (8 changed places, plus one new line), and every line they touch in s13.md, s08.md, the day list, frame.md, scope-and-sequence.md, s14.md to s16.md. The six fixes hold. Splitting the log hand-in is fair in preparation and fits the clocks, but the plan leaves two small gaps: nothing stops the day 377 groups from changing an entry overnight, and a student absent on day 377 has no stated way.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:54 | SOFT | fairness | Every student drafts on day 372, revises on day 374 and self-checks on day 375, so preparation in class is equal. The three groups that hand in on day 377 still keep the entry one more evening and could improve it. | "self-checked day 375, handed in" becomes "self-checked day 375 and not changed after that, handed in" |
| s13.md:84 | SOFT | absence | A student absent on day 376 hands in on day 377. A student due on day 377 and absent then, or absent both days, has no stated way. | Replace "(about 15 min each; an entry missed on day 376 comes in on day 377), all back on day 378;" with "(about 15 min each), all back on day 378; an absent student's entry comes in on the next day in class and is back the day after;" (absent only on day 376: in on 377, back on 378, as now) |
| s13.md:75 | SOFT | sample | The defense and statement rest on a "sudden reversal" that the new end piece line never names; "without stopping" also sits oddly beside its pauses. | "without stopping, that keeps the student's own late arms and pauses." becomes "without losing its place, that keeps the student's own late arms and pauses and adds a sudden reversal." |
| s13.md:80 | SOFT | leave-out task | The card's new line is true, but it is a fact about the music. Nothing says how it answers "one structural choice". | After "a Haydn symphony" add "; putting two unlike kinds of music in one dance can be the structural choice" |

Counts: 0 FIRM, 4 SOFT.

All four are in `tmp/r2-fix-dance13/fix2.py <in> <out>`, run on a copy: 4 swaps. Checked outside the repository, the copy shows only the two path-related lines (`DA:Pr5.1.IIIa`, `DA:Pr5.1.IIIb`) that dance-13-small1.md reports for an unchanged copy too, and no cap failure. All are in field 5, which the cap does not count. Not applied.

For the layer above:
- The day list (days.csv, day 377) says the log is "handed in and scored" that day. Line 54 says half come in as day 376 ends. The score still belongs to day 377, so this read does not count it a fault, but a note on days 376 and 377 in days.csv would stop a section writer following the older words.
- No line in the plan, and none found in the frame, says what a student does who is absent for a showing (days 377, 395). Older than these fixes, and a course-wide question.

For the layers below: the day 375 page needs the 3-minute check, the day 376 page the hand-in for three groups, the day 367 swap card the ABT line.

Checked:
- **Day 375:** the check takes the last 3 work minutes; no other timed task is named there.
- **Day 376:** 15 students hand in a paper during the 3 minutes of room back. No marking in class. The dress run is unchanged.
- **Day 377:** 3 + 7 + 24 + 8 + 3 = 45, unchanged; the last 15 entries come in as the class collects. No student needs the entry that day: the showing is from memory.
- **Day 378:** 3 + 7 + 28 + 4 + 3 = 45; both halves are marked by then, so error B can be worked on.
- **Evenings:** 376 and 377, 15 entries each at a minute, 15 minutes. Nothing else is marked on 376.
- **Item wording:** what is scored, the answer and the wrong answer on line 54 are unchanged. Look-for 2 matches the day 375 check.
- **Swap card against s08.md:** lines 17 and 84 teach a blend of ballet and popular, jazz-inflected dance. The music line agrees with that and contradicts nothing, but Unit 8 itself does not teach the music, so the added card line is needed.
- **Line 83, scored work and swap:** true. The items for days 377, 395 and 396 ask for neither dance, neither sample names one, and no goal row after day 385 uses a work card. Line 12 now says "after studying", which agrees.
- **Sample against the guide:** look-fors 1, 2 and 4 met; look-for 3 met, clearer with the fix above.
- **Day 396:** 2 + 15 + 25 + 3 = 45. Five statements at a minute is 5 of the 25 minutes, leaving about 20 for spoken statements; the other 25 take about 25 minutes that evening, at the ceiling and not over.
- **Day 387:** 30 seconds for both choices now matches line 77 and day 395 (60 seconds + 5 at 30 = 210 of 240).
- Page opened: abt.org, *Push Comes to Shove* (Lamb's "Bohemia Rag", Haydn's Symphony No. 82; it says nothing about the dance's sections).

Not checked: the rest of the plan again, the content-note pages again; section plans, days, items (none written).

unitplan.py check: 0 failures on s13.md, at 1,599 of 1,600 counted words.

<!-- read-hashes {"unit:dance-grades-9-to-12:13": {"docs/courses/dance-grades-9-to-12/s13.md": "33e856e6da185936"}} -->
