STATUS: FAIL
Line: days world-history-ii 45-47

## Reader: clock (its own verdict: fail)

I read days 45, 46 and 47 in order, including their preparation, classroom activities, home versions, shorter routes, supports and marking directions. I traced one adult working with 30 students, including the branches for a few misses and for more than a third missing. Day 46 requires squared paper that the supply lists do not specify. Its two scan overruns are counted once in the section report.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/world-history-ii/u04-2/d046.md:16-17,27,41,79,83` | FIRM | lost | The preparation calls for gridded notebooks, the Warm-up requires notebook grids, and the home lesson requires squared paper. The materials line and `materials.csv:166` provide ordinary notebooks without specifying grids. The graph-paper entry at `materials.csv:46` ends on day 26. The geographic table at `sources-46.md:16-20` supplies no square plotting grid for the two scales. The scheduled 120 seconds assume that the plotting surfaces already exist. | Specify one squared notebook per student on day 46 in the materials line and CSV. Require two clear plotting areas with room for at least four horizontal and six vertical squares from the origin. Add the same supply to the home Swap line, with instructions to rule the two grids beforehand if squared paper is unavailable. |
| `d045.md:69`, `d046.md:71`, `d047.md:71` | SOFT | timing | Each exit allows 30 seconds to close practice, distribute tickets and enter names, plus 30 seconds to collect. Individual delivery at even one second per student consumes the entire opening allowance. Simultaneous row passing makes the stated 30 + 240 + 30 = 300 seconds possible, but the distribution method is unspecified. Day 47 also has folded sheets. | Prepare six covered stacks of five. Allow five seconds to close practice, 15 for simultaneous row passing and ten for names. Reverse the row procedure during the final 30 seconds while students file practice. Keep day 47's folding in preparation. |
| `d045.md:16,27,47`, `d046.md:16,47`, `d047.md:16,27,51` | SOFT | other | The day headers name the board and, on days 45 and 47, glue for raised lines. The corresponding course materials rows omit these supplies. The ordinary paper activities remain possible using the existing printed diagrams and descriptions. | Add shared board and raised-line glue entries to `materials.csv`, with their days and quantities. Identify the drawing implement with the board. |

Counts: 1 FIRM, 2 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 45 | 0 | 2 shared |
| 46 | 1 | 2 shared |
| 47 | 0 | 2 shared |

The two shared SOFT findings count once each. The day 46 timing finding is already counted in the section report.

Data fixes for the lead:

- In `data/plans/world-history-ii/materials.csv:166`, append to the `note` field of `Pencils and notebooks` the sentence `On day 46 supply one squared notebook per student with two clear plotting areas, each extending at least four squares right and six squares up from the origin.`
- Add `Board and writing implement,45,45 46 47,classroom,room,One shared board for modeling and the supporting question.,no`.
- Add `Raised-line glue,45,45 47,teacher file,room,Prepare tactile diagrams as needed ten minutes each and dry overnight.,no`.

For the layer above: The day 46 scan allocation requires the section-plan correction reported above. No unit-plan change is needed.

Checked / not checked:

- **Day 45.** Full schedule 9 + 7 + 9 + 15 + 5 + 5 = 50 minutes. Short schedule 45. The 150-second terrain scan runs during caption writing. The last 180 seconds of independent work accommodate 150 seconds of time-link checks and brief pointers. The guided repair leaves 14 minutes of individual work.
- **Day 46.** Full schedule 11 + 6 + 9 + 14 + 5 + 5 = 50 minutes. Short schedule 45. The guided repair leaves 13 minutes of individual work. Checked the exposure and terrain branches, the 30-star check, both scale bars and all 90 role symbols.
- **Day 47.** Full schedule 9 + 8 + 8 + 15 + 5 + 5 = 50 minutes. Short schedule 45. Together uses 100 + 120 + 150 + 90 + 20 = 480 seconds. The 120-second unit scan fits inside 180 seconds of policy writing. Six policy notes at 20 seconds each fit the separate 120-second judgment interval.
- All three home schedules total 35 minutes. All three classroom exits retain five minutes on the short route. The 15 pairs work simultaneously. The other students have named work during the repair and checking periods.
- The supervised makeup blocks including tickets total 36, 35 and 35 minutes respectively, or 31, 30 and 30 when shortened. These require separate supervised time before the following class.
- Verified the referenced material pages exist. Checked the printed and reusable paper routes, advance tactile preparation, private returns and the stated 30 × 20 = 600 seconds of marking per day.
- No unsafe activity identified. Mechanical checks, substantive question and answer review, historical source verification and independent review of promises between pages were outside this reader's assignment. No files were changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read days 45, 46 and 47 in order, including the practice, partner exchanges, independent work, exits, extensions and home directions. I checked the earlier instruction supporting retrieval and the evidence available before each response. Three additional question and key mismatches remain. The faults originating in the section pieces and section plan are counted in the preceding report only.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/world-history-ii/items.csv:353` | FIRM | key | `s04-P46b(a)` asks students to place US “entry and combat” in the dated cells. The required answer specifies combat at Cantigny in 1918. Source 46F, the [US Army account](https://www.army.mil/article/7916/u_s_declares_war_on_germany), records American artillery fire and fighting in 1917 as well as the May 1918 Cantigny attack. A historically correct 1917 combat answer can fail the prescribed key. The question omits the distinction required by `u04-2.md:110`. | Change the first sentence to “Place US entry, the American attack at Cantigny, Russia’s change of government and Russia’s separate peace in the correct cells.” Preserve the draft and voting questions. Keep the 1918 Cantigny answer and accept additional accurate combat information. |
| `data/plans/world-history-ii/items.csv:348` | FIRM | key | `s04-P45w` asks only “What could change?” The required look-for specifies greater weaving capacity in the same time and a supply condition. A student could correctly identify increased yarn demand or a higher possible output without addressing both required features. The printed prompt and home directions do not request them. This breaks `lessons.txt:56,63`. | Ask “How could the second loom change the amount woven in an hour? What would the workshop need for that change to happen?” Accept a supported enabling condition such as yarn, power or available workers. Keep the distinction between possible and guaranteed output. |
| `data/plans/world-history-ii/items.csv:350` | FIRM | key | `s04-P45b` asks how repeated exposure affects casualties over time. Its entire sample, including shelter between attacks, appears under “Needed for has it.” A student who explains that successive exposed crossings under machine-gun fire add new casualties has answered the question completely. The current required wording adds a separate shelter contrast. This breaks `lessons.txt:63`. | Ask “How could repeated crossings under fire increase casualties over time even when troops had shelter between attacks?” Retain the existing historical reasoning and accept equivalent explanations. Make the same question available at home. |
| `courses/world-history-ii/u04-2/key-47.md:12` | SOFT | key | `s04-P47w` asks for a plot as well as the three interval judgments. The key supplies only the interval judgments. A correct description could therefore conceal an incorrectly plotted sequence. | Add “Four equally spaced points at heights 2, 5, 5 and 9, in order” before the existing interval answer. Include that feature in the item's answer and look-fors. |
| `courses/world-history-ii/u04-2/key-47.md:18` | SOFT | key | The `s04-P47m` sample ends by observing that neither example required fighting. That supports the claim about activity beyond combat, but gives a weak example of the requested limit on the extent of mobilization. | End the sample with “These examples do not establish that every household faced the same controls or that everyone obeyed them.” Keep other defensible limits acceptable. |

**Counts:** 3 FIRM, 2 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 45 | 2 | 0 |
| 46 | 1 | 0 |
| 47 | 0 | 2 |
| **Total** | **3** | **2** |

**Data fixes for the lead:**

- `items.csv:348`, `s04-P45w`. Replace `stem` as specified above. Set `steps` to “Needed for has it: Explain a possible increase in output per unit of time and name one condition needed for it.” Update `answer` and `key-45.md:12` to admit other valid conditions.
- `items.csv:350`, `s04-P45b`. Replace `stem` as specified above. Set `steps` to “Needed for has it: Connect repeated exposure to concentrated fire with accumulating casualties despite shelter between attacks.” Align `d045.md:61,84`.
- `items.csv:353`, `s04-P46b`. Replace the opening sentence of part (a) as specified above. Keep the rest of the stem and the existing dated key.
- `items.csv:354`, `s04-P47w`. Include the plotted positions and equal spacing in `answer`, `steps` and the successful sample.
- `items.csv:396`, `s04-P47m`. Replace the successful sample's closing clause with the explicit limit above.
- Preserve the IDs, increment changed versions and synchronize the printed keys. The `s04-P47b` change is listed in the section report.

**For the layer above:** The day 47 rifle-series discrepancy is reported against `s04.md:105` in the section report. No additional change to a higher layer is required.

**Checked / not checked:**

- **Day 45.** Checked the returned E44 exercise against `d044.md:41-55,67`. Checked the workshop retrieval against `d016.md:43-53`. Checked terrain, profile labels, exposure, caption testing, extension and home questions against `d045.md:45-65,81-93` and both sides of the work page. `s04-X45` is taught at lines 47, 55 and 61. The invented reports at `e45.md:16-18` supply observations without supplying the reconciliation.
- **Day 46.** Checked scale retrieval against `d008.md:40`, `d028.md:51-55` and `d029.md:67`. The coast converts to `(4, 6)` on the second grid. The bars span two and four squares. Checked service symbols, location precision, chronology, the draft, voting evidence, partner claims, extension and home questions. Earlier distinction between eligibility and actual access appears at `d013.md:51` and `d023.md:49-53`. `s04-X46` is taught at `d046.md:45-57,95`. The reserved soldier and records at `e46.md:14-20` still require the student to connect imperial service, American entry and military consequences.
- **Day 47.** Checked graph retrieval against `d019.md:35,49-53` and the grade 8 graph-reading prerequisite. The invented interval changes are 3, 0 and 4. The extension additions are 12 and 7. Checked the audience question, policy comparison, household inference, synthesis, partner exchange and home directions. `s04-X47` draws on `d047.md:45-61`. I inspected the poster, explanatory caption, accessible table, axis labels and plot. The caption fault is counted in the section report.
- Checked private keys, teacher explanations, goals, source headings, frame language, alternate descriptions and the student-facing evidence for answers given away. Parent-only answers were treated as private teacher material.
- No additional safety issue surfaced in the questions. No historical finding rests on memory. I did not run the mechanical checks or adjudicate timing and handoffs, as directed for this reader.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read days 45, 46 and 47 in order against their section blocks, pieces, exit and practice rows, the relevant ledgers, day 44's exit and Tomorrow, and day 48's receiving instructions. Day 45 receives its prior work. Days 46 and 47 retain their main tasks and exits, but two planned discussions lose part of their purpose. Day 47 also sends two mechanically failing error letters and an incomplete graph repair into day 48. The receiving page needs correction without weakening day 47's promises.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `d047.md:103`, `u04-3/d048.md:33-37,59` | FIRM | mechanical | The lesson check reports `"Tomorrow" sends error J to day 48, which never names it`. `u04-2.md:58`, `errors.csv:80` and `handbacks.csv:71` promise the soldier, factory work and food-limit sort. Day 48 supplies no such task. Its return list also omits `s04-P47m`, the practice item that reveals J (`wrongs.csv:526`). | On day 48 name Orders and appeals and E47 in materials and returns, add `sources-47.md` to `leans_on` and `s04-P47m` to the returned items. Add the J branch sorting a soldier, factory production and rationing by function within the existing repair allocation. |
| `d047.md:103`, `u04-3/d048.md:37` | FIRM | mechanical | The lesson check reports `"Tomorrow" sends error Y to day 48, which never names it`. The promised order-versus-invitation contrast is present, but the receiving page omits its identifying letter. `u04-2.md:59` and `errors.csv:95` assign Y. | Add “(error Y)” immediately after the receiving page's reference to claims of voluntary service. Keep the existing contrast and minute allocation. |
| `d047.md:103`, `u04-3/d048.md:37,59` | FIRM | handoff | `u04-2.md:61`, `errors.csv:78` and `handbacks.csv:71` require students to underline the measure **and replace the unsupported cause with measured change**. Day 48 stops at underlining the quantity. Its generic retry does not specify the replacement. Its whole-class trigger also counts K alone, although day 47 promises the largest gap when more than a third miss overall. | Direct H writers to underline the measure and rewrite the claim as a measured change with units. Select the largest error from the total missed tickets when more than a third miss. Give the remaining writers their assigned written contrasts and preserve the independent retry. |
| `d046.md:57` | FIRM | lost | `u04-2.md:139` promises “Whose contribution disappears if we map only battles?” The day instead revisits whose service the American and Russian date lanes omit. A country timeline can omit Indian and African soldiers as well as laborers. The proposed battle-map discussion specifically tests whether students recognize support work outside combat. | During the existing discussion or P46a revision, ask the planned battle-map question and have students point to the Chinese workers clearing the road as evidence. Preserve the dated-lane task. |
| `d047.md:67` | FIRM | lost | `u04-2.md:134` requires partners to compare the policy account and poster on **audience and freedom to refuse**. The day directs pairs to compare refusal only. P47a identifies the appeal's audience, but no step asks who the compulsory policy addresses in comparison. | Have each partner identify whom the appeal addresses and whom the selected order binds, then compare freedom to refuse. Check both distinctions against the two sources during the existing three-minute review. |
| `d045.md:77-84` | SOFT | handoff | The home version retains the terrain records and question, but `u04-2.md:153` explicitly calls for the adult and student to compare the records side by side. The home Say line only asks where the ground changes. | Ask the adult to place the two dated records side by side and have the student identify the contrast. |
| `d046.md:16,27,79-83` | SOFT | other | The teacher sets out gridded notebooks and the home version requests squared paper, while the materials and Swap lines name only notebooks. The intended grid is recoverable from the directions. | Specify a squared notebook or paper drawn into equal squares in materials and Swap. |
| `d046.md:61-63,71`, `d047.md:37-39` | SOFT | handoff | P46g is on World service grid and receives same-day self-check. Its work stays with the writer, but the day 47 return list and `handbacks.csv:70` omit its ID while listing the other practice on that sheet. The physical sheet does return. | State that P46g stays with its writer after the grid check, or include `s04-P46g` in both return lists without adding another repair. |

Counts: 5 FIRM, 3 SOFT

| Day | FIRM | SOFT |
|---|---:|---:|
| 45 | 0 | 1 |
| 46 | 1 | 2 |
| 47 | 4 | 0 |

Data fixes for the lead: `handbacks.csv:71` already lists `s04-P47m`, J, H, K and Y correctly. Preserve that row's assignments when repairing day 48. If the grid practice is included in the formal handback, append `s04-P46g` to `handbacks.csv:70` and the matching day 47 return list. Keep the existing minutes. The shared repair-routing change is counted in the section report.

For the layer above: The unit plan's graph figures require the correction documented in the section report. The registration distinction and multiple-error routing are also counted there, once.

Checked / not checked:
- Day 44's E44, Timing and reach, decision fork, six-minute missing ticket and day 45 correction are carried forward.
- E45 and E46 return with their evidence and practice in the next five-minute Warm-up. The receiving independent blocks provide one minute of guidance and four minutes of written retry. The 45-minute versions retain those allocations.
- Checked B/R, C/S, the American-entry link, and K/H/J/Y against their originating and receiving pages. The outstanding day 48 discrepancies are listed above.
- Checked all three exit IDs, all twelve practice IDs, the practice keys, paper titles, material use days, home exits and calendar cuts. The three home versions each retain a five-minute exit within 35 minutes.
- Both verbose day-shape reports returned no in-scope flags.
- The full `lesson.py check` stopped at a temporary-directory error in the read-only sandbox. The course-filtered nonprint equivalent reported zero failures on days 45 and 46 and the two quoted failures on day 47. The two notes about 21 refer to the kit number. The structural frame check passed.
- Printed fit was not checked. Independent timing and question-quality judgments belong to the other readers. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-history-ii:45": {"courses/world-history-ii/u04-2/d045.md": "566e53ec5375274a"}, "day:world-history-ii:46": {"courses/world-history-ii/u04-2/d046.md": "b5d01051d1341728"}, "day:world-history-ii:47": {"courses/world-history-ii/u04-2/d047.md": "27809427f3f7ad11"}} -->
