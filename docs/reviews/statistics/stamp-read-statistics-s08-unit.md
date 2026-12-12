STATUS: PASS
Line: unit statistics 08

I read s08.md in full with its rendered facts, the frame, scope and sequence, all 19 scope rows, the progression rows and their handoffs, and the shared math and statistics guidance. As found, it failed on coin collection timing, the justification for independent samples and the data for the two-proportion part of lab 10.5. The fixes keep the sitting, the three owned outcomes and all day rows intact.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:80 | FIRM | statistical reasoning | The model answer treats unmatched rolls as proof of independent random sampling. Two convenience samples could also have no matches. | Cite the independent simple random draws in the stem, then explain the absence of pairing separately. |
| s08.md:22,24 | FIRM | sequence | Drawing both samples on day 117 leaves no collection on day 119 as required by the scope. Only 117 and 120 have scales in days.csv. | Draw the older sample on 117 and the newer IDs from the record sheet on 119. Weigh each sample in class on its scheduled scale day. |
| s08.md:108 | FIRM | source map | A single site sample or one Colorado sample cannot supply the two independent file proportions specified by frame line 186 for lab 10.5. | Keep the one-sample contrast and reuse the two state files' counts and denominators in the day 132 design sort. |
| s08.md:50 | SOFT | retrieval | The glider prompt splits the shuffle and the judgment into two questions. | Ask for one assessment of the gap supported by the shuffle rule and tail fraction. |
| s08.md:90 | SOFT | exit | Deriving bounds for a named stock leaves their interpretation implicit. | Ask for a sentence interpreting the calculated bounds for that stock. |

Counts: 3 FIRM, 2 SOFT.

For the layer above: Clarify scope-and-sequence.md:98 to say “collect (draw the older sample on day 117 and the newer sample on day 119, weigh them in class on days 117 and 120 respectively).” This distinguishes the collection dates from the equipment dates in days.csv. Both fit without changing a day row.
For the layers below: none

Checked:
- All six displayed fields match days.csv verbatim. Days 117 to 135 have 10 understanding, 3 fluency, 4 application, 1 check and 1 respond day. Checked section boundaries, codes, models, MP2, MP5, earlier work, unit 9, Check 3 and the investigation. Day 130 retrieval takes 4 + 3 + 3 = 10 minutes. Shuffle rates are 2.8% and 33%.
- Checked CUR-ST.16 through CUR-ST.18 against progression wording, the returning CUR-ST.13 and named CCSS prerequisites. The rendered facts have generic missing-code and base-text labels. The written plan identifies the elective file and the frame's actual base.
- Recomputed timer mean 62, s = 3, t = 2 and bounds 59.694 to 64.306 seconds. Drawer changes total 18 with mean 2, s = 1.5, t = 4 and bounds 0.847 to 3.153 newtons. Welch degrees of freedom 36.923 round down to 36. The felt interval is 1.132 to 6.868 meters and t = 2.828. The strict rejection rule agrees at an endpoint.
- Checked [cent mass](https://www.usmint.gov/learn/coins-and-medals/circulating-coins/penny), [station periods](https://www.ncei.noaa.gov/products/wmo-climate-normals), [the dated city listing](https://city.milwaukee.gov/dcd/city-real-estate/cityhouses/-extended-listed-with-city) and [the home costs lab](https://openstax.org/books/statistics/pages/8-4-confidence-interval-home-costs). The archive PDF did not open. The published lab calls for sourcing a listing, and the plan uses supplied prices only for a coverage critique.
- Checked exit and practice shapes, teaching order, item owners, teacher samples and look-fors, error responses, language access, privacy, family choices, supplies and paper alternatives. Three scales serve 15 pairs in parallel in 5 × 2 = 10 minutes. Day 134 takes 5 + 12 + 10 + 16 + 5 + 2 = 50 minutes. Marking takes 120 minutes outside class. Day 135 takes 5 + 10 + 5 + 21 + 5 + 4 = 50.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Field 5 now bases independence on the two random draws in item 3.
2. Field 2 separates the two draws and preserves the scheduled weighing days. Each draw takes 15 of 150 coins.
3. Field 5 restores both file samples for lab 10.5 alongside the method-choice contrast.

unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.
<!-- read-hashes {"unit:statistics:8": {"docs/courses/statistics/s08.md": "aec0fde0caaa0a22"}} -->
