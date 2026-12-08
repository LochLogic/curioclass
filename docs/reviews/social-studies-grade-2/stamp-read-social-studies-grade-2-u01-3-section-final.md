STATUS: PASS
Line: section social-studies-grade-2 1.3 (trusted final read)

I read the section plan docs/courses/social-studies-grade-2/u01-3.md in full and all 9 of its pieces: the opener, the claim frame, the North America sheet, the paper shell, the Mercator card and cut-outs, the North America cards, the day 12 repair cards, and exit cards 9 to 12 with their built key. I judged them against s01.md, the days.csv rows for days 9 to 12, the s01 rows of items.csv and wrongs.csv, and UNIT-PLAN.md. The projection content is right: Mercator keeps local shapes and draws a constant compass course straight but enlarges high latitudes; Gall-Peters keeps relative area but stretches shapes; Greenland looks about the size of Africa on a Mercator map. The North America facts are right. The safety controls hold: the teacher alone tears the shell and handles a peel, children never cut, and no place or people are ranked by drawn size. Each day sums to 35 minutes. I found no FIRM fault.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-2/u01-3.md:49; cards-mercator-and-cutouts.md:14 | SOFT | instrument claim | The pieces say a Greenland cut-out made from the Peters card "fits the globe" and that children see the sizes "by laying the cut-outs on the globe". A cut-out matches a globe only if both are printed at the same scale. | Say that the cut-outs show true sizes compared with each other, or print them at the class globe's scale. |
| courses/social-studies-grade-2/u01-3/cards-exits-9-12.md:14 | SOFT | ambiguity | A salad bowl "lies flat" on a table in everyday speech, so the X9 distractor can confuse children. | Use a ball or half an orange skin in a future revision. |
| docs/courses/social-studies-grade-2/u01-3.md:93 | SOFT | print | The day 12 key has "blue ripples", but everything prints in black and white (unit field 8, and the pieces say "ripples"). | Drop "blue". |
| courses/social-studies-grade-2/u01-3/cards-exits-9-12.md:18 | SOFT | heading | The day 10 card heading says "two islands", but the card and X10 show two lakes. | Change "islands" to "lakes". |
| docs/courses/social-studies-grade-2/u01-3.md:31 | SOFT | plan paraphrase | E12's prompt differs from the printed stem of s01-X12 ("By each number, write one North American name for the kind of place the arrow points to"). | Copy the stem. |

Counts: 0 FIRM, 5 SOFT.

Items whose printed task or key changed: none
For the layer above: wrongs.csv s01-X10c: the error letter "x" on "It keeps all the sizes right." becomes G, with the note "takes the Mercator map as keeping what a flat map cannot".
For the layers below: none

Checked:
- Agreement with s01.md items 2 and 5 and the day 9 to 12 exits, and with days.csv days 9 to 12 (goals and "shows").
- Keys X9 to X12b: every right answer is credited. X12 scores the kind of label, not its location, so it is practice only. X11 cannot be answered from the stem without the day 10 idea.
- The projection, Greenland and Africa, and North America facts.
- Native nations note on the day 12 map.
- Safety with the shell, the peel and the cups.
- Minutes, including day 12's 4 minutes of label writing.

Not checked: day files.

The read found 0 FIRM. Fixed and re-checked: none

Checks: unitplan.py passes for u01-3.md. plan.py: only the baselined "shape-note" FAIL lines name u01-3.md (days 9 to 12). printday.py and keypages.py report no FAIL. gate.py shows no new failing line. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-grade-2:1.3": {"courses/social-studies-grade-2/u01-3/blank-claim-frame.md": "7c8c832fb540ccc5", "courses/social-studies-grade-2/u01-3/blank-north-america-sheet.md": "7808c1aaae6a698c", "courses/social-studies-grade-2/u01-3/blank-paper-shell.md": "aefa9051ebe0f032", "courses/social-studies-grade-2/u01-3/cards-exits-9-12.md": "0a70d6c1114e9be4", "courses/social-studies-grade-2/u01-3/cards-mercator-and-cutouts.md": "7466c09db4ee0980", "courses/social-studies-grade-2/u01-3/cards-north-america.md": "20d2ad8da674bda6", "courses/social-studies-grade-2/u01-3/cards-repairs-day-12.md": "244bac7e13a117f5", "courses/social-studies-grade-2/u01-3/key-exits-9-12.md": "b15d238f53f1e397", "courses/social-studies-grade-2/u01-3/opener.md": "d1c7f6e8dc175fe2", "docs/courses/social-studies-grade-2/u01-3.md": "c879e58bc804cd03"}} -->
