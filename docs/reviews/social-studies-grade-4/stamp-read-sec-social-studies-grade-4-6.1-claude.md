STATUS: PASS
Line: section social-studies-grade-4 6.1

Read cold: the section plan u06-1.md in full, every piece in courses/social-studies-grade-4/u06-1/ (five atlas strips, the seven reference and outline SVGs, island-reference, cards, practice sheets, held exit stimuli and exit slips, family, opener, record, source-index, keys), against s06.md, days.csv rows 107-110, and items/wrongs rows. Every atlas locator (50 state capitals, D.C., seven island rows) was checked against known positions and the reference SVG capital dots were fitted to the atlas coordinates (all within 1.3 px, no outlier). The exit-110-ocean dots resolve to Guam, Northern Mariana Islands, Wake, Midway and American Samoa on a consistent scale. Plan, days.csv and unit plan agree on days, goals, codes, exits, items, shapes and hand-offs. unitplan.py check passes; daycheck 0 FAIL. Verdict: no FIRM found.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| cards-107.md "Hook A: Paterson" vs key steps of s06-K107-hook ("Read Source A") | SOFT | other | The card is titled Hook A, the item steps say Source A. | Change the step to "Read Hook A". |
| exit-110-ocean.svg | SOFT | content | Pacific box stretches latitude about half as much as longitude (about 2.9 px per degree north-south, 5.9 east-west); only the caption "different enlargements" warns of it. Positions are correct. | Use equal scale on both axes when the SVG is next regenerated. |
| s06-K107-map / s06-P107-2 | SOFT | other | The day 107 teaching example (map parts = atlas key) is also one of the five practice matches, so one row is pre-answered. | Use a different question in the teaching example. |

Counts: 0 FIRM, 3 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: none
For the layers below: none (see days report)
Checked / not checked:
- Checked: plan against s06.md and days.csv; atlas rows and SVG capital dots; island rows; exits do not repeat lesson cases; no key on child pages; family note; safety.
- Not checked: rendered look of the outline SVGs; live source pages.
The read found 0 FIRM. Fixed and re-checked: none
Checks after fixes: clean (daycheck 0 FAIL; dayshape triage ok; unitplan PASS u06-1)

<!-- read-hashes {"section:social-studies-grade-4:6.1": {"courses/social-studies-grade-4/u06-1/atlas-midwest.md": "8fbf4ee12354e4f1", "courses/social-studies-grade-4/u06-1/atlas-northeast.md": "dafbe2f95980830a", "courses/social-studies-grade-4/u06-1/atlas-southeast.md": "bd73aa2f8b8de5b2", "courses/social-studies-grade-4/u06-1/atlas-southwest.md": "1e472ce95cd94ae2", "courses/social-studies-grade-4/u06-1/atlas-west.md": "7874877ddbe8ace6", "courses/social-studies-grade-4/u06-1/cards-107.md": "2e392c5be7854fd8", "courses/social-studies-grade-4/u06-1/cards-108.md": "7e457017b0894fd0", "courses/social-studies-grade-4/u06-1/cards-109.md": "a77037da7098e184", "courses/social-studies-grade-4/u06-1/cards-110.md": "2275d95838d9ab41", "courses/social-studies-grade-4/u06-1/exit-107-stimulus.md": "4ad762dbfd2b6e87", "courses/social-studies-grade-4/u06-1/exit-107.md": "c8250207b694da26", "courses/social-studies-grade-4/u06-1/exit-108-stimulus.md": "7b483005fede40f0", "courses/social-studies-grade-4/u06-1/exit-108.md": "a4dd275cc7f644c3", "courses/social-studies-grade-4/u06-1/exit-109-stimulus.md": "b83f1eb01f8cabd7", "courses/social-studies-grade-4/u06-1/exit-109.md": "b14028b90efa9c7e", "courses/social-studies-grade-4/u06-1/exit-110-stimulus.md": "a653c10586e73f53", "courses/social-studies-grade-4/u06-1/exit-110.md": "7c608b8eee426850", "courses/social-studies-grade-4/u06-1/family.md": "96a7387404de0a80", "courses/social-studies-grade-4/u06-1/island-reference.md": "54d820f60302ca1d", "courses/social-studies-grade-4/u06-1/key-teacher.md": "a8b7cb1c6c9670a1", "courses/social-studies-grade-4/u06-1/opener.md": "5bfa70abb3923c7a", "courses/social-studies-grade-4/u06-1/practice-107.md": "dfedc75e1c103416", "courses/social-studies-grade-4/u06-1/practice-108.md": "3403d37a685aba79", "courses/social-studies-grade-4/u06-1/practice-109.md": "d3eccb7e0ed2103f", "courses/social-studies-grade-4/u06-1/practice-110.md": "383d74e2d5119692", "courses/social-studies-grade-4/u06-1/record.md": "a5eed932e9e20f94", "courses/social-studies-grade-4/u06-1/source-index.md": "2256a49f1dc2af49", "courses/social-studies-grade-4/u06-1/teacher-key.md": "30de044a14391fce", "docs/courses/social-studies-grade-4/u06-1.md": "5ded954a2e18b456"}} -->
