STATUS: FAIL
RIPPLE: yes (teaching-day timing, the combined day 4, exit recording and error routing affect the day pages and their supporting data)

# Independent read of section 1.1

Library and Research Skills, grade 1  
Unit 1, *What we know, and which book*  
Days 1 to 6

The instructional sequence is sound. The individual assessment cases generally support their keys. The section fails on four specific faults, most importantly the time available for teaching and the private record's inability to hold the observations its instructions require.

## FIRM faults

### 1. The teaching days exceed the available working time

**Location.** `docs/courses/library-and-research-skills-grade-1/u01-1.md`, lines 85, 93–108, 116–120 and 128–136. Compare `frame.md`, lines 15–19, and `scope-and-sequence.md`, lines 13–16 and 201–217.

Every day totals 25 minutes on paper. The frame reserves about six of those minutes for arrival, materials and departure. The shorter session has about 14 working minutes.

| Day | Listed minutes | Problem |
|---|---:|---|
| 1 | 25 | No shorter allocation for the model, copying and exit. |
| 2 | 25 | Five minutes of retrieval, eight of paired practice, six of repair and six of exit consume the entire session. |
| 3 | 25 | The retrieval, model, trio work, repair and exit likewise consume the entire session. |
| 4 | 25 | Even omitting the entire four-minute share leaves 21 minutes. |
| 5 | 25 | Fits, including both transitions. The specified 20-minute alternative also fits. |
| 6 | 25 | Fits the full allocation by combining return and settling, then retry and closing. No workable shorter allocation is supplied. |

Day 2 establishes the failure without relying on an estimate of children's speed. Each practice round costs exactly 240 seconds. Each drum exit round costs exactly 180 seconds. Even with three-minute retrieval and only the five promised repair minutes, the work requires **22 minutes**.

**Exact fix.** Rewrite the timed blocks for days 1–4 with arrival and departure included explicitly, and supply a separate 14-working-minute schedule for each shorter session. On day 2, integrate the A/B comparison into the paired recall work, with the bag contrast demonstrated first and the same distinction checked during both rounds. Replace the blanket 45-second speaking allowance with separately costed short responses where appropriate. Preserve both practice topics, feedback on every know, both independent drum responses and the reveal order. Cost day 6 separately for the shorter session. Escalate any remaining conflict with the mandated repair minutes as described below.

### 2. The private record combines observations that must remain separate

**Location.** `courses/library-and-research-skills-grade-1/u01-1/record.md`, lines 7–16. Compare `items.csv`, lines 3–6, and `scripts/lesson.py`, lines 3300–3318.

The record instructs the teacher to use two spaces on day 2 and two on day 3. Its header supplies no `exitlooks` setting. The record generator therefore produces one scoring cell for each of those days.

| Day | Current generated heading | Required separate observations |
|---|---|---|
| 2 | E2 (know, wonder) | X2a and X2b |
| 3 | E3 (choice, reason) | X3a and X3b |

A child who chooses correctly but gives an unrelated reason needs a different response from a child who chooses the story. The current record cannot preserve that distinction as directed.

**Exact fix.** Add this header line before the closing front-matter delimiter in `record.md`.

```yaml
exitlooks: 2;3
```

Keep the existing `Heard`, `Draw` and `Retry` columns. I checked the column selection logic against the actual item rows. This change produces the four separate headings required.

### 3. The combined day 4 has an additional handback overrun

**Location.** `u01-1.md`, line 136. Compare `handbacks.csv`, lines 3–5, and `scope-and-sequence.md`, lines 212–217.

The combined lesson allocates five minutes to returning the day 2 work and conducting the umbrella repair. The handback rows require five minutes for the shared A/C demonstration and one additional minute for returning the annotated paired sheets.

The combined lesson also retains 25 minutes of activities against the scope's explicit 19-working-minute limit.

**Exact fix.** Return the annotated sheets and private reminders during settling. Preserve the five-minute umbrella repair. Rebuild the working allocation around the following sequence.

| Activity | Minutes |
|---|---:|
| Closed first ideas and sunflower choice model | 5 |
| Umbrella comparison and repair | 5 |
| Bin match, book choice and reading | 2 |
| Check the original and draw a finding | 3 |
| Three short shares, class idea and reflection | 2 |
| Independent E4 comparison and explanation | 2 |
| **Total** | **19** |

Specify the shorter partner turns and collection procedures explicitly. This is a proposed allocation, untested with children. Keep the first drawings ahead of the sunflower model on the stand-alone route.

