STATUS: PASS
Line: days science-grade-5 79-81

Read d079 to d081 in full (days 82 to 84 are stretch C and were skipped). The Check days keep their shape: neutral directions, unaided items and collection, no exit. Day 81 runs respond: mark-the-page feedback with a scan, at most four groups with the teacher at the largest, 15 minutes alone on one assigned R81 retry (floor 11) and a 5-minute exit every child answers, with gaps sent to days 85 and 92. As found, one FIRM: the s04-Q2 stem asks only to "Select reliable records for an argument about down at P and Q", yet its key gives 6 of 10 points to a centerward claim, reasons for rejecting rows 3 and 4, and a noncontact-pull link. s04 field 5 asks "which records independently support the direction of gravity, and how does a revised model explain them?" A child who did exactly what was printed could score 4 of 10. Fixed on the day page.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/science-grade-5/u04-5/d080.md:61 | FIRM | key | The s04-Q2 printed task asks only to select records, but the key scores a claim, rejection reasons and causal reasoning (6 of 10 points). | Added under [[s04-Q2]] on the student page: "Argue for one meaning of down at P and Q. Explain why each record you reject cannot show it." (done; stem and key unchanged; data fix listed) |
| courses/science-grade-5/u04-5/d081.md:36 | SOFT | other | The day's Exit ticket is the earlier-Earth retrieval (P81 rows), while the days.csv `exit` cell lists the R81 retry rows (done in On your own). | Fine as run; the lead may align the days.csv `exit` naming. |

Counts: 1 FIRM, 1 SOFT (79: 0; 80: 1 FIRM; 81: 1 SOFT).
Retrofit verdict per day:
- 79, check: same; unchanged Check shape, with minutes matching s04 (12/12/12/4 plus 5).
- 80, check: same; unchanged shape, and the Q2 task now matches its key.
- 81, respond: better; the scanned feedback mark, capped groups and a solo fresh retry replace open-ended repair.
Items whose printed task or key changed: s04-Q2 (directive line added on the d080 student page; stem and key unchanged)
Data fixes for the lead: s04-Q2 stem: append "Argue for one meaning of down at P and Q. Explain why each record you reject cannot show it." (s04 field 5 asks "Which records independently support ..., and how does a revised model explain them?"). After that, delete the matching added line on the d080 student page.
For the layer above: days.csv `note` cells for days 45 to 81 and the s03/s04 field 5 minute rows still carry the pre-engine part lists (for example day 45 "Parts: 7 min Opening; 6 min Teaching first ..."); ENGINES.md puts how a day runs in the section plan, so the data job should drop or re-time those `Parts:` phrases so they stop contradicting the engine plans. Not a fault of these pages. Also: s04 field 7 gives day 81 "fresh retry 20", but days.csv day 81 gives "15 min Fresh retry; 5 min Earlier Earth review". Field 7 should read "fresh retry 15, earlier Earth review 5" to match days.csv.
Checked / not checked:
- Each day read in full, in order; minutes summed per part; I1 to I4 checked in substance; Tomorrow lines checked against the next day's Warm-up and On your own; item rows of every day read and spot-solved.
- One-adult arithmetic done for every station, turn and marking line (shown in the table where it bears on a finding).
- Not checked: printed side count (no Chrome); outside sources.
The read found 1 FIRM. Fixed and re-checked: 1. d080.md student page: Q2 directive line added; lesson.py re-run, 0 failures.
Checks after fixes: clean (dayshape report --verbose and --plans --verbose name none of these days; lesson.py check: 0 failures on each day).

<!-- read-hashes {"day:science-grade-5:79": {"courses/science-grade-5/u04-5/d079.md": "c10c5abceedf301a"}, "day:science-grade-5:80": {"courses/science-grade-5/u04-5/d080.md": "ef540e9ac568d769"}, "day:science-grade-5:81": {"courses/science-grade-5/u04-5/d081.md": "ff11c974656afa8a"}} -->
