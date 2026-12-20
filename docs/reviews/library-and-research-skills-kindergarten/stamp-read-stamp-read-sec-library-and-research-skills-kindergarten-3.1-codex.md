STATUS: FAIL
RIPPLE: yes (timing changes affect the day pages, especially days 17 and 19)

# Section 3.1: Listening for the answer

Library and Research Skills, kindergarten. Independent contributor read.

The assessment cases and keys hold up. The blocking faults concern the time available to teach the section and conflicting instructions about how that time is spent.

## FIRM faults

### 1. The shorter path exceeds the available period

**Location:** `docs/courses/library-and-research-skills-kindergarten/u03-1.md:68-143`, against `scope-and-sequence.md:162-168`.

The scope promises a 20-minute period with about 14 working minutes. All five section schedules total 25 minutes. Applying the specified shorter retrieval saves only two minutes on days 15 and 16. Day 17 has neither retrieval nor a circle share to shorten. Day 18 is outside the scope's list of assessments requiring a full period.

Day 16 has a further conflict. The one-minute stop-rule return, two 45-second book turns and optional one-minute cup review already require 3½ minutes before correction.

**Exact fix:** Add a shorter schedule for each day in field 6. The following allocations are proposed, untested. Each preserves three minutes at each end.

| Day | Working minutes | Total |
|---|---|---:|
| 15 | Retrieval 3, model and guided practice 5, independent tracking 4, exit 2 | 14 |
| 16 | Retrieval 3, three guided passages 5, independent tracking 4, exit 2 | 14 |
| 17 | Cycle and reading 1½, first sketch 1½, return and replay 2, captions and revision 7½, exit 1½ | 14 |
| 18 | Reading 2, private walk 10, familiar work and longer turns 2 | 14 |
| 19 | Paired sharing 1, reflection 4, repair A 3, repair B 3, fresh try and scan 3 | 14 |

On day 16, move the cup reminder into settling. Begin the five-minute E15 return in the guided block and continue it through independent tracking. Specify shorter paired turns and simultaneous sketch collection on days 15 and 16. Preserve every passage, first response and check item.

### 2. Day 17 overbooks the drawing block

**Location:** `u03-1.md:106-109`, `handbacks.csv:24`, against `s03.md:53`.

The 13-minute block requires the following work.

| Work | Seconds |
|---|---:|
| First sketch | 180 |
| E16 correction | 90 |
| Rabbit replay and return to food | 30 |
| Five table visits at 90 seconds | 450 |
| Final changes | 60 |
| **Total** | **810** |

Only 780 seconds are available. Even without the explicit 30-second replay in the handback ledger, the other activities consume the entire block. The opening also combines settling with the cycle work that the unit plan budgets separately.

**Exact fix:** Restore the unit's allocation. Use 3 minutes to settle, 2 for the cycle, 2 for initial listening, 2 for the private first sketch, 2 for the E16 return and rabbit replay, 7½ for table visits while children draw, ½ for final changes, 3 for E17 and 3 for collection. This totals 25 minutes. Keep the first sketch folded away before revealing clover.

### 3. Day 19 contradicts the unit's response allocation

**Location:** `u03-1.md:133-139`, against `s03.md:76-81` and `days.csv:20`.

The section allows four minutes for reflection, seven for the fresh try and exit combined, and only 45 seconds within that exit for stacking supplies, returning drawings and discarding the checklist. The unit specifies five minutes for reflection, three for the fresh try and three for collection.

The section follows the day ledger here. The two reference layers disagree.

**Exact fix:** Reconcile the ledger with the unit allocation. Use 3 minutes to settle, 5 to share, 5 to reflect, 3 for each repair group, 3 for the manatee retry including the scan, and 3 to collect. Within the retry, allow 30 seconds to ask and read, 75 seconds to sketch and 75 seconds to scan five sets of six. Confirm the answer as collection begins.

## SOFT notes

