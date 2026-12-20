STATUS: PASS
Line: delta unit:science-grade-6:4
RIPPLE: none

The cleanup changed only docs/courses/science-grade-6/s04.md (drift 0.031, parent unchanged): readiness items s4-rock-layers and stability-change and the s4-earth-feature-maps prompt were reworded as single tasks with unchanged keys; item T's prompt became "build an annotated timeline with order, dates, gaps and a scale rationale" and its sample answer adds why the 1 cm per 100 million years scale fits and separates the 400 and 300 million year dates by a full centimeter; exit 96 now critiques a student claim (key unchanged and correct: 36/9 = 4 and 35/5 = 7 millimeters a year, the second site faster); exit 112 adds an inset dating folds to 28 and 12 million years ago and asks the student to defend one of two accounts; field 8 now names the tool by its id (plate-motion-on-a-map, light, days 106 and 107) as built and unsigned; and the day 92 Everest source moved from a USGS page to a 2015 regional survey bulletin, with the April shift kept separate from the 2005 to 2015 annual estimates. I checked these against data/instruments.csv (plate-motion-on-a-map: unsigned, "Built, not signed off"), days.csv days 92, 106 and 107 (tool id on both days), sources.csv U4S00 (the same bulletin, checked 2026-12-14: about 4 cm northeast and 0.3 cm up a year 2005 to 2015, April 25, 2015 shift 3 cm southwest, no summit series), the day piece courses/science-grade-6/u04-1/everest.md (same figures), and items.csv s04-X96, s04-X112 and s04-T (prompts and keys match the new lines; X112's key uses the 16 million year fold spread the inset supplies). The T scale arithmetic holds (46 cm for 4.6 billion years, 4 cm and 3 cm marks). Changed lines carry no em dashes or product names. unitplan.py check science-grade-6: PASS. No FIRM.

| File:line | Severity | What | Fix |
|---|---|---|---|
| docs/courses/science-grade-6/s04.md:139 | SOFT | The day 92 background source is a provincial government page, likely not in English, for an adult background read; facts match sources.csv U4S00 and the everest piece. A second English source for the same 2015 survey figures would help a teacher. | not fixed |
| docs/courses/science-grade-6/s04.md:124 (day 112 exit) | SOFT | The prompt is long for a one-question exit (two records, an inset and two accounts); still one decision. Curly apostrophe in "last week’s" against straight quotes elsewhere. | not fixed |

For the layer above: none.

Data fixes for the lead: none.

<!-- read-kind delta -->
<!-- read-hashes {"unit:science-grade-6:4": {"docs/courses/science-grade-6/s04.md": "2b65492586233f56"}} -->