### 4. Error D is assigned beyond its registered meaning

**Location.** `u01-1.md`, lines 41, 58, 65 and 73. Compare `s01.md`, line 70, `errors.csv`, line 15, and `wrongs.csv`, lines 5, 11 and 15.

The register defines D as choosing the made-up story for a question about how real snails move. The section expressly extends it to other fact questions. The seed parade and sleeping clock are then filed under that snail-specific definition.

The underlying misconception is recognizable, but the registered text does not describe two of its assigned wrong answers. `UNIT-PLAN.md`, lines 201–204, requires that it do so.

**Exact fix.** Retain D for its registered snail case. Add G for choosing a story when the question asks what is inside an object. Give the pumpkin-seed comparison as its example, use the existing purpose comparison as its repair, and assign `s01-X3a` and `s01-X6c` to G in the corresponding wrong-answer and handback records. Keep the existing scoring demands and item IDs. Alternatively, the unit owner can generalize D's definition at the higher layer and preserve the present routing.

## SOFT notes

1. **The reserved assessment format is described inconsistently.** `u01-1.md`, lines 24, 43–44 and 130. The plan reserves a sketch linking a cover feature to a finding for day 5, but day 3 already requires such a sketch and day 4 revisits it. The actual seed and snail cases are different, and the earlier work supplies no snail answer. Narrow the reservation to the personal snail strip, held point and private movement explanation.

2. **Make the day 3 bin sequence explicit.** `u01-1.md`, lines 116–118. Retrieval fetches the bin before the model, while the goal describes fetching it after the choice. Return the bin to its place after retrieval and let the class identify it again when shelving the selected guide.

3. **Preserve the distinction between an unclear mark and an observed misconception.** `u01-1.md`, lines 24, 43 and 120. A decorative border alone may leave the child's reason unknown. Use E when the child actually offers preference as the reason. Seek private clarification before interpreting an ambiguous drawing.

4. **Update the source-status prose.** `u01-1.md`, lines 28, 34 and 188. The leaf, drum and clock sources have already been supplied in `sources.csv`. The section still calls them sources to check. Point readers to rows 1B, 2A and 6A.

5. **The shorter whisper walk has no spare time.** `s01.md`, line 44, and `u01-1.md`, line 148. Thirty turns at 14 seconds consume exactly seven minutes. Prepare the route and materials before starting those turns. The accommodation for longer drawers is workable because they draw while other children respond.

## For the layer above

- **Shorter sessions need a substantive allocation decision.** `scope-and-sequence.md`, lines 203–207, assumes that reducing retrieval and sharing is sufficient. Day 2 has no share circle to shorten. If the paired-work and separate repair allocations must both remain fixed, the 14-minute working budget cannot hold them alongside the required retrieval and exit. The lead should settle the permitted overlap or revised allocation without dropping evidence.

- **Generated competency ownership is inaccurate.** The merged section view from `plan_facts.py` describes `~AASL.V.C.1` as begun here and owned later. The progression and `frame.md`, lines 37–38, identify kindergarten as its owner. `scripts/section_skeleton.py`, lines 272–277, applies the same ownership phrase to every carried code. Correct the generator's ownership lookup. The authored section correctly describes the wonder as review.

- **Generated assessment ownership is incomplete.** The merged section view displays only the prior-fact row from unit field 5 in its owned-assessment table. The wonder and book-choice rows also belong to this section. Check carried-code matching in `section_skeleton.py`, lines 163–169 and 334–357. The authored section and item data retain all four observations.

## For the lower layers

- `d001.md` through `d004.md` inherit the timing problem. Revise their activity allocations and shorter-session instructions after the section allocation is settled.
- `d004.md`, lines 12 and 73, carries the combined lesson forward. Synchronize its return timing, reading turns and shortened share with the corrected section.
- `d003.md`, line 45, uses a cheek touch for a statement where the section uses a gesture near the eye. Settle on one cue.
- `d006.md`, lines 44–50 and 67–69, needs the shorter response schedule and revised error routing.

These are handoffs for the day-page read. They do not independently determine this section verdict.

## Late leans

- **`g1-story-or-fact-book` → `ela:e1-stories-and-information` — (d) stands.** Day 3 teaches the distinction directly with the two sunflower books.
- **`g1-what-i-know` → `ela:e1-shared-research` — (d) stands.** Day 1 models the sheet and day 2 practices it before the later ELA work.
- **`g1-what-i-know` → `science:s1-parent-offspring` — (d) stands.** The animal-parent host is deferred to unit 4. Day 4 has two earlier science options and a complete sunflower alternative.

