STATUS: FAIL  
Line: section world-geography-and-ancient-civilizations-i 5.1

I read the complete section plan, all 22 non-day pieces, the unit plan, relevant course rules and planning records. The section builds a coherent inquiry from river geography to royal representation. Three FIRM findings remain. The teaching evidence does not cover a pharaoh in painting, the independent retries lack item records, and the final source card omits required context.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u05-1.md:10,116-117; scale.md:18 | FIRM | ladder | The section claims analysis of pharaohs in painting and sculpture. The sculpture represents Hatshepsut, but the only identified painting represents Nebamun, a [scribe and accountant](https://www.britishmuseum.org/sites/default/files/2019-11/Nebamun-support-notes-for-teachers.pdf). The invented banner represents an official. Neither teaches how painters represented a pharaoh, required by s05.md:46 and UNIT-PLAN.md:143-147. | Replace the marsh detail with a short, attributed description of [Amenhotep III enthroned, object 15.5.1](https://www.metmuseum.org/art/collection/search/557768). Distinguish the ancient tomb painting from its 1914 facsimile. Have students identify how placement conveys royal importance and whose response remains uncertain. Keep the reserved Huy painting unseen. |
| repair-57.md:12; repair-58.md:12-16; repair-59.md:12-16; compass.md:12 | FIRM | lost | Eight student tasks have no corresponding item rows. These include seven independently collected retry prompts whose answers exist only in key.md:20-24 and the day 56 retrieval task. LESSON-DAY.md:54-58,212,273-276 requires the question and key in data. These tasks escape the item checks and reuse comparison. | Add the eight practice rows specified below, with their own answers, look-fors, samples and wrongs. Reference their IDs from the relevant day parts and retain the diagrams as separate pieces. |
| u05-1.md:47; held-59.md:10 | FIRM | content | The unit plan explicitly requires place, period and purpose on the E59 source card (s05.md:93). The card gives the site, period, commissioner and appearance, but omits the temple's purpose. | Add “The temple included a sanctuary for worship.” This supplies the setting without giving the interpretation of size or the missing voice. The [Egyptian antiquities ministry's account](https://egymonuments.gov.eg/en/archaeological-sites/abu-simbel) documents the sanctuary. |
| basin.md:10-18 | SOFT | content | “Fold over the upper view” presupposes a second view. The piece has one cross section with three water lines. Neither channel line is identified as the low-year level. The day supplies a usable covering instruction, but the sheet alone is ambiguous. | Label the two channel lines “ordinary” and “low.” Replace the fold instruction with “Cover the held water. Find the lower line in the channel.” |
| u05-1.md:37 | SOFT | other | The copied E57 answer begins with lowercase “expect” while items.csv:344 and key.md:14 begin with “Expect.” The meaning agrees. | Capitalize “Expect” to restore the exact copy. |
| u05-1.md:145 | SOFT | timing | The plan leaves simultaneous talk implicit. Fifteen pairs speaking sequentially for 45 seconds each would consume 675 seconds, or 11 minutes 15 seconds of Together. The opener and days correctly specify simultaneous talk, which costs 90 seconds for both turns. | Write “All 15 pairs work simultaneously, 45 seconds each way, or exchange notes.” |

Counts: 3 FIRM, 3 SOFT

**Data fixes for the lead**

- In `items.csv`, add the following rows with `stretch=5`, `unit=5.1`, `check=practice`, `judged=teacher`. Use the existing wording of the cited pieces. Populate `steps` and `samples` from the indicated correct and incorrect responses. Add each incorrect response to `wrongs.csv` with the indicated letter.

| Proposed item_id | Day / n | Code / part | Answer | Incorrect response / error |
|---|---|---|---|---|
| s05-P56-4 | 56 / 4 | MA.6.T3c.1 / regions | North is left, opposite south. Either branch above the fork works. | North must be at the top. / A |
| s05-P57-5 | 57 / 5 | MA.6.T3c.1 / regions | Upper lies upstream at left. Lower lies downstream near the right-hand mouth. | Upper belongs at the top edge. / A |
| s05-P58-4 | 58 / 4 | MA.6.T3c.2 / river | Clear or repair the gate to restore managed flow. | The river will manage the closed gate by itself. / B |
| s05-P58-5 | 58 / 5 | MA.6.T3c.2 / river | The pass permits movement despite remaining difficulties. | No traveler can cross. / I |
| s05-P58-6 | 58 / 6 | MA.6.T3c.2 / river | Delay sowing until the water recedes sufficiently. | Planting time cannot change. / AB |
| s05-P59-5 | 59 / 5 | MA.6.T3c.4 / royalty | Enlargement can emphasize rank. | It establishes actual height. / C |
| s05-P59-6 | 59 / 6 | MA.6.T3c.4 / royalty | The ruling family changes, suggesting a new dynasty. | The palace must change for a dynasty to change. / J |
| s05-P59-7 | 59 / 7 | MA.6.T3c.4 / royalty | The decree joins claimed divine backing and governmental authority. | A religious claim means the ruler has no governmental authority. / X |

- Use `ss6-egypt-nile` for the geography and river rows and `ss6-egypt-society` for the royalty rows.
- Add `58G5paint` to `sources.csv` for day 58, teaching use, [Amenhotep III and his Mother, Mutemwia, in a Kiosk](https://www.metmuseum.org/art/collection/search/557768), Nina de Garis Davies, 1914, object 15.5.1, public domain, checked 2026-12-21. Update ledger.csv:804 to identify the new teaching painting. Retain the kneeling statue reference.

**For the layer above:** None requiring a change to the unit plan or days.csv.

**For the layers below:** Day 56 releases pairs before the required check. Day 58's home version loses essential teaching. Day 59 misdefines trade. The days report gives the fixes.

**Checked / not checked**

- Both verbose dayshape reports returned zero exceptions. The frame check returned zero failures.
- `lesson.py check` stopped because the sandbox had no usable temporary directory. The scoped in-memory day and piece checks returned no failures. Printed pagination and exit-slip fit remain unverified.
- Checked the exit stems, keys, wrong answers, recording letters, reserved stimuli, source assignments, accessibility provisions and bilingual family note.
- Verified the geography against [Digital Giza](https://giza.fas.harvard.edu/faq/) and [The Land of Nubia](https://www.metmuseum.org/essays/nubia), the settlement against [the excavation account](https://aeraweb.org/projects/lost-city/), and the delta reminder against [NASA's 2021 account](https://science.nasa.gov/earth/earth-observatory/the-nile-deltas-disappearing-farmland-149183/).
- Verified irrigation and seasonal claims against [Arizona State University's basin study](https://seslibrary.asu.edu/case-study/213/), the [Kelsey Museum guide](https://prod.lsa.umich.edu/content/dam/kelsey-assets/kelsey-documents/education/teacher-resource-guides/EDU_curriculum_AEgypt_webready.pdf#page=7) and [St Andrews](https://mathshistory.st-andrews.ac.uk/HistTopics/Egyptian_mathematics/). The University of North Georgia PDF was inaccessible through the web tool.
- Verified the art descriptions against [Art History chapter 3](https://content.uagrantham.edu/academics/GU_AR310/Ch03.pdf), the [kneeling statue catalogue](https://www.metmuseum.org/art/collection/search/544447), the [Hatshepsut temple account](https://egymonuments.gov.eg/monuments/hatshepsut-temple/) and the [Abu Simbel guide](https://www.memphis.edu/egypt/resources/colortour/abusimbel-gtr2.php).
- No factual finding rests solely on memory. Error predictions remain the plan writer's anticipated errors. Timing estimates are judgments, untested with students. Figure content was checked without judging artistic quality.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-i:5.1": {"courses/world-geography-and-ancient-civilizations-i/u05-1/basin.md": "d4c934794d3f8817", "courses/world-geography-and-ancient-civilizations-i/u05-1/board.md": "92637e5e4c12260f", "courses/world-geography-and-ancient-civilizations-i/u05-1/border.md": "6c80a1018ac6b971", "courses/world-geography-and-ancient-civilizations-i/u05-1/compass.md": "2148346ae31c66de", "courses/world-geography-and-ancient-civilizations-i/u05-1/family.md": "e7fc5a180ce048fb", "courses/world-geography-and-ancient-civilizations-i/u05-1/held-56.md": "2d6c08f71396e567", "courses/world-geography-and-ancient-civilizations-i/u05-1/held-57.md": "c0734bbeb590ef2f", "courses/world-geography-and-ancient-civilizations-i/u05-1/held-58.md": "f10054d6aa928dce", "courses/world-geography-and-ancient-civilizations-i/u05-1/held-59.md": "2e80c2ac65895a1f", "courses/world-geography-and-ancient-civilizations-i/u05-1/journey.md": "309f087839c94aa4", "courses/world-geography-and-ancient-civilizations-i/u05-1/key.md": "17d5e430ab95a57a", "courses/world-geography-and-ancient-civilizations-i/u05-1/opener.md": "526076f81217c018", "courses/world-geography-and-ancient-civilizations-i/u05-1/pose.md": "4837d83dccf86bf2", "courses/world-geography-and-ancient-civilizations-i/u05-1/record.md": "c575e6806c030dc0", "courses/world-geography-and-ancient-civilizations-i/u05-1/repair-57.md": "53a831dffa0e700c", "courses/world-geography-and-ancient-civilizations-i/u05-1/repair-58.md": "0896f9d02a530e6c", "courses/world-geography-and-ancient-civilizations-i/u05-1/repair-59.md": "cc6752a55ed25e89", "courses/world-geography-and-ancient-civilizations-i/u05-1/river.md": "b04fcb2591485f9c", "courses/world-geography-and-ancient-civilizations-i/u05-1/route.md": "945076a084c03a70", "courses/world-geography-and-ancient-civilizations-i/u05-1/scale.md": "7a1e79a80b067d21", "courses/world-geography-and-ancient-civilizations-i/u05-1/site.md": "bab3e861d099e243", "courses/world-geography-and-ancient-civilizations-i/u05-1/vocabulary.md": "25802e13a9d94356", "docs/courses/world-geography-and-ancient-civilizations-i/u05-1.md": "64571377b4c3be64"}} -->
