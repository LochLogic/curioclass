STATUS: PASS
Line: frame us-history-ii (trusted final read)

Read docs/courses/us-history-ii/frame.md in full (222 lines), cold, against its frames.csv row (12 units, 160 days, 50 minutes, 5 a week, 32 weeks, year) and course-list row (`prefix:us2-`), all 25 us2- progression rows in full, the one-hop rows their `assumes` and `hands_on` name (ss8, wh2 and us1 rows), social-studies-excluded.csv (nothing at grade 12), the social studies lens, DEFAULTS.md, the AGENTS.md read and rules bullets, the MA 2018 USII codes, the C3 and CCSS literacy codes named, and one-hop seam checks in the World History II, ELA 12, Economics and US Government frames. As found, the frame had one FIRM fault: the cross-subject table called Algebra I (grade 9) "two years earlier" than this grade 12 course, which is false (three years). Everything else holds: the days add up, every owned row sits in exactly one unit, every earlier-grade `assumes` has a seam, every day reference falls in its unit's range, and the facts and sensitivity controls match the rows. The fault is fixed, so the read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/us-history-ii/frame.md:204 | FIRM | wrong fact (quantity) | "Two years earlier" for Algebra I, grade 9, in a grade 12 course: the gap is three years | "Three years earlier: a short reminder on reading where two lines cross is enough" (done) |
| docs/courses/us-history-ii/frame.md:74-75 | SOFT | internal precision | "the paper path keeps every product off a device" conflicts with unit 12's optional documentary or site (line 172, line 69). The WHST.11-12.6 decision itself is sound | "WHST.11-12.6 is not claimed: the paper path never requires a device." |
| docs/courses/us-history-ii/frame.md:162 (also 80, 137) | SOFT | internal precision | Unit 1 says 2008's "full case is unit 11's", and unit 1's toolkit is "used in units ... 11", but unit 11 holds 2008 only as a check-set candidate, which a short senior year cuts first (line 16) | "(2008 as the panic and the policy response; unit 11 may add its full case)" |
| docs/courses/us-history-ii/frame.md:10-13 | SOFT | internal precision | The general rule says a row last used two or more grades back gets a readiness check before its unit opens. Two seams follow their rows' own conditional checks instead: ss8-civil-rights-laws on day 86 (line 123) and wh2-soviet-collapse on day 130, mid-unit 10 (line 126) | Add "except where a seam below gives the row's own conditional check (units 7 and 10)" |
| docs/courses/us-history-ii/frame.md:172 (unit 7 row) | SOFT | coverage visibility | The owned D2.Civ.12 work in us2-civil-rights-movement (people using or challenging a bus rule, state school policy, federal law and international human-rights commitments; the NAACP's 1947 UN petition compared with a domestic court remedy) is not named in "What students learn" | Add "; how people used or challenged a local rule, state policy, federal law and the NAACP's 1947 UN petition (D2.Civ.12)" |
| docs/courses/us-history-ii/frame.md:126 | SOFT | wording | A capital "If" after a semicolon | "...weighed; if Economics unit 1 has not checked..." |
| docs/courses/us-history-ii/frame.md:163 | SOFT | wording | Unit 2's "What students learn" names "the 1924 quotas" twice | Drop the first "and the 1924 quotas" after the Red Scare |
| docs/courses/us-history-ii/frame.md:163 | SOFT | precision | The span "about 1913 to 1930" holds the Bread and Roses strike (1912). "About" covers it, but the row and the code put it in the decade's tensions | Optional: "about 1912 to 1930", or leave as is |
| docs/courses/us-history-ii/frame.md:32, 36 | SOFT | house style | The store folder ids carry a trailing backslash and a product name (`openstax-retired-ccby\`). The frame is internal, but the rule bars product names in anything a teacher reads | Keep the folder ids out of teacher-facing copy; name the book by title only |

Counts: 1 FIRM, 8 SOFT.

For the layer above: none

For the layers below:
- Unit 1's teacher note points to "Day 9" (Lakota land, Chinese railroad labor). Confirm that day 9 in days.csv and s01 carries the canal and railroad (T1.9b) lesson.
- The seams name exact days (1, 2, 25, 41, 56, 66, 86, 87, 93, 102, 113, 123, 130, 134, 149, 150, 154 to 156). The scope and sequence and days.csv must hold them.
- The paired ELA 12 calendar (ELA unit 8 days 125 to 160: source list 135, draft 145, talks 150 to 156, paper 158) agrees with the ELA 12 frame. The paired schedule lives in the scope and sequence.

Checked:
- Unit days: 12+13+14+15+10+17+17+11+10+11+11+13 = 154. With 3 checks x 2 days = 160, which matches frames.csv (160 days, 32 weeks x 5, 50 minutes, year, 12 units).
- Day ranges: u1 1-12, u2 13-25, u3 26-39, check 1 40-41, u4 42-56, u5 57-66, u6 67-83, check 2 84-85 (week 17 = days 81-85), u7 86-102, u8 103-113, u9 114-123, u10 124-134, u11 135-145, check 3 146-147, u12 148-160. Every day reference falls in its unit or at the named unit's eve. The fall half ends at day 80 inside unit 6 (rest of unit 6 = days 81 to 83).
- Ownership: all 25 us2- rows are placed once (2+2+2+3+2+3+3+2+1+2+2+1). No intra-grade `assumes`. Every earlier-grade `assumes` (22 of them) appears in the seams table. Every `hands_on` into us2- rows matches. Seam conditions (day 41 items, day 86 and 87, day 130) match the row notes.
- Models: model_in = model_out for every us2- row. Origin rows and first-use units in the models table are right.
- Standards: every MA USII code (T1.1 to T5.6, the lettered parts) exists, and each sits with the row that owns it. The T1.3a to c, T1.9a and b, T2.4a to k, T3.5a to f, T3.8a to f, T4.5a to d, T4.7a and b and T4.8a to f glosses match the code text.
- C3 codes exist, and the frame's "owned grade 9 or 10" and "Economics owns D2.Eco.1 and 12" claims match the rows. No `~` code claimed. The CCSS RH and WHST codes exist, and the per-unit literacy claims match the row leans.
- Facts: Fed 1913; panics 1907, 1933, 2008; Tulsa 1921; quotas 1924; Buck v. Bell 1927 (never formally overruled); Evian 1938; St. Louis 1939; War Refugee Board 1944; about 120,000 incarcerated; Korematsu 1944 and its 2018 repudiation; 1988 redress; 1983 commission report; 1995 exhibit dispute; Executive Order 1941; Menominee and Klamath termination; Brown 1954; Swann 1971; Keyes 1973; Milliken 1974; Boston order 1974; METCO 1966; Shelby County 2013; the 2023 ruling; Roe 1973 and Dobbs 2022; Goodridge 2003; Obergefell 2015; PATCO 1981; Berlin Wall 1989; Soviet collapse 1991; Patriot Act 2001; Freedom Act 2015; Hamdi 2004; Boumediene 2008; Afghanistan 2001 to 2021; Iraq 2003 to 2011.
- Book chapters: Principles of Economics 2e chapters 25 (Keynesian) and 26 (neoclassical).
- Check-set references: CA 11.5, 11.7 and 11.10; NY 11.7 to 11.11; college-level framework periods 8 and 9.
- Cross-references: World History II unit 6 (bomb), unit 8 (social movements and civil rights laws) and unit 10 (terrorism) match that frame. The 1977 sit-ins and Stonewall are met in grade 5 (ss5-civil-rights-movements). The Government unit 2 and Economics unit 1 seams match those frames.
- Sensitivity controls (hard history, Holocaust no simulation, incarceration not "relocation", Native nations in the present tense with Since Time Immemorial, family privacy, informed action never a course-picked cause) match the row teacher notes.
- `python -X utf8 scripts/frame.py check`: us-history-ii 0 failures before and after the fix.

Not checked: scope and sequence, days.csv, unit plans, days.

## Fixed and re-checked
1. FIRM, frame.md line 204 (cross-subject math table, the Algebra I row): "Two years earlier" became "Three years earlier: a short reminder on reading where two lines cross is enough" (Algebra I is grade 9 in frames.csv and math.csv; this course is grade 12).

`frame.py check`: 0 failures. Status flipped to PASS.
<!-- read-hashes {"frame:us-history-ii": {"docs/courses/us-history-ii/frame.md": "323e42542fe0f5d0"}} -->
