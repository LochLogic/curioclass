STATUS: PASS
Line: section social-studies-grade-4 7.3 (trusted final read)

Read cold: docs/courses/social-studies-grade-4/u07-3.md in full and all 13 pieces (cards-146 to cards-150, evidence-sheet, exit-148-records, exit-masters, opener, relationship-strips, repair-cards, static-inventories, teacher-key). Judged against s07.md, days.csv rows 146 to 150, items.csv rows X146 to X150 (X148a and X148b), P146 to P150, the K and F rows for 146 to 150, H1 to H4, M2a and M2b, plus DEFAULTS.md and UNIT-PLAN.md. Hazards by region, codes, minutes (40 each), owned items (H1 to H4 and M2) and the disaster-content controls agree with the unit plan: no family disaster accounts, adults handle clearance, all invented records are labeled. Exits are fresh, single-ask and fairly keyed. One FIRM was found: the plan stated that data labels s07-X148b as practice, but items.csv holds it as an exit. That is a claim the data does not support. It is fixed in the plan.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-4/u07-3.md:142 | FIRM | claim the data does not support | "data labels s07-X148b practice ... have the data owner reconcile that label". The items.csv row for s07-X148b has check = exit. | Fixed: "data holds both as exits (s07-X148a, s07-X148b). Treat X148b as a supplemental independent check, never a worked practice example." |
| docs/courses/social-studies-grade-4/u07-3.md:91 to 92 | SOFT | duplicate | Day 148 has two **Shape:** lines. | Merge them into one line naming E148a and E148b. |
| courses/social-studies-grade-4/u07-3/cards-147.md | SOFT | piece incomplete | The plan and goal map have practice "reject irrelevant notices / notices that do not match". cards-147 has no mismatched notice to reject. | Add one made-up notice that does not match any record. |
| courses/social-studies-grade-4/u07-3/opener.md:53 | SOFT | misplaced | A day 141 Buffalo Soldiers context line sits in the 7.3 opener. | Remove it (it belongs to 7.1). |
| courses/social-studies-grade-4/u07-3/static-inventories.md:19 | SOFT | US spelling | "cancelled" | "canceled". |
| courses/social-studies-grade-4/u07-3/cards-148.md:21 | SOFT | support load | The notice prints "it does not create rainfall", so P148's "mark the unsupported weather claim" is trivial. The X148b exit is unaffected. | Consider letting children find it. |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: none
For the layers below: d147 needs a mismatched notice if the practice rejects one.

Checked:
- Day rows 146 to 150: Southeast hurricanes and floods, Midwest tornado, flood and drought, Southwest hurricane and drought, West drought and wildfire, Johnstown 1889, settlement change. Codes, minutes, routing (N/E to 151).
- Exits E146, E147, E148a, E148b, E149 and E150 against unit field 5 and items: keys credit equivalent explanations, and the wrong-answer letters are in the register.
- H and M2 shapes. The final flood-wall, uphill and downstream cases and H1 to H4 records are absent from practice.
- Johnstown card: South Fork Dam failure on May 31, 1889, and warnings downstream (NPS). The Joplin school shelters card (NIST).
- Safety: no graphic losses, no reenactment or rescue, clearance stays with adults.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. u07-3.md field 11: the stale X148b practice-label claim is replaced with the data's actual exit labels.
Checks: unitplan.py PASS for u07-3.md; plan.py no lines naming the section; printday.py and keypages.py no FAIL; gate.py 0 new failing lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-4:7.3": {"courses/social-studies-grade-4/u07-3/cards-146.md": "238fc1bab0055c37", "courses/social-studies-grade-4/u07-3/cards-147.md": "466c5b0280fef644", "courses/social-studies-grade-4/u07-3/cards-148.md": "e7d0dc05a1cea5e4", "courses/social-studies-grade-4/u07-3/cards-149.md": "a916947c53bc21bd", "courses/social-studies-grade-4/u07-3/cards-150.md": "7c0c2b5dc3f68ee7", "courses/social-studies-grade-4/u07-3/evidence-sheet.md": "7ec3e5360f95ae59", "courses/social-studies-grade-4/u07-3/exit-148-records.md": "7d24fc833899670b", "courses/social-studies-grade-4/u07-3/exit-masters.md": "ce767bd1e99f4a2b", "courses/social-studies-grade-4/u07-3/opener.md": "1965fd4f4d6d4966", "courses/social-studies-grade-4/u07-3/relationship-strips.md": "d6fcde6171fb7a19", "courses/social-studies-grade-4/u07-3/repair-cards.md": "132f0a05214aa2bd", "courses/social-studies-grade-4/u07-3/static-inventories.md": "f453e9d11dc0d36b", "courses/social-studies-grade-4/u07-3/teacher-key.md": "3649e95e2f688740", "docs/courses/social-studies-grade-4/u07-3.md": "5c554b8b2043686d"}} -->
