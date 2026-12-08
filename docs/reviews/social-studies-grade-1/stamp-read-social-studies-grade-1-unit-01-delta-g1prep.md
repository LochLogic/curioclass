STATUS: PASS
RIPPLE: none

The own diff only names the one-ask data items under rows 4 and 5 of the end-of-unit table (docs/courses/social-studies-grade-1/s01.md:68-69). Every id it cites (s01-E4, E4b, E4c, E5, E6, E6b, E6c, E7, E7b, E7c) exists in items.csv on day 9, and each label matches its item's ask (E6 worker adds, E6b volunteers add, E6c why they matter, E7 shared task, E7b who assigns and checks, E7c what each volunteer does). Row text, look-fors and errors are unchanged. The parent diff for this node is empty; the days.csv day 9 cells now cite E4b, E4c and E7b, all consistent with these rows. The prep worker's note held: items.csv s01-E1, s01-E2, wrongs.csv and courses/social-studies-grade-1/u01-3/cards-day9-check.md and d009.md all use the school field day, while s01.md rows 1 and 2 said music show. The items are right, so s01.md was brought to match (below). Nothing below needs a look.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-1/s01.md:65-66 | FIRM | Rows 1 and 2 used a school music show (instruments, players, "Is the show fun?") while items.csv s01-E1/E2, wrongs.csv and the day 9 cards use the school field day: the unit plan contradicted its own items. | Copy fix to field day, fixed. |

For the lower layers: s01.md:57 says item 2 uses "four question cards read aloud"; cards-day9-check.md lists three question cards (cones, starting flag, finish ribbon). Listed, not failed.

Fixed and re-checked
- s01.md:65 row 1 question now "How can a group make a school field day work well?", matching s01-E1.
- s01.md:66 row 2 now "For that field day question", Meets example "Who sets out the cones? ... setter's job; role. How do racers know when to start? ... the starting signal; rule.", error "Is field day fun? Do I like it?" (G), matching s01-E2 and wrongs.csv. Re-checked: no "music" or "instrument" left in s01.md.
<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-1:1": {"docs/courses/social-studies-grade-1/s01.md": "29e0ff74229547c8"}} -->
