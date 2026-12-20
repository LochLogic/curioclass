STATUS: PASS
Line: unit dance-grades-9-to-12 09

This was a sweep for the growth fault the unit 7 final read (r/u6f7) found, not a full new final read. Against frame.md:135-145 (two marks a unit on the same look-for; the growth is the change) and APPROACH.md:94 (the baseline is recorded met, partly or not yet), I compared the plan's baseline look, patterns tied to form and meaning (`DA:Re7.1.IIa`, days.csv day 244), with the mark it was compared to: day 279, whose `DA:Re7.1.IIb` item compares patterns across cultures (a different look-for); goal-map row 281 compared with day 279 guide marks. That mark does not mark the baseline's look-for, so no growth could be computed. The only mark on the baseline's look-for in the plan's item table and days.csv is the day 257 `DA:Re7.1.IIa` written mark (after day 258's second try), so the comparison now uses it; the baseline is recorded met, partly or not yet, never counted in the mark. I then re-read the plan's fields 2 to 7 and the Day list as contributor reader for anything the change touches (items, goal map, register, respond days, Day list against days.csv). Purpose and sequence are unchanged. The error register still holds several mistakes under some letters (A (no repetition spotted; no form/meaning), C (unrevised dance; log without evaluation), D (separate paragraphs; no cultural communication), F (several omissions in one plan)); per this pass's brief that is listed, not fixed. Sources line 153 cites `https://www.arts.gov/` (a site root) for the 1987 Hodson-Archer reconstruction and says "Checked December 2026" while line 155 says the direct page needs a browser check; not reopened or judged here.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s09.md:81, :120 | FIRM | other (growth rule) | Baseline on patterns tied to form and meaning compared with day 279, whose `DA:Re7.1.IIb` item compares patterns across cultures (a different look-for); baseline called "unscored" against APPROACH:94. | Line 81: "Baseline look on tying patterns to form and meaning starts day 244 (recorded met, partly or not yet, never counted in the mark) and is compared on day 281 with each student's day 257 `DA:Re7.1.IIa` mark (after day 258's second try)." Goal-map line 120: exit "compare baseline to the day 257 patterns-and-meaning mark"; practice "review day 244 baseline notes beside day 257 sitting marks". |
| s09.md error register | SOFT | data-agreement (UNIT-PLAN field 6) | Some letters hold more than one mistake: A (no repetition spotted; no form/meaning), C (unrevised dance; log without evaluation), D (separate paragraphs; no cultural communication), F (several omissions in one plan). | Not fixed in this pass (brief: s07 only); split one mistake per letter in a later pass. |

Counts: 1 FIRM, 1 SOFT.

The read found 1 FIRM. Fixed and re-checked:
1. docs/courses/dance-grades-9-to-12/s09.md:81 (The check: growth compared with the day 257 `DA:Re7.1.IIa` written mark (after day 258's second try); baseline recorded met, partly or not yet).
2. docs/courses/dance-grades-9-to-12/s09.md:120 (goal-map portfolio row names the same mark).

Checks after fixes:
- `python -X utf8 scripts/unitplan.py check dance-grades-9-to-12`: PASS for s09.
- `python -X utf8 scripts/plan_facts.py dance-grades-9-to-12 s09.md`: runs; merged view agrees.
- The named mark exists in the plan's item table with the baseline's code, and the respond day named is the days.csv respond day right after it.
- days.csv: no change (no note names a growth day; see r/ufix4/changes.md). Day list unchanged and matching.
- Not checked this pass: sources, safety documents, art.

<!-- read-hashes {"unit:dance-grades-9-to-12:9": {"docs/courses/dance-grades-9-to-12/s09.md": "7b56e60158be17e2"}} -->
