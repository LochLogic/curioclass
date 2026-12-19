STATUS: PASS
Line: delta unit:physical-education-grades-k-to-2:12
RIPPLE: none

The change rewrites day 134's marking-time paragraph (new knowledge-prompt routine for half-classes, safety steps for reloading, the scale switched to shown, shown with help, not yet seen), switches the day 135 response wording to the same scale, adds a day 126 practice step introducing "muscle" via a squeeze sign, and updates the day 134 days.csv row. The minutes add up, the scale matches DEFAULTS.md, and the copied days.csv rows match the current days.csv exactly. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s12.md:87 | SOFT | "Shown with help (partial or prompted)" sits next to "Note incomplete actions separately"; a teacher may not see how a partial action differs from an incomplete one. | Say what "incomplete" covers (for example, an attempt the teacher stopped for safety). |
| s12.md:87 | SOFT | The paragraph is a long run of very short imperatives ("Point during turns. Reserve separate preloaded paths. Secure equipment.") that is hard to follow as a sequence. | Group the motor watch and the knowledge rounds into two sentences each. |
| s12.md:89 | SOFT | "cue shown with help" can read as "the cue was shown with help" rather than "give a cue to those marked shown with help". | "give a cue to children marked shown with help". |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 134: 2+2+3+18+2+2+1 = 30 minutes. Motor watch is 6 groups x (5 x 16 s + 20 s) = 600 s = 10 min. Knowledge is 2 half-classes x 4 rounds x (5 + 45 + 10 s) = 8 min. 10 + 8 = 18, which matches the watch.
- Water slot is 2 min. Two 45-second clarifications = 90 s, which fits.
- Day 135: 2+3+18+3+4 = 30.
- The scale on lines 87, 89 and 124 is shown / shown with help / not yet seen, which matches DEFAULTS.md "One marking scale". Line 124 matches the days.csv day 134 note word for word. All of the unit's copied days.csv rows match days.csv (day, school day, kind, goal, codes, note).
- Day 126 squeeze-sign practice teaches muscle before item 4 and does not give away the day 134 answer (the question there is unaided and fresh). Items 4 to 7 are still taught before day 134 (days 126, 130, 132).
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:physical-education-grades-k-to-2:12": {"docs/courses/physical-education-grades-k-to-2/s12.md": "ec616f33626779a9"}} -->
<!-- read-kind delta -->
