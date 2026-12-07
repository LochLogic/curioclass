STATUS: PASS
Line: ss library-and-research-skills-grade-1 (trusted final read)

Read cold: docs/courses/library-and-research-skills-grade-1/scope-and-sequence.md in full and every row of data/plans/library-and-research-skills-grade-1/days.csv (scope columns), against the frame, the course's frames.csv and course-list.csv rows, the eight grade 1 rows and seven kindergarten rows of data/progressions/library.csv, library-excluded.csv, the lens, APPROACH.md, STANDARD.md, library-edges.md and the named AASL ids. Unit count, order, names, day spans, check and respond days, minutes, weeks, retrievals, seams, hosts, leans and safety controls all carry the frame. Two FIRM faults were found: a days.csv note that contradicts the frame and the scope on day 25's kind, and a ladder gap (day 26 assesses "This page taught me ___", ~AASL.I.C.1, which unit 4 taught only on day 27, after the check). Both were fixed in the scope's home; the read passes.

| file:line (or days.csv day N) | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| days.csv day 25 (note) | FIRM | contradiction with frame and scope | Note says "The frame calls this day 'practice'"; the frame calls unit 4's star-and-wish pair work an inquiry day, and scope line 24 says the frame now says so | Note now reads "It is Application, as the frame sets it, because each maker revises a page (GLOSSARY, teaching day)." |
| days.csv days 21, 25, 26; scope-and-sequence.md:156-159 | FIRM | ladder gap | Day 26's whisper walk assesses "This page taught me ___" (~AASL.I.C.1, g1-class-book); no grade 1 day before it models or practices the move (day 21 carries the code with nothing for it; the move first appears on day 27, after the check; the kindergarten move is not retrieved) | Day 21 goal: the teacher then says one thing the pretend page taught them ("This page taught me ___"); day 25 goal: each child says one thing a classmate's draft taught them, then gives a star and a wish; the scope's unit 4 arc names both |
| days.csv unit 4 / scope:163 | SOFT | skill card | Unit 4's card is held on day 23 and withdrawn on day 25, not on the first inquiry day (22) as APPROACH section field 5 sets; a deliberate choice, since the card holds the star and wish taught on day 24 | none |
| scope-and-sequence.md:207-208 | SOFT | arithmetic | Shorter path "about 11 to 12 minutes" for check days; day 11's sheet, teacher-page and pointing items sum to about 13 (the walk runs alongside); still inside the 14 working minutes | none (say "11 to 13" at the next edit) |
| scope:71; days.csv day 5 note | SOFT | precision | "AASL.V.C.1" written without `~` in running text; the codes column carries it as `~` correctly | none |
| scope:113 | SOFT | wording | Unit 2's whose-voices line says read-alouds and pictures; the frame says mini-books | none |

Counts: 2 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: unit 4's plan (s04, not yet written) should carry "This page taught me ___" on days 21 and 25 as now in days.csv.

Checked:
- 30 days = units 6+6+6+7 (25) + check 13, respond 14, check 28, respond 29 and 30; matches frames.csv (4 units, 30 days, 25 minutes, 1 a week, 30 weeks) and frame.
- school_day = 5n - 2 for every row (3 to 148), week = n; checks in weeks 13 and 28, not grade 1 core check weeks (14, 15, 16, 19, 29 to 32).
- Kinds per unit match the frame's day lists; Fluency on days 2, 8, 17; day 25 Application.
- Seven kindergarten retrievals on the frame's days (2, 2, 3, 8, 9, 16, 17); unit 4 retrievals on 22, 23; retrieves column matches the scope's table.
- All eight grade 1 rows taught before assessed (5, 11, 19, 26; 13, 28); AASL.I.A.2 the only owned id; ten carried ids each owned later (V.C.1 by k-wonder), confirmed in library.csv; nothing excluded claimed; ~ codes not counted as completed; ~AASL.IV.B.1 not claimed on day 28.
- Check minutes: 17, 18, 17, 18, 18, 18; day 27 6+2+2+9 = 19; fold-ins 19 each; shorter day 28 4+3+5+2 = 14, day 19 1 + 10 x 1.3 = 14.
- Hosts and leans against calendar.csv and science/ELA days.csv: s1-sky-patterns weeks 1 to 4, s1-parts-mimic 4 to 9, s1-parent-offspring 24 to 26, ELA units 1 to 4 weeks 1-7, 7-15, 16-24, 24-32.
- Safety: one shared device or the card frame, no child types, pretend cases only, upsetting-picture and health-steps teacher page, never typing name or school, neutral case sets, no family photo or fact, kind feedback, honest use without shaming; match frame and rows. "eyes look, wait my turn" is SEL's kindergarten turn card (sel.csv k-rel-talk-listen).
- sequence.py check: 0 failures; frame.py check: library-and-research-skills-grade-1 0 failures.

Not checked: unit plans, section plans, days, items.

The read found 2 FIRM. Fixed in the scope and re-checked:
1. days.csv day 25 note: the false "frame calls this day 'practice'" replaced by the frame's inquiry-day reason.
2. days.csv day 21 and day 25 goals, and the scope's unit 4 arc: "This page taught me ___" modeled on day 21 and practiced in pairs on day 25, before day 26 assesses it.
SOFT fixes applied: none. Other SOFTs accepted. sequence.py check: 0 failures; gate: 0 new failing lines (no stored baseline existed for this course; it was stored from the unchanged files before the fixes were reapplied). Result after fixes: PASS.

<!-- read-hashes {"ss:library-and-research-skills-grade-1": {"docs/courses/library-and-research-skills-grade-1/scope-and-sequence.md": "a0f2c8e019bf8264", "data/plans/library-and-research-skills-grade-1/days.csv": "6b513f5b3d09f196"}} -->
