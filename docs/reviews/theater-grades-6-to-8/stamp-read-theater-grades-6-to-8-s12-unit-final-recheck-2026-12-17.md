STATUS: PASS
Line: unit theater-grades-6-to-8 12 (trusted final re-check of the fixed text)

The first reader's fixes replaced Britannica and home-page links with item pages: the Harvard Gazette 2003 article on Boal (with an NYU Hemispheric Institute record kept for the teacher), Stellenbosch University's ESAT entry for *Woza Albert!*, and the Autry's 32nd Festival of New Plays page. The festival entry carries "As of December 2026". The fixes also moved the "no student plays police" and "no Native stories" lines into Sensitive ground, which still holds both. They dropped `venue-plan`/`cue-sheet` from Carried, which matches the frame's model list for unit 12 (day 186 still retrieves unit 11's plan and cues through th-g8-design). They split the error letters into A to H with the items re-lettered, made the Meets sample neutral to the unseen description, rewrote the day 190 response time to 40 minutes, and listed the acting days with the frame's safe-use lines. The facts check out on the web, and the Cn10 task keeps its invented-town option marked the same. Verdict: PASS.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/theater-grades-6-to-8/s12.md:22 | SOFT | Stray punctuation after the Harvard link: "`...oppressed`,;" | Delete the comma: "`...oppressed`; teacher reference" |
| docs/courses/theater-grades-6-to-8/s12.md:22 | SOFT | The Harvard Gazette article describes spect-actors and Theatre of the Oppressed but never uses the words "forum theater" | Fine for the claim made; the NYU record covers forum theater for the teacher |
| docs/courses/theater-grades-6-to-8/s12.md:24 | SOFT | The festival page is a "browser check" (automated read refused). The search confirms the two readings and the playwrights, but its snippets give no year | The lead opens the page in Chrome at grade close |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the layers below: none
Checked:
- Harvard Gazette, "Augusto Boal's 'Theatre of the Oppressed'", 11 December 2003 (fetched).
- ESAT Woza Albert!: opened 25 March 1981 at the Market Theatre, Johannesburg, directed by Barney Simon, devised by Percy Mtwa and Mbongeni Ngema (fetched).
- Autry 32nd Festival of New Plays: staged readings of Smoke by Drew Woodson and Medea's Masquerade by Frances Koncan (search; the 31st festival was July 2025, so the 32nd in 2026 is consistent).
- Carried list against the frame's models table (unit 12: group-agreements, rehearsal-log, critique-protocol, two-ties).
- Response arithmetic 3+3+25+5+4 = 40; showing 39 minutes, as days.csv.
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:theater-grades-6-to-8:12": {"docs/courses/theater-grades-6-to-8/s12.md": "103d6c9ac320e044"}} -->
