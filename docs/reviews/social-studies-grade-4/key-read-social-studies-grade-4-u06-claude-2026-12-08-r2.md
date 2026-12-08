# Key read: social-studies-grade-4 unit 6, named items, round 2 (Claude, 2026-12-08)

- Run: social-studies-grade-4-u06-20261208-2
- Kind: named-item read (recheck), not a full read. Step 6 (ledger reuse, source rows, held passages) was not run.
- Items: 22. Solved cold: 22. Unsolved: 0. Exposed: 0.
- Ids: s06-X110a, s06-X110b, s06-M1a to s06-M1g, s06-F1a to s06-F1g, s06-F3d, s06-F3u, s06-P132-1 to s06-P132-4.
- Directions file: none. Open points from the lead: none.
- Reader: Claude, a worker who had not written, read, reviewed or fixed any part of this unit.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: the job file (/tmp/ss-sec/g4-key2-u6.md), packet.md and its two pictures (retry-line, retry-grid), answers.csv, and these pages through `keyread.py view` (each with its linked pictures):
u06-1/exit-110-stimulus.md, u06-1/island-reference.md, u06-1/reference-southwest-mainland.svg, u06-1/atlas-southwest.md, u06-1/atlas-west.md, u06-1/d110.md, u06-1/cards-110.md, u06-1/cards-109.md, u06-1/d109.md, u06-1/practice-109.md, u06-1/exit-109-stimulus.md (`--for none`), u06-4/M1-locations.md, u06-1/atlas-northeast.md, u06-1/atlas-southeast.md, u06-1/atlas-midwest.md, u06-4/checklist-119.md (`--for none`), u06-6/cards-126.md (first `--for none`, then linked to s06-P132-2), u06-7/F1-locations.md, u06-7/F6-source.md (`--for none`; a held record for F6 items, which are not in this run), u06-7/atlas-I-layer1.svg to atlas-I-layer5.svg and atlas-I-response.svg.

After reveal I opened reveal.md, AGENTS.md, and to settle the D.C. point: u06-1/d109.md (whole file, teacher part), u06-1/source-index.md, u06-6/d126.md and u06-1/cards-108.md.

## Results

Every one of the 22 answers matches its key. There are no mismatches in answer content.

| Item | Result |
|---|---|
| s06-X110a, s06-X110b | match |
| s06-M1a to s06-M1e | match |
| s06-M1f | match, but see blocking fault 1 |
| s06-M1g | match (1 American Samoa, 7 Guam, 4 Northern Mariana Islands, 6 Midway, 2 Wake) |
| s06-F1a to s06-F1e | match |
| s06-F1f | match, but see blocking fault 1 |
| s06-F1g | match (7 American Samoa, 6 Guam, 3 Northern Mariana Islands, 1 Midway, 5 Wake) |
| s06-F3d, s06-F3u | match (see small faults 2 and 3) |
| s06-P132-1 to s06-P132-4 | match |

## Blocking faults

### 1. s06-M1f and s06-F1f: no printed source tells a child where D.C. is (blocking)

- What is wrong: both items ask the child to locate D.C. on an outline (M-locator, F-locator), and the key wants "D.C. at Potomac capital district". The sheets say "Use the atlas reference index". None of the four atlas indexes (northeast, southeast, midwest, west, southwest) has a D.C. row or locator, the reference maps carry no D.C. mark, and the locator outlines draw neither D.C. nor the Potomac. Day 109 (K109-dc, cards-109) and day 126 teach only that D.C. is the capital district and not a state, never where it is. cards-108 does not place it either. So a child who does not already know the position cannot do this part from what is printed or said. I placed it from my own geography, not from the course.
- Why blocking: the job's bar says a fault is blocking when a child cannot do the task from what is printed or said. I checked the day 108, 109 and 126 pages and the five atlas indexes and found no location. I did not check days 111 to 119 or every teacher key. If D.C. is located on one of those days, this becomes small, but I am not sure, and the brief says to call it blocking when unsure.
- Suggested change: add a row "Washington, D.C. | national capital district | 38.9 N, 77.0 W" with a D mark on reference-southeast-mainland.svg (atlas-southeast.md, since our Southeast grouping holds Maryland and Virginia). Teach it in the day 109 locator work, and name the Potomac on the reference map if the key keeps "at Potomac". Or change the key to "between Maryland and Virginia" if that is the taught locator.
- Stage: data and page (atlas reference piece and day 109). The section plan should list D.C.'s locator as a source fact.

