STATUS: FAIL
Line: unit visual-arts-grades-k-to-2 07 (trusted final read)

Read docs/courses/visual-arts-grades-k-to-2/s07.md in full and through plan_facts.py, against the frame's unit 7 row, Seams, Models carried, checks and For the lead, the scope's unit 7 section and course-level checks, days.csv days 101 to 114 (every column), the va-g1-design and va-g1-judge rows with their assumes, and the arts context (APPROACH, STANDARD, lens, UNIT-PLAN, plan-arts.md Settled, AGENTS.md read rules). The plan is sound on the technique (pinch pot in harder steps), the showing (day 111, another class, pointing counts), the Cn10 option, the check-day minutes and the scored-work order (pot made 110, critiqued 110, revised 111, scored 112). One hard fault remains: the frame and days.csv day 103 name a Martinez black-on-black jar, and the plan studies a plate. I could not swap in a jar whose holding museum page I could confirm shows no Avanyu, so the fault needs a change above the unit plan. Verdict: FAIL.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| s07.md:18 (also 24, 86, 123, 125) | FIRM | contradiction with layer above and with own Day list | Frame unit 7 row ("a black-on-black jar by Maria Martinez and Julian Martinez ... the unit plan picks one whose holding museum page shows no Avanyu design") and days.csv day 103 goal ("Study a black-on-black jar") name a jar. The plan studies *Plate with Four-Part Geometric Pattern* (Art Institute of Chicago 104930), and its own Day list row 103 still says "jar". The frame allows a swap only when a rights line fails. | Not fixable in the plan with a checked jar: the Met's Black-on-Black Jar (2016.738.2, Maria and Julian, 1919 to 1920) shows Avanyu; the Hood Museum jar (2005.9, about 1923 to 1925) has page text with no Avanyu, but its design could not be seen; the UMMA, FAMSF and Carlos Museum pages refused automated reads. The plate is the better-checked pick (its open record tags it geometric, quadrant, eating, blackware; no serpent). Change the layer above (below). |
| s07.md:119 | SOFT | safe use, practicality | The pot made on day 110 is revised on day 111, two school days later; air-dry clay or dough will have stiffened. | Add: "Pots are wrapped in a damp cloth or a closed bag at clean-up on day 110." |
| s07.md:106 | SOFT | error register | Letter G holds two errors (pot not linked to a use group; pot with no even wall). | Split into G (not linked to a group) and J (no even wall), and refile the item's wrong answers. |
| s07.md:59 | SOFT | check item | The unseen Re8.1 work is "e.g., a painted wooden bowl or folk scene"; no work is named yet. | Name one public domain or Curio Class work in the section plan. |
| s07.md:88 | SOFT | goal map | Day 105's practice shape is the baseline sort opener, not the pot drill. | "pinch and turn a small ball with feedback on wall thickness". |
| s07.md:93 | SOFT | critique | Day 111 revises the sort sheet "after the critique", but the day 110 critique is about the pot only. | Say the day 110 partner also gives one describe-ask-suggest line on the sort sheet. |
| s07.md:123, 125 | SOFT | family note | "(students 18 or older decide for themselves)" does not fit grade 1. | Drop the parenthesis in both languages. |

Counts: 1 FIRM, 6 SOFT.

For the layer above:
- frame.md, Units table row 7, column "Processes, anchors and works": replace "a black-on-black jar by Maria Martinez and Julian Martinez (San Ildefonso Pueblo, New Mexico, twentieth century; the unit plan picks one whose holding museum page shows no Avanyu design)" with "a black-on-black vessel (a jar or a plate) by Maria Martinez and Julian Martinez (San Ildefonso Pueblo, New Mexico, twentieth century; the unit plan picks one whose holding museum page shows no Avanyu design)". Also change "The Martinez jar:" to "The Martinez vessel:" in the row's last column.
- days.csv day 103, goal: "Study a black-on-black jar by Maria and Julian Martinez" becomes "Study a black-on-black plate by Maria and Julian Martinez". In the note, "picks a Martinez black-on-black jar" becomes "picks a Martinez black-on-black vessel". Then regenerate the Day lists (unit_skeleton.py --day-lists). Change scope-and-sequence.md unit 7 ("the Martinez jar (103)", "the Martinez jar (day 103)") the same way.
- After that, the plan passes as written.

For the layers below: the section plan names the unseen Re8.1 work and the two unseen Re9.1 works; it wraps pots between days 110 and 111; it gives the sort sheet one critique line on day 110.

For the brief: when the frame names an object type (jar, plate, print), the plan keeps that type. If no checked page of that type can be found, it keeps the frame's type, writes "to be named" and puts the swap under "For the layer above". It never studies a different object type while the Day list names the frame's.

Checked:
- Met 42497 *Dish with dragon amid waves*: Ming, Xuande mark and period 1426 to 1435, porcelain with underglaze cobalt blue, accession 1975.99, public domain (Met open API, read today).
- AIC 104930 *Plate with Four-Part Geometric Pattern*: Maria Montoya Martinez and Julian Martinez, c. 1933, earthenware and slip, not public domain, so described and linked is right; tags blackware, geometric, eating (AIC open API, read today; the page itself is 403).
- Met 736324 Black-on-Black Jar (2016.738.2): shows Avanyu (Met text through search); Hood 2005.9 Jar: page text read, design not described.
- Day list matches days.csv; day numbers in prose; days by kind; minutes of days 111, 112, 113 and 114 sum to 40; Cn10 option on days 106 and 112; the clay safe-use days (104, 105, 110, 111); the family note in two languages with the family's yes.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked: none (the FIRM needs the frame and days.csv change above; s07.md not edited).
unitplan.py check: 0 failures on s07.md. Result after fixes: FAIL (the FIRM above the layer is still open).

<!-- read-hashes {"unit:visual-arts-grades-k-to-2:7": {"docs/courses/visual-arts-grades-k-to-2/s07.md": "437813cf08d86fa9"}} -->
