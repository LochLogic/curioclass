# Cold key read: social-studies-grade-4, unit 1 (full read)

Reader: Claude (blind key reader, cloud). Date: 2026-12-08.
Run: social-studies-grade-4-u01-20261208-1. Items: 47. Solved cold: 47. Unsolved: 0. Exposed: 0.

I did not write, read, review or fix any part of this unit before this run.

## Exposure

None. No answer was seen before reveal.

Project files opened before reveal: this job file and its brief; packet.md; every picture the packet and views named;
answers.csv; and these pages through `keyread.py view`: u01-1/d003.md (--for s01-X3), u01-3/d010.md (--for s01-X10),
u01-4/d016.md (--for none), u01-4/assessment-c.md (--for s01-A1a, A1b, A1c, A1d, A4a, A4b, A4c,
A4c-interpretation), u01-4/assessment-measurement.md (--for s01-A1c, A1d), u01-4/assessment-d.md (--for s01-A2a,
A2a-outline, A2b-province, A4a, A4b, A4c, A4c-interpretation), u01-4/assessment-location-index.md (first --for none,
then --for s01-A2a-outline, A2b-province, A4a, A4b, A4c, A4c-interpretation), u01-4/assessment-inset-card.md
(--for s01-A2b, A2b-county, A2d), u01-4/assessment-grid.md (--for s01-A2c, A2c-read), u01-4/assessment-e-f-g.md
(--for s01-A3a, A3b, A3c), u01-4/claim-reference.md (--for none). The d003 view was too long for the shell result, so
I read the rest of that same view output from the tool's saved result file.

## Result

Every one of my 47 answers matches its key. No key marks a right answer wrong or a wrong answer right. Every item can
be done from what is printed or said. Nothing gives an answer away. I found no blocking fault.

One difference I checked after reveal: s01-P11-E's key asks the child to say the nation governs itself "within the
United States", which Card N does not print. The d011 teacher page says it aloud in Terms and government ("Explain: a
Native nation can govern itself within the United States, without being an independent country"), so the scoring step
rests on something the child is told. Not a fault.

## Small faults (none blocks the unit)

1. **s01-A1c, s01-A1d (assessment-measurement.md), page stage.** Under the "800 km" label there is a second thick
   line, 2 cm long, with no end ticks and no label, just above "N →". A child may wonder whether it is a second bar or
   the arrow's shaft. It is the same length as the bar, so it cannot change a score. Suggested change: delete the
   line (the `M32 27L52 27` path), or join it to the arrow so it reads as one north arrow.
2. **s01-A2a, s01-A2a-outline (assessment-d.md), page stage.** The "Canada" label is printed on top of the Arctic
   islands, so it looks doubled and is hard to read. Suggested change: move the label into open land south of the
   islands (for example y about 45), or give it a white outline like the a, b, d labels' neighbors.
3. **s01-A3a (assessment-e-f-g.md), page stage.** The "Lake Monona" label sits below the street on the left, while the
   lake oval is on the right below the park, with no leader line. I linked them, but a child could read the label's
   place as the lake's place and give a different park-to-lake relationship than the key's "beside". Suggested
   change: move the label next to the oval (for example x about 200, y about 140 with text-anchor end) or add a
   leader line from the label to the oval.
4. **s01-P16-5 (retry-5.md), page stage.** "Repair Record D using its zero-line diagram" reads as if the diagram were
   a correct reference, but the diagram is the record with the two swapped headings. The child can still do the task
   (keep each zero line and direction, swap the headings). Suggested change: "Record D's zero-line diagram has two
   wrong headings. Repair them." 
5. **s01-P2-E and s01-X2, section plan stage.** Both use the Exit Water Map, and the Exit box labeling of Lake
   Winnipeg at 2 comes before the lake-key explanation. Related steps, already noted in the unit's ledger row as kept
   separate; logged only.
6. **s01-P4-E and s01-X4, page stage.** The Exit Hemisphere Map index says the Canadian Shield surrounds "the
   northern inland sea" and the Amazon Basin lies in "the southern continent", which points toward X4's continents
   without naming them. The child still has to name North America and South America. Logged only; a possible change
   is to word the index by position alone, for example "the Amazon Basin lies along the equator".

## Step 6 checks (full read)

- **Reuse (UNIT-PLAN.md rule 4).** I searched the ledger with `ledger.py show social-studies --before
  social-studies-grade-4` for Madison, Denver, Hudson Bay, Cherokee, Seattle, Rocky, Chickasaw and Hualapai. No whole
  case, picture or story is reused. Places reused from lower grades in new cases: Denver (grade 1 globe dot; grade 3
  founding extract) now in the day 7 Denver map windows; Chickasaw Nation (grade 2 homeland and removal card) now in
  Card H, a present-government case; the Amazon, Rocky Mountains, Andes and Appalachian Mountains (grade 2 compass and
  word-bank work) now on the day 4 and day 15 maps. These are reused places, not reused cases. No number-only reuse
  found.
- **Sources.** I opened no source rows or source pages. I judged these facts true from general knowledge: Hudson Bay
  and Lake Winnipeg positions; Sierra Madre Occidental in western Mexico and the Mojave northwest of it; the Canadian
  Shield around Hudson Bay and the Amazon Basin in northern South America; Prince Edward Island a province; Sonora a
  Mexican state and Barbados in the eastern Caribbean; Tucson in Pima County, Arizona; Madison in Dane County,
  Wisconsin, on Lake Monona; the Hualapai main reservation beside the Colorado River and Grand Canyon; Manitoba a
  province, Oaxaca and Kansas states, Jamaica a country; Chickasaw Nation's elected officials and supreme court;
  Citizen Potawatomi Nation's constitution and government. Source 8B is marked "browser check" on exit-08 itself; I did
  not open it.
- **Held passages.** The held exit maps on d002, d003 and d004 print on Side 2 marked "Open only when told", and
  Card N prints in d011's Side 2 Exit box. I did not open other day pages to check that none prints Map C, D, E, F, G,
  the Madison inset or Card H before day 15. Not checked.
- reveal.md listed no withheld pages and no answer-choice pages.

## My own errors and rules broken

- In answers.csv, the method text for s01-A3c and s01-P16-7 contained commas without quotes, so those two methods were
  cut short. The answers themselves were saved whole.
- After reveal I ran one Bash command that was neither keyread.py nor ledger.py (a Python line count of
  u01-3/d011.md) before reading that file with the Read tool. It changed nothing.

## Not checked

Teacher directions for days other than 11 and 16; whether any earlier day prints a day 15 map or card; source rows;
print scale of the centimeter-based bars (X5, A1d, P16-2 assume printing at actual size).