1. **`u03-1.md:22-24,77,95` and `record.md:14`.** Every child prepares a sketch and takes a spoken turn, but the adult hears only one exit pair. The plan correctly distinguishes selection from oral retelling. Make that distinction explicit on the record sheet so a correct sketch never becomes an observed spoken retell. The individual day 18 walk supplies the stronger evidence.

2. **`u03-1.md:147`, `materials.csv:62`.** Five trios simultaneously point to a burrow panel in a single room copy. Specify an enlarged demonstration panel or have each child point to the corresponding first space on their tracking strip.

3. **`u03-1.md:42-44`.** Field 3 repeats the complete unit assessment passage despite `UNIT-PLAN.md:249-252` assigning it to the unit plan. The wording currently matches. Retain the item reference and administration instructions here, with the unit plan as the single source of the passage.

4. **`materials.csv:63-65`.** The reminder sketches require a writing implement on days 15 and 16. Add pencils to the reminder-scrap supply description.

## For the layer above

- Resolve the day 19 conflict between `s03.md:76-81` and `days.csv:20`. The section cannot satisfy both allocations simultaneously. Finding 3 gives my recommended resolution.
- `scope-and-sequence.md:164-168` understates the reductions needed for a 20-minute period. Its retrieval and paired-sharing changes alone cannot accommodate this unit. Record the additional reductions or the circumstances requiring a full session.
- No change to the progression, inquiry question, assessment target or standard ownership is indicated.

## For the lower layers

- `d017.md:43-49` already gives the rabbit replay 30 seconds and leaves 30 seconds for final changes. The section currently promises a full minute for changes. Reconcile the schedules after finding 2.
- `d019.md:26-60` carries the ledger's current timing. Update it after the response allocation is settled.
- `d015.md:79-81`, `d016.md:77-79`, `d017.md:72-74`, `d018.md:69-71` and `d019.md:77-79` will need the corresponding shorter-period instructions.

These are handoffs for the day layer. They did not determine the section verdict.

## Late leans

**`k-listen-and-retell` to `ek-shared-research` — ruling (d), stands as written.** Library begins in week 15 and ELA begins in week 16. Day 15 teaches the listening move independently, and the supplied rabbit inquiry runs without the ELA project. Science is an optional host. The unit 1 warning falls outside this section.

## What I checked

### Assessment

Read all 25 section item rows and 37 wrong-answer rows. The four exits and end-of-unit item match their keyed prompts and have distinct registered A and B responses. The seven `x` entries concern practice responses outside the diagnostic groups, as permitted by `scripts/plan.py:881-883`.

| Day | Evidence | Correct response |
|---|---|---|
| 15 | Puppet retell | Grass |
| 16 | Partner whisper | Flat |
| 17 | Kept drawing and separate exit | Clover, then a bush |
| 18 | Individual whisper walk | Leaves or eucalyptus |
| 19 | Unscored fresh sketch | Seagrass, regardless of placement |

The new excerpts preserve different cases despite reusing familiar animal species. The rabbit food answer remains concealed until inquiry. The koala passage is reserved for assessment. The private walk allows 7½ minutes for 30 responses and 2½ for movement and access.

### Sequence and classroom

Verified the five day kinds, order, goals, retrieval links, materials, handbacks, skill-card withdrawal, cycle-card return and later retrieval. All five headline schedules total 25 minutes. The section contains 1,284 counted words against the 1,600-word cap.

The closed paper set, reachable bins, seated work, cleared paths, adult read-alouds, alternative communication, private responses, one-child adaptation and projector instructions are appropriate. Both family-note languages convey the practice and leave-out information.

### Sensitivity and sources

No required disclosure about children's home lives, families, finances, bodies or beliefs. No child serves as the wrong example. The invented animal scenes, privacy provisions and stop-and-tell routine are consistent with the section's requirements.

I verified the animal facts against the following adult references.

