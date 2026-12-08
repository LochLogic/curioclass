STATUS: PASS
RIPPLE: yes (courses/social-studies-grade-2/u01-4/d014.md and d016.md: their exit-ticket lines still name the old error letters)

Own diff: the X13 wrongs now use P (one symbol for both kinds) and I (positions not seen), which match the section plan's E13 and the parent's new day 13 row. The X16b wrong is now "points to the park's name (J)", and the card notes print no keeper label. The X14b wrong is now "It shows everything in the zoo" with no letter. The section plan's E14 still scored that same answer as error N, so the section's own files disagreed on how one answer is scored. That was a FIRM fault, and I fixed it in the plan (below). Parent diff: day 15 now has three minutes to set up, 22 for items (8, 6, 4 and 4), five to hear children and three to collect. That matches the section plan's day 15 (33 minutes, as in its header line). The day 16 seven-pace card (7, 9 or 14) matches E16. The family note's "not your home" matches the plan's limit that a child never maps a home. After the fix, nothing in the section's own files contradicts the parent or each other.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-2/u01-4.md:29 | FIRM | E14 scored "says the map shows everything" as error N, but the key's X14b now scores the same answer with no letter (record not yet seen), so plan and key disagreed on scoring. | Changed to "says the map shows everything (no letter: record not yet seen)". Fixed. |
| docs/courses/social-studies-grade-2/u01-4.md:30 | SOFT | E16 lists "the keeper's label as maker (E)", but the day 16 card prints no keeper label (key card notes); the key now scores "points to the park's name" for the maker as J. | Replace with "the park shown as the maker or the place made (J)". |

For the lower layers:
- courses/social-studies-grade-2/u01-4/d014.md:39: "'it shows everything' is error N". The key now records it with no letter (record not yet seen).
- courses/social-studies-grade-2/u01-4/d016.md:35: "the keeper as maker is error E". The card has no keeper label, and the key now scores the park named as maker as error J.

Fixed and re-checked:
- docs/courses/social-studies-grade-2/u01-4.md:29: E14's "shows everything" wrong changed from (N) to (no letter: record not yet seen), to match key X14b. Re-read against the key and the parent's day 14 row: they now agree. `python -X utf8 scripts/unitplan.py check social-studies-grade-2`: PASS on every plan. `python -X utf8 scripts/printday.py check social-studies-grade-2`: "every check item prints on a page of its own day".

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-2:1.4": {"courses/social-studies-grade-2/u01-4/blank-count-and-graph-sheet.md": "f9551f6aa3e98cde", "courses/social-studies-grade-2/u01-4/blank-familiar-place-map.md": "676d04c3e4921683", "courses/social-studies-grade-2/u01-4/blank-feedback-slip.md": "5953e5f3e9bd3b92", "courses/social-studies-grade-2/u01-4/blank-purpose-cards.md": "c2de6df259074c18", "courses/social-studies-grade-2/u01-4/blank-response-page.md": "04d8db1a1f444f0f", "courses/social-studies-grade-2/u01-4/blank-self-check-strip.md": "7dc3b739cf3b1088", "courses/social-studies-grade-2/u01-4/cards-exits-13-14-16.md": "79d0d4c6e84dc2ac", "courses/social-studies-grade-2/u01-4/cards-fresh-tasks-day-16.md": "eb0627e4c2e1926c", "courses/social-studies-grade-2/u01-4/cards-nested-outlines.md": "ef62c597c0056293", "courses/social-studies-grade-2/u01-4/cards-room-photograph.md": "669ba61ab9f7fac0", "courses/social-studies-grade-2/u01-4/key-assessment.md": "cc403c9242757248", "courses/social-studies-grade-2/u01-4/key-exits-13-14-16.md": "e0cdb47b5b86fbae", "courses/social-studies-grade-2/u01-4/opener.md": "6bc590ffc230c6ea", "courses/social-studies-grade-2/u01-4/packet-assessment.md": "f2298044a6acb866", "docs/courses/social-studies-grade-2/u01-4.md": "4c93399a81004267"}} -->
