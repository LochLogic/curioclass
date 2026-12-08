STATUS: PASS
Page delta read of key-read fixes, social-studies-grade-3 units 5 to 7, 2026-12-08. No new fault found; no file changed by this read.

## Hunks checked
1. u05-7/cards-days113-116.md:83 (s05-R4 exposure): key line removed; Record now asks only the question; nothing else on the card keys R4. OK.
2. u05-7/d116.md:30 (Look for, s05-P116a/s05-R4): matches P116a answer and steps (sea access | skills | forced movement) and R4; teacher page only; gate word caps pass. OK.
3. u06-4/cards-day134.md:26-32 (s06-P134b, R1, R3): three asks match d134 student page word for word and R1 (who cares, why), R2/R2b (drafted, approved, national plan), R3 (denied vote, citizen); no answer given. OK.
4. u06-4/d134.md:28 (teacher, Revise the records): agrees with the student page and u06-4.md day 134 (15 min, five each). OK.
5. u06-4/d134.md:77-85 (student page labels): one label per box; R3 question now asked, so the folder holds what R3 scores; no answer given. OK.
6. u07-5/d159.md:24 ("card D is made up"): matches packet (only D is made up). OK.
7. u07-5/d159.md:44 (packet E "a real record from our town"): matches packet heading and the "never made up" line. OK.
8. u07-5/key-day159.md:12 (Card notes: Q2 answer, packet E shape): teacher-only key; agrees with s07-Q2 key and s07-Q5b sample. OK.
9. u07-5/key-day159.md:61 (s07-R2 built block): matches items.csv row. OK.
10. u07-5/key-exits-158-160.md:31,34 (s07-E160b, s07-E160c built block): matches items.csv rows; E160b sample passes its one step; E160c key credits route and library records and linking testimony. OK.
11. u07-5/packet-day159.md:14 (Map A, s07-Q2): Maine sentence gone from the child print; Q2 no longer answered on the page. OK.
12. u07-5/packet-day159.md:52-54 (Packet E heading, teacher look-for moved to key): no teacher-only shape line left for children. OK.
13. items.csv s05-S1, S5, S7, S8 steps: each stem now scored only on what it asks; S7 sample passes; d120/packet-day120 carry only ids. OK.
14. items.csv s07-E160b, s07-E160c: see 10; d160 frames ("The stop may have helped because ___", "We need ___ records") still lead to credited answers. OK.
15. items.csv s07-R2: steps and sample agree; s07.md P0a Meets names no nation, consistent. OK.
16. docs/courses/social-studies-grade-3/u07-5.md:30 (E160 key): agrees with E160c row. OK.

## New faults found
None.

## Noted, not new, left alone
- u07-5/opener.md:18 "Route records and library records, not one stop." is narrower than the new E160c key but still a credited answer; not a contradiction.
- u07-5.md:30 gives E160c's wrong letter as M; wrongs.csv gives x (pre-existing).
- s07-Q2 still rests on the unverified Buell crop showing Maine (sources.csv U7B, browser check, as the fix list records).
- s05-R4 "skills" step narrower than days 115-116 (u05 report finding 6, not in the fix list).
- packet-day159.md still mixes teacher lines into the child print (fix list: left alone).

## Checks
printday check: every check item prints on a page of its own day. keypages check: 131 pages, 0 lines. unitplan check: all PASS. gate --course social-studies-grade-3: 0 failing findings, no FAIL-NEW (1 new note line, printday, not blocking).
