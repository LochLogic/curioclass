STATUS: PASS
Line: section social-studies-grade-1 8.4 (trusted final read, re-check of the open FIRM)

Re-checked the one FIRM the first read left open, plus the three fixes it made. items.csv row s08-X93a2 (line 223) now has steps "says 11 for the hat | or says the 4 belongs to the bread". That matches its own stem (bread at 4 dollars, wool hat at 11, "What does the hat cost? Or: Which offer has the 4 on its tag?"), its answer ("The hat costs 11 dollars, and the 4 is the price of the bread") and its samples. In the section folder, only cards-fresh-tries-day-93.md:12 quotes the spoken flyer: "bread at 4 dollars and a wool hat at 11: 'What does the hat cost?' or 'Which offer has the 4?'", which agrees. d093.md:31 and :50 cite [[s08-X93a2]] only by tag and print no scoring. The words scarf, mowing and 12 appear only in the L mark case (the first flyer: mowing 7, scarf 12), which belongs to s08-X93a and is correct there. No copy disagrees. The three fixes in the first read are all present.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-grade-1/u08-4.md:27 | FIRM, fixed | contradicts days.csv | Said items 1 to 6 are scored from revised records "made on days 82, 84, 86, 88, 90 and 91"; days.csv day 92: item 1 on 84, item 2 on 86, item 3 on 88, items 4 and 5 on 90, item 6 on 91. | Listed by item as in days.csv (done; present, line 27). |
| docs/courses/social-studies-grade-1/u08-4.md:79 | FIRM, fixed | self-contradiction | Plan says Teo's story is "the lunch box handle broke"; the piece and day 91 say Teo ranked the wind chime first and the lunch box second. | Plan now says the ranking (done; present, line 79). |
| courses/social-studies-grade-1/u08-4/packet-day-92.md:14 | FIRM, fixed | contradicts unit plan | Reserved packet said "Dara cuts hair at a salon"; s08 field 5 packet: "Dara repairs bicycles for hourly pay". | "Dara repairs bicycles and is paid by the hour" (done; present, line 14). |
| data/plans/social-studies-grade-1/items.csv:223 (s08-X93a2) | FIRM, fixed (by the lead) | key, layer above | Stem asks about bread at 4 and a wool hat at 11, but steps described the other flyer (scarf, mowing). | Steps now "says 11 for the hat \| or says the 4 belongs to the bread" (present; matches stem, answer and samples). |
| courses/social-studies-grade-1/u08-4/packet-day-92.md:2 | SOFT | piece kind | lesson.py FAIL: piece "packet" not an allowed kind (in the gate baseline). | Set `piece: story`, as packet-day94/95 do. (Still `piece: packet`; not judged here.) |
| docs/courses/social-studies-grade-1/u08-4.md (field 11) | SOFT | scope | The folder holds the course check 2 pieces for days 94 to 96, which the plan never names. | Add one line under "Not in this section" naming packet-day94, packet-day95 and cards-day96 as the course check's pieces. |
| docs/courses/social-studies-grade-1/u08-4.md (days 91, 93) | SOFT | check | plan.py shape-note FAIL, course-wide baseline. | Course-wide pass. |

Counts: 4 FIRM (4 fixed: 3 in the section, 1 in items.csv by the lead), 3 SOFT (not re-judged).

For the layer above: none.
For the layers below: none (d093.md cites s08-X93a2 by tag only and prints no scoring).

Checked:
- items.csv line 223, s08-X93a2: stem, answer, steps, samples agree (hat 11, bread 4).
- courses/social-studies-grade-1/u08-4/ all files, searched for X93a2, scarf, mowing, bread, hat: only cards-fresh-tries-day-93.md:12 quotes the spoken flyer, and it agrees; cards-repairs-day-93.md:15 "day-old bread" is the D case, unrelated.
- d093.md:31 and :50: tag references only.
- docs/courses/social-studies-grade-1/u08-4.md:27 (revised-record days by item) and :79 (Teo ranking): fixes present.
- packet-day-92.md:14 (Dara repairs bicycles, paid by the hour): fix present.
Not checked: the SOFT findings, the scripts (not re-run), anything outside the two points asked.

<!-- read-hashes {"section:social-studies-grade-1:8.4": {"courses/social-studies-grade-1/u08-4/cards-day96-repairs-and-fresh-tries.md": "7175367a773f5af3", "courses/social-studies-grade-1/u08-4/cards-exit-day-91.md": "9de964e16f8ff35e", "courses/social-studies-grade-1/u08-4/cards-fresh-tries-day-93.md": "9294be257ac9e18b", "courses/social-studies-grade-1/u08-4/cards-mira-and-teo-day-91.md": "810586609b5bb4d5", "courses/social-studies-grade-1/u08-4/cards-repairs-day-93.md": "b943a0e99a564805", "courses/social-studies-grade-1/u08-4/opener.md": "66458aafdea0ae17", "courses/social-studies-grade-1/u08-4/packet-day-92.md": "aa10b525cd2a88bd", "courses/social-studies-grade-1/u08-4/packet-day94.md": "8e50ffdfebfc822f", "courses/social-studies-grade-1/u08-4/packet-day95.md": "0f8c108abf9e103e", "courses/social-studies-grade-1/u08-4/sheet-claim-reason-closing-day-91.md": "be7284857b6f0466", "docs/courses/social-studies-grade-1/u08-4.md": "265060e8f175a0c3"}} -->
