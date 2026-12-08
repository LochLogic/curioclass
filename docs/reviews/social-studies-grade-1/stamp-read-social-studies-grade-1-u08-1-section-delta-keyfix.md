STATUS: PASS
RIPPLE: none

Small-change read of section 8.1: the new "How a revised record earns credit" paragraph in record.md, the salary wording and error H row in u08-1.md, and the parent s08.md diff (salary limits, day 81 retrieval, item 6 "Say why or why not", rows 85 to 90, day 86 tokens). The salary wording in u08-1.md (field 1 and row H) now matches s08's limits line, items.csv s08-E1a and packet Part 1. Day 81 retrieval in u08-1.md already matches the new s08 row 81. Item 1 to 3 and 5 look-fors in record.md match the sheets and items.csv. Two record.md look-fors contradicted the key on what is scored, while saying "the key, items.csv, says the same". Both were FIRM, both are fixed in this node's own file, and the node passes after the fix. No day page restates these look-fors, so nothing below needs a look.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| courses/social-studies-grade-1/u08-1/record.md:24 | FIRM (fixed) | Item 4 listed "the same price, 9, written or said" as a needed look-for, so a child who left it out would go on the day 92 list. items.csv s08-E4 calls the same price "a strong extra, not a needed part", and s08 item 4 requires only both practices. | Made the price a strong extra, not a needed part. |
| courses/social-studies-grade-1/u08-1/record.md:26 | FIRM (fixed) | Item 6 credited the saver's amount on My Bank Page with no condition. items.csv s08-E6 says that when the day 92 fresh bank card is marked, its circle decides the step, and the page meets only for a child who does not mark the card. | Added that a child who marks the fresh bank card is scored on that circle for the saver step. |
| courses/social-studies-grade-1/u08-1/record.md:25 | SOFT | Item 5 counts "a later purchase ... in its box". s08 item 5 requires all three purposes, but items.csv s08-E5a/E5b give page credit only for the gift and the emergency circle. | For the lower layers: items.csv E5a could name the purchase box. |

For the lower layers
- data/plans/social-studies-grade-1/items.csv s08-E5a: the revised My Saving Page's later-purchase box earns no step, though s08 item 5 requires all three purposes.

Fixed and re-checked
- record.md item 4 and item 6 bullets edited. Re-read lines 19 to 28: the paragraph's frame ("A look-for that no page and no hearing shows stays blank", "the key says the same") now holds for every bullet, and line 17 ("items 1 to 6 are scored from the revised records") stays true, with item 6's single exception scoped to that bullet. unitplan.py check social-studies-grade-1: PASS (all). printday.py check social-studies-grade-1: every check item prints on a page of its own day.

<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-grade-1:8.1": {"courses/social-studies-grade-1/u08-1/cards-bread-and-jam-chains-day-82.md": "0e91d25937579b58", "courses/social-studies-grade-1/u08-1/cards-class-store-flyers-day-84.md": "aeafbd1124d6881a", "courses/social-studies-grade-1/u08-1/cards-exits-81-84.md": "615c31adbd617ac3", "courses/social-studies-grade-1/u08-1/cards-goods-and-services-day-83.md": "308ccee28c6e195e", "courses/social-studies-grade-1/u08-1/cards-pilar-noor-hal-day-81.md": "a555818c030a3972", "courses/social-studies-grade-1/u08-1/cards-repairs-section-8-1.md": "ea1a3d78e40c5a2a", "courses/social-studies-grade-1/u08-1/family.md": "81de6f10c392ffa7", "courses/social-studies-grade-1/u08-1/opener.md": "7748c2cae4b56430", "courses/social-studies-grade-1/u08-1/record.md": "438e51f88a526282", "courses/social-studies-grade-1/u08-1/sheet-my-earning-page-day-81.md": "ffc32570c1f19a22", "courses/social-studies-grade-1/u08-1/sheet-my-flyer-page-day-84.md": "4b55842e0636bb45", "docs/courses/social-studies-grade-1/u08-1.md": "d95bf4d68ece8e1a"}} -->
