STATUS: PASS
Line: delta unit:world-geography-and-ancient-civilizations-i:5
RIPPLE: none

The Codex cleanup changed only docs/courses/world-geography-and-ancient-civilizations-i/s05.md (parent unchanged). These lines changed: the item 4 key (line 46: "farmers supported estates; scribes recorded obligations"); the reserved cards H, W, J and K (lines 56 to 59: H's caption now separates tribute objects from the procession and notes uncertain legal status; W is rewritten with an enslaver-agency sentence, an explicit pharaoh link and a source credit; J is shortened with an inline gloss of "deceased"; K's quote is cut to the residential-houses clause and paraphrased); the item 4 meets-example (line 71); the day 67 exit (line 101: "Date changes in rule using Dynasty 25 and a kandake", key now dates Kushite rule over Egypt to the eighth and seventh centuries BCE and names Amanirenas); and the day 70 retry routine (line 188). I read each change in context and checked it against the item keys, the rubric rows, the goal map, the error register and response routing, section plans u05-3.md (E67 at lines 49 to 51 and day 67 teaching at line 138, which teaches Dynasty 25 dates and Amanirenas) and u05-4.md (line 31, word budgets for W, J, K and the instruction to separate the procession from the tribute objects; line 481, day 70 with "up to three short component prompts or the full time for a complex explanation"), and data/plans/.../items.csv (s05-X67, s05-E3-2/3, s05-E4-1..3, s05-E5-2..5, which already carry the new wording: "Enslavers force enslaved people to work", "Homes and bakeries", "Anubis protects the dead or oversees embalming"). The facts are correct and fit grade 6: Dynasty 25 ran about 744 to 656 BCE, Amanirenas ruled in the late first century BCE, and kandake is a title. W still gives the item 4 task all six groups, with the pharaoh reached through "the pharaoh's project". J still carries the conduct, judgment and two-god content that item 5 asks for. Day 70 still totals 50 minutes, with the retry cap inside its fifteen independent minutes. `scripts/unitplan.py check` PASSES s05.md. No FIRM remains. I edited nothing.

| File:line | Severity | What | Fix |
|---|---|---|---|
| s05.md:71 | SOFT | Item 4's "Meets the look-fors" example ("Officials supervised royal projects...") names five groups. It reaches the pharaoh only through "royal", but the look-for asks for all six groups. items.csv s05-E4-1 names it ("Artisans supply royal projects for the pharaoh"). Suggest "Officials supervised the pharaoh's projects". | not fixed (SOFT) |
| s05.md:57, 58 | SOFT | The new W and J text uses curly apostrophes ("pharaoh’s", "Ma’at"), while the rest of the file uses straight ones. This is cosmetic only. | not fixed |
| s05.md:56 | SOFT | H's "original caption" now says "Individual legal status is uncertain". That reads as interpretation on a student card, while the card line says to keep interpretations in teacher notes, and it leans toward the item 3.3 and item 8 answers. | not fixed |
| s05.md:58 | SOFT | J no longer says that mummification *preserved the body*, only that it expressed "hopes of continued life". Item 5 asks why preserving a body mattered. Day 61 teaches it, so the item still runs. | not fixed |

For the layer above: none.

Data fixes for the lead: none. items.csv s05-X67, s05-E3-*, s05-E4-* and s05-E5-* already match the changed plan text.

<!-- read-kind delta -->

<!-- read-kind delta -->
<!-- read-hashes {"unit:world-geography-and-ancient-civilizations-i:5": {"docs/courses/world-geography-and-ancient-civilizations-i/s05.md": "fe8bdb3c668be170"}} -->
