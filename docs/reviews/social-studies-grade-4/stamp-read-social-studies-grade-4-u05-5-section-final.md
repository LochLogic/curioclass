STATUS: PASS
Line: section social-studies-grade-4 5.5 (trusted final read)

Read in full: the section plan docs/courses/social-studies-grade-4/u05-5.md and its 17 pieces in courses/social-studies-grade-4/u05-5/ (opener, living-peoples, teacher-key, cards-095 to 097, practice-095 to 097, exit-095 to 097, the sources files, and the exit-096 and exit-097 stimuli). I judged them against s05.md, days.csv rows 95 to 97, the items.csv rows for X95 to P97, the scope, frame, DEFAULTS, UNIT-PLAN and the lens. The following agree with the layers above: the exits E95a/b, E96 (the held Cuba record) and E97; the Q2 Alaska and Puerto Rico share with 5.1; the minutes (40 each day); and the sensitivity controls. Those controls cover the overthrow named plainly with Queen Liliuokalani, the Tlingit named as a specific people, Alaska Native peoples shown as many peoples, present-tense community cards, and no ancestry questions. Facts checked: 1867 purchase, Tlingit protest, the 1893 overthrow backed by United States forces, 1898 annexation, Spain giving up its claim to Cuba and Congress rejecting annexation, and the 1898 cession of Puerto Rico. Found: one FIRM, the same day 102 marking-time contradiction in the opener. It is fixed.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-4/u05-5/opener.md:39 | FIRM | contradicts layer above | "Day 102 marking takes about sixty minutes for thirty", but s05.md field 7 and days.csv say four minutes a child, 120 for thirty. | Replaced with "Day 102 marking takes about four minutes per child, 120 minutes for thirty, untested." (done) |
| docs/courses/social-studies-grade-4/u05-5.md:77 | SOFT | stale line | "Reserve ... E96 Queen detail": E96 is now the Cuba record and holds no Queen detail. | Cut "and E96 Queen detail". |
| docs/courses/social-studies-grade-4/u05-5.md:60 | SOFT | routing | "E95 paper; B/T to 96" leaves out A, which is X95-1's predicted wrong answer. | "E95 paper; A/B/T to 96." |
| courses/social-studies-grade-4/u05-5/teacher-key.md:67 | SOFT | error letter | The P96-4 wrong "Both were one event in 1893" is filed under F, which the register defines as Texas independence, annexation and war. F97-5 and F97-6 are filed the same way. | Item-row change, listed for the layer above. |
| courses/social-studies-grade-4/u05-5/exit-097-stimulus.md:12 | SOFT | weak exit | The community card prints X97-2's answer. The item is an extraction by the unit plan's design. | None needed. |
| courses/social-studies-grade-4/u05-5/cards-096.md:10 | SOFT | piece thin | The card does not name Hui Aloha Aina, which P96-2's look-for asks for. The d096 student page carries the name, so no score changes. | Add "Hui Aloha Aina" to the Silva sentence. |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: wrongs.csv rows for s05-P96-4 and s05-F97-5/6 file a general sequence error under F (Texas-specific). Refile them under a sequence letter, or add one to the register.
For the layers below: none

Checked:
- The plan against s05.md and days.csv.
- Key blocks against items.csv; each exit for one ask, give-aways and fair keys.
- Card facts and sources, sensitivity and the opener.
- unitplan.py (u05-5 PASS), plan.py (no FAIL naming 5.5), printday.py, keypages.py, gate.py.

Not checked: day files, except d096 opened to confirm the P96-2 card text. I did not read the progression rows in depth.

The read found 1 FIRM. Fixed and re-checked:
1. u05-5/opener.md: the day 102 marking time now reads four minutes a child, 120 for thirty.

Checks: unitplan.py PASS for u05-5.md. plan.py: no failing line names 5.5. printday.py and keypages.py: no FAIL. gate.py: 0 new failing findings, no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:5.5": {"courses/social-studies-grade-4/u05-5/cards-095.md": "abdbf730dfd6b483", "courses/social-studies-grade-4/u05-5/cards-096.md": "13359e97c8b7d625", "courses/social-studies-grade-4/u05-5/cards-097.md": "efcedb111939f443", "courses/social-studies-grade-4/u05-5/exit-095-sources.md": "aa87a65ac53e8103", "courses/social-studies-grade-4/u05-5/exit-095.md": "46df07b3a41908d4", "courses/social-studies-grade-4/u05-5/exit-096-sources.md": "46145b08ab663e63", "courses/social-studies-grade-4/u05-5/exit-096-stimulus.md": "eca264401b2c8c04", "courses/social-studies-grade-4/u05-5/exit-096.md": "21cd7cb056b3d66a", "courses/social-studies-grade-4/u05-5/exit-097-sources.md": "7a827905300725e1", "courses/social-studies-grade-4/u05-5/exit-097-stimulus.md": "cae7dbad38be2903", "courses/social-studies-grade-4/u05-5/exit-097.md": "0afb3b89f5e0c393", "courses/social-studies-grade-4/u05-5/living-peoples.md": "02b2392c20cdbe96", "courses/social-studies-grade-4/u05-5/opener.md": "1fc9440646f0f275", "courses/social-studies-grade-4/u05-5/practice-095.md": "40c4a72be6e69537", "courses/social-studies-grade-4/u05-5/practice-096.md": "61ed47dcc9212893", "courses/social-studies-grade-4/u05-5/practice-097.md": "1907e73cfef819c8", "courses/social-studies-grade-4/u05-5/teacher-key.md": "dd3ae598b9dbe82a", "docs/courses/social-studies-grade-4/u05-5.md": "0a530985898bac13"}} -->
