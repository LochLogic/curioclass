STATUS: FAIL
Line: days biology 14

## Reader: clock (its own verdict: fail)

I read Day 14 in full, the section plan and its supporting pieces, the unit plan, the applicable course rules and the relevant data rows. I walked the 50-minute classroom lesson, the 45-minute shortened lesson and the 35-minute home lesson, including preparation, repairs, collection and marking. One FIRM timing fault prevents the classroom lesson from running as written. The five retrieval checks exceed their allocation even under the most generous scanning assumption.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u02-1/d014.md:43-47` | FIRM | timing | Each of five two-minute rounds reserves 60 seconds for drawing, followed by a scan of all 30 attempts and an explanation. Even a single-mark glance takes 30 × 3 = 90 seconds. The minimum is 5 × (60 + 90) = 750 seconds against 600 available, before reading prompts, explaining or redrawing. Reading the labeled gene arrows and the written growth explanation at five seconds each raises that minimum to 300 + 3 × 90 + 2 × 150 = 870 seconds. The last student also holds a written response for up to 150 seconds without another task. Dropping Share leaves this same overrun. The section plan at `u02-1.md:67` prescribes the same impossible sequence. | Keep all five prompts and original attempts. Replace the five successive hold-ups with a staged notebook walk. Allow 30 seconds to read the prompts and 300 seconds to draw in the order P14-2, P14-5, P14-4, P14-3, P14-6. During the last 240 seconds of drawing, scan chromosome placement and particles in completed spaces, allowing 180 seconds for looks and 60 for movement. Spend 60 seconds modeling those links, then 180 seconds checking growth explanations while students annotate their first two sketches, then 30 seconds revealing the growth comparison. In Together, use 60 seconds to model the runner and pea views, 330 seconds to check the two remaining written links while students draw the views, mark the proposed cause and write and sort their questions, 90 seconds to model the remaining links and redraw misses, and 120 seconds to consolidate the question board. Keep the wall reveal last. Change the section plan with the day. |
| `courses/biology/u02-1/d014.md:13-17,25` | SOFT | other | The five-minute supervised makeup requires a matched Day 13 recheck strip. The master exists, but the materials and print lines omit it, and `materials.csv:24` lists its use only on Day 13. The teacher can run the branch with a retained strip, so this is a preparation risk rather than a proven missing resource. | Add “Recheck strips, one retained matching strip per student who owes Day 13” to materials. Name the existing `courses/biology/u01-3/strips.md` master in `leans_on` and tell the teacher to reserve the assigned strip before the five supervised minutes. Update its materials row. |

Counts: 1 FIRM, 1 SOFT. Day 14: 1 FIRM, 1 SOFT.

**Data fixes for the lead:** In `data/plans/biology/materials.csv:24`, change `Recheck strips` from `used_days=13` to `used_days=13 14`. Retain `made_day=13` and add “Reserve the assigned strip for an owed Day 13 response before Day 14 feedback” to the note. No change to the Day 14 goal or retrieval allocation.

**For the layer above:** Revise `docs/courses/biology/u02-1.md:67-68` to distribute the five teacher checks across Launch and Together as specified above. Its current one-minute scan-and-explain allowance cannot accommodate even 30 three-second glances. Preserve the ten-minute retrieval allocation in `s02.md:44,170`, the original attempts, all five checks and the ten-minute question-board block. No unit-plan change is needed.

**Checked / not checked:**

- Checked the full and shortened classroom paths for 30 students and one adult. The nominal totals are 8 + 10 + 10 + 12 + 5 + 5 = 50 minutes and 45 minutes without Share. Both retain the Launch fault.
- Checked the Warm-up boundary scan, the five-minute systems group, independent modeling, filing, optional Share and exit collection. The remaining blocks can fit with materials ready and students working concurrently.
- Checked the owed-strip branch, the many-miss redraw branch and the allocated subsequent repair slots for the Day 14 evidence.
- Checked the 35-minute home path and board-only alternative. No separate once-a-week path is specified.
- Checked the paper masters, materials rows and ten-minute marking allowance of 30 × 20 seconds. No unsafe Day 14 handling was identified.
- Ran `python -X utf8 -B scripts/dayshape.py shape --course biology` for timing context. Mechanical reports, question quality and independent handoff adjudication were excluded by the assigned reader split.
- Timing judgments use the brief's scanning rates and estimated classroom action times. No classroom trial, outside source or memory-derived factual claim was used.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read Day 14 in full against the unit and section plans, all section pieces, the relevant ledger rows and earlier teaching. I solved the questions in order, including the home versions, and checked the SVG drawings and generated key rules. Three practice keys impose requirements the questions do not establish. One also permits a student to repeat an answer just supplied. The exit ticket uses a fresh case and leaves its proposed cause for the student to supply.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `data/plans/biology/items.csv:83`, `courses/biology/u02-1/d014.md:43-47` | FIRM | key | `s02-P14-6` asks for any plant cell structure and its job. The sole look-for requires the cell wall and shape. A student who correctly connects the membrane to control of passage cannot satisfy it. That answer was explicitly taught in grade 6 `d153.md:78,124`. Moreover, the teacher has just supplied “The nucleus holds chromosomes,” another valid response to the unrestricted question. This breaks lessons 29 and 41. | Ask “Choose a plant cell structure other than the nucleus. Show how its structure helps it do its job.” Accept any accurate structure-function link. Keep the wall as an example and reveal its function after the attempt. Match `probes.md:17`. |
| `data/plans/biology/items.csv:81` | FIRM | key | `s02-P14-4` asks for a possible cause of unequal heights. Its only look-for specifies light or water. Different growing temperatures or nutrient availability are also valid. Unit plan `s02.md:44` requires recognizing that conditions affect growth. The narrower checklist excludes correct evidence of that understanding. | Accept any plausible difference in growing conditions that could affect height. Retain light and water as examples. |
| `data/plans/biology/items.csv:84` | FIRM | key | `s02-P14-7` asks for a model from instructions through cells and tissues to the leg, with a link marked for testing. The checklist requires different proteins and marks the proposed ideas collectively as tentative. A student could draw shared instructions leading to cells doing different jobs, those cells forming different tissues and those tissues rebuilding the leg, with the first link dashed. That meets the question and `u02-1.md:69` without naming different proteins. The checklist requires a specific mechanism beyond this initial proposal. | Require the four connected levels and one identified tentative link. Accept a scientifically plausible proposal consistent with shared DNA. Keep different proteins as an example of a possible mechanism. |
| `courses/biology/u02-1/views.md:13-15` | SOFT | content | The pump caption identifies both tissues as belonging to the pump before `s02-P14-1` asks students to establish its boundary. The student still has to interpret the drawing and mark the boundary, but the caption makes the retrieval less informative. | Change the caption to “Pump cross section. Sketch it and mark the boundary of the whole organ.” Retain the individual tissue labels. |
| `courses/biology/u02-1/d014.md:35`, `courses/biology/u02-1/limb.md:13-17` | SOFT | other | The returning-structure observation and written notice have no corresponding item row. `LESSON-DAY.md:212,291` calls for warm-up questions in data. The task itself is answerable from the drawing. | Add an unscored practice row for marking a returning structure and recording an observable change without a causal claim. Reference it in the Warm-up and home Notice step. |

Counts: 3 FIRM, 2 SOFT. Day 14: 3 FIRM, 2 SOFT.

**Data fixes for the lead**

In `data/plans/biology/items.csv`, retain the existing IDs and make these changes.

- `s02-P14-4` — Replace `steps` with “Needed for has it: Suggest a plausible difference in growing conditions that could affect height. | Extra, never required: Light and water are examples.” Broaden `answer` accordingly.
- `s02-P14-6` — Replace `stem` with the wording in finding 1. Replace `steps` with “Needed for has it: Identify a plant cell structure other than the nucleus and accurately relate a feature of it to its job. | Extra, never required: The firm wall helps the cell hold its shape.” Broaden `answer` and retain the wall example in `samples`.
- `s02-P14-7` — Replace `steps` with “Needed for has it: Connect shared instructions, cells, tissues and the returning leg in a plausible model. Mark at least one link that needs testing. | Extra, never required: Different cells might make different proteins.” Retain the existing model as a sample.
- For the SOFT observation finding, add `s02-P14-8`, day 14, practice, teacher judged, HS-LS1-4, skill `bio-mitosis-differentiation`. Stem “Mark a returning structure on the last outline. Write one change you can see.” Accept any visible change across the outlines, such as the appearance of toes.

The existing `wrongs.csv` examples can stand. No change to the day goal or exit is needed.

**For the layer above:** none.

**Checked / not checked**

- Checked the observation, all seven practice items, question sorting, model comparison, exit, home prompts and family invitation. Checked the generated checklist behavior in `scripts/lesson.py:2680-2685,3197-3198`. The home answers are designated for the adult.
- Traced the organ boundary to biology `d002.md:34`, chromosome placement and gene-protein-trait links to grade 8 `d112.md:45`, `d113.md:52-56` and `d114.md:42-50`, growth to grade 8 `d128.md:44-54`, dissolved particles to grade 5 `d005.md:39`, and structure-function to grade 6 `d153.md:78,124`. Day 14 reviews these links after the retrieval attempts.
- Checked `s02-X14` against `d014.md:37,45,51,57,65` and `feeler.md:13`. The two tissue properties and matching DNA are given observations. The diagram supplies no causal mechanism. The earlier model uses the limb, and the practice is put away before the ticket.
- Verified source rows B2-1 and B2-6 against the [NHGRI DNA fact sheet](https://www.genome.gov/about-genomics/fact-sheets/Deoxyribonucleic-Acid-Fact-Sheet) and [Tank, Carlson and Connelly's axolotl regeneration study](https://ambystoma.uky.edu/genetic-stock-center/documents/Tank%20et%20al%201976.pdf). Checked the proposed shared-DNA explanation against [NIH Stem Cell Basics](https://stemcells.nih.gov/info/basics/stc-basics).
- Independently checked the alternative answers against [Oregon State University Extension on plant growth](https://extension.oregonstate.edu/catalog/em-9903-environmental-factors-affecting-plant-growth) and [Biology 2e on eukaryotic cells](https://openstax.org/books/biology-2e/pages/4-3-eukaryotic-cells). Checked dissolved particles against the [American Chemical Society's dissolving lesson](https://www.acs.org/middleschoolchemistry/lessonplans/chapter5/lesson4.html).
- The anticipated errors are marked from memory in the unit records. No finding relies on an unverified recollection.
- Read the engine shape for context. Mechanical gates, timing and handoffs were outside this reader's assignment. No safety fault found in the questions.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs).


## Reader: promises (its own verdict: fail)

I read Day 14 in full against the unit and section plans, all 15 section pieces, the relevant course rules and ledger rows, and the preceding and receiving days. The five retrieval probes, initial model, exit goal, Day 13 tissue repair and first Day 15 error D repair are present. Six broken promises remain, including the private paper return, missing home materials and a planned question absent from the item ledger. Day 14 needs a fix round before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `courses/biology/u02-1/d014.md:14,65-67` | FIRM | handoff | The zero-print route collects 30 loose notebook half sheets, sorts them individually and promises private return on Day 15. Nothing identifies their owners. `lessons.txt:28,57` requires identification on returning papers. The generated ticket's name line does not reach the loose-paper route. | During the opening, have each student prepare a half sheet with their private roster number and Day 14. Keep it blank otherwise until the exit. Match the numbers to the class record and closed folders after marking. |
| `courses/biology/u02-1/d014.md:73-83` | FIRM | lost | The home route refers to “the pictures,” “the plant view” and “the new picture” without identifying the three separate sheets. `scripts/lesson.py:2557-2560` gives the parent a print list containing the student page and ticket only. Neither contains the axolotl, pump, plant or feeler diagrams. The parent cannot give the promised illustrated exit under `u02-1.md:24,143` from those pages. | Name **What returned?**, **Cutaway cards** and **Feeler cross section** in Swap. Have the adult obtain or display all three, cover the plant and growth views initially, and keep the feeler entirely hidden until the independent exit. Use loose paper for the answer. |
| `courses/biology/u02-1/d014.md:13-17,25` | FIRM | handoff | Before class promises an owed Day 13 strip. The material and print lines omit it, `leans_on` omits its master, and `materials.csv:24` lists Day 13 alone. Day 13 assigns one of five distinct cases (`d013.md:60`), so the teacher needs the assigned case to conduct this makeup. | List **Recheck strips** for an owed response, add `courses/biology/u01-3/strips.md` to `leans_on`, and direct the teacher to retain the unused assigned strip or reveal that case privately from the covered master. Preserve the five supervised minutes and update `used_days`. |
| `courses/biology/u02-1/d014.md:51-57` | FIRM | lost | `u02-1.md:46` promises that **each student keeps** the runner and pea views beside the new molecular-to-organism sketch. The page tells the teacher to redraw and compare the views, then tells students to make and file the limb model. No student direction preserves the two earlier views. The existing foldout's `used_days` ends at Day 13 (`materials.csv:2`). | Within Together, have everyone copy the two brief change-over-time views into the limb notebook, marking a possible cause and what remained stable. Keep that page facing the first limb model. This uses the existing notebook and needs no new printing or earlier foldout. |
| `courses/biology/u02-1/d014.md:35,109-111` | FIRM | lost | `u02-1.md:131` assigns “Which change can you point to?” to Day 14. The student makes a related observation, but the planned question is absent from the teacher page and all Day 14 item rows. `LESSON-DAY.md:54-56,129-131` requires the planned question and its item record. The only Warm-up row is about the pump. | Add the observation as `s02-P14-8` and use it as the **Ask.** in the existing four-minute outline activity and on the student page before the pump. Accept a visible returning structure without requiring a cause. Use the same row in the home Notice activity. |
| `courses/biology/u02-1/d014.md:91,127-131` | FIRM | lost | The teacher promises “I see ___. I think ___ might explain it.” The student page omits the frame. `LESSON-DAY.md:207-208,212-213` explicitly requires a Words and supports frame on the student page under its question. The section's additional record/prediction frame does appear on Day 17. | Print the Day 14 frame immediately below `[[s02-P14-7]]`, above the sketch space. |
| `courses/biology/u02-1/d014.md:95` and `d015.md:34` | SOFT | handoff | The scheduled one-minute return agrees with `handbacks.csv:25`. The receiving page directs students to circle shared information on the returned slip, whereas `u02-1.md:83` refers to yesterday's sketch. A student who omitted the DNA match can have nothing to circle on the slip. The separate five-minute D repair still exists. | Have students open the returned slip beside their initial model. Circle the shared information where present, or flag its absence for the repair. |
| `courses/biology/u02-1/d015.md:58` | SOFT | handoff | The first D repair has five distinct minutes. A fresh second opportunity exists for everyone on Day 20 (`d020.md:38-50`, `s02-P20-2` and `s02-P20-3`), but the teacher is not explicitly told to follow students who still miss D into that opportunity. | At the end of the Day 15 repair, flag persistent D on the class record. On Day 20, check those students' predictions and comparisons during the existing Launch and Groups work. |
| `courses/biology/u02-1/probes.md:14` and `d014.md:14,43` | SOFT | other | The teacher reference says to link a gene, protein and trait. `items.csv:80` calls for labeled arrows. The student page uses the correct row, so the full task survives, but a teacher reading from the reference alone could omit the labels. | Make the reference's second prompt match `s02-P14-3` exactly, or explicitly direct the teacher to read the displayed item and use the reference only to track the five attempts. |

Counts: 6 FIRM, 3 SOFT. Day 14: 6 FIRM, 3 SOFT.

**Data fixes for the lead**

- `materials.csv:24`, **Recheck strips**. Change `used_days` from `13` to `13 14`. Retain `made_day=13`. Change the note to `One matching strip only. Keep an owed case covered for day 14.`
- `items.csv`, add `s02-P14-8` with `stretch=2`, `unit=2.1`, `day=14`, `check=practice`, `n=8`, `code=HS-LS1-4`, `judged=teacher`, `skill=bio-mitosis-differentiation`. Stem `Which change can you point to?` Answer `The last outline shows a longer limb with toes. Accept another visible change across the outlines.` Steps `Needed for has it: Identify a visible change between the outlines.` Samples `Toes appear on the last outline. | The animal wanted a new leg.` Leave other fields blank.
- `wrongs.csv`, add `s02-P14-8` with `shown=The animal wanted a new leg.`, `error=x`, `note=A proposed cause replaces a visible change.` Leave `compute` and `value` blank.
- `handbacks.csv:25` can remain unchanged. Its Day 15 Warm-up allocation is one minute.

**For the layer above:** none. The existing plans provide the necessary work and materials. The findings can be repaired below them.

**Checked / not checked**

- Read the section plan, unit plan, all section pieces, Day 14, the preceding exit and Tomorrow, and receiving pages through the relevant later repairs. Checked the section boundary into Day 18.
- Traced the Day 14 goal, five probes, question board, model, private exit, paper returns, error letters, alternate rooms and shorter-calendar route. The short route drops Share and preserves the Day 13 repair and E14.
- Confirmed the Day 15 particle follow-up and Day 16 cell, growth and structure-function follow-ups. Confirmed separate Day 18 repair slots for the preceding section's B and F errors.
- Both verbose `dayshape.py` reports ran. Neither identified Day 14 or its section plan. Findings elsewhere in biology were excluded.
- The full filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. The scoped `lesson_course.py biology 14 17` check with print rendering disabled reported zero failures across the four days and their pieces. `frame.py check biology` reported zero failures.
- Printed page fit was not checked. Detailed timing and independent question solving belong to the other readers. No outside factual claim was needed for this handoff read. No findings rest on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:biology:14": {"courses/biology/u02-1/d014.md": "f8036f24c4346608"}} -->
