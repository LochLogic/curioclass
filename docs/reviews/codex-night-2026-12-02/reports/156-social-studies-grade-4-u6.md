STATUS: EXPOSED
Run: social-studies-grade-4-u06-20261201-3
Course: social-studies-grade-4  Unit: 6

## Opened before reveal

1. Read `_scratch/keyread/social-studies-grade-4-u06-20261201-3/packet.md`. It showed the student portion of `courses/social-studies-grade-4/u06-7/d132.md`, followed by `courses/social-studies-grade-4/u06-7/practice-132.md`.
2. Ran `python -X utf8 scripts/keyread.py view social-studies-grade-4-u06-20261201-3 courses/social-studies-grade-4/u06-7/retry-grid.svg --for s06-P132-3`.
3. Inspected the rendered grid at `_scratch/keyread/social-studies-grade-4-u06-20261201-3/pictures/00ff145d76347cfd.png`.
4. Ran `python -X utf8 scripts/keyread.py view social-studies-grade-4-u06-20261201-3 courses/social-studies-grade-4/u06-7/response-132.md --for s06-P132-3,s06-P132-4`.
5. Read and filled `_scratch/keyread/social-studies-grade-4-u06-20261201-3/answers.csv`.

**Exposure.** The view in step 4 showed the unassembled adult master for both requested items. After reveal, I found that `d132.md` line 7 designates it as an adult assembly guide and instructs the adult to replace the generic judge caption. I saw that unused caption at `response-132.md` line 26. For s06-P132-3, lines 35 to 40 also showed the alternate map direction. For s06-P132-4, lines 46 to 50 showed the alternate exchange direction and the same three source statements as the student page. Neither item section contained a scoring line. The exchange giveaway below appears on the child's own page.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s06-P132-3 | On a north-up map with 1 km per square, put O at (1,2) for the pond. Draw a thick road line from (0,0) to (3,0) and mark X at (2,0) for the bridge. Show all three symbols in the key. | Those three locations and any consistent symbols. | FAIL | My map matches the key. The supplied grid hides the bottom edge where the entire road and bridge belong. I had to infer the zero row. The recording sheet also tells the child to use a key that Brook Basin does not supply. |
| s06-P132-4 | The worker earns money packing fruit and buys fruit. The business sells packed fruit and buys boxes. The clerk saw packed fruit leave. That supports the shipment only. | Both sales and both purchases, with the freight record supporting the shipment only. | FAIL | The child's notes give away all four buy/sell answers in those very words. The evidence judgment is still worth asking, but the prompt tells the child to use the freight notes for both exchanges. The one freight note only documents a departure. |

## Blocking faults

Page filenames below are relative to `courses/social-studies-grade-4/u06-7/`.

1. **s06-P132-3, missing zero row.** In `retry-grid.svg` line 1, the five white label backgrounds cover the horizontal line at y=220. The vertical lines end above the column numbers, and the left edge has no row numbers. In that line, replace all five occurrences of `y="218" width="45" height="29"` with `y="223" width="45" height="29"`. Immediately before `</svg>`, insert `<g text-anchor="end"><text x="43" y="226">0</text><text x="43" y="181">1</text><text x="43" y="136">2</text><text x="43" y="91">3</text><text x="43" y="46">4</text></g>`. This restores the road's baseline and labels the grid intersections without drawing any answer.
2. **s06-P132-3, missing key implied.** Replace `practice-132.md` line 24 with "On the Brook Basin grid, draw the pond, road, and bridge at the places listed. Make a key that shows what each of your symbols means."
3. **s06-P132-4, gives the answer away.** Replace `d132.md` lines 105 to 107 and the corresponding `response-132.md` lines 46 to 48 with these three records, one per line:
   - "Orchard worker's notebook: I got paid for packing apples today. I spent some of my pay on a bag of fruit."
   - "Packing business's account: Money in from the grocery store for packed fruit. Money out to the box maker for empty boxes."
   - "Freight clerk's log: A truck left the packing business this morning carrying packed fruit."
4. **s06-P132-4, unclear evidence request.** In `data/plans/social-studies-grade-4/items.csv` line 1053 (`stem`, printed at `d132.md` line 108), `practice-132.md` line 30, and `response-132.md` line 50, use "What did the worker sell and buy? What did the packing business sell and buy? Use their records to explain. What part of their story can you check with the freight clerk's log?"

## Small faults

None beyond the wording addressed above.

## Refused by keyread

None.

## Held back

None listed in reveal.md.

## Not checked

Other items, the unrelated timeline picture, and a physical printout. I inspected the supplied grid at its rendered size.
