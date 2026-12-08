STATUS: PASS
Line: section social-studies-grade-2 2.2 (trusted final read)

Read the section plan docs/courses/social-studies-grade-2/u02-2.md in full and all nine pieces in courses/social-studies-grade-2/u02-2/ (blank-cue-sheet, blank-region-frame, cards-exits-21-23, cards-four-places, cards-marsh-town-and-rain-strip, cards-regions, cards-repairs-22-23, key-exits-21-23, opener). I judged them against s02.md, the days.csv rows for days 21 to 23, and the items.csv rows s02-X21 to X23d and P21 to P23. As found, the read had two FIRMs. Two spoken asks the data gives the section were missing from the exit card and the plan, so they were never asked on their day. The globe routine in the supported-work block could not cover the class (shared with 2.1). Both are fixed. The climate content is right for the grade: weather against climate, colder higher up, the windward and lee sides of a ridge, cold deserts, and regions without job destiny.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-2/cards-exits-21-23.md:22, 28; u02-2.md:28-29, 78-80, 89-91 | FIRM | spoken ask named but never asked | X22e (near the equator) and X23d (the Dune Flat farmer) are in items.csv, days.csv and the built key, but they were on neither the exit card nor the plan. Days.csv maps "near the equator" only to X22e. | Added "Is it often warm or cold on low land near the equator?" to the day 22 spoken list and "On Dune Flat, say one thing a farmer might do because little rain falls there." to the day 23 list. Plan field 3, the exit lines and the evidence lines now read X22 to X22e and X23 to X23d, with the data's answers. |
| u02-2.md:64, 76, 87 | FIRM | cannot run in its minutes; contradicts unit plan field 5 | Supported work gave each day's six "four globe locations 15 seconds each". Under the record's rotation that leaves most children without their 12 globe places by day 27 (see 2.1). | Day 21 now reads: "the day's six at the globe (about 20 seconds each, 2 minutes) and five children's globe turns (twelve places, about 2 minutes each, 10 minutes; record sheet)." Days 22 and 23 read "and five globe turns, as on day 21". |
| u02-2.md:28 | SOFT | garbled note | "Birch Ridge (invented; renamed from Birch Ridge, which grade 1 already uses)" names the same place twice. If grade 1 really uses Birch Ridge, the exit reuses an earlier name. | Check grade 1. Keep the name if it is unused, and drop the rename note. |
| u02-2.md:41 | SOFT | runnable | The E row sends a small group to "Pairs work" on day 23, but day 23 has no pairs part. The pairs talk sits inside Regions. | "a small group in the supported-work block's last 3 minutes". |
| u02-2/cards-four-places.md:35 | SOFT | teacher-level accuracy | "Higher is colder because the ground warms the air near it" leaves out the main reason, rising air expanding and cooling. | Add: "and rising air spreads out and cools". |
| u02-2.md:119 | SOFT | stale | "Still to make" lists cards that now exist as pieces. | List only what is still missing (sources.csv rows). |
| s02.md goal map day 23 against u02-2/cards-regions.md | SOFT | layer note | The unit plan's goal map names Dune Flat and Salt Plain as the practice cards, but they are the exit cards. The section correctly keeps them for the exit. | Listed below for the layer above. |

Counts: 2 FIRM, 5 SOFT.

Items whose printed task or key changed: none. The X22e and X23d asks were added to the exit card word for word from their item rows. No stem or key changed.
For the layer above:
- s02.md field 5, goal map day 23: the practice shape should name the taught region cards, not Dune Flat and Salt Plain, which are the exit cards.
- s02.md field 5, day 23 exit: the stem differs from the item rows. The unit plan has "Circle the true sentence: Crops here need added water", but no item carries it.
For the layers below: days 21 to 23 should hear X22e and X23d, and should use the five-turns-a-day globe routine.

Checked:
- days 21 to 23 against days.csv and s02.md: kinds, codes, errors B, C, L, M, D, E, K, O and F
- every exit against its item and key, with new cases kept apart from the taught ones (Birch Ridge apart from Granite Peak; Dune Flat and Salt Plain apart from the region cards)
- minutes: 39, 37 and 39
- facts: weather and climate, the rain shadow, cold deserts, the equator
- sensitivity: no home or family-weather questions, and no job destiny
Not checked: day files.

The read found 2 FIRM. Fixed and re-checked:
1. cards-exits-21-23.md and u02-2.md: X22e and X23d added to the spoken lists, field 3, the exit lines and the evidence lines.
2. u02-2.md days 21 to 23 supported work: the day's six plus five 2-minute globe turns, 12 minutes.
Checks: unitplan.py PASS for u02-2.md. plan.py: only the course-wide shape-note lines for days 21 to 23, which are in the baseline. keypages.py check: 0 lines. printday.py check: OK. gate.py: 0 failing findings against the baseline and no "changed upstream" line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:2.2": {"courses/social-studies-grade-2/u02-2/blank-cue-sheet.md": "b0624c3dd5e0263c", "courses/social-studies-grade-2/u02-2/blank-region-frame.md": "ab6dc42b30aa965e", "courses/social-studies-grade-2/u02-2/cards-exits-21-23.md": "2fbd00229a688559", "courses/social-studies-grade-2/u02-2/cards-four-places.md": "62fd5b6c2ade56a2", "courses/social-studies-grade-2/u02-2/cards-marsh-town-and-rain-strip.md": "cfe587fafce7b905", "courses/social-studies-grade-2/u02-2/cards-regions.md": "a6b755a44a20d78e", "courses/social-studies-grade-2/u02-2/cards-repairs-22-23.md": "bca9811f9bc3c62e", "courses/social-studies-grade-2/u02-2/key-exits-21-23.md": "5ccebb3c75e132d7", "courses/social-studies-grade-2/u02-2/opener.md": "c599a9b7803ac425", "docs/courses/social-studies-grade-2/u02-2.md": "ad70facd486a4dbb"}} -->
