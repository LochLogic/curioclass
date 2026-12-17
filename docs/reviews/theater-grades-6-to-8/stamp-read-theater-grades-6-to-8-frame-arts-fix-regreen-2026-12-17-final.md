STATUS: PASS
Line: delta frame:theater-grades-6-to-8
RIPPLE: none

There are four changes:
- The Sensitive ground line now names unit 2 (a killing in each backstory, told not shown, plus Goldoni's sword fight) and unit 10 (the chalk circle plays' poisoning and governor's death, days 147 and 151).
- Foriwa and Stanislavski sources widen to include a reference work's page, per the owner's call.
- In the Heights now reads off-Broadway 2007, Broadway 2008, and Ilbijerri's founding year changes to 1991.
- The calendar note now says grade 6 to 8 electives count as one and that there is no clash.

All facts check, and they agree with s02, s10 and days.csv. No fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| frame.md:336 (unit 11) | SOFT | Ilbijerri's founding date is given as 1990 by Wikipedia, AustLit and ArtsHub, but as 1991 by the company's own About page. 1991 follows the page the frame links to, so it is defensible. | None; could say "formed 1991 (its own page)" |
| frame.md:229-232 | SOFT | The content-note sentence is long, with three works in one clause chain. | Split if touched again |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Goldoni: Beatrice's brother Federigo was killed by Florindo in a duel, told not shown, and Silvio fights Beatrice with swords. Bean: Roscoe Crabbe was killed by Stanley Stubbers. s02:27 carries the same note.
- Li Xingdao: Mrs. Ma poisons her husband. Brecht: Governor Georgi Abashvili is killed in the uprising. s10 and days.csv day 147 give the content note on days 147 and 151.
- In the Heights: off-Broadway 2007 (37 Arts), Broadway March 2008. This matches s05.
- Ilbijerri: 1991 per ilbijerri.com.au/about. Other sources say 1990.
- `frame.py calendar` prints no clash for grades 6 to 8.
Fixed and re-checked: none. sequence.py, unitplan.py and plan.py checks: PASS (not edited).

<!-- read-hashes {"frame:theater-grades-6-to-8": {"docs/courses/theater-grades-6-to-8/frame.md": "b77c0e8039653add"}} -->
<!-- read-kind delta -->
