STATUS: FAIL
Line: section english-language-arts-grade-7 2.1

I read `u02-1.md` in full, all four pieces (`opener.md`, `family.md`, `idea-chart.md`, `record.md`), the unit plan, the relevant course rules, text masters and data rows. The section has a coherent reading sequence, four usable exit questions and appropriate safeguards for the historical material. Two required responses to student errors are missing, and one practice assignment contradicts the ledger. The section needs a fix round before Claude's final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u02-1.md:56,102-103,120-123` | FIRM | handoff | `errors.csv:54` explicitly assigns error Z to day 33. `wrongs.csv:294` identifies accepting the demonstration claim on authority in P32-3. Day 32 checks one written limit, and the day 33 routes in `handbacks.csv:62-63` cover A and B only. The receiving pages never require a reader who accepted the claim on authority to test its evidence. This loses a named repair under `s02.md:199-202`. | Inspect the P32-3 responses before supplying the model and flag Z. Add a day 33 route that asks what paragraphs 38 and 39 establish and what remains unresolved. Give Z the opening priority when warranted, otherwise use the small group or a separate five-minute written repair within the eleven annotation minutes. Keep one route per reader and give the rest named annotation work. Update both days and the handback rows. |
| `u02-1.md:140` | FIRM | lost | `s02.md:50` requires a model before clause teaching when a recast changes the facts **or** simply reorders words without explaining the effect. The plan triggers the model only when facts change. `d034.md:32` repeats the omission. A correct rearrangement with no explanation is precisely the second failure the unit requires the teacher to address. | Scan for the recast and its stated effect as well as the pronoun. If either the fact changes or the effect is absent, model the recast and name the new emphasis before teaching clauses. Use the same condition on day 34. |
| `u02-1.md:84` | FIRM | content | The case row `ledger.csv:592` restricts the Dodge City deposits to the day 31 opening. The five-minute Share explicitly returns to those measurements, as do `items.csv:206` and `d031.md:52`. The assignment and the recorded limit cannot both stand. | Retain the opening and the useful measurement comparison. Correct the case note through the ledger script to specify the opening and day 31 Share. Keep the measurements out of the exit. |
| `u02-1.md:103` | SOFT | handoff | The small-group description names removing an opinion, although E31's registered errors are A and AA. The receiving day correctly supplies the missing action or location. | Replace “find a missing location or remove an opinion” with “turn a topic into an idea or supply a missing location.” |
| `u02-1.md:125` | SOFT | timing | The five-minute exit combines two minutes of independent history reading with the three-minute response. `s02.md:294,312` describes a three-minute exit. The work fits, but the allocation is difficult to reconcile without an explicit cross-reference. | Identify the first two minutes as the reserved individual reading taken from the history allocation and the final three as the response and collection. Preserve the late release of A3. |
| `u02-1.md:161` | SOFT | other | The reading-load note says day 34 revisits fewer than 250 words. The five complete numbered paragraphs referenced that day contain 263 words under `lesson.words()`. Some tasks use only individual sentences, so the actual required reading can be shorter. | Name the sentences students must reread or state that the five source paragraphs contain about 263 words, with selected sentences used for annotation. |

Counts: 3 FIRM, 3 SOFT.

**Data fixes for the lead**

- `ledger.csv:592`, case `Dodge City gutter and street deposits`, change `note` to `Day 31 opening and Share only.` through the ledger script.
- `handbacks.csv:62-63`, include Z in the eligible day 32 to 33 priorities alongside A and B. Add a distinct row for `32,33,s02-P32-3,own,5,Z` with the note `When the other two routes are occupied, use five separate annotation minutes for a written evidence-limit repair. One route per reader.` Make the timed routes explicit in the plan and day.
- Retain the original error letters, exit goals and item IDs.

**For the layer above**

- `s02.md:222` names the original federal web editions. `ela-texts.csv:683` and `sources.csv:10-11` register alternate editions after access failures. Update the unit's source list to identify the actual [USDA history, page 1](https://danr.sd.gov/Conservation/docs/HistoryConservationDistricts/111%20USDA%20NRCS.pdf) and [USDA Bennett biography](https://www.farmers.gov/blog/dr-hugh-hammond-bennett-sparked-creation-conservation-agency), with their actual excerpt boundaries. The supplied A1 through A3 match the alternate history.
- `DEFAULTS.md:13` excludes invented exit cards, while `s02.md:274` expressly requires the invented wind-and-house sentence. Clarify the course rule to permit a fresh invented language example expressly specified by the unit plan. Preserve the sentence and both functions on E34.
- `g7-u2-02.md:149` credits the Smithsonian entry for migrant prejudice, while `sources.csv:17,99` marks that reference unused and identifies the [California State Capitol Museum account](https://capitolmuseum.ca.gov/experiences/exhibits/the-dust-bowl-california-and-the-politics-of-hard-times/) as the replacement. Update the feature's credit to the registered source.

**For the layers below**

Day 32 omits seven required feature paragraphs and uses part of its protected reading block for unfinished classroom work. All four days lack the course's 40-minute route. The day 33 Z repair and day 34 retrieval branch are counted above at their origin.

**Checked / not checked**

- Read the four pieces, including both languages of the family note. The opener's content warning, separate source releases, chart and private record support the intended work.
- Checked the four `text` engine blocks against `ENGINES.md`, the course shape, `LESSON-DAY.md`, the applicable `UNIT-PLAN.md` rules and the repository read criteria. Both verbose shape reports listed no fault in section 2.1.
- The filtered `lesson.py check` stopped because the sandbox supplied no writable temporary directory. The four individual piece checks and additional piece gates returned no failures in memory. `frame.py check english-language-arts-grade-7` returned zero failures.
- Verified historical and scientific claims against the [National Weather Service Dodge City account](https://www.weather.gov/ddc/BlackSunday1935), [National Drought Mitigation Center history](https://drought.unl.edu/DustBowl/Home.aspx), [Kansas State wind-erosion guide](https://www.ars.usda.gov/ARSUserFiles/30200525/419PrinciplesofWinderosionanditscontrol.pdf), [Encyclopedia of the Great Plains](https://plainshumanities.unl.edu/encyclopedia/doc/egp.pe.022.html), [National Weather Service drought explanation](https://www.weather.gov/safety/drought), [University of Kansas grasslands study, page 6](https://lawjournal.ku.edu/sites/lawjournal/files/documents/Volume%2026/Russell-V26I3.pdf#page=6) and the sources linked above.
- The anticipated errors are marked as memory-based in the plan and register. No factual verdict here rests solely on memory. Classroom timing is estimated. Printed fit and classroom performance were not tested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:2.1": {"courses/english-language-arts-grade-7/u02-1/family.md": "92d7c823009902a7", "courses/english-language-arts-grade-7/u02-1/idea-chart.md": "ec0cb5e25bca436a", "courses/english-language-arts-grade-7/u02-1/opener.md": "2cd41d33453d3137", "courses/english-language-arts-grade-7/u02-1/record.md": "8a8574c9889e8b2d", "docs/courses/english-language-arts-grade-7/u02-1.md": "2cbada39581b5ef9"}} -->
