STATUS: PASS
Line: section english-language-arts-grade-3 2.2

I read the section plan u02-2.md (fields 1 to 5 and 7 to 11; the day blocks in field 6 are the older day drafts and were not judged) and all pieces in u02-2/: opener, cards-exits-43-47, verb-cards, three-time-line, word-check-day-45 and item-sheets-day-46. I checked them against s02, the days.csv rows 43 to 47, the items, wrongs, handbacks and materials rows, the texts g3-u2-01, -03, -04 and -05, and the PR #1779 hunks. The section's own files had four content faults (Latona length, error examples that did not match the day 46 items, an unsupported 0/1/2 scale, a wrong recording-day claim), all fixed in place. One FIRM remains in data (items.csv s02-A5 key), so the read stays FAIL until the lead fixes that row.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| items.csv s02-A5 (answer and samples) | FIRM | content/key | The key retells an event the text never has: "She finds another stream and drinks." Latona at the Pool ends with the workers as frogs. | Data fix below (lead). |
| u02-2.md field 3 (46A) and field 9 | FIRM | content | Latona Part 1 is 405 words, not "about 360". | Changed to "about 400 words, 3 to 4 minutes" and "about 400 words". Fixed. |
| u02-2.md field 4 row A | FIRM | content | "the lines name a pool and a hidden frog" is not what item A4 tests. | Right: the sentence shows the workers refusing or spoiling the water. Fixed. |
| u02-2.md field 4 row C | FIRM | content | "Right: moonlight on the water" does not match A7 (silver crown of rain). | Right: bright raindrops on its head look like a crown. Fixed. |
| u02-2.md field 4 row D | FIRM | content | Example "Parched means angry" does not match 46C (A11 tests fouled; wrongs row is "Fouled means cooled"). | Replaced with the fouled example. Fixed. |
| u02-2.md fields 2 and 3 | FIRM | other | "0, 1 or 2 on the s02 keys": no such scale exists; the s02 keys are Meets / Not yet and the items record shown, shown with help, not yet seen. This also contradicted the opener. | Changed to that scale in both places. Fixed. |
| u02-2.md field 11 | FIRM | other | "poem recorded on days 50 and 51" contradicts s02 (windows on days 49 and 50; day 51 is the check). | Changed to "recorded on days 49 and 50 and checked on day 51". Fixed. |
| u02-2.md field 1 | FIRM | other | RL.3.3 (day 47 code) appeared nowhere in field 1. | Added a one-line RL.3.3 note in Connections. Fixed. |
| opener.md errors list | SOFT | other | Errors B to G, which day 47 repairs, were missing. | Added B to G lines. Done. |
| item-sheets-day-46.md 46B | SOFT | other | The teacher note "Each question below starts..." sits inside the child's sheet text. | Not changed; print only the poem and questions. |
| word-check-day-45.md | SOFT | timing | 30 s a child for three endings and two sentences, changes included, is tight; plan already allows extra time. | None. |
| items.csv s02-P47-7v2 (steps) | SOFT | content | "his words about bravery": Ranna says no such words (he thanks the frogs). | Data fix below. |

