STATUS: PASS
Line: delta ss:visual-arts-grades-k-to-2
RIPPLE: none

Scope and days.csv scope columns: day 19 and day 129 notes now "described and linked" (Kandinsky, Monet); day 34 respond adds the partner bridge retry (VA:Cr1.2.Ka in codes, tape and blunt-tip scissors note); day 61 note says the Pr6.1 kept card is scored after the end-of-unit session on day 62, matching day 62; day 103 goal says "plate" and the note lets the unit plan pick "a vessel (a jar or a plate)"; day 190 goal and note and the scope's unit 12 assessment line now name one way art outside school and one way art inside school. Day numbers, kinds and minutes unchanged. sequence.py, unitplan.py and plan.py checks pass. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| days.csv day 189 note | SOFT | Untouched note says the Pr5.1 kept card is "scored with the showing" (day 191) while day 190 says "scored after the session"; same shape as the day 61 wording just fixed. Readable as the merged 190+191 end session, so not a hard fault | Optional: match day 61's wording ("scored after the end-of-unit session on day 190") and requote in s12 |

Counts: 0 FIRM, 1 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Day 34 adds Cr1.2.Ka, which is assessed on day 33 (from the day 31 showing record), so a retry is owed; the scissors and tape safety note matches s02's safe-use line.
- Day 61/62: kept card made 61, scored after 62; consistent.
- Day 103 goal (plate) inside the note's "vessel (a jar or a plate)"; scope lines 183 and 198 match.
- Day 190 note and scope line 301 match frame's Pr6.1.2a item; museum and Cloud Gate taught before (181; museums in units 4 and 8).
- sequence.py check: 0 failures; unitplan.py check: all PASS; plan.py check: 0 failures.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"ss:visual-arts-grades-k-to-2": {"data/plans/visual-arts-grades-k-to-2/days.csv#-shows,tools,supplies,safety,opens,opens_min,holds,by_hand,exit,check_min,tool,mark,tool_use,tool_min,leans_on": "e639f59b5b4cfd8c", "docs/courses/visual-arts-grades-k-to-2/scope-and-sequence.md": "5e13c6716035d866"}} -->
<!-- read-kind delta -->
