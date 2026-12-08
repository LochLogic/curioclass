STATUS: PASS
Line: section social-studies-grade-2 2.3 (trusted final read)

Read the section plan docs/courses/social-studies-grade-2/u02-3.md in full and all seven pieces in courses/social-studies-grade-2/u02-3/ (blank-then-and-now-chart, cards-exits-24-25, cards-harbor-street, cards-pine-cove, cards-repairs-25, key-exits-24-25, opener). The Aletsch sheet, a 2.1 piece used on day 24, was read with 2.1. I judged them against s02.md, the days.csv rows for days 24 and 25, and the items.csv rows s02-X24 to X25h and P24 and P25. As found, the read had five FIRMs. Field 3 disagreed with the item rows. The plan described Pine Cove as a different story from its card. A teaching line previewed the day 28 tram answer. An error row quoted a 1905 date that no card prints. The day 25 exit card never asked X25h. Supported-work globe timing is shared with 2.1. All are fixed in the section's files.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-3.md:26-27, 62-64, 74-76 | FIRM | plan contradicts data | Field 3 listed X24 to X24e, leaving out X24f. For day 25 it printed X25b as a paper box mark, while the data has it spoken. Its X25d ("What kinds of change...") is not the data's ask ("Which change on the diagram is physical?"). It left out X25g and X25h. | Field 3 now quotes X24 to X24f and X25 to X25h with the data's stems and answers, and says "the six share the seven asks, each ask put to at least one child". The day 24 and day 25 exit and evidence lines are aligned. Day 25's exit is X25 only. |
| u02-3/cards-exits-24-25.md:24 | FIRM | spoken ask never asked | X25h (Harbor Street) is in the data and the key but was not on the card. | Added "Say one thing that changed on Harbor Street between the two dates." to the day 25 spoken list. |
| u02-3.md:59; u02-3/opener.md:12 | FIRM | plan contradicts piece and data | The plan called Pine Cove "a lake that shrank in a dry spell". The card and P24-3 show a cove whose beach grew wider when storms carried sand in. | Changed to "an invented cove, Pine Cove (dated 1985 and 2010, a beach that grew wider when storms carried sand in)". "shows a lake and a shore" became "a beach and a shore". The opener now says "invented cove". |
| u02-3.md:37 | FIRM | gives an assessment answer away (rule 4) | The day 24 G right example said "the street's shops and trams are cultural". The tram is Change Pair B's day 28 change, and E21 asks whether the tram is cultural. | Changed to "a street's buildings and buses are cultural". |
| u02-3.md:39 (and u02-4.md:40) | FIRM | wrong content | The N row's right example said "Read the date: this is 1905". The Brattleboro photograph is not printed. Day 25 uses invented Harbor Street, dated 1925. | Changed to "That old street picture shows the town today" and "this is 1925". |
| u02-3.md:60, 72 | FIRM (shared with 2.1) | cannot run in its minutes | The supported-work globe routine was four places per hearing (see 2.1). | Changed to "The day's six at the globe (about 2 minutes) and five globe turns (about 10 minutes; record sheet)". |
| items X25h | SOFT | rule 4 | X25h asks about Harbor Street, the taught pair, not a new case. | Listed for the layer above. |
| u02-3.md:13, 70 | SOFT | sources | The Swiss bulletin is cited as page 10 here and as section 2 in s02.md. | Cite one form in both. |
| u02-3/cards-harbor-street.md:10 | SOFT | marking | The dates are printed and the street is invented, but the card heading does not say "invented for practice" on the card face. | Add the line to each card. |
| u02-3.md:104 | SOFT | stale | "Still to make" lists pieces that now exist. | Trim to what is still missing. |

Counts: 6 FIRM, 4 SOFT. Five of the FIRMs are this section's own; the globe-timing FIRM is shared with 2.1.

Items whose printed task or key changed: none. X25h was added to the card word for word from its row.
For the layer above:
- s02.md field 5, days 24 and 25: the dates (1995 and 2025), "circle the date with more trees", "box a continuity" and the "people planted trees" cause differ from items X24 to X25h, which use 2015, "circle one thing that changed", a spoken continuity and a "wetter years" cause. Bring the unit plan in line with the rows, or the rows with the unit plan.
- items.csv s02-X25h reuses the taught Harbor Street pair. Make it a practice row, or ask about a new street.
- Days 24 and 25 run Harbor Street (invented, North America) in place of Main Street, Brattleboro. s02.md field 5 and the days.csv day 25 note still name Main Street.
For the layers below: the day 25 page should carry X25b to X25h as spoken asks shared among the six, with X25h on the card. The days 24 and 25 pages should use the five-turns-a-day globe routine.

Checked:
- days 24 and 25: kinds, codes, errors F, G, H and N
- Change Pair A cards against their items and key, kept apart from the Aletsch, Pine Cove and Harbor Street teaching cases and from Change Pair B
- minutes: 40 and 40
- Aletsch dates and credit
- sensitivity: no alarm, no ranking of cultures, no family questions, bilingual signs shown neutrally
Not checked: day files.

The read found 6 FIRM. Fixed and re-checked:
1. u02-3.md field 3 and the day 24 and day 25 rows: aligned to X24 to X24f and X25 to X25h.
2. cards-exits-24-25.md: X25h ask added.
3. u02-3.md day 24 and opener.md: Pine Cove matches its card.
4. u02-3.md G row: "trams" removed.
5. u02-3.md N row, and the same row in u02-4.md: 1905 corrected to 1925.
6. u02-3.md days 24 and 25 supported work: five 2-minute globe turns.
Checks: unitplan.py PASS for u02-3.md. plan.py: only the course-wide shape-note lines for days 24 and 25, which are in the baseline. keypages.py check: 0 lines. printday.py check: OK. gate.py: 0 failing findings against the baseline and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:2.3": {"courses/social-studies-grade-2/u02-3/blank-then-and-now-chart.md": "7a4efa99de5c80fc", "courses/social-studies-grade-2/u02-3/cards-exits-24-25.md": "e647816e91165d7e", "courses/social-studies-grade-2/u02-3/cards-harbor-street.md": "36b1b3ad27f14957", "courses/social-studies-grade-2/u02-3/cards-pine-cove.md": "5b810337186e3ef8", "courses/social-studies-grade-2/u02-3/cards-repairs-25.md": "a689e3d4ef4579d7", "courses/social-studies-grade-2/u02-3/key-exits-24-25.md": "e23e2c030b1103d0", "courses/social-studies-grade-2/u02-3/opener.md": "088eb8c7663ec22b", "docs/courses/social-studies-grade-2/u02-3.md": "5fffc3bdfb704802"}} -->
