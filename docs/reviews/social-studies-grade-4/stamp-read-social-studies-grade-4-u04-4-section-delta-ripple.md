STATUS: PASS
RIPPLE: none
Small-change read of section 4.4 after the layer-above pass. s04 now files X71-2's wrong answer under x (no register letter fits), and items.csv and wrongs.csv agree. The rebuilt teacher-key.md:24 change from N to x is right and matches the row. The section plan still gave that wrong answer as N, which contradicted the unit plan's exit row and the key. That is fixed and re-checked. s04 field 5 now names section 4.4 as owner of Q3 and Q4, which matches u04-4.md:23. The exit-71.md stem, inset caption and key still agree.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-4/u04-4.md:26 | FIRM | E71's X71-2 wrong answer "every river segment is freely navigable" was filed under (N). s04's day 71 row, items.csv, wrongs.csv and teacher-key.md:24 now give x. | Changed to "(x; no register letter fits)" (done). |
| docs/courses/social-studies-grade-4/u04-4.md:68 | SOFT | "C/N enter 72" after E71, and day 72's repair says "E71 C/N". E71 no longer keys a C or N wrong answer. C and N reach day 72 only from day 71's collected practice (P71-6, P71-2). | Next edit: say "Practice C/N and E71 route gaps enter 72". |
| courses/social-studies-grade-4/u04-4/teacher-key.md:24 | SOFT | Own-file change checked: error x matches the row. This closes the full read's error-letter SOFT. | none |

Fixed and re-checked:
1. u04-4.md:26 now gives x for X71-2's wrong answer, matching s04, items.csv, wrongs.csv and the key (re-read).
Checks after the edits: unitplan.py check social-studies-grade-4 gives PASS on every file. printday.py check: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-4:4.4": {"courses/social-studies-grade-4/u04-4/exit-71.md": "70dc73900c6cf23c", "courses/social-studies-grade-4/u04-4/exit-72.md": "540c29a837d4dd7e", "courses/social-studies-grade-4/u04-4/exit-73.md": "3dcf3893585d7d81", "courses/social-studies-grade-4/u04-4/exit-74.md": "022932be9c6543f4", "courses/social-studies-grade-4/u04-4/opener.md": "4ea73e59196b12c0", "courses/social-studies-grade-4/u04-4/practice-71.md": "0119fa753cc19767", "courses/social-studies-grade-4/u04-4/practice-72.md": "f967dcff84134810", "courses/social-studies-grade-4/u04-4/practice-73.md": "5408c2cf438a0b3e", "courses/social-studies-grade-4/u04-4/practice-74.md": "1e3768e2d991fcd7", "courses/social-studies-grade-4/u04-4/teacher-key.md": "1a4a6eade7c31910", "docs/courses/social-studies-grade-4/u04-4.md": "75b505cd81991ec5"}} -->