Counts: 8 FIRM (7 fixed here, 1 in data), 3 SOFT (+1 fixed).
Items whose printed task or key changed: none
Data fixes for the lead (all now done, see the re-check paragraph; the three below are resolved):
- items.csv s02-A5: change answer to "Latona, thirsty, asks the workers for water. They refuse and muddy the pool. She turns them into frogs. The frogs can only croak." Change the samples first entry the same way (drop "She drinks at a stream.").
- items.csv s02-P47-7v2 steps: "his words about bravery" to "his words of thanks".
- wrongs.csv s02-X46 and s02-X43b use error "x" (register X means a note in the wrong category). Suggest A (a claim the card does not make) for both, or add a register letter.
For the layer above: s02 L.3.4a row (day 46, line 172) says "Explain parched using the myth's sentence clue... Not yet: angry (D)". Items A11 and sheet 46C test fouled ("Fouled means cooled"). Change the row to fouled (Meets: made dirty; the next sentence says the water was no longer clean), or change A11.
For the layers below: field 6 day blocks (copies of the old day drafts) have engine faults for the rewrite, e.g. day 43 Partners (7 min) holds a 10-minute foundations routine plus three one-minute reads; day 45 On your own (30 min) holds a 10-minute fluency group and 30 turns of 30 s; stray "error x" on day 47.
Checked / not checked:
- Checked: plan vs s02, days.csv, items, wrongs, handbacks, materials; the 4 texts; all pieces; PR #1779 hunks (only P47-7v2 "Ranna blinked" touches this section; it now matches the text).
- Not checked: day files and plan field 6 day blocks; art; blind keys.
The read found 8 FIRM. Fixed and re-checked: (1) Latona length, (2) error rows A, C, D, (3) scale in fields 2 and 3, (4) recording days, (5) RL.3.3 in field 1, (6) opener B to G; (7) after the data pass, s02-A5 key against g3-u2-05, s02-P47-7v2 against g3-u2-04, the two register changes and d047 and u02-2.md line 158.
Checks after fixes: clean (daycheck 0 FAIL lines for the unit, unitplan check 39 PASS 0 FAIL, re-run 2026-12-20)

Finding status after the data pass: every finding above is resolved. The seven FIRM fixed in my files stand. The one FIRM in data (items.csv s02-A5 key) is now resolved. SOFT: opener B to G added (done); item-sheets-day-46 teacher note inside the child's sheet (open, no change; print only the poem and questions); word-check-day-45 timing (open, tight but allowed); s02-P47-7v2 "words about bravery" (resolved); register x on s02-X46 and s02-X43b (resolved). Still open, and not mine to edit: the s02.md L.3.4a row (day 46, line 172) names parched and "Not yet: angry (D)" while items A11 and sheet 46C test fouled ("Fouled means cooled"). Layer above; the lead changes the row to fouled or changes A11. The field 6 day-block engine notes for the layers below are unchanged.

Re-check after the data pass (2026-12-20)
The data-fix log has four entries that touch this section. (14) s02-A5 answer and samples[0] now read "Latona, thirsty, asks the workers for water. They refuse and muddy the pool. She turns them into frogs. The frogs can only croak." I checked it against g3-u2-05 Part 1, which ends with the workers turned into croaking frogs; it matches, and the steps (four sentences, order, refusal, muddy pool, change into frogs) fit. d046 and the 46A sheet print A5 by [[token]] and u02-2.md names only the id, so no page carries the old key. (15) s02-P47-7v2 steps now say "his words of thanks ("I'll always remember who showed me")"; the line is in g3-u2-04 at the end, spoken by Ranna to the frogs, so the claim is true. The wrongs rows s02-X46 ("empty") and s02-X43b ("The friend is telling it.") moved from register x to A, with notes that fit (a claim the card does not make; the friend named as the teller). d047.md line 24 and u02-2.md line 158 now read "error E (...) and error A" and agree with the data and with d046 line 63. No other log entry touches days 43 to 47, their items, texts or materials. The earlier open data FIRM (A5) and the two data suggestions are resolved. Items whose printed task or key changed in data: s02-A5 (key), s02-P47-7v2 (steps). Both match their text. daycheck u02-2 and unitplan are clean.

<!-- read-hashes {"section:english-language-arts-grade-3:2.2": {"courses/english-language-arts-grade-3/u02-2/cards-exits-43-47.md": "d722660b8bbe6464", "courses/english-language-arts-grade-3/u02-2/item-sheets-day-46.md": "547be7985bd306c5", "courses/english-language-arts-grade-3/u02-2/opener.md": "7adcc22a4300a52e", "courses/english-language-arts-grade-3/u02-2/three-time-line.md": "e45c2cc0b16f57a4", "courses/english-language-arts-grade-3/u02-2/verb-cards.md": "2741febc9af038d8", "courses/english-language-arts-grade-3/u02-2/word-check-day-45.md": "b3d7e9296a36ebaf", "docs/courses/english-language-arts-grade-3/u02-2.md": "fdb51804a04ab36c"}} -->
