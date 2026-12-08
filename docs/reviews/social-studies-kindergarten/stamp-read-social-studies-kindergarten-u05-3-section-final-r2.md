STATUS: PASS
Line: section social-studies-kindergarten 5.3 (trusted final read)

Read the section plan docs/courses/social-studies-kindergarten/u05-3.md in full and all eight pieces in courses/social-studies-kindergarten/u05-3/: the opener, Two Celebrations, the day 49 pictures, exit cards 48 and 49, the day 50 hearing cards and key, the day 51 fresh tries, and the same-and-different chart. I judged them against s05.md (items 7 and 8, the day 50 and 51 administration, the tradition sources) and the days.csv rows for days 48 to 51. As found, there was one FIRM: the opener said days 48 and 49 "are 30 minutes", while the plan's day 48 parts total 25. That is fixed.

I web-checked the Japanese American National Museum blog. It gives the festival date as January 8, 2023, and names mochitsuki, a koto performance, candy sculptures and large-scale calligraphy, so the cards' facts hold.

The timings are as follows:
- Day 48: 25 minutes.
- Day 49: 30 minutes. Its 17 supported minutes hold 5 for symbols, 7.5 for item 7 and about 4 for holidays.
- Day 50: 20 minutes, or 30 on the long route.
- Day 51: 20 minutes. Twelve children at 50 seconds take 10 minutes.

Religious practice is described only, no child is asked about family, and the invented towns are marked.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-kindergarten/u05-3/opener.md:12 | FIRM | self-contradiction (time) | "Days 48 and 49 are 30 minutes", but the plan's day 48 parts sum to 25 (2+4+6+11+2). | Done: "Day 48 is 25 minutes and day 49 is 30 minutes". |
| courses/social-studies-kindergarten/u05-3/cards-day49-pictures.md:18 | SOFT | measure | Item 7 is scored on day 49 from invented Bay Town and Mill Town, which "stand for no real group". That is a weaker match to "people from different cultural backgrounds" than the reserved real-tradition cards. It is allowed by the unit plan ("new cards"). | Consider sourced real-tradition cards for the scored hearing; no change now (the item just passed a blind key read). |
| courses/social-studies-kindergarten/u05-3/pages-day50-hearing.md:14 | SOFT | picture spec | The unit plan's item 1 scene has "Washington and Lincoln portraits"; the card has "two framed drawings of people in old-fashioned clothes". | "two framed drawings of Washington and Lincoln (our drawings, not copied portraits)". |
| courses/social-studies-kindergarten/u05-3/sheet-same-and-different-chart.md:21 | SOFT | wording | "The record notes one look-for:" is followed by three look-fors. | "three look-fors". |
| docs/courses/social-studies-kindergarten/u05-3.md:66 | SOFT | plan drift | The unit plan hears all 30 revised symbol whys on day 48 (10 minutes); the section splits them 15 and 15 across 48 and 49. The arithmetic works, but it differs from the unit plan's administration. | Note it under the unit plan's "ours, untested" timings, or keep it as is. |
| courses/social-studies-kindergarten/u05-3/cards-day51-fresh-tries.md:24 | SOFT | ask | The tradition fresh try asks only "What is the same?", so it cannot re-check F or M. | Add "What is different?" if the card is revised. |

Counts: 1 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: none
For the layers below: none

Checked:
- The plan against s05.md and days.csv 48 to 51.
- Items 7 and 8 ownership and the E11 to E13 ids.
- The exits E48 and E49 against the unit exit table. E49 avoids latkes and mochi, and its key credits "special food" while excluding "people sharing" for the plate-only card.
- The day 50 hearing arithmetic: 18 x 50 seconds = 15 minutes, and 12 x 50 seconds = 10 minutes.
- Facts and makers of every tradition card; I web-checked the museum blog.
- Sensitivity: no tasting, play, singing or prayer, and no scene stands for all families.

Not checked: day files.

The read found 1 FIRM. Fixed and re-checked:
1. opener.md now states the day lengths as the plan's parts give them.

Checks: unitplan.py PASS for u05-3.md. plan.py: no lines name u05-3. gate.py: 0 new failing findings (one new note line for the opener only). Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:5.3": {"courses/social-studies-kindergarten/u05-3/cards-day49-pictures.md": "a4506d8088d72541", "courses/social-studies-kindergarten/u05-3/cards-day51-fresh-tries.md": "33796b29fcb755a6", "courses/social-studies-kindergarten/u05-3/cards-exit-48-49.md": "0ece0dd6aac7ea48", "courses/social-studies-kindergarten/u05-3/key-pages-day50-hearing.md": "7ba63073cb30b910", "courses/social-studies-kindergarten/u05-3/opener.md": "2f2dcf522c4d343e", "courses/social-studies-kindergarten/u05-3/pages-day50-hearing.md": "0c6133669b7607c9", "courses/social-studies-kindergarten/u05-3/readaloud-two-celebrations.md": "c6e073978f44078d", "courses/social-studies-kindergarten/u05-3/sheet-same-and-different-chart.md": "9f02d82051473548", "docs/courses/social-studies-kindergarten/u05-3.md": "bf29e5d8f90b104f"}} -->