The fourth calendar warning concerns unit 2 and falls outside this read.

## What I checked

### Assessment

I read all 45 listed pieces in the requested order, followed by the complete section plan. I checked the six day rows, 14 items, 15 listed wrong answers, six registered letters, four standard parts, handbacks and 31 unit materials.

Every listed wrong answer has exactly one letter. Finding 4 concerns the meaning of that letter.

The substantive keys hold.

- The leaf and drum exits allow genuine prior facts, with the pictured detail withheld until the required response.
- *Pumpkin Seed Album* promises the sliced view relevant to the question.
- All six day 4 note variants support their intended keep-or-change decisions. The gate comparison uses the bloom center as directed.
- The snail outline withholds the distinguishing inner details. The close examination of a real snail is the stronger source for the movement question. The choice and justification are separately assessable.
- *Clock Workshop* is the appropriate retry choice. The independent clock recall and question precede the reveal.

I found no repeated worked case that supplies an assessment answer.

### Sequence and classroom

The six kinds and their order match `days.csv`. The kindergarten retrievals, skill-card withdrawal, inquiry cycle, day 30 chart and subsequent sheet retrievals are identified. The counted section length is **1,083 words**, below the 1,600-word cap.

The closed paper set, light bins, seated alternatives, adult handling of folds, clear routes, private corrections, home-language responses, tactile and enlarged copies, one-child arrangement and projector arrangement are appropriate. The optional parallel scribes require advance arrangement.

### Sensitivity and sources

The practice topics are neutral. I found no demand for personal or family disclosure, no child presented as the mistake, no company or product names in the audience-facing pieces, and no unsupported endorsement. The English and Spanish family notes convey the same essential information.

