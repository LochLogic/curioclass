STATUS: PASS
RIPPLE: none

Parent diff (s05): the Owner column now gives 5.3 Q3c (73), Q5, Q6a and Q7 origins/purposes (74). The section's ownership line said Q6a was only taught here and that "final Q6 ownership follows 5.4". That contradicted s05's "section 5.3 (Q6a); section 5.4 (Q6b)", so it was a FIRM fault, now fixed. The shapes (u05-3.md:21 to 24) and cold keys (u05-3.md:48) already cover Q3c, Q5, Q6a and Q7 origins. Unit 5 has no items.csv rows and no built pieces or day files yet.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-5/u05-3.md:20 | FIRM | Said Q6a's final ownership followed 5.4; s05 now names 5.3 as Q6a's owner | Now: "owned: Q3c, Q5, Q6a and Q7 origins/purposes. Q6a's process is taught here on 68; Q6b belongs to 5.4." |

Fixed and re-checked:
- u05-3.md:20 now matches s05 field 7. unitplan.py check passes every grade 5 file. printday.py check passes. keypages.py build mapped 199 pages and changed 0 lines. keyprep.py check found 0 faults. gate.py --course social-studies-grade-5 shows 0 new failing findings.

For the lower layers: none.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-5:5.3": {"docs/courses/social-studies-grade-5/u05-3.md": "9da4d1162521453f"}} -->
