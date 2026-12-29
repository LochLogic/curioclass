STATUS: FAIL
Line: section world-history-i 7.3

## Reader: clock (its own verdict: fail)

I read the complete section plan, all nine non-day pieces, the unit plan and the relevant course rules and data. The full and short schedules balance on paper. The repeated scan schedule leaves one adult insufficient time to move between students and deliver private corrections. The section needs a timing revision before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-3.md:67,69,87,90,107-108` | FIRM | one-adult | The Warm-up scans consume 30 × 3 = 90 seconds of 90. Together consumes 30 × 2 × 3 = 180 seconds of 180. Even allowing just one second to move between 15 pairs of desks adds 14 seconds to each scan. The marks are on individual source sheets. On days 99 and 100 the private correction branches also consume 10 × 6 = 60 seconds of 60 and 10 × 5 = 50 seconds of 50 respectively, before moving between writers. Both short paths retain these blocks. This breaks the one-adult timing rule and kit lesson 43. | Stage the sheets at paired desks. Give 15 seconds to begin the single mark and 105 seconds for the Warm-up circuit, with the first pair ready first. In Together reserve 210 seconds for the double scan, including movement. Take the additional 30 seconds from the opening reading and marking allocation on days 99 and 100. Keep the final minute, allowing four seconds per private cue plus two for movement on day 99, and three plus two after the ten-second confirmation on day 100. Give the day 101 plan an equivalent movement allowance. Update the corresponding day directions. |
| `opener.md:16-20`, `detail-99.md:8-12`, `detail-100.md:8-12` | SOFT | timing | The exit fronts print two per sheet. Each reverse is a separate single-copy piece. Fifteen ordinary duplex copies would supply only 15 populated backs for 30 fronts. The nine-minute preparation estimate assumes the reverse masters and day 100's combined source and strip master are ready. | Supply two-up reverse masters aligned with the half slips and a combined day 100 source and detachable strip master. State the duplex orientation and prepare the masters before the timed copying run. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead: In `data/plans/world-history-i/materials.csv`, change `used_days` for `Trade links` from `98` to `98 99`, `City label` from `99` to `99 100`, `Mirror design` from `100` to `100 101`, and `Northern contribution` from `100` to `100 101`. These are the physical papers used again in the scheduled returns.

For the layer above: none

For the layers below: Carry the scan revision into both day pages. The days report identifies the additional repair-work and scribing issues.

Checked / not checked:
- Checked all three section-plan schedules, the 50-minute and 45-minute routes, retry allocations, collection, marking arithmetic and separate make-up periods.
- Checked the source files for the physical pieces and the earlier network, timeline, repair case and record. No rendered print test or classroom trial.
- Read the engine shape with `dayshape.py shape`. Mechanical gates, questions, historical verification and hand-off judgments were outside this reader's assignment. No outside sources or memory-based historical claims were used.
- The course has no once-a-week route. Its shorter-year schedule does not combine these days.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the complete section plan, all nine non-day pieces, the unit plan and the relevant course and assessment records. The section needs one correction before Claude's final read. Day 100 assigns an independent comparison that the teacher has already completed with the class. The reserved exit evidence itself remains fresh.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/world-history-i/u07-3.md:89-91` | FIRM | key | Line 89 directs the teacher to contrast Leonardo's diver proposal with Michelangelo's finished sculpture. Line 91 then assigns students that same proposal-versus-sculpture comparison independently. The distinction and both examples have already been supplied. This breaks lesson 46 in `lessons.txt` and the brief's requirement that independent work use a new case. The repetition also appears in `d100.md:48,58`. | Retain the guided comparison. Replace the independent opening comparison with two fresh invented records, one showing a proposed fountain in a sketch and one recording payment after installation of a carved doorway. Ask which supports completion, which supports only a proposal and what further evidence would settle the uncertainty. Keep the existing alternate library comparison and retry routes. |
| `courses/world-history-i/u07-3/sources-100.md:22` | SOFT | content | The statement about producing many impressions is accurate. The registered [Melencolia I object record](https://www.metmuseum.org/art/collection/search/336228) identifies the engraving and links to the supporting essay, but the explanation of repeated printing appears in that separate essay. This matters because the mechanism supports both `s07-P100-3` and `s07-P100`. | Add the direct [museum account comparing two impressions](https://www.metmuseum.org/perspectives/melencolia-i) to the source register and identify it as the evidence for repeated printing from one plate. |

Counts: 1 FIRM, 1 SOFT

Data fixes for the lead:

- Add `items.csv` row `s07-P100-5`, stretch `7`, unit `7.3`, day `100`, check `practice`, n `6`, code `MA.WHI.T4.5`, part `whole`, judged `teacher`, skill `wh1-renaissance`. Stem: “An invented workshop record shows a sketch for a fountain. Another records payment after a carved doorway was installed. Which record supports completion? What does the other establish, and what further evidence would help?” Answer: “The payment record supports installation of the doorway. The sketch supports a proposal. A dated record of installation or observation of the completed fountain would help.” Steps: “Needed for has it: supported completion judgment | proposal distinguished from completion | relevant further evidence.”
- Add `wrongs.csv` row for `s07-P100-5`, shown `Both objects were finished because both appear in records.`, error `x`, note `Distinguish a proposed design from a record of installation.`
- Add `sources.csv` row `U7-MEL-IMP`, kind `reference`, title `A Happy Occasion for Melencolia I`, author `Nadine M. Orenstein`, URL [museum essay](https://www.metmuseum.org/perspectives/melencolia-i), rights `paraphrase only. Original summary.`, difficulty `teacher summary`, why `Repeated printing and differences between impressions from one plate`, days `100 108`, use `teach`, status `checked: 2026-12-28`.

For the layer above: none.

For the layers below: Day 100 needs the replacement comparison above, a fresh Erasmus retry and a revised independent Leonardo audience question. Day 99 has two nonblocking question issues detailed below.

Checked / not checked:

- Checked the section's questions against `s07.md:47-58,127-129`, relevant `days.csv`, `items.csv`, `wrongs.csv`, `parts.csv`, `ledger.csv`, materials and source records.
- Verified the transmission and humanism evidence against [Arabic philosophy and Latin translation](https://plato.stanford.edu/archives/spr2021/entries/arabic-islamic-influence/), [Hunayn's Greek translations](https://mathshistory.st-andrews.ac.uk/Biographies/Hunayn/), [Chrysoloras's teaching in 1396 and 1397](https://bmcr.brynmawr.edu/2018/2018.07.04/), [Medici patronage](https://www.lib.uchicago.edu/collex/exhibits/tensions-renaissance-cities/double-rivalry-rome-and-florence/patronage-and-power/), [Renaissance philosophy](https://iep.utm.edu/renaissa/?need_sec_link=1&sec_link_scene=im) and [Erasmus's scholarship](https://plato.stanford.edu/entries/erasmus/).
- Checked the section's remaining reserved pieces against [Christine's biography](https://departments.kings.edu/womens_history/chrisdp.html), [the Queen manuscript and modern appraisal](https://www.bl.uk/stories/blogs/posts/christine-de-pizan-and-the-book-of-the-queen), [Vasari's terminology](https://www.getty.edu/news/did-artists-in-the-renaissance-know-they-were-in-the-renaissance/) and [Michelet and Burckhardt's chronology](https://erenow.org/postclassical/a-short-history-of-the-italian-renaissance/2.php).
- The anticipated errors are marked as memory-derived in the existing register. No historical finding here rests solely on memory.
- Mechanical checks, timing and handoff review were excluded by the assigned reader role. Day 101's lesson was outside the assigned days.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all nine supporting pieces, the unit plan, the relevant course rules and data rows, and the adjoining handoffs. The section preserves the principal teaching sequence, independent checks and return periods. Two promises remain incomplete, concerning the Northern contribution repair and the unit's required significance sentence.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-3.md:43,107,109,113`, `opener.md:31`, `wrongs.csv:653` | FIRM | handoff | The correction for `s07-P100` explicitly requires linking an earlier resource to a maker's work **and showing how a copy could reach the school**. The day 101 catalog and Mira retry address predecessors or completion. Neither gives the school-access correction. `d101.md:34,40,48` confirms the omission. A writer whose Northern contribution is the priority miss can complete the prescribed repair without revisiting circulation. | In the five-minute day 101 return, have writers with this particular miss trace the older pattern to Lise's plate and explain how an impression could reach a distant learner. Give that group a corresponding fresh circulation detail in the existing Mira retry. Keep the completion branch separate and give each writer one priority. |
| `s07.md:25,176`, `u07-3.md:52,91,131` | FIRM | lost | The unit explicitly requires rehearsal of “Its significance changed because ___; this source cannot establish ___.” The section offers only “This mattered to ___ because ___.” The edition model discusses limits, but neither it nor the section's other pieces asks students to rehearse the promised two-part sentence. | Include the unit's complete sentence in the day 100 edition model and have students rehearse it during the existing three-minute model. Keep the completed model closed before day 101 independent judgment. |
| `u07-3.md:131`, `d099.md:82`, `d100.md:90`, `d101.md:80` | SOFT | handoff | The section's extension calls for defending a different criterion for importance. The three day extensions instead test access, readership or independent evidence. No day is assigned the criterion extension. | Add the alternative criterion to day 100's optional extension, asking whether reach or usefulness better establishes the edition's importance and why. |
| `strip-100.md:12-16`, `strip-101.md:12-16` | SOFT | handoff | Neither detachable strip has a designated identification line. The day pages instruct students to number the strips, so ownership is recoverable, but the two sheets supply only answer lines. | Add a short `Folder number ______` field above each prompt, retaining both answer lines. |

**Counts:** 2 FIRM, 2 SOFT.

**Data fixes for the lead:** Amend `handbacks.csv:245,267-268` to name the school-access correction and the alternative fresh circulation retry for `s07-P100`. Preserve the existing days, five-minute slots and threshold branches. Keep the `wrongs.csv:653` requirement intact.

**For the layer above:** None.

**For the layers below:** Carry both FIRM fixes into the receiving pages. Day 101 needs the Northern contribution correction. Day 100 needs the full significance rehearsal. The additional day findings appear below. Day 102's future writer must also collect the obligations in `u07-3.md:48` and `handbacks.csv:246,269-270`, including the separate naming-strip correction.

**Checked / not checked:**

- Checked section days 99 through 101, including all planned parts, support routines, checks, folds, saved work, marking, absence arrangements and return routes.
- Checked the day 98 transfer, day 101 receiving page, section 7.4 receiving plan, day 107 folder use and day 109 planned repair groups.
- Both requested day-shape reports produced no finding for section 7.3.
- The standard lesson check could not create its temporary print files. The rerun without rendering reported zero failures on all nine section pieces and the three day files. The repository-wide command exited 1 outside the filtered results. The fallback frame check reported zero failures.
- Day 102 and day 109 lesson pages are unwritten. Their implementation remains unverified. The mechanical notes about them are informational.
- This was a handoff read. Independent historical source verification, blind solving, full timing analysis and rendered page inspection were outside the narrowed assignment. No finding rests on memory.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-history-i:7.3": {"courses/world-history-i/u07-3/detail-100.md": "99ff6f07640568c3", "courses/world-history-i/u07-3/detail-101.md": "76ee31077df32515", "courses/world-history-i/u07-3/detail-99.md": "b7684ae125baa628", "courses/world-history-i/u07-3/opener.md": "c7235a90705b4969", "courses/world-history-i/u07-3/sources-100.md": "f9ac4967eeff8383", "courses/world-history-i/u07-3/sources-101.md": "2da36ea5812c6418", "courses/world-history-i/u07-3/sources-99.md": "a2c0654e257aec41", "courses/world-history-i/u07-3/strip-100.md": "f83e741c82067e23", "courses/world-history-i/u07-3/strip-101.md": "c156ba055b6483ec", "docs/courses/world-history-i/u07-3.md": "5aa4ed8eae8d42be"}} -->
