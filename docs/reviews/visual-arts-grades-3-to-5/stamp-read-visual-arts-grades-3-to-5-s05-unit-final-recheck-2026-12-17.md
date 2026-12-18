STATUS: PASS
Line: unit visual-arts-grades-3-to-5 05 (trusted final re-check of the fixed text)

The fix (drift 0.061) dropped the proposed section breaks; gave each work an item page and a fuller setting; moved El-Salahi's *The Inevitable* to its actual holder, the Herbert F. Johnson Museum, citing Vigo Gallery, with the Tate page kept as a description; added White Hawk's medium and a dated living basis; marked the Powell poster "attributed" with a 1938 date and a browser check; and corrected the Builds-on and readiness lines to last use: `va-g3-look` day 36 (a respond day after the mid-year check) and `va-g3-craft` day 18. I checked those last-use days against days.csv and both are right. Field 10 now points to the work lines, which carry every URL. PASS.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| s05.md:16 | SOFT | "living, per his gallery's July 2026 page" names no URL. | Add `https://www.vigogallery.com/news/352/` (23 July 2026, "Now 95"). |
| s05.md:17 | SOFT | The talk that grounds "living" (November 19, 2025) is on the Block's events page, not the cited blog post. | Optionally cite `https://www.blockmuseum.northwestern.edu/events/2025/dyani-white-hawk-and-caroline-kent-in-conversation.html`. |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the layers below: none
Checked:
- Met: *Wheat Field with Cypresses*, 1889, 1993.132, object 436535, open access.
- Vigo Gallery: *The Inevitable*, 1984 to 1985, Indian ink on Bristol board, nine panels, Herbert F. Johnson Museum. The 23 July 2026 Vigo news item calls El-Salahi "Now 95" (living).
- Block Museum blog: *They Gifted (Day)*, 2024, color screenprint, marks recall beadwork and quillwork, White Hawk Sičáŋǧu Lakota, born 1976. The Block events page shows her in conversation there on November 19, 2025.
- LOC 2007676133: 1938 Yellowstone poster of Old Faithful, attributed to Chester Don Powell (AIGA, USU exhibit).
- days.csv last use: va-g3-look days 35 and 36 (check and respond), va-g3-craft day 18. Both are retrieved on day 66.
- Day list against days.csv (unitplan.py check PASS).
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:visual-arts-grades-3-to-5:5": {"docs/courses/visual-arts-grades-3-to-5/s05.md": "331a08602e33cdb5"}} -->
