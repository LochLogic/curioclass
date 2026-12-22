STATUS: PASS
Line: section physical-education-grades-k-to-2 13.1

I read the full section plan, all eleven accompanying pieces, unit plan 13, the applicable course rules and the supporting CSV records. The section provides a coherent progression from matching an external beat to performing a two-source dance independently. The assessment separates movement, tempo, level and conduct evidence, and the shorter path preserves the required observations. I found no FIRM fault in the section plan or pieces. The optional substitution on day 143 needs a correction in the day file before the complete set is ready for final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u13-1.md:27-57 | SOFT | content | The printed answer descriptions for E137 through E144 paraphrase their `items.csv` answers. The criteria agree in substance, but these copies do not match word for word. | Use the exact `answer` cells from `items.csv:472-479` for the corresponding answer descriptions. Retain the separate administration directions and Shape notes. |
| u13-1.md:51-53 | SOFT | key | E143's example includes all three dances, but the corresponding answer criterion requires only the two rate shifts and two levels. A child could repeat one figure throughout and satisfy that wording. This weakens the evidence for the three-dance part of the goal. | Explicitly include a recognizable figure from each announced dance in the look-for. Retain both rate changes and the two levels. Align `s13-X143` with that wording. |
| u13-1.md:238-246 | SOFT | content | The response menu describes all eleven actions, but the section's checks field does not identify the eleven corresponding exit rows individually. The teacher must recover their mapping from the day or key. | Add a compact A-to-K mapping in field 3 to `s13-X147a` through `s13-X147k`, with the corresponding prompt and look-for from each row. |
| items.csv:501 | SOFT | other | The unscored practice item `s13-P142-1` uses part `share` for SHAPE.S3.2.5. The existing course part for that code is `kind` in `parts.csv:39,43`. The prompt and answer concern kindness and remain usable. | Change the item's `part` cell to `kind`. Keep the practice item unscored and separate from the conduct observation. |

Counts: 0 FIRM, 4 SOFT

Data fixes for the lead:

- `items.csv`, `s13-P142-1`, change `part` from `share` to `kind`.
- `items.csv`, `s13-X143`, suggested `answer` wording: “Uses a recognizable figure from each announced dance, shows both rate shifts across the excerpts and shows distinct levels somewhere in the set.” Preserve the existing goal and examples. Apply the repository's version rule if adopted.

For the layer above: none

For the layers below:

- Day 143's optional substitution uses all three minutes for individual group watches and omits the specified whole-class corrective repeat.
- Day 145 has damaged quotation marks in the home assessment instructions. Day 147 should clarify when the differentiated exit prompts are read.

Checked / not checked:

- Read `u13-1.md`, `s13.md`, `DEFAULTS.md`, the relevant frame and scope and sequence lines, and the specified engine, lesson-day, unit-plan and read rules. Checked all eleven pieces, including their embedded SVG content.
- Checked the relevant days, assessment parts, items, wrong answers, errors, handbacks, materials, ledger, source and source-map records. The unit day-list goals, notes, codes and school days agree with the CSV.
- Both verbose day-shape reports returned no finding for section 13.1. The course's other day-shape findings concern days 73, 75 and 76.
- The filtered `lesson.py check` stopped because the sandbox has no usable temporary directory. `frame.py check physical-education-grades-k-to-2` returned zero failures. The lesson checker's individual `check_piece` calls returned no failures for these eleven pieces.
- Checked Seven Jumps against the [Dutch song archive](https://www.liederenbank.nl/genre_detail.php?lan=nl&zoek=danslied), [Danish and Dutch dance notes](https://folkdancefootnotes.org/dance/a-real-folk-dance-what-is-it/1st-generation-dances/childrens-dances-1st-generation-or-living/seven-jumps-l-syvspring-denmark-de-zevensprong-netherlands/) and [teaching guide 50, page 11](https://folkways-media.si.edu/docs/folkways/artwork/EA00050.pdf#page=11). These support the geographic attribution, circle movement and upright balance during a sustained note.
- Checked La Raspa against [The Americas and Self-Identification, PDF page 145](https://files.eric.ed.gov/fulltext/ED052100.pdf#page=145) and [teaching guide 630, page 11](https://folkways-media.si.edu/docs/folkways/artwork/EA00630.pdf#page=11). The alternating heel action and Mexican dance context are supported. The unit's [Mexican family activity sheet](https://www.imss.gob.mx/sites/all/statics/pdf/guarderias/kit-acvtividades-socioemocionales.pdf#page=108) did not open, so that citation remains a browser check.
- Checked the cited [dance safety guidance](https://education.qld.gov.au/curriculums/school-curriculum/Pages/Dance.aspx) and [outdoor activity precautions](https://education.qld.gov.au/curriculum/stages-of-schooling/CARA/activity-guidelines/track-running). Checked the stated purposes of the [crisis support service](https://988lifeline.org/) and [child abuse support service](https://www.childhelphotline.org/).
- The error predictions A through K rest on the authors' stated memory. The classroom timings are untested estimates. This read does not establish community teaching permission, replace the required sensitivity read, assess artistic quality or verify rendered print fit.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:physical-education-grades-k-to-2:13.1": {"courses/physical-education-grades-k-to-2/u13-1/check.md": "ab82bb61e382fb04", "courses/physical-education-grades-k-to-2/u13-1/circle.md": "ecab7f0ea2ebaeb4", "courses/physical-education-grades-k-to-2/u13-1/cues.md": "140feca057dd8936", "courses/physical-education-grades-k-to-2/u13-1/family.md": "0907fb10fb00be84", "courses/physical-education-grades-k-to-2/u13-1/heels.md": "39e63806da282a64", "courses/physical-education-grades-k-to-2/u13-1/opener.md": "fc2a90f826ab0793", "courses/physical-education-grades-k-to-2/u13-1/record.md": "7eb8627f2ca53393", "courses/physical-education-grades-k-to-2/u13-1/scarf.md": "0003449ba5cf0737", "courses/physical-education-grades-k-to-2/u13-1/slip.md": "5abad2c36e175b3d", "courses/physical-education-grades-k-to-2/u13-1/spaces.md": "c095ce91f03bea85", "courses/physical-education-grades-k-to-2/u13-1/trail.md": "7c6e901529030b09", "docs/courses/physical-education-grades-k-to-2/u13-1.md": "7d70766d5f654a55"}} -->
