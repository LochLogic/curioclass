STATUS: FAIL
Line: scope media-arts-grades-9-to-12 (trusted final read, align up)

The trusted final read of the text the contributor passed (docs/reviews/media-arts-grades-9-to-12/stamp-read-fix456-media-arts-grades-9-to-12.md) found 4 FIRM. The fixes were made in the scope's home in the same change and are re-checked in media-arts-grades-9-to-12-scope-final-recheck.md. The full read follows.


I read the whole scope-and-sequence.md (392 lines) and every one of the 640 rows of days.csv (goal, note, codes, skills, retrieves). I checked them against the frame (in full), the course's rows in frames.csv and course-list.csv, the 28 progression rows for grade:9|10|11|12&strand:ma, and the brief's context documents: the arts lens, the STANDARD levels rule, the APPROACH sections the brief names and the AGENTS read rules. The two files match the frame on units, spans, weeks, short-path counts, course-level checks, owned ids and safety controls. The read found 4 FIRM faults:
- The fold-in lists in the scope did not match days.csv.
- The Cn10 own-life option was missing in units 5 and 15.
- MA:Pr6.1.Ib, IIb and IIIb were assessed but never taught on an Understanding day.
- Two studied works with killings had no family content note, which APPROACH "Sensitive ground" requires.
All four are fixed in the scope's home, and the re-runs of sequence.py and the gate show 0 failing lines. Verdict: PASS.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| scope-and-sequence.md:378-379; days.csv days 267, 274, 427, 434 | FIRM | scope and days.csv contradict | The scope lists ten fold-in days a level, and its own paragraph names 274 and 434 as fold-ins, but the Level 2 and Level 3 lists leave them out. days.csv marks 11 fold-in days in each of those levels (267 and 274; 427 and 434), so the "ten a level, 150 days" claim was false | Removed the fold-in sentence from the notes of days 267 and 427. The scope lists now read 252, 274, 281 (Level 2) and 412, 434, 441 (Level 3) |
| days.csv days 123, 155 (unit 5); 443, 475 (unit 15) | FIRM | Cn10 own-life option | The frame ("Every task that ties media to a student's own life ... units 2, 5, 7, 10, 12, 15 and 18"), APPROACH "Ties to the student's own life" and the lens's cross-arts error all require an invented or public option. Units 2, 7, 10, 12, 16 and 18 carry it; units 5 and 15 (MA:Cn10.1.Ia/Ib, MA:Cn10.1.IIIa/IIIb) had none | Appended "Every personal-tie choice has an invented or public option marked the same." to the notes of days 123, 155, 443 and 475 |
| days.csv days 131, 291, 451 | FIRM | assessed before taught (ladder gap) | MA:Pr6.1.Ib, MA:Pr6.1.IIb and MA:Pr6.1.IIIb (judge the showing, act on an improvement, weigh the effects) are scored on days 154/155, 315 and 475. Before this fix they first appeared on Application days (151, 311, 471), and no day taught them | Days 131, 291 and 451 (Understanding) now end with a "then how a showing / premiere / results are judged ... and effects weighed" step, and their codes add MA:Pr6.1.Ib, MA:Pr6.1.IIb and MA:Pr6.1.IIIb |
| days.csv days 174, 239 | FIRM | sensitive ground | APPROACH "Sensitive ground", "Content notes to families": a work whose subject includes a killing gets a content note even when it is only described. Nostalgia for the Light (the dictatorship's disappeared) and the Odessa steps sequence (soldiers firing on a crowd) had none; sibling 9 to 12 arts courses carry the note in days.csv | Appended to each note: "A content note goes to students and families before ... (... ; APPROACH \"Sensitive ground\")." |
| days.csv day 335 note | SOFT | copy slip | "Practice of the two sense days just taught" on a systems drill after systems days | Read "the two systems days" (left for the unit plan) |
| days.csv day 352 note | SOFT | copy slip | "on a different case card", but the goal is a route map for a studied work | Unit plan to align |
| days.csv days 493, 527, 575, 612 notes | SOFT | template wording | Level 4 work is solo, but the notes say "each team walks the teacher through its record" | Read "each student" |
| days.csv day 449 note | SOFT | wording | The note says "while" twice | Unit plan |
| scope-and-sequence.md:30 | SOFT | retrieval | Unit 4 retrieves ma-g9-ideas and ma-g8-make, not ma-g8-judge, which its judge row assumes. The frame's retrieval line allows this | None needed |
| scope-and-sequence.md:302 | SOFT | wording | "Level 4 from unit 17's works" draws the mid-year brief from the unit just ended, against the paragraph's own "not rerun" logic. No item is rerun | None needed |

Counts: 4 FIRM, 6 SOFT.

For the layer above: none.

For the layers below:
- Unit plans 4 and 14: decide whether La Ciénaga (drinking) and Atlantics (deaths at sea) need a family content note under APPROACH.
- Unit plan 2: Salgado's living status. The frame leaves it to the unit plan to record whether he is living; he is reported to have died in 2025, so check his holder's page.
- Unit plan 12: day 335's note text.
- Unit plan 17 and the teacher pages for Level 4 (unit plans 16 to 19): change the "team" wording in Level 4 checkpoint notes to "student".
- Every unit plan: health's "If a student tells you something" steps go on the teacher pages.

Checked:
- **Arithmetic.**
  - 19 units, with 154 unit days and 6 check and respond days a level (640 in all), matching frames.csv (19 units, 640 days, 45 minutes, 5 a week, 128 weeks).
  - Every unit's span, day count and level week matches the scope; I checked them by script with (level day - 1) // 5 + 1.
  - Short-path counts are 6/15/17/18/20, 3/16/19/18/20 and 24/14/20/18. Every group covers its unit's days, and every merged day's "folds into day N" note matches.
  - Mid-year checks fall on level days 77 and 78 and year-end checks on 157 to 160 (weeks 16 and 32); on the short path they fall on days 39/40 and 79/80.
- **Placements.**
  - Each of Levels 1 to 3 codes exactly its 18 owned ids and assesses all 18; Level 4 codes only the eleven re-assessed Level 3 ids.
  - No grade 8 id is claimed and no other strand is touched.
  - Every check-day code has an earlier Understanding day (after the fix).
  - The scope's assessment-day lists match the assess column, and the retrieval table matches the retrieves column (16 rows).
- **Cn10 options.** Present in units 2, 5 (fixed), 7, 10, 12, 15 (fixed), 16 and 18.
- **Safety.** The frame's controls are carried on the making days:
  - devices wiped, cords taped, card cut by an adult
  - charcoal dust; ink and wet media
  - headphones low, screen breaks, no flashing light, Mothlight's flash check
  - filming only where the school allows; consent with the 18-and-over rule
  - showings only in the school's space, and promotion never through a student's accounts.
- **Sensitive ground.** Every frame flag is carried (Curtis, Romero, Salgado, Kentridge, Martel, Faye, NK360, war posters, Guzmán, Bear 71, Potemkin, Dash, Waste Land, Skawennati, Hopinka, Mana Waka, Du Bois, Varda, Neshat, Diop, Isuma, and Level 4's self-chosen subjects).
- **Facts verified from the record, none doubted** (no web search needed):
  - Méliès 1902; Curtis 1907 to 1930; TV Indians 2017; Serra Pelada 1986; Bead Game 1977; Journey to the Moon 2003; Mothlight 1963
  - La Ciénaga 2001; Kaddu Beykat 1975; FESPACO 1969; Powers of Persuasion 1941 to 1945; El Lissitzky 1919 to 1920; Nostalgia for the Light 2010
  - Feelings of Mountains and Waters 1988; Bear 71 2012; Potemkin 1925; Daughters of the Dust 1991, Registry 2004; TimeTraveller 2008 to 2013; Waste Land 2010
  - Kicking the Clouds 2021; Du Bois 1900; Gleaners 2000; Mana Waka 1990; (Des)Ordres 1974; Vectorial Elevation 1999; Rapture 1999; Atlantics 2019; Isuma 2008
- **Script results** (before and after the fixes):
  - `sequence.py check media-arts-grades-9-to-12`: 0 failures.
  - `frame.py check`: frame media-arts-grades-9-to-12, 0 failures.
  - `gate.py --course media-arts-grades-9-to-12`: 0 failing lines, and 0 new against the baseline. The index-reports and plan-links gates exit non-zero across the repository, which is pre-existing and not this course.

Not checked: unit plans, section plans, days, items.

The read found 4 FIRM. Fixed in the scope and re-checked:
1. Fold-ins: removed the fold-in sentence from days.csv days 267 and 427. In scope-and-sequence.md the Level 2 list now has 274 in place of 267, and the Level 3 list has 434 in place of 427, so there are ten a level in both files.
2. Cn10 option: added the invented or public option sentence to days.csv notes on days 123, 155, 443 and 475.
3. Pr6 teaching: days.csv days 131, 291 and 451 now teach judging a showing and weighing its effects, and add MA:Pr6.1.Ib, MA:Pr6.1.IIb and MA:Pr6.1.IIIb to their codes.
4. Content notes: added a family content note to days.csv notes on days 174 and 239.
After the fixes, sequence.py shows 0 failures and the gate shows 0 failing and 0 new lines.
Result after fixes: PASS.

Final message to the lead: STATUS: PASS. The read found 4 FIRM and 6 SOFT; all 4 FIRM are fixed. The fixes: the scope's Level 2 and 3 fold-in lists did not match days.csv; units 5 and 15 had no Cn10 invented or public option; MA:Pr6.1.Ib, IIb and IIIb were scored without being taught; and Potemkin and Nostalgia for the Light had no family content note. Files changed: docs/courses/media-arts-grades-9-to-12/scope-and-sequence.md and data/plans/media-arts-grades-9-to-12/days.csv (days 123, 131, 155, 174, 239, 267, 291, 427, 443, 451, 475). sequence.py: 0 failures. gate.py: 0 failing, 0 new.

<!-- read-hashes {"ss:media-arts-grades-9-to-12": {"data/plans/media-arts-grades-9-to-12/days.csv": "05cea9a334b67345", "docs/courses/media-arts-grades-9-to-12/scope-and-sequence.md": "81cef706e2678387"}} -->
