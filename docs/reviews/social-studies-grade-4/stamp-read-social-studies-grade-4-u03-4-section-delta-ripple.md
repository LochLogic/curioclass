STATUS: PASS
RIPPLE: none
Small-change read of section 3.4 after the s03 layer-above pass (full read: /tmp/ss-sec/social-studies-grade-4-u03-4.md). items.csv s03-P52a's stem is now "Underline the source's maker." The built teacher-key.md:22 has the new stem. s03 field 10 now lists 52A as checked, which clears the full read's SOFT at u03-4.md:133. As found, one FIRM: site-practice.md, the printed practice master, still asked "Underline the government source's maker." That contradicted the item row and this section's own key, and it called the Indian Pueblo Cultural Center a government source, which the key says it is not. Fixed.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| courses/social-studies-grade-4/u03-4/site-practice.md:25 | FIRM | The printed task said "Underline the government source's maker", against items.csv s03-P52a and teacher-key.md:22 ("Underline the source's maker."). | Recopied the stem from items.csv (done). |
| courses/social-studies-grade-4/u03-4/site-practice.md:17-21 | SOFT | The sheet has three sources (42B, 42C, 47A), so "the source's maker" no longer points to 42C. 42C still names no maker, and the key wants "Indian Pueblo Cultural Center". The day 52 page prints the center, per the full read. | Add "Indian Pueblo Cultural Center:" to the 42C line, and make the stem name Source 42C (items.csv row, layer above). |

Fixed and re-checked:
1. courses/social-studies-grade-4/u03-4/site-practice.md:25: the stem is now "Underline the source's maker." Re-read the line: it matches items.csv s03-P52a and teacher-key.md:22. unitplan.py check social-studies-grade-4: PASS (u03-4.md PASS). printday.py check: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-4:3.4": {"courses/social-studies-grade-4/u03-4/exit-52.md": "edae96e029a3a076", "courses/social-studies-grade-4/u03-4/exit-53.md": "4ddb794cc3a6675f", "courses/social-studies-grade-4/u03-4/exit-54.md": "f46f99764511edf3", "courses/social-studies-grade-4/u03-4/map-scale.md": "ce3c7180169f4135", "courses/social-studies-grade-4/u03-4/opener.md": "1381baafe7690453", "courses/social-studies-grade-4/u03-4/preservation-practice.md": "c02726bf6dee728f", "courses/social-studies-grade-4/u03-4/site-practice.md": "ef140b62b61dae9a", "courses/social-studies-grade-4/u03-4/teacher-key.md": "a357f2c84780bccb", "docs/courses/social-studies-grade-4/u03-4.md": "fc2328ec35f6f962"}} -->