## Small faults (not in `--bad`)

1. **s06-F1f, s06-F1g: two printed forms.** d131 prints the F1f and F1g stems ("On F-locator and F-ocean, locate D.C. and the two Caribbean territories"; "On F-ocean, match the five Pacific names to the new numbered dots"). end-assessment.md prints the M1f and M1g wording instead ("Locate D.C. and both Caribbean territories"; "Match the five Pacific names to their ocean dots"), and the pack tool records M1f and M1g as printed on end-assessment.md. A child gets the same task either way, so no score changes. Suggested change: print the F1f and F1g stems on end-assessment.md. Stage: page.
2. **s06-F3d and s06-F3u score the same map parts twice.** The F3d key requires "title/north/key/scale", and the F3u key scores "title, north, dated key and matched scale" in the same F3d map. A child who leaves out the north arrow loses on both items. Under the owner's round 1 bar this is overlap between related steps, so it is small. Suggested change: make F3d score the content and dated symbols only, and leave title, north, key and scale to F3u, or the reverse. Stage: data (item keys).
3. **s06-F3d stem does not name the map parts it scores.** "Construct New Mexico's dated map from I" does not ask for a title, north arrow, key or matching scale. M4's stem does ("with all map parts"). The response outline prints Title and Key blanks and an unlabeled scale bar but no north arrow. Taught class convention covers this, so it is small. Suggested change: "Construct New Mexico's dated map from I with title, north arrow, key and matching scale." Stage: page and data.
4. **"Calibration A to B" on response scale bars** (exit-110.svg, M-locator, F-locator, atlas-I-response). The label is unexplained wording for grade 4, and on atlas-I-response the child must work out that the bar matches the source's "About 100 km". Suggested change: "Scale: write the distance from the source" or similar. Stage: page (art).
5. **atlas-I-layer1 crowded labels.** The two Mescalero Apache locators (homeland before 1863, present reservation) almost overlap. The homeland label sits beside the present-reservation ellipse, and only the present label has a leader line, so a child could swap them. I read them correctly by following the leader. Suggested change: offset the ellipses and give both labels leader lines. Stage: page (art).
6. **Crowded reference maps.** reference-southeast-mainland.svg (C8/S8, C13/S13, C3/S3 overlap) and reference-southwest-mainland.svg (the S1 label sits by the C1 dot and the reverse, joined by a leader) are hard to read. The atlas tables' locators resolve every case, so this is small. Suggested change: spread the labels or add leader lines. Stage: page (art).
7. **s06-P132 items print in three forms.** The wording differs across d132 side 2, practice-132.md and response-132.md. For P132-2, response-132 adds governor and town-record distractors that d132 does not show. P132-4 says "freight notes" (plural) in its stem, "freight clerk" on d132 and "freight note" on response-132, but there is only one note. Suggested change: use response-132.md as the one form, drop the duplicate stems from practice-132.md, and write "freight note" in the stem. Stage: page.
8. **s06-P132-1 "invented records" are only years.** No record names are given, so "records" means three year marks. This is harmless. Suggested change: give each record a short made-up name, or say "Place 1920, 1940 and 1950". Stage: page.
9. **s06-P132-3: a bridge with no water.** Brook Basin has a pond, a road along the bottom edge and a bridge at (2,0), but no brook, so the bridge crosses nothing. This does not affect the key, which accepts any consistent symbols. Suggested change: add "brook from (2,0) to (2,3)" or call it a culvert or road marker. Stage: page.
10. **The same ocean-dot layout appears three times.** exit-110-ocean, M-ocean and F-ocean use one layout, renumbered each time. The positions are real geography, so the reuse is reasonable, but the wrongs.csv shape says "unseen ocean-dot arrangement". Suggested change: word the shape as "renumbered" or vary the inset framing. Stage: data.

## My own errors, unsolved items, not checked, rules

- My own errors: none against the keys.
- Unsolved: none. No item needed class data, so no sample was made.
- Not checked: this is a named-item read, so step 6 was not run (UNIT-PLAN.md rule 4 ledger reuse, source rows for each fact, held passages printed early). The D.C. finding rests on the pages listed above. I did not open days 111 to 119, any key-teacher.md, items.csv or wrongs.csv beyond reveal.md. I checked facts in the atlas tables (capital coordinates, island positions) against my own knowledge and they agree. I opened no web source.
- Rules: none broken that I know of. I ran no git and no gate, edited nothing in courses/, data/ or scripts/, and wrote answers.csv once with the Edit tool before reveal.
