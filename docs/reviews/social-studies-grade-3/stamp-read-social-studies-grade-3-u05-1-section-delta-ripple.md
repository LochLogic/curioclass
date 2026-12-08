STATUS: PASS
RIPPLE: none

Small-change read of section 5.1 (days 90 to 92) against the layer-above diff: s05.md field 5 (Owner column, exit row 90 now the Mill Creek Dock Card, D1.1 row now R1 and R1b from the revised day 90 exit, Seloy no longer in dossier B), items s05-R1 and s05-R1b (now "Day 90 exit, revised. Who besides the town clerk ..."), sources U5A (Seloy not used in dossier B). No own file changed since the full read. The three layer-above notes that read raised (exit row 90, R1/R1b stems, Owner column) are now settled above, and E90/E90b in the plan, cards and key agree with the new exit row and with R1/R1b. The change above left two places where the plan now contradicts the unit plan on who scores what and on what day 120 uses; both are fixed. Days.csv rows 90 to 92 are unchanged.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u05-1.md:25 | FIRM (fixed) | Plan said the section owns D1.1.3-5 on day 120; s05.md field 5 now gives the D1.1 row (R1, R1b) to section 5.8, and items s05-R1/R1b are section 5.8. | "Unit assessment items owned: none. D1.1.3-5 is judged on day 120 (R1 and R1b, owned by section 5.8, unit plan field 5) from the revised day 90 exit set here." |
| docs/courses/social-studies-grade-3/u05-1.md:12 | FIRM (fixed) | "every other Seloy fact waits for day 97 and the day 120 packet": the unit plan's sources now list Seloy for 90 and 97 only, and U5A says it is not used in dossier B (Q8's B passage is U5R9). | "every other Seloy fact waits for day 97 (rule 4); the day 120 packet uses no Seloy card." |
| docs/courses/social-studies-grade-3/u05-1.md:28 | SOFT | "it replaces the unit plan's Seloy exit, which would repeat the hook" is now stale: s05.md exit row 90 is itself the Mill Creek Dock Card. | Drop the parenthetical clause, or say "as in the unit plan". |
| courses/social-studies-grade-3/u05-1/opener.md:17 | SOFT | "A town named Seloy" is right per U5A, but U5AG (new) records Seloy as the principal chief whose town it was; a teacher may be asked. | Optional: "Seloy's town, home to Timucua people". |

Fixed and re-checked:
1. u05-1.md:25, ownership line rewritten to match s05.md field 5 and items s05-R1/R1b; re-read against both, now agrees.
2. u05-1.md:12, the day 120 packet claim removed; re-read against s05.md sources and U5A, now agrees; line 113 already said day 97 only.
Checks: `unitplan.py check social-studies-grade-3` PASS on every file including u05-1.md. `printday.py check social-studies-grade-3`: 8 FAIL lines, s05-S1 to s05-S8 (day 120) print on no piece; these are section 5.8 items added above, not this section's.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-3:5.1": {"courses/social-studies-grade-3/u05-1/blank-day90-record.md": "a8091ccd001ebacb", "courses/social-studies-grade-3/u05-1/cards-day90.md": "0057028e4d5b5bd1", "courses/social-studies-grade-3/u05-1/cards-day91-strips.md": "b60793e5829ddc86", "courses/social-studies-grade-3/u05-1/cards-day92-rounds.md": "c399c841f84ac7c8", "courses/social-studies-grade-3/u05-1/cards-exits-90-92.md": "046d6c957593f0ac", "courses/social-studies-grade-3/u05-1/family.md": "9643fcd85337e0cd", "courses/social-studies-grade-3/u05-1/key-day92-answers.md": "2e5772f6c75827bd", "courses/social-studies-grade-3/u05-1/key-exits-90-92.md": "4cc5ccd1bec9c925", "courses/social-studies-grade-3/u05-1/opener.md": "22e45391058b2605", "courses/social-studies-grade-3/u05-1/record.md": "bb5fd7eac912eca3", "docs/courses/social-studies-grade-3/u05-1.md": "c59af9b014f7be8f"}} -->