- The [National Park Service desert tortoise account](https://www.nps.gov/moja/learn/nature/desert-tortoise.htm) supports the burrow, flowers, grass and valley.
- The [Missouri eastern cottontail field guide](https://mdc.mo.gov/discover-nature/field-guide/eastern-cottontail-cottontail-rabbit) supports the tail and clover. The [National Park Service desert cottontail account](https://www.nps.gov/whsa/learn/nature/desert-cottontail.htm) supports resting under brush and brown fur.
- The [giraffe account](https://animals.sandiegozoo.org/animals/giraffe) and [Giraffe Conservation Foundation diet reference](https://giraffeconservation.org/facts-about-giraffe/what-do-giraffe-eat/) support coat patterns and seasonal fruit.
- The [zebra account](https://animals.sandiegozoo.org/animals/zebra) supports stripes and clipping grass tips.
- The [Smithsonian beaver account](https://nationalzoo.si.edu/animals/beaver) supports dam materials, aquatic plants, swimming and the flat tail.
- The [koala account](https://animals.sandiegozoo.org/animals/koala) supports tree resting, gripping branches and eating eucalyptus leaves.
- The [U.S. Fish and Wildlife Service manatee account](https://www.fws.gov/species/manatee-trichechus-manatus) supports breathing at the surface and eating seagrass.

The [Maryland eastern cottontail reference](https://dnr.maryland.gov/wildlife/pages/plants_wildlife/eastern_cottontail.aspx) in `sources.csv:40` was inaccessible through the web tool. The unit's Missouri reference independently supports the facts.

**From memory:** The unit identifies error B as a predicted misconception from memory. I found no need to rely on memory for the animal facts. The proposed classroom timings are arithmetic estimates, untested with children.

### Checks and limits

- `frame.py check` passed with zero failures. `unitplan.py check` passed all eight plans. The scoped `plan.py check` passed its sequence stage, then stopped because the Python `markdown` dependency was unavailable. The aggregate gate writes files and was excluded by the read-only instruction.
- Ran `school_year.py pack` and inspected the generated section facts.
- Read all 13 named pieces and the section plan in full, in the requested order. Checked lower pages only for handoffs and clashes.
- Did not conduct a classroom trial, render print pages, judge illustration quality, independently reopen the external standards framework or perform a formal blind key read.
- No files were changed, created or deleted.

<!-- read-hashes {"section:library-and-research-skills-kindergarten:3.1": {"courses/library-and-research-skills-kindergarten/u03-1/beaver.md": "ea8fec75e17547d5", "courses/library-and-research-skills-kindergarten/u03-1/family.md": "0258655e9295f357", "courses/library-and-research-skills-kindergarten/u03-1/giraffe.md": "8c2e778de57226a5", "courses/library-and-research-skills-kindergarten/u03-1/listen.md": "6dae9d68310fef68", "courses/library-and-research-skills-kindergarten/u03-1/marks.md": "0511fab33201f9f5", "courses/library-and-research-skills-kindergarten/u03-1/opener.md": "7584e7e7daf80633", "courses/library-and-research-skills-kindergarten/u03-1/picture.md": "ba7036f8ff2629e4", "courses/library-and-research-skills-kindergarten/u03-1/rabbit.md": "f43ac1dd6be5f441", "courses/library-and-research-skills-kindergarten/u03-1/record.md": "40f8db807cdcb80e", "courses/library-and-research-skills-kindergarten/u03-1/tortoise.md": "d2ed4fb75799f048", "courses/library-and-research-skills-kindergarten/u03-1/track.md": "3d8c7afa9e5f6354", "courses/library-and-research-skills-kindergarten/u03-1/waterline.md": "0d42bc17f09794ff", "courses/library-and-research-skills-kindergarten/u03-1/zebra.md": "0411aaa4a98ee846", "docs/courses/library-and-research-skills-kindergarten/u03-1.md": "7c3add4df5b8849b"}} -->
