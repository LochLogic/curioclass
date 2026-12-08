STATUS: PASS
RIPPLE: none
Small-change read of section 3.1 after the s03 layer-above pass (full read: /tmp/ss-sec/social-studies-grade-4-u03-1.md). s03 dropped A1d (the record now has 39 day 58 components, matching record.md) and changed day 43's exit errors from "F, K and O" to "F and O". wrongs.csv refiled s03-X43a's "The floor came first because it sits higher" from K to x. The own-file change in teacher-key.md (K to x) matches that row. As found, one FIRM: the plan's copy of X43a still scored that wrong as K, against s03 (F and O for E43) and the teacher key (x). Fixed. K remains a day 43 teaching contrast in s03 ("K checks a disturbed layer") and a day 58 A1c error, so the K row in field 4 and the "F/K/O" routing still have a purpose.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-4/u03-1.md:33 | FIRM | The X43a copy gave "Wrong: The floor came first because it sits higher. (K)". s03 day 43 now scores F and O, and the key page and wrongs.csv give x. | Changed "(K)" to "(x)" to match the data row (done). |
| courses/social-studies-grade-4/u03-1/teacher-key.md:83 | SOFT | x is a catch-all, not a register letter, so X43a's only listed wrong now has no named error. (A reversed-order reading has no letter in s03's register.) | Layer above: give the wrong a register letter, or add a letter for "higher means earlier", in wrongs.csv/s03. |
| docs/courses/social-studies-grade-4/u03-1.md:103,111 | SOFT | "Route F/K/O to 44" and "E43 F/K/O" still name K, which E43 no longer scores. K can still come from day 43 practice. | At the next edit, read "E43 F/O, and K seen in practice". |

Fixed and re-checked:
1. docs/courses/social-studies-grade-4/u03-1.md:33: the X43a wrong is now "(x)". Re-read the line: it matches teacher-key.md:83 and wrongs.csv. unitplan.py check social-studies-grade-4: PASS (u03-1.md PASS). printday.py check: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-4:3.1": {"courses/social-studies-grade-4/u03-1/exit-42.md": "2fca6a86fd5acd60", "courses/social-studies-grade-4/u03-1/exit-43.md": "7a59a0cc8eca4ad1", "courses/social-studies-grade-4/u03-1/exit-44.md": "9919783e6107f2df", "courses/social-studies-grade-4/u03-1/family.md": "2848befd6bc0339a", "courses/social-studies-grade-4/u03-1/hook-cards.md": "9e8f74cc5f34d59c", "courses/social-studies-grade-4/u03-1/methods-cards.md": "eca185fa9d086b36", "courses/social-studies-grade-4/u03-1/opener.md": "823796b0c78126e7", "courses/social-studies-grade-4/u03-1/question-board.md": "23747e5ea47f7eae", "courses/social-studies-grade-4/u03-1/record.md": "9d1b6afa09f39419", "courses/social-studies-grade-4/u03-1/retrieval.md": "7fc17af491c66e99", "courses/social-studies-grade-4/u03-1/source-log.md": "08108ad6efb49ef8", "courses/social-studies-grade-4/u03-1/teacher-key.md": "b6d9cbe1b97cfbe2", "courses/social-studies-grade-4/u03-1/timeline-practice.md": "ac49a5d967bf0cfd", "docs/courses/social-studies-grade-4/u03-1.md": "042d4982c407b5c6"}} -->