I opened the [AASL learner framework](https://standards.aasl.org/wp-content/uploads/2026/07/250918-AASL-framework-for-learners.pdf) and checked the three competency IDs against the repository's own-word descriptions.

All seven background references opened and support the relevant factual claims.

| Source row | Verified support |
|---|---|
| 1A | [Utah State University Extension](https://extension.usu.edu/productionhort/research/sunflower-cut-flower-production-in-utah) supports sunflowers growing taller than an adult. |
| 1B | [Harvard Forest](https://harvardforest.fas.harvard.edu/education-opportunities/classic-outreach-resources/autumn-foliage-color/leaf-science/leaf-process/) supports green leaves. |
| 2A | [Penn State acoustics](https://www.acs.psu.edu/drussell/demos/membranecircle/circle.html) supports sound from striking a drumhead. |
| 4A | [Center for Science Education](https://scied.ucar.edu/activity/sunshine-shadows) supports shorter shadows with a higher sun. |
| 4B | [Colorado State University Extension](https://extension.colostate.edu/resource/understanding-tree-roots/) supports roots anchoring a tree. |
| 5A | [University of California IPM](https://ipm.ucanr.edu/home-and-landscape/snails-and-slugs/) supports the spiral shell, muscular foot and slime trail. |
| 6A | [Hong Kong Heritage Museum](https://hk.heritage.museum/en/resources/e_materials/masterclock.html) supports clock hands and internal gears. |

The anticipated student slips are marked from memory in the plan. My classroom pacing judgments are estimates. The timing contradictions above follow from the written allocations and arithmetic.

### Checks and limits

- `frame.py check` passed with zero failures.
- `unitplan.py check` passed for the unit and section.
- `ledger.py check library` reported 1,427 rows and zero problems.
- `dayshape.py report` found no exception in section 1.1. Its one course exception concerns day 10.
- `school_year.py pack` completed.

**Gate limitation.** The filtered `plan.py check` passed the sequence stage but stopped because the Python `markdown` module was unavailable. The full gate writes and replaces output directories, so I did not run it under the read-only instruction.

I inspected the SVG content for factual and key consistency without judging drawing quality. I checked the record-generation logic without producing files. I did not print or render the packet, conduct a classroom trial, independently reread the PK–2 continuum file, or perform a full lower-layer day review.

No files were created, changed or deleted.

<!-- read-hashes {"section:library-and-research-skills-grade-1:1.1": {"courses/library-and-research-skills-grade-1/u01-1/bag.md": "c5cd83268441a132", "courses/library-and-research-skills-grade-1/u01-1/bench.md": "4929375f6a1b32c5", "courses/library-and-research-skills-grade-1/u01-1/bins.md": "1f588e8810b5ba32", "courses/library-and-research-skills-grade-1/u01-1/board.md": "1a49fc179299b78f", "courses/library-and-research-skills-grade-1/u01-1/chart.md": "da6a9a0c8dce7e57", "courses/library-and-research-skills-grade-1/u01-1/clock.md": "af61243b32e4b4a9", "courses/library-and-research-skills-grade-1/u01-1/compare.md": "6ac5222bdae0571a", "courses/library-and-research-skills-grade-1/u01-1/covers.md": "46043d8ab5ee2451", "courses/library-and-research-skills-grade-1/u01-1/cycle.md": "d491d8c23d4e9169", "courses/library-and-research-skills-grade-1/u01-1/dance.md": "ddcce996f85d1337", "courses/library-and-research-skills-grade-1/u01-1/detail.md": "084c4cf989bba635", "courses/library-and-research-skills-grade-1/u01-1/drum.md": "1d6dcd7a0b2e74c8", "courses/library-and-research-skills-grade-1/u01-1/envelope.md": "94ff742b36c05cd2", "courses/library-and-research-skills-grade-1/u01-1/family.md": "ac965cdbc8315f42", "courses/library-and-research-skills-grade-1/u01-1/flaps.md": "4e1aec4086d2fc86", "courses/library-and-research-skills-grade-1/u01-1/foldout.md": "e972f024143ee305", "courses/library-and-research-skills-grade-1/u01-1/garden.md": "88fb910bccf3c35b", "courses/library-and-research-skills-grade-1/u01-1/gate.md": "447bf5e19cf7de5a", "courses/library-and-research-skills-grade-1/u01-1/height.md": "f15c4061deb8e6c1", "courses/library-and-research-skills-grade-1/u01-1/inquiry.md": "486b0e10329b59a9", "courses/library-and-research-skills-grade-1/u01-1/leaf.md": "47cb856e084b10c7", "courses/library-and-research-skills-grade-1/u01-1/model.md": "86a697cb5ee783a5", "courses/library-and-research-skills-grade-1/u01-1/opener.md": "b302516b3e37eca2", "courses/library-and-research-skills-grade-1/u01-1/outline.md": "e0bc83ada9fe6b8a", "courses/library-and-research-skills-grade-1/u01-1/pairs.md": "325679e62a5e1427", "courses/library-and-research-skills-grade-1/u01-1/party.md": "0f369881190891ec", "courses/library-and-research-skills-grade-1/u01-1/path.md": "d541be85f3bb2965", "courses/library-and-research-skills-grade-1/u01-1/pumpkin.md": "2e1689fe730fca95", "courses/library-and-research-skills-grade-1/u01-1/rain.md": "c47e5a71a2042f69", "courses/library-and-research-skills-grade-1/u01-1/record.md": "6b69425ef56abdf8", "courses/library-and-research-skills-grade-1/u01-1/retry-pick.md": "992fc50d1aafd792", "courses/library-and-research-skills-grade-1/u01-1/retry-question.md": "8cf55c1eb45ac4a3", "courses/library-and-research-skills-grade-1/u01-1/retry-recall.md": "32d253d14f8e638e", "courses/library-and-research-skills-grade-1/u01-1/retry-show.md": "b9c08401a5267562", "courses/library-and-research-skills-grade-1/u01-1/ribbons.md": "c08c1a2e8cc84166", "courses/library-and-research-skills-grade-1/u01-1/roots.md": "1f81371e4162da4f", "courses/library-and-research-skills-grade-1/u01-1/run.md": "258db55fd9ab151d", "courses/library-and-research-skills-grade-1/u01-1/shadow.md": "5372dbb9e7fe4ec3", "courses/library-and-research-skills-grade-1/u01-1/shadows.md": "d8bc468f9c91a826", "courses/library-and-research-skills-grade-1/u01-1/skill.md": "8654727f1587eeb1", "courses/library-and-research-skills-grade-1/u01-1/strip.md": "982c09875fd0d799", "courses/library-and-research-skills-grade-1/u01-1/sun.md": "8e1d859a281706e6", "courses/library-and-research-skills-grade-1/u01-1/tree.md": "ad86c207eff0cb37", "courses/library-and-research-skills-grade-1/u01-1/umbrella.md": "27216b68f110d73e", "courses/library-and-research-skills-grade-1/u01-1/zipper.md": "0f66e35651b004e1", "docs/courses/library-and-research-skills-grade-1/u01-1.md": "545a0916190b692d"}} -->
