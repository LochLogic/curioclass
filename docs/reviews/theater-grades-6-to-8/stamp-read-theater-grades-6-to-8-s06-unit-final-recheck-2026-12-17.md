STATUS: PASS
Line: unit theater-grades-6-to-8 06 (trusted final re-check of the fixed text)

The first reader's changes (drift 0.127) were judged against the frame's unit 6 row, the scope's unit 6 block and days 83 to 96 of days.csv, with the whole plan read once. The changes are:
- The works lines are rewritten with exact pages.
- `given-circumstances` is added to Carried, as the frame's Models table has it for unit 6.
- The baseline is moved to day 87, matching days.csv's note.
- A new error D (one viewpoint renamed) is used by the Cr1.1.7a item and the respond day, timed 3 + 5 + 28 + 4 = 40.
- The safe-use line names its floor and prop days, with the card props and the spoken arrest.
- The family note now holds English and Spanish.
Every changed fact checks out: Ryder's Shakuntala translation is Gutenberg eBook 16659. The INFLIBNET chapter dates the Natyashastra to the "3rd century BC and 1st Century AD", inside the frame's hedged span. The Met record 39406 is "Gold Coin Showing King Chandragupta II as an Archer", ca. 376 to 414, accession 1990.319.2. The coin's open-access label stays marked as a browser check, as the plan says. No FIRM.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
| --- | --- | --- | --- |
| docs/courses/theater-grades-6-to-8/s06.md:14 to 18 | SOFT | The parts list fewer days than days.csv codes: Pr4.1.7a is also on 83, 88 and 93, Cr1.1.7a also on 92, Cr2.1.7a also on 90 and 92, and Cn11.2.7a and 7b also on 89 (the second touch). These are unchanged lines | Add those days to each part |
| s06.md:116 | SOFT | The old "Sensitivity & safety" line still cites cpsc.gov and oehha.ca.gov while the other units now say "against the frame's free guides". This is a style drift only | Match units 4 and 5's line |
| s06.md:21 | SOFT | The 1855 translation the frame names is "not opened in this read" | The lead or the sensitivity read confirms it, or the plan relies on Ryder 1912 alone (it does now) |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the layers below: none
Checked:
- The kinds count (5 U, 2 F, 4 A, 2 C, 1 R), the baseline day, the carried models against the frame, the error letters, the respond-day arithmetic and the floor days were all checked against days.csv.
- Sensitive ground: rites and worship are studied by reading only, with no mudra or costume, and the arrest is spoken with no contact.
- Web: the Gutenberg 16659 title, author and translator (Ryder 1877 to 1938, contents include Shakuntala); the INFLIBNET Natyashastra chapter date quote; the Met object 39406 record (title, date, accession 1990.319.2, Gallery 236).
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:theater-grades-6-to-8:6": {"docs/courses/theater-grades-6-to-8/s06.md": "798fc28e4f3df91d"}} -->
