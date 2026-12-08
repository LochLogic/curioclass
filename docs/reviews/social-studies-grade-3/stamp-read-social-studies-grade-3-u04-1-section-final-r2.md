STATUS: PASS
Line: section social-studies-grade-3 4.1 (trusted final read)

Read the section plan docs/courses/social-studies-grade-3/u04-1.md in full and its 16 pieces (opener, record, family, hook, rain map, question board, importance and supporting-question records, relationship strip, Pond Day, Seed Pot and sort cards, day 74 source cards, exit cards and both keys), against s04.md, days.csv and the items.csv and wrongs.csv rows for days 72 to 74. As found, the day 74 source cards did not match the unit plan: they paraphrased Grignon's interview where the unit plan fixes his exact words, they changed the textbook page text the unit plan fixes, and the basket card was text only, with no photograph of the object. These are 3 FIRM, all fixed in the piece. The plan, the exits and the keys otherwise agree with the data. Timings are 40 minutes each day.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-grade-3/u04-1/cards-day74-sources.md:12 | FIRM | contradicts layer above; source claim | Card 1 gave Grignon's words in our paraphrase and said "made 25 August 2014". The unit plan says to preserve his excerpt and gives 25 August 2014 as the publication date. A paraphrase is not the oral history the sort calls primary. | Done: quote "In the fall, we had wild rice. Then wintertime was a time of fishing again, and doing hunting." with his name, "published 25 August 2014" and the transcript check date. The frontmatter credit is updated to match. |
| courses/social-studies-grade-3/u04-1/cards-day74-sources.md:18 | FIRM | contradicts layer above | The textbook page text differed from the unit plan's "factual text fixed here". | Done: print the unit plan's three fixed sentences. |
| courses/social-studies-grade-3/u04-1/cards-day74-sources.md:14 | FIRM | piece contradicts plan; sort key | The basket card was text from the catalog record, with no photograph. Children would be classifying a description, not the object the key calls primary. | Done: added "Print the museum's photograph of the basket on this card, with the museum's credit and notice beside it." |
| courses/social-studies-grade-3/u04-1/cards-exits-72-74.md:26 | SOFT | layer above disagrees | E74 is the Snow Records Card (items.csv s04-E74), but days.csv day 74 note and s04 field 5 say "Garden Records". The section follows the item row. | For the layer above. |
| courses/social-studies-grade-3/u04-1/cards-day73-sort.md:15 | SOFT | piece gap | Card 4 (School History Book) names no maker, and card 2 has no date, but the strip asks "Who made it" and "When". | Add "Written by a town historian" to card 4 and "Dated the day of the fair" to card 2 when next edited. |
| courses/social-studies-grade-3/u04-1/cards-day74-sources.md:14 | SOFT | source to check | "28 by 28 centimeters" and "bought from her in 1985" are not on the unit plan. The NMAI page refused an automated read. | Browser check of NMAI_271238 by the lead. |
| courses/social-studies-grade-3/u04-1/key-exits-72-74.md:31 | SOFT | wrong-letter fit | E73's wrong "Record 2, the history" is filed under x, while the plan files it under D. No score changes. | wrongs.csv: file it under D. |

Counts: 3 FIRM, 4 SOFT.

