STATUS: PASS
RIPPLE: none

Small-change read of section 6.1. Own diff: the X73 and X74 key answers now name the card ("The third card, the question that asks what year she came"; "The first note, the one that holds only bus and job"). The exit card file (cards-exits-72-75.md lines 22 and 29) prints those cards in that order, so the key still scores the same choice as the plan. Parent diff: s06.md now gives all three day 80 rows to section 6.3, E1 to E7 are scored by the teacher from the child's records, and the X73 and X74 answers use the new wording. The plan said items 1 and 3 were owned by 6.3 and item 2 by 6.2. That contradicted the parent on ownership. It was a FIRM fault, now fixed. No day page is affected: 6.1 owns no item, and nothing it teaches or scores has changed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-2/u06-1.md:28 | FIRM | The plan gave item 2 (D2.His.12.K-2) to 6.2. The parent's owner column now gives all three day 80 rows to section 6.3. | Rewritten to say items 1, 2 and 3 (s06-E1 to s06-E20) are owned by 6.3. Fixed. |
| docs/courses/social-studies-grade-2/u06-1.md:33,35 | SOFT | The plan's X73 and X74 answers still quote the card text. The key and the parent now name the card by position. Both point to the same card, so this is not a contradiction. | Optional: match the plan's wording to the key's. |

Fixed and re-checked
- u06-1.md:28 ownership line. Re-read against s06.md lines 46 to 48, and it now agrees. `unitplan.py check social-studies-grade-2`: PASS (u06-1.md PASS). `printday.py check social-studies-grade-2`: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-2:6.1": {"courses/social-studies-grade-2/u06-1/blank-four-box-card.md": "5c8507dfd3b37e59", "courses/social-studies-grade-2/u06-1/blank-home-sheet.md": "6ff9933e63f4de9a", "courses/social-studies-grade-2/u06-1/blank-interview-sheet.md": "f5abe7c8b26a344c", "courses/social-studies-grade-2/u06-1/cards-beck-street.md": "54a84265af578554", "courses/social-studies-grade-2/u06-1/cards-culture-chart.md": "1b7601a483a3cc39", "courses/social-studies-grade-2/u06-1/cards-exits-72-75.md": "eca3c6418d2b367e", "courses/social-studies-grade-2/u06-1/cards-fact-day-75.md": "dce6e44300193f2d", "courses/social-studies-grade-2/u06-1/cards-hana-street.md": "9504291841b4ba08", "courses/social-studies-grade-2/u06-1/cards-music-here.md": "7fa19c5c9227e753", "courses/social-studies-grade-2/u06-1/cards-repairs-73-75.md": "c8c77e84d78abba3", "courses/social-studies-grade-2/u06-1/cards-tellers-73-74.md": "5ebcdc4dd853defa", "courses/social-studies-grade-2/u06-1/family.md": "a9fc445015a7fb3d", "courses/social-studies-grade-2/u06-1/key-exits-72-75.md": "7f27047c123eed73", "courses/social-studies-grade-2/u06-1/opener.md": "acbfd7f8eeb7cb5a", "courses/social-studies-grade-2/u06-1/record.md": "587ce79617c89198", "docs/courses/social-studies-grade-2/u06-1.md": "68dde9cf9caeef45"}} -->
