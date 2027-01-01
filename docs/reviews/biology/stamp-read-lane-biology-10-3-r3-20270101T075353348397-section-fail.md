STATUS: FAIL
Line: section biology 10.3

Read the complete section plan, all six supporting pieces, unit 10 plan, relevant frame and scope provisions, course defaults, engine and lesson rules, and applicable data rows. The simulation arithmetic checks out, and the section develops a coherent progression from predictions to matched comparisons and qualified claims. One timing conflict prevents the planned feedback return from running as written. The evidence basis for the urban species model also needs an upstream decision.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u10-3.md:181`, `handbacks.csv:220-223,239` | FIRM | timing | Day 152 owes five one-minute returns, including the combined E151 and Fleet retests insert. The plan reserves the last 30 seconds for correcting missing starts or outcomes. Five returns take 5 × 60 = 300 seconds. The separate correction brings the requirement to 330 seconds in a 300-second opening, even allowing the travel question and teacher scan to overlap reading. The 45-minute path retains this opening. | Keep the five uninterrupted return minutes. Move the 30-second correction into the first 30 seconds of Teach, using the fleet comparison already scheduled there. Leave 5½ minutes for the argument model. Make the same change on day 152. |
| `docs/courses/biology/u10-3.md:17,91,114,150,176,198,221` | SOFT | handoff | The plan repeatedly describes earlier work as planned only. The checkout contains the earlier lessons, including day 148's specific changed-input repair and dock-charge retry at `d148.md:98`. The fallback remains useful, but the status descriptions are stale. | Replace the planned-only statements with references to the existing lessons. Retain the supplied records as fallbacks for missing work. Name the incoming day 148 retry in field 4. |
| `docs/courses/biology/u10-3.md:134,158` | SOFT | content | “Holding each plan’s costs fixed” and keeping costs matched can be read as fixing total expenditure. The table correctly changes booking costs from 26 to 30 and retrieval costs from 30 to 36 when fleet capacity changes. | Specify that the cost per trip and each plan's fixed fee remain unchanged. Recalculate total expense from actual trips on every run. |
| `courses/biology/u10-3/log.md:11-27` | SOFT | other | “Copy one block per trial” appears to require every argument, power, earnings and consensus field for every run. Several fields have no applicable input in the surge and revision tasks. The day instead expects two trial rows and one comparative argument. | Direct students to copy the conditions, predictions and output row per trial, then write one comparison and argument per pair. Mark the remaining fields for use only when assigned. |

**Counts:** 1 FIRM, 3 SOFT.

**Data fixes for the lead:** In `ledger.csv:1518-1524`, remove the obsolete “planned only” qualifiers from the earlier biology references while retaining the day references and fallback directions. No numerical item or key changes are needed.

**For the layer above:** `frame.md:132` requires a supplied, evidence-based relationship between fishing effort and persistence for each affected species. `s10.md:126` supplies five invented trip limits, and `u10-3.md:55` correctly identifies them as invented. Neither cited biological source establishes those thresholds. Supply the empirical relationship and its source in unit field 10, explaining how the classroom limits represent it, or have the owner resolve the frame requirement. Do not present the invented values as measured biological limits.

**For the layers below:** Carry the corrected day 152 opening into `d152.md:35-37`. Complete the day 155 receiving instructions for the E152 and E153 handoffs described in the days report.

**Checked / not checked:**

- Read `lessons.txt` first, then the section plan, `build.md`, `dock.md`, `key-trials.md`, `log.md`, `opener.md` and `urban.md`.
- Checked the requested higher layers, applicable data, earlier teaching and incoming and outgoing handoffs.
- Both verbose `dayshape.py` reports returned no finding for section 10.3 or days 149-153. `frame.py check biology` returned zero failures.
- The normal lesson check stopped because the sandbox had no writable temporary directory. The text-only rerun reported zero failures for all five days, and direct read-only piece checks returned no failures. Browser printing and physical page fit remain unverified.
- Recalculated both urban trajectories, dock balances, auction and fleet comparisons, surge and practice runs, and independent build. The stated numerical checks agree with the supplied rules.
- Verified the feeding account against [NOAA Fisheries, North Atlantic Right Whale, Behavior and Diet](https://www.fisheries.noaa.gov/species/north-atlantic-right-whale) and the gear mechanism against [NOAA Fisheries, Developing Viable On-Demand Gear Systems](https://www.fisheries.noaa.gov/new-england-mid-atlantic/marine-mammal-protection/developing-viable-demand-gear-systems). The model's numerical mortality rates and persistence limits are classroom assumptions.
- The error hypotheses are marked from memory in the plan and register. I did not independently establish their classroom prevalence. Device performance and classroom execution were not tested.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:10.3": {"courses/biology/u10-3/build.md": "10dbcf4439d50f48", "courses/biology/u10-3/dock.md": "7c73c46d3759a871", "courses/biology/u10-3/key-trials.md": "c5b472ecb776c483", "courses/biology/u10-3/log.md": "272f304254790d89", "courses/biology/u10-3/opener.md": "5b0fd3d784bc1615", "courses/biology/u10-3/urban.md": "74564ce1b6deda60", "docs/courses/biology/u10-3.md": "fc3112e594f81206"}} -->