Items whose printed task or key changed: none. Only the source cards changed; P74a's key, "David Grignon, in 2014", still holds.
For the layer above: in days.csv, change the day 74 note "exit uses new Garden Records" to "Snow Records", and change the s04.md field 5 row 74 to the Snow Records Card (neighbor's same-day note, town weather history). In wrongs.csv, file the s04-E73 wrong "Record 2, the history" under D.
For the layers below: none.

Checked:
- Days, kinds, codes, exits E72 to E74, retrieval R72 and R73, against days.csv, items.csv and s04 fields 4 and 5.
- Every exit and practice key against its printed card. The keys are fair, and no item is printed on two pages.
- The Penobscot hook facts (Chief and Council, Indian Island) and the day 74 source facts against the unit plan.
- Sensitivity: no child is asked about home or family, no impersonation, no replicas.
- Minutes: 72, 73 and 74 each total 40.
- unitplan.py, plan.py, printday.py, keypages.py and gate.py.

Not checked: day files.

The read found 3 FIRM. Fixed and re-checked:
1. cards-day74-sources.md Card 1: his exact excerpt, the publication date and the credit.
2. cards-day74-sources.md Card 4: the unit plan's fixed text.
3. cards-day74-sources.md Card 2: the photograph and notice instruction. The frontmatter credit is corrected.

Checks: unitplan.py PASS for u04-1.md. plan.py shows only the course-wide shape-note lines (baseline). printday and keypages show no FAIL. gate.py shows 0 new failing lines. Result after fixes: PASS.

## Re-check after the layer-above changes (small-change read)

RIPPLE: none
Delta read of section 4.1 after the layer-above pass. The unit plan now names the day 74 exit the Snow Records Card (field 5 row 74 and the goal map), days.csv day 74 says Snow Records, and wrongs.csv files the s04-E73 wrong "Record 2, the history" under D. All three were this section's earlier "For the layer above" asks, and the section plan, the exit cards and the rebuilt key-exits-72-74.md now agree with them. The key change (E73 wrong under D, "the later history taken as primary for every question") is right: register D covers author or publication format taken as making a source primary for every event, and no score changes. The new Q1 (B and D, owned here by the skeleton) still sits with the plan's note that its parts are taught on 72, 75 and 84. No FIRM.

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/u04-1.md:43 | SOFT | Error table row D's right example still says "the gardener made it on planting day", from the retired Garden Records exit; the exit is now Snow Records. | When next edited, say "The note is primary: the neighbor wrote it the morning of the snow." |

For the lead (not this node): the generated "Day list" table at the end of s04.md still shows the old days.csv notes (day 74 "Garden Records", day 78 "Cherokee Removal Exit Card"); regenerate it with plan.py tables.

<!-- read-hashes {"section:social-studies-grade-3:4.1": {"courses/social-studies-grade-3/u04-1/blank-day72-importance-record.md": "e9251e3fa2fb75a4", "courses/social-studies-grade-3/u04-1/blank-day72-supporting-question-record.md": "80475eb9973544e6", "courses/social-studies-grade-3/u04-1/blank-day73-relationship-strip.md": "7614c94e79433012", "courses/social-studies-grade-3/u04-1/cards-day72-hook.md": "158f1bcce996c20c", "courses/social-studies-grade-3/u04-1/cards-day72-question-board.md": "d07d6685146fec69", "courses/social-studies-grade-3/u04-1/cards-day72-rain-map.md": "b96c4bac133e1843", "courses/social-studies-grade-3/u04-1/cards-day73-pond.md": "414876b5b708dd9e", "courses/social-studies-grade-3/u04-1/cards-day73-seed-pot.md": "bc8188ebce739867", "courses/social-studies-grade-3/u04-1/cards-day73-sort.md": "e34c603c9c177af4", "courses/social-studies-grade-3/u04-1/cards-day74-sources.md": "3b4c1a6bd0a4868c", "courses/social-studies-grade-3/u04-1/cards-exits-72-74.md": "786e6be542d9f8b8", "courses/social-studies-grade-3/u04-1/family.md": "e8a6f4ea2ad134ef", "courses/social-studies-grade-3/u04-1/key-exits-72-74.md": "b8f7aedbabbf070b", "courses/social-studies-grade-3/u04-1/key-sorts-73-74.md": "de673af434542472", "courses/social-studies-grade-3/u04-1/opener.md": "48a4bdc2ffe40fe8", "courses/social-studies-grade-3/u04-1/record.md": "6ae47aafcfab64f8", "docs/courses/social-studies-grade-3/u04-1.md": "b2fa1b77e1fde9c4"}} -->
