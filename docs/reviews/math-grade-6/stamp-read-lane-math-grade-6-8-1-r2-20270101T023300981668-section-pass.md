STATUS: PASS  
Line: section math-grade-6 8.1

I read the complete section plan and all nine non-day pieces against the unit plan, applicable course rules, ledger rows and day engines. The section has a coherent progression from statistical questions through individual observations to distribution descriptions. The supplied figures agree with their data, the three exits preserve the intended evidence, and the readiness work has a usable place. No FIRM originates in this section plan or its pieces. The outgoing repair handoff has a receiving-page fault reported below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/math-grade-6/u08-1.md:27` | SOFT | content | The P1g description omits precision. The unit plan at `s08.md:65`, `items.csv:1684` and `record.md:21` include it. The assessment still retains the component. | Change the description to “Identify attribute, instrument, precision and units on the report.” |
| `docs/courses/math-grade-6/u08-1.md:39` | SOFT | content | The quoted Display 144 heading uses singular “Strip length” while `display-144.md:12` prints “Strip lengths.” The measurements and meaning agree. | Use “Invented for practice. Strip lengths measured by ruler in centimeters.” in the plan. |
| `docs/courses/math-grade-6/u08-1.md:64` | SOFT | other | The marking routine says to circle a cue, but the generated tickets have no designated cue choices. Teachers can circle the relevant part of the response and write a retry number, although the routine leaves that interpretation unstated. | Specify that the teacher circles the first incorrect or missing feature on the student's response and writes the matching retry number beside it. Carry that wording into the opener and Tomorrow blocks. |

Counts: 0 FIRM, 3 SOFT

Data fixes for the lead: In `data/plans/math-grade-6/source-map.csv:127-128`, rows `6.8.3` and `6.8.4`, replace “Adapt 6.8.4 Homework Time to supplied paper-object times.” in `why` with “Adapt 6.8.4 Homework Time to supplied paper-band lengths measured in centimeters.” The actual adapted task uses lengths throughout. Preserve the base lesson goals.

For the layer above: `docs/courses/math-grade-6/s08.md:58,64` gives the observation count in the introductory P1a wording and subsequently asks students to establish it in P1f. Remove “eight” from the introductory description while retaining all eight readings. The section's reservation at `u08-1.md:26`, the administering plan at `u08-5.md:21` and `items.csv:1683` already protect the independent count.

For the layers below: The day 144 outgoing handoff is missing its separate receiving slot on day 145. See the days report. Also align the reference to day 143 Teach in `u07-6/d141.md:140` with the actual Together placement recorded in `handbacks.csv:159`. The receiving day does perform the graph repair.

Checked / not checked:

- Read the kit lessons first, followed by the section, pieces, days, full unit plan, applicable frame and scope lines, defaults, engine rules, lesson rules, section-plan requirements and relevant data.
- Verified the fallback lengths of 14, 18 and 23 centimeters, sticker counts of 2, 5 and 8, bar heights of 10, 20 and 30, both guided and independent plot pairs, and Display 144. The embedded copies of the practice figures match their pieces.
- Verified the three exit stems against their item rows, error routes A, B, C, D, P and Q, and the retained assessment components.
- The source sequence agrees with the public lesson narratives for [Got Data?](https://im.kendallhunt.com/MS/teachers/1/8/1/preparation.html), [Statistical Questions](https://im.kendallhunt.com/MS/teachers/1/8/2/preparation.html), [Representing Data Graphically](https://im.kendallhunt.com/MS/teachers/1/8/3/preparation.html), [Dot Plots](https://im.kendallhunt.com/MS/teachers/1/8/4/preparation.html) and [Using Dot Plots to Answer Statistical Questions](https://im.kendallhunt.com/MS/teachers/1/8/5/preparation.html).
- The error predictions are identified as from memory in the plan and register. I used no remembered external facts for the verdict.
- Both requested day-shape reports returned zero exceptions. The full lesson check stopped because the sandbox had no writable temporary directory. The read-only targeted check with print rendering disabled returned zero failures across all nine pieces and three days. `frame.py check math-grade-6` returned zero failures.
- Physical print fit and classroom delivery were not tested. Figure content was checked from source. No visual-quality judgment was made.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:8.1": {"courses/math-grade-6/u08-1/bands.md": "61a0d2f25a3c548b", "courses/math-grade-6/u08-1/display-144.md": "f46b7c02b501ed7c", "courses/math-grade-6/u08-1/family.md": "19a8305e00a5db70", "courses/math-grade-6/u08-1/opener.md": "536e21b0e468eae1", "courses/math-grade-6/u08-1/readiness.md": "2b225295aea6e3f0", "courses/math-grade-6/u08-1/record.md": "bcdd5a6eb3a4b3f2", "courses/math-grade-6/u08-1/stickers.md": "0fbf7a46ed75d0ea", "courses/math-grade-6/u08-1/strip-record.md": "82878aa453b49e49", "courses/math-grade-6/u08-1/twin.md": "1dd75ab275f1df77", "docs/courses/math-grade-6/u08-1.md": "b57dc0df68dda86e"}} -->
