STATUS: FAIL
Line: unit english-language-development-grades-6-to-8 2

I read docs/courses/english-language-development-grades-6-to-8/s02.md in full, with its data facts (plan_facts.py). I judged it against the frame's unit 2 row, seams, claim chart line, mid-year check and ELA lean lines, the scope's unit 2 section and retrieval table, the days.csv rows for days 31 to 47, the eld.csv rows g6-la-argue and g6-si-argue (one hop to g5 and g7), and the ELA grade 6 unit 2 host texts (g6-u2-01 to 06). The header counts, retrieval on day 32, withdrawal days (37 and 44), assessed days 45 and 46, respond day 47, change of audience (41), talk about language (37), self-check page (42) and sensitivity controls agree with the layers above. All minutes add up.

I found two FIRMs:
1. The plan named no host passage for the day 33 Language Dive and the day 44 paragraph ("the host's argument paragraph with a source named"). APPROACH field 8 asks for the model text by title and record, and a teacher with no prep could not find it. Also, no host text cites evidence with "according to" as days.csv day 33 expects.
2. The claim chart was said to return in unit 8 "from day 132". days.csv puts the equivalence claims from day 141.

Both FIRMs are fixed. Verdict after the fixes: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s02.md:135 | FIRM | host text not named (APPROACH field 8; no-prep teaching) | No host paragraph was named for days 33 to 42 or day 44, and the host has no "according to" citation to dive into | Named the receipt paragraph of *Babylon and Its Scribes* (g6-u2-01, "Law 104 in Hammurabi's collection calls for receipts ...", rebuilt as "According to Law 104, ___") from day 33. Named Imani Cole's editorial *Post the Whole Rulebook* (g6-u2-03) from day 37, when ELA reads it, and its second paragraph (the shed tally) for day 44 (done) |
| s02.md:149 | FIRM (same fault, its source line) | sources | "Source to check before printing: ... passage locations" while days quote host words | Now: "The field 8 passages were checked in the host text files (2026-12-11). Source to check before printing: the host's edition and rights lines." (done) |
| s02.md:33 | FIRM | wrong fact against days.csv | "in unit 8 for equivalence claims from day 132": day 132 is the math explain hook, and equivalence claims start on day 141 | "from day 141" (done) |
| s02.md:117-121 | SOFT | error register source | The Source column says "proposed interpretation" rather than "from memory" (UNIT-PLAN rule 16). Letter A cites item 3, which does not use A | Write "from memory" and drop item 3 from A |
| s02.md:100 | SOFT | exit reuse for alternate users | The day 33 exit ("According to the clerk, three visitors missed the spoken rule") nearly repeats the alternate *Posting the club rules* (club secretary, three visitors missed) | Change the count or the setting in the exit |
| s02.md:117-121 | SOFT | APPROACH field 6 | No letter covers a form error in the taught citation forms (for example "According to the log says") or says why it happens | Add one letter with a transfer reason and a remedy |
| s02.md:7 | SOFT | wording | "For the lead. Possible split" sits in the plan header as a note to the lead | Move it to the lead's notes or cut it |
| s02.md:46 | SOFT | layer-above fit | *The map drawer* is a club proposal about maps. The frame asks for "a new short argument about a school rule". It is close enough to stand | Optionally phrase the claim as a rule ("The school rule should let students sign out maps at lunch") |

Counts: 2 FIRM, 5 SOFT.

For the layer above:
- days.csv day 33 goal and frame Units row 2 ("where evidence is cited with 'according to' and a reporting verb"): no ELA grade 6 unit 2 text cites evidence with "according to". The only hit is law 47's "according to agreement" in g6-u2-06, which is not a citation. Suggested day 33 goal: "Take apart one paragraph of the ELA law-code unit in a Language Dive: the writer's claim and where evidence is cited with a source and a reporting verb ("calls for"), rebuilt with "according to"." Make the matching change in the frame row ("where the writer cites evidence with a source and a reporting verb, rebuilt with 'according to'") and in g6-la-argue's notes if wanted.

For the layers below: none. No section plan u02-*.md exists yet.

Late leans:
- g6-la-argue on ela:e6-trace-argument (overlap, week 8) and ela:e6-argument-writing (overlap, week 9): (d) stands as written. The host-teacher note says ELD models tracing (day 34) and builds a cited paragraph with the teacher (day 38) ahead of ELA's lessons, so neither day needs the host lesson first.

Checked:
- Header kinds (5, 3, 6, 2, 1) against days.csv. The day list matches days.csv word for word (gate passes). Codes per day.
- Retrieval only on day 32, with 2 + 4 + 4 = 10 minutes. No readiness check (frame).
- Withdrawal days: 5 and 6 from day 37, after first application day 36; 3 and 4, and the 1 and 2 cloze, on day 44.
- Items 1 to 4: one ask each, new cases, taught before assessed, look-fors and two samples per entry point for the teacher-judged items 3 and 4, and keyed wrong answers.
- Minutes: day 45 is 6 + 35 + 4 (5 circles × 3 chairs × 2 minutes = 30). Day 46 is 5 + 36 + 4 (30 minutes at the page). Day 47 is 5 + 32 + 8. Marking is 60 minutes after class.
- Host texts g6-u2-01 and g6-u2-03: the wording quoted, and that ELA reads them on days 33 and 37.
- Mid-year check (days 81 and 82). Comes-back days 102, 108, 117, 141 and 249. Seams g5 to g6 to g7.
- APPROACH fields: host-teacher note, notes for newcomers and long-term English learners, accommodations, a line on language need against disability, the sensitive-ground lines (punishments not ranked, enslaved people as people, no vote on a classmate), the family note in English and Spanish with the other-text offer, tools None, paper path.
- Standards words for the three codes. US spelling, no em dashes. unitplan.py check.

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s02.md:135 (field 8): the host passages are named by title, record and sentence. s02.md:149 (field 10): the source line now says they were checked.
2. s02.md:33 (field 3): the unit 8 return day was corrected from 132 to 141.

unitplan.py check: 0 failures on s02.md. Result after fixes: PASS.

As read, the unit failed on the FIRM(s) above; the fixes are filed as a fix-pass read with a final re-check.

<!-- read-hashes {"unit:english-language-development-grades-6-to-8:2": {"docs/courses/english-language-development-grades-6-to-8/s02.md": "d63fb51fb8e79830"}} -->
