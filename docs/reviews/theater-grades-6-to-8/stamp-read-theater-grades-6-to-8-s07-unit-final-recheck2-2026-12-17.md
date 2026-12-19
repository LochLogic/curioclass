STATUS: PASS
Line: unit theater-grades-6-to-8 07 (trusted final re-check of the fixed text)

The first reader's fix (drift 18 percent, so read in full) names the hook print as Utagawa Kunisada's 1858 kabuki theater interior (Wellcome Collection, Public Domain Mark) instead of an unverified Met object. It also names Devlin's *The Lehman Trilogy* set with a dated living status, gives each end-of-unit wrong answer its own error letter (A to H, with new rows D to H), and rewrites the scoring guide so each line is tied to one id. It moves the baseline to day 105 and the portfolio to day 108, matching days.csv, and rebuilds the day 112 response budget (3+3+4+26+4 = 40) and the day-by-day safe use. Full read against the frame row, the scope's unit 7 block and days.csv rows 99 to 112: the kinds (5/2/4/2/1), ids, assessed days, retrieval on day 100, the showing, the works and the controls all agree. Day 110 adds up to 39 minutes and day 111 to 40. No hard fault remains. Verdict: PASS.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| s07.md:11, :120-121 | SOFT | The frame and day 99 ask the sensitivity agent to read a Japanese arts council's kabuki page as well as UNESCO's. The unit plan's sources and teaching moves name only UNESCO and museum pages. This is a process step, not a unit fault. | Optionally add the Japan Arts Council kabuki page to the Sources line when the Devlin and kabuki cards are made. |
| s07.md:68 | SOFT | Scoring guide line (4) marks cue timing in the live scene under TH:Pr5.1.7b, but the day 110 item for that id is the kept cue sheet only. | Optionally say in the item that the live run confirms the cue sheet, or fold (4) into (2). |
| s07.md:120 | SOFT | The cited esdevlin.com work page is images only. The production facts rest on the National Theatre page (403 to automated fetch) and reviews. | None needed. The facts are verified below. Keep the NT page as a browser check. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the layers below: none
Checked:
- Wellcome item nkm79563: "Interior of a Kabuki theatre while a performance is in progress", Utagawa Kunisada (Kunisada I), Edo 1858, colour woodcut, Public Domain Mark. The page describes the raised passage through the audience (the hanamichi). Fits the frame's "nineteenth-century woodblock print".
- *The Lehman Trilogy*: National Theatre (Lyttelton) 2018, directed by Sam Mendes, Es Devlin's revolving glass box set (reviews; Cooper Hewitt Devlin exhibition page).
- Es Devlin is living and working. The Design Museum retrospective "Es Devlin: Other Worlds" runs from 2 October 2026 to 4 April 2027 (one listing gives 11 April), so "to April 2027" holds.
- Day list matches days.csv. Day numbers in prose match. Nothing is assessed before it is taught. Kept work is made on days 101, 104, 105 and 108, after the day 107 critique.
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:theater-grades-6-to-8:7": {"docs/courses/theater-grades-6-to-8/s07.md": "a37cb2b7098baf04"}} -->
