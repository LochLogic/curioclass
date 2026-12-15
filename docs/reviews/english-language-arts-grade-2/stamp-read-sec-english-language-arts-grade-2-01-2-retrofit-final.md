STATUS: PASS
Line: section english-language-arts-grade-2 1.2

Section 1.2 finishes the school story, runs the day 11 check and a day 12 respond. Engines (text overrides on days 7 and 9, text default on 8 and 10, check on 11, respond on 12) are present in substance and hand-offs are two-sided. Keys in s01-X7 to X12 and the dictation words are right. No FIRM; the minute split on day 11 differs from the unit plan but matches days.csv check_min, so it goes to the layer above.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/english-language-arts-grade-2/u01-2/d011.md:30 | SOFT | other | Topic minutes 5+6/28/21 differ from unit plan and opener 1.2 (12/28/20); days.csv check_min matches the day | Owner aligns s01.md (layer above) |
| courses/english-language-arts-grade-2/u01-2/day-11-new-event-card.md:14 | SOFT | content | Asks "Mira ___ because ___" for an event where the text gives no Mira response | Ask "Mira felt ___ . The text says ___ ." |
| courses/english-language-arts-grade-2/u01-2/d011.md:62 | SOFT | ladder | Foundations Together 15 min leaves Teach+Together under 30 percent, within 5 points | Move 3 minutes from On your own to Together |
| courses/english-language-arts-grade-2/u01-2/d012.md | SOFT | one-adult | Fresh retry has the teacher read three passages twice in 12 minutes, about 4 minutes left for writing | Read each once, then reread only the one chosen |

## Counts
FIRM 0 (all fixed), SOFT 4.

## Retrofit verdict per day
- Day 7: text; foundations; better than a plain lesson. Picture-adds claim shown by each child.
- Day 8: text; foundations; better than a plain lesson. Two events, two responses, each written alone.
- Day 9: text; foundations; better than a plain lesson. Linking comments rehearsed then recorded.
- Day 10: text; foundations; better than a plain lesson. Fluency reread with partner check; exit peer-checked, teacher cannot hear 30.
- Day 11: check; foundations; same than a plain lesson. A check day: written response collected.
- Day 12: respond; foundations; same than a plain lesson. Groups from day 11 errors; retry is tight.

## Items whose printed task or key changed
- none

## Data fixes for the lead
- none

## For the layer above
- s01.md assessment timing for day 11 (12/28/20) differs from days.csv check_min and day 11 (11/28/21): owner picks one.

## For the layers below
- Section 1.3: day 13 receives day 12's lowest readers for the first rotation group.

## Checked / not checked
Checked: section plan fields and day-by-day lines, every piece in the folder, every day file against ENGINES.md (engine parts, floors, Show: list, I1 to I4, one-adult arithmetic), LESSON-DAY.md, the unit plan s01.md rows for these days, items.csv exits and keys, days.csv rows, and the texts cited (g2-u1-01, 02, 03, cr and pp readers). Not checked: docs/reviews/, earlier reports, project files, git history (by rule); other sections' days; audio or staged photographs, which do not exist yet.

The read found 0 FIRM. Fixed and re-checked: none needed.

## Checks after fixes
After fixes: dayshape.py report --course english-language-arts-grade-2 --verbose and --plans --verbose: no line for this section (PASS). lesson.py check: every day of this section 0 failure(s), notes only (info). All PASS.

<!-- read-hashes {"section:english-language-arts-grade-2:1.2": {"courses/english-language-arts-grade-2/u01-2/cards-exits-7-12.md": "f730ec87fd8d0fef", "courses/english-language-arts-grade-2/u01-2/cycle-2-written-check.md": "63324dfc7611056c", "courses/english-language-arts-grade-2/u01-2/day-11-new-event-card.md": "8bed2d79b4d5395e", "courses/english-language-arts-grade-2/u01-2/day-12-group-record.md": "d86028a1980134d3", "courses/english-language-arts-grade-2/u01-2/link-card-day-9.md": "4caff0f64759a286", "courses/english-language-arts-grade-2/u01-2/opener.md": "2bee3fe342b74dd4", "courses/english-language-arts-grade-2/u01-2/picture-card-day-7.md": "8ec816317109dc21", "docs/courses/english-language-arts-grade-2/u01-2.md": "e333c44421d57dd7"}} -->
