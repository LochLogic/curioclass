STATUS: PASS
Line: unit media-arts-grades-9-to-12 06

I read docs/courses/media-arts-grades-9-to-12/s06.md in full, plus its merged view from `plan_facts.py`. I checked it against the frame (Units row 6, Scored evidence, Readiness, Recording, Safety), the scope and sequence (Level 2 and unit 6, short path, For the lead 1 and 4), days.csv rows 161 to 166 (all columns), APPROACH, STANDARD 3.2, UNIT-PLAN (facts, rules, fields, length) and the AGENTS read rules. `unitplan.py check` gives PASS. The Day list matches days.csv word for word. The unit claims no Level 2 id, as the frame says. The readiness check sits on day 161, as the frame sets it (the gate's exception is already listed in the scope and sequence's For the lead 1). The screening sum is 5 + 24 + 5 + 5 = 39 of 45. The respond day sums to 45. The facts of the hook film hold: the Library of Congress lists it as "Star Theatre" (item 00694388), American Mutoscope and Biograph, 1901, camera Frederick S. Armitage, time-lapse, public domain. Verdict: PASS, with SOFTs only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:15, 95 | SOFT | source | The rights link is the National Screening Room collection page, not the item's own page. The Library of Congress catalogs the film as "Star Theatre" (also "Star Theater"). | Link `https://www.loc.gov/item/00694388/` and add "(catalogued by the Library of Congress as Star Theatre)". |
| s06.md:18, 57; days.csv 164 | SOFT | one-adult | Placing students may make the piece "alone" (day 164), but the screening counts only six team slots. Each solo piece adds about 4 minutes: one fits (39 + 4 = 43), two do not (47 of 45). | Add: "a placing student's solo piece shows in a 2-minute slot after the teams (at most three, 39 + 6 = 45); beyond that, the placing student shows inside a team's slot or by portfolio after class." |
| s06.md:54 | SOFT | other | Look-for 3 asks for a stage critique and a logged revision on the piece. The piece is made in one day (164), and the only critique day (163) comes before it, so placing students cannot show a revision made from a critique of this piece. | Run a 5-minute pair critique at the midpoint of day 164 and log one change, or score look-for 3 from the placing student's Level 1 portfolio. |
| s06.md:17 | SOFT | content | "Units 7 to 10 add living makers across ... Asia": the one Asian work in Level 2 (Te Wei, died 2010) has no living maker. | "Units 7 to 10 add works from Africa, Latin America, Asia, Canada, Europe and Indigenous nations, with living makers among them." |
| s06.md:35 | SOFT | content | The key accepts the "what-if list" as a Level 1 idea method. It is the grade 8 method, retrieved in Level 1 unit 3; Level 1's own methods are forced pairing and the random-word link. | "Two valid methods (forced pairing, random-word link; the what-if list accepted as the method retrieved in Level 1)". |
| s06.md:86 | SOFT | safety | "20-minute screen breaks" reads as breaks that last 20 minutes. The frame's rule is no student at a screen more than about 20 minutes at a stretch. | "a screen break at least every 20 minutes". |

Counts: 0 FIRM, 6 SOFT.
Data fixes for the lead: none
For the layer above: none (the readiness check on a level's first day is already listed as the scope and sequence's For the lead 1)
Checked / not checked:
- Checked: `unitplan.py check` PASS; the Day list against days.csv 161 to 166; screening and respond arithmetic; that no Level 2 id is claimed; the short path (161+162+163; 164+165; 166); the family note (EN and ES, 18-or-over rule); safety rules against the frame; the film's date, maker, company and public domain status (LOC item page, filmpreservation.org).
- Not checked: the teacher's two cuts (not made yet); the placement guide (still to make).
The read found 0 FIRM. This is a no-edit final: nothing was changed.

<!-- read-hashes {"unit:media-arts-grades-9-to-12:6": {"docs/courses/media-arts-grades-9-to-12/s06.md": "30bc313d7847c8b9"}} -->
