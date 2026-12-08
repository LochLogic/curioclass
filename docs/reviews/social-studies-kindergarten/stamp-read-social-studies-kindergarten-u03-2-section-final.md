STATUS: PASS
Line: section social-studies-kindergarten 3.2 (trusted final read)

Read the section plan docs/courses/social-studies-kindergarten/u03-2.md in full and its pieces cards-exit-22-23.md, opener.md, sheet-land-and-water.md and two-world-maps.md, against s03.md, days.csv days 22 and 23, items.csv s03-X22, s03-X23 and s03-E2 to E2e, the progression row ssk-maps-globes, the MA.K.T2.2 text, DEFAULTS.md, UNIT-PLAN.md and the lens. Verdict as found: one FIRM. The plan's E23 named a second map centered on Asia. The card and items.csv use the Americas, and with Asia in the middle the Indian Ocean island would sit near the middle of both maps, so the case could not show the move to the edge. Everything else agrees: the facts (Natural Earth is public domain; Atlantic and Pacific; Australia stands alone), no projection words, and no family-origin questions. Fixed; PASS after the fix.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/social-studies-kindergarten/u03-2.md:25 | FIRM | wrong content / contradicts data and piece | E23 said "one centered on the Indian Ocean, one on Asia". items.csv s03-X23 and cards-exit-22-23.md:22 say the Americas. An island near the middle of an Indian Ocean map is also near the middle of an Asia-centered map, so it cannot be "near the edge of the other". | Changed to "one on the Americas ... near the right edge of the other". Done. |
| courses/social-studies-kindergarten/u03-2/sheet-land-and-water.md:12 | SOFT | rule 4 risk | The day 22 flat outline sheet does not say what is in its middle, so it could match E22's Asia-centered card. | State the middle, for example "the Atlantic Ocean in the middle, as on Two World Maps map 1". |
| docs/courses/social-studies-kindergarten/u03-2.md:16 | SOFT | completeness | "item 2 is heard on day 29" leaves out the revised explanations heard in the rotating groups of days 24 to 28 (s03.md field 5). | Add "and the revised explanation in the rotating groups of days 24 to 28". |
| courses/social-studies-kindergarten/u03-4/response-rows.md:18 (item 2, owned here) | SOFT | freshness | The day 29 flat map is centered on Africa (about 20 degrees E), close to the taught Atlantic-centered map (about 0 degrees). The object is new, but the view is much the same. | Consider an Indian Ocean or Asia middle for the day 29 flat map. |
| data/plans/social-studies-kindergarten/items.csv s03-X23 | SOFT | one ask | plan.py one-ask: the stem has two questions (data). | Listed for the layer above. |

Counts: 1 FIRM, 4 SOFT.

Items whose printed task or key changed: none (the plan line now matches s03-X23; no piece or data item was changed).
For the layer above: items.csv s03-X23: two question marks (plan.py one-ask). Split it into two asks, or accept it as one item with look-fors.
For the layers below: none.

Checked:
- Days, kinds, goals, codes and the day 23 exposure-only note against days.csv and s03.md.
- E22 and E23 against items, cards and the key, and rule 4 against the taught cases.
- Map facts: Natural Earth terms, ocean names, and the island and edge geometry for the Indian Ocean and Americas middles.
- Errors B and I against the register.
- Sensitivity: no family-origin questions, the "maker chose" wording, and access (tactile land).
- Minutes: 2/6/10/2 on both days.
- unitplan.py PASS; gate.py 0 new failing.
Not checked: day files.

The read found 1 FIRM. Fixed and re-checked: (1) u03-2.md:25, E23's second middle is now the Americas and the island sits near the right edge, matching s03-X23 and the card.
Checks: unitplan.py PASS for u03-2.md; plan.py has no new lines for this file (the shape-note lines for days 22 and 23 and one-ask s03-X23 were there before this read); gate.py reports 0 new failing findings and no "changed upstream" lines. Result after fixes: PASS.

<!-- read-hashes {"section:social-studies-kindergarten:3.2": {"courses/social-studies-kindergarten/u03-2/cards-exit-22-23.md": "07ac1c071544561b", "courses/social-studies-kindergarten/u03-2/opener.md": "f99de40adb62f610", "courses/social-studies-kindergarten/u03-2/sheet-land-and-water.md": "4f4e709e2c072e17", "courses/social-studies-kindergarten/u03-2/two-world-maps.md": "4800e38e0ec135c7", "docs/courses/social-studies-kindergarten/u03-2.md": "72d32dff594cd4ee"}} -->
