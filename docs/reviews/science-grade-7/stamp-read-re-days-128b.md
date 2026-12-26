STATUS: PASS
Line: delta day:science-grade-7:128
RIPPLE: none

FIRM: none.

What I checked (the whole of courses/science-grade-7/u05-6/d128.md and key-answer-cards.md):

- **The change.** Only the leans_on line changed. It adds courses/science-grade-7/u05-6/key-answer-cards.md, and that file exists.
- **The cards hold what the page asks for.** There are three sheets with a dashed cut line and five cards: dunes (day 123), orchard problem (day 124), orchard plans (day 125), salmon (day 126) and seedlings and seabirds (day 127). Each card has letters (a) to (e). The page asks for six sets of three sheets, for groups of five, and materials.csv:155 says the same.
- **The cards are right.** I compared all 25 answers with the keys of s05-E1 to s05-E5. The ideas and numbers agree. Card (e) for the salmon paper is marked as spoken, as the page says.
- **The page.** Minutes add to 50. Five turns of two minutes plus three make the 13 minutes. I solved items 1, 2, 4, 5, the slip and the readiness question, and they agree with their keys. The rain garden answer read aloud matches the key of s05-X126.
- **Print.** The student page is 2 sides and the slip is 1. Both print whole.

SOFT, not from this change (both pages are the same as at the last commit):

| file:line | issue | exact fix |
| --- | --- | --- |
| courses/science-grade-7/u06-1/d129.md:35 | chk.py and lesson.check_day report 2 failures on day 128: its "Tomorrow" sends errors D and E to day 129, which never names them. Day 129 does read the slip's answer aloud and does look for the idea behind D, so the teaching is there. kit21 shows 0 failures. | `Look for a student who writes that one hedge can never matter (unit 5 error D), or who still agrees with the sign (unit 5 error E), and add that name to your small group.` |

<!-- read-kind delta -->
<!-- read-hashes {"day:science-grade-7:128": {"courses/science-grade-7/u05-6/d128.md": "2ca474cb8669acfa"}} -->
