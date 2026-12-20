STATUS: PASS
Line: unit dance-grades-9-to-12 13

This was a sweep for the growth fault the unit 7 final read (r/u6f7) found, not a full new final read. Against frame.md:135-145 (two marks a unit on the same look-for; the growth is the change) and APPROACH.md:94 (the baseline is recorded met, partly or not yet), I compared the plan's baseline look, a stated intent carried by a named risk (`DA:Cr1.1.IIIa`, days.csv day 368), with the mark it was compared to: day 395, which marks only `DA:Cr2.1.IIIa`; goal-map row 398 compared day 395 growth with the baseline. That mark does not mark the baseline's look-for, so no growth could be computed. The only mark on the baseline's look-for in the plan's item table and days.csv is the day 377 `DA:Cr1.1.IIIa` mark (after day 378's second try), so the comparison now uses it; the baseline is recorded met, partly or not yet, never counted in the mark. I then re-read the plan's fields 2 to 7 and the Day list as contributor reader for anything the change touches (items, goal map, register, respond days, Day list against days.csv). Purpose and sequence are unchanged. The error register still holds several mistakes under some letters (C (copying signature moves; "it looked good" defense), B arguably (habits; intent links)); per this pass's brief that is listed, not fixed. Sources not reopened or judged here.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s13.md:77, :109 | FIRM | other (growth rule) | Baseline on a stated intent carried by a named risk compared with day 395, which marks only `DA:Cr2.1.IIIa`; baseline called "unscored" against APPROACH:94. | Line 77: "Baseline look on stated intent carried by a named risk runs day 368 (recorded met, partly or not yet, never counted in the mark) and compares to each student's day 377 `DA:Cr1.1.IIIa` mark (after day 378's second try) for growth." Goal-map line 109: exit "choose a portfolio piece, write a one-line reflection, and compare the day 377 intent-and-risk mark to the day 368 baseline" (practice unchanged). |
| s13.md error register | SOFT | data-agreement (UNIT-PLAN field 6) | Some letters hold more than one mistake: C (copying signature moves; "it looked good" defense), B arguably (habits; intent links). | Not fixed in this pass (brief: s07 only); split one mistake per letter in a later pass. |

Counts: 1 FIRM, 1 SOFT.

The read found 1 FIRM. Fixed and re-checked:
1. docs/courses/dance-grades-9-to-12/s13.md:77 (The check: growth compared with the day 377 `DA:Cr1.1.IIIa` mark (after day 378's second try); baseline recorded met, partly or not yet).
2. docs/courses/dance-grades-9-to-12/s13.md:109 (goal-map portfolio row names the same mark).

Checks after fixes:
- `python -X utf8 scripts/unitplan.py check dance-grades-9-to-12`: PASS for s13.
- `python -X utf8 scripts/plan_facts.py dance-grades-9-to-12 s13.md`: runs; merged view agrees.
- The named mark exists in the plan's item table with the baseline's code, and the respond day named is the days.csv respond day right after it.
- days.csv: no change (no note names a growth day; see r/ufix4/changes.md). Day list unchanged and matching.
- Not checked this pass: sources, safety documents, art.

<!-- read-hashes {"unit:dance-grades-9-to-12:13": {"docs/courses/dance-grades-9-to-12/s13.md": "c36394ab7b76c57c"}} -->
