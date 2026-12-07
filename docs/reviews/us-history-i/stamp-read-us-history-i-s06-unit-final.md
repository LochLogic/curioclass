STATUS: PASS
Line: unit us-history-i 06 (trusted final read)

I read docs/courses/us-history-i/s06.md in full. I judged it against the unit 6 row and every line in frame.md that names the unit, the unit 6 section of the scope and sequence, the days.csv rows for days 96 and 97 to 109, the progression rows us1-jim-crow and us1-native-west, the lens, STANDARD.md, DEFAULTS.md and the MA.USI.T5.7, T5.8 and T6.5 lines. As found, the plan matched days.csv in every mechanical field. Its reserved packet of court, treaty and statute sources is accurate (Cumming 1899, the Howard charter of 1867, Fort Laramie article XII, Sioux Nation 1980, Dawes section 5, Elk, Wong Kim Ark, Yick Wo, Minor, the 1855 and 1870 acts). Its day 108 timing fits: 5 + 8 + 10 + 16 + 11 = 50. Its current-law note on Trump v. Barbara (June 30, 2026) checks out. It had two hard faults. First, the teacher background said the day 101 Huckleberry Finn excerpt is "Huck's deliberation only and ends before the letter scene's slur". That is false: the deliberation before the letter and the letter itself both contain the slur, and the slur-free stretch comes after the letter. A teacher following the note could print a slur (rule 6). Second, the Carried line used the region model on day 102, but the frame's models table says region is not used after unit 5. Both are now fixed. The read passes.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s06.md:155 | FIRM | wrong fact, safety (rule 6) | The note placed the slur-free chapter 31 excerpt in Huck's deliberation "before the letter scene's slur". The slur occurs in the deliberation and in the letter; only the stretch after the letter is free of it (checked against the chapter text). | Now names the excerpt: from "I felt good and all washed clean of sin" to "and tore it up". It states that the deliberation and the letter are left out. |
| s06.md:24 | FIRM | contradicts frame (models) | "Revise region to show overlapping homelands on 102", but frame models: region is used in unit 5 only, then none. | Now "use map-scale to show overlapping homelands on 102" (map-scale is a unit 6 model in the frame and in us1-native-west). |
| s06.md:102 | SOFT | exit gives away the assessment | The day 102 invented consent case rehearses the exact comparison of W1 and W2 that item 3a asks. | Section plan: a different consent question (for example, who signed, and for whom). |
| s06.md:107 | SOFT | one ask | The day 107 exit sorts three claims and also explains voting; several other exits stack asks too. | Score one ask. |
| s06.md:20 | SOFT | wording | "Day 107 teaches Elk, Wong and Yick Wo", while C2 and C3 reserve those opinions' passages. Consistent (facts and holdings only), but easy to misread. | Add "(facts and holdings only)". |
| s06.md:97 retrieval row | SOFT | crowded warm-up | Day 97's warm-up holds both the removal retrieval and Gap 1's repair, with a fallback to 102. | Keep the retrieval on 102 and 104, as the scope sets it. |

Counts: 2 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: none (no u06-*.md section plan exists). When day 101 is written, it must cut its excerpt from the post-letter stretch only.

Checked:
- Day span 97 to 109, sections 6.1 and 6.2, kinds (7/4/1/1), goals, codes and notes against days.csv (all match)
- Readiness on day 96 (ss5-jim-crow); retrieval of removal and sovereignty before 102 and 104; Since Time Immemorial credit on 104 and 105
- Compelling question answered inside the day 108 assessment (item 4), as the scope says; frame candidates (Chinese and Mexican American West on 107; Populists dropped)
- Facts on every reserved source; Trump v. Barbara (Roberts for five, Kavanaugh concurring in the judgment, 6 to 3 judgment); boarding school report Vol. II (973, July 2024) and the October 2024 apology; Wounded Knee medals, 2025; Black Hills award refused
- Sensitivity controls: lynching, Wounded Knee and boarding schools named plainly, a choice of text, nations today, slurs, Chinese American and Mexican American study for day 107
- unitplan.py check

Not checked: section plans, days, items.

The read found 2 FIRM. Fixed in the unit plan and re-checked:
1. s06.md:155: the Huckleberry Finn excerpt is now the slur-free stretch after the letter, with the deliberation and the letter left out.
2. s06.md:24: day 102 uses map-scale, not region, matching the frame's models table.
unitplan.py check: 0 failures on s06.md. Result after fixes: PASS.

<!-- read-hashes {"unit:us-history-i:6": {"docs/courses/us-history-i/s06.md": "04df15da102d9900"}} -->
