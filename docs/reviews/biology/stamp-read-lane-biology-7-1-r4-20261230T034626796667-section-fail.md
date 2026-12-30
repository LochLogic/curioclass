STATUS: FAIL
Line: section biology 7.1

## Reader: clock (its own verdict: fail)

I read the full section plan, all nine non-day pieces, the unit plan, the relevant course rules and the supporting CSV rows. I traced the work for one adult and 30 students on both classroom schedules and the home paths. Day 95's written prediction check exceeds its allotted time on both classroom paths. The section needs a timing correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u07-1.md:82 | FIRM | timing | The teacher must distinguish an observable comparison from a proposed cause in 30 written predictions. The brief allows three seconds for one mark and at least five for a written answer. Reading takes 30 × 5 = 150 seconds. The Launch requires 45 + 150 + 45 + 60 + 360 = 660 seconds against 600 available, even before walking. Day 95 repeats this at lines 42–50. Dropping Share saves nothing inside Launch. | Keep the written comparison and prediction. Have each student also show one large forecast symbol under “Next marine coverage ___ next lake coverage,” using >, <, = or ? for no comparison yet. Scan those 30 marks at three seconds each from the front while students annotate their evidence. Use the existing 45 seconds to contrast predictions and causes. Change both the plan and day page. |
| docs/courses/biology/u07-1.md:84–85 | SOFT | one-adult | The short path gives the teacher five minutes with the transmission group. Everyone else labels outline observations already compared, marked and entered in the parent table. The page leaves uncertain what sustains the remaining students for all five minutes. | Give those students two minutes to sketch and label both plate rows, then three to distinguish a shared feature, a difference and an observation that would test their prediction. Use the same directions on the full path and in d095.md:62,90. |
| docs/courses/biology/u07-1.md:65 | SOFT | timing | Day 99's proposed return uses 150 seconds for opening, guidance and response, then 30 × 5 = 150 seconds for checking. That exhausts five minutes. It can work with readily visible corrections, but private written evidence corrections leave no separate movement allowance. | Reserve 120 seconds for opening, guidance and response, 150 for checking one correction each and 30 for movement. Have students continue their written justification during the check. |

Counts: 1 FIRM, 2 SOFT

Data fixes for the lead: none

For the layer above: none

For the layers below: Apply the day 95 Launch correction and annotation directions to the day page. The days report gives the separate day-level findings.

Checked / not checked:

- Checked the section's 50-minute and 45-minute schedules, repair branches, grouping, individual work, collection, preparation and marking against the unit and course requirements.
- Checked the paper records, numbered folders, earlier inheritance grid and assigned tickets, reusable views, class record and relevant materials and handback rows.
- The course provides five meetings a week. No separate once-a-week version applies.
- Ran `python -X utf8 scripts/dayshape.py shape --course biology`. Mechanical checks, question validity and cross-page promises were assigned to the other readers.
- No outside source was needed for this timing and materials read. The timing judgments use the supplied rates and page instructions. Nothing rests on memory or a classroom trial.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: pass)

I read the section plan, all nine non-day pieces, the unit plan and the relevant curriculum and data rows. I checked the four planned exit questions against their teaching sequences, answers, source records and student-facing diagrams. All four require a defensible inference from a new case. I found one wording ambiguity in the section plan and no FIRM fault originating there. The day-level findings below need correction before the combined section goes to final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| docs/courses/biology/u07-1.md:37-41 | SOFT | content | E97 says younger fossils “lack shoulders.” That could mean the animals lacked shoulders or that the shoulder region was not preserved. The intended inference concerns a preservation gap. Either reading leaves the split undated, so the ambiguity does not invalidate the key. | Replace the sentence with “The younger fossils preserve no shoulder region.” Carry that wording into `s07-X97`. |

Counts: 0 FIRM, 1 SOFT

Data fixes for the lead: `data/plans/biology/items.csv:598`, `s07-X97`, replace “Younger fossils lack shoulders.” with “The younger fossils preserve no shoulder region.” No key change.

For the layer above: none

For the layers below: Correct the restrictive recruitment key, repeated runner explanation, missing home instruction for molecular branching, four-source prompt mismatch and two day 98 answer giveaways detailed below.

Checked / not checked:
- Checked all four exit stems, answers, error examples and evidence requirements against `s07.md:46,115-131,182-189` and `days.csv:96-99`.
- Read the actual drawing code and legends in `fish.md`, `layers.md` and `substitute.md`, together with `stages.md`, `runners.md` and `alignment.md`. The diagrams support the intended observations.
- Verified source B7-1 against [Colosimo and colleagues, Figure 1 and inheritance results](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020109). The parental coverage contrast and the reserved Cross 1 comparison are supported.
- Verified B7-3 against [National Academies, Evolution Resources](https://www.nationalacademies.org/evolution-resources). Checked the natural-laws assumption against [HS-LS4-1](https://www.nextgenscience.org/pe/hs-ls4-1-biological-evolution-unity-and-diversity) and `data/standards/ngss-pe-dimensions.csv:1126-1132`.
- B7-2a supplies the invented developmental series. The pages make no claims about observations of the named animals in the unavailable B7-2 panels. Checked developmental timing and the rejection of ancestral replay against [Keyte and Smith](https://people.duke.edu/~kksmith/papers/2014%20Heterochrony%20Keyte%26Smith.pdf).
- The plan identifies the ladder and need misconceptions as judgments from memory. No finding depends on an unverified recollection.
- Mechanical gates, timing and hand-off coverage were excluded by the question-reader assignment.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: pass)

I read the full section plan, all nine supporting pieces, the unit plan and the applicable course and ledger records. The section provides the promised investigation sequence, evidence records, individual exits, error contrasts and follow-up opportunities. The invented developmental series follows the unit's current fallback direction. The section is ready for the next read on the promises checked here. The receiving-day omissions are reported below.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `docs/courses/biology/u07-1.md:162` | SOFT | handoff | “These are planned only” describes earlier Biology lessons that now exist, including days 16, 62, 66, 79 and 81. The supplied reviews still work. | Replace that sentence with “Supply each comparison even when students have not completed the earlier lesson.” |
| `docs/courses/biology/u07-1.md:174` | SOFT | other | The direction to use the named animal panels precedes the fallback without stating that the fallback is currently required. `s07.md:188` and `sources.csv:47,49` settle the current choice. Both day pages correctly use Amber and Blue. | State that days 97 and 98 currently use *Two developmental series* until the named panels and their credits have been checked. |
| `data/plans/biology/ledger.csv:995,999` | SOFT | handoff | The case notes overstate reuse. Ala-Gly and Ala-Val appear on day 96. The GGA TCA missing-tip case belongs to E96 and its day 97 correction. E98 uses another record. The actual items and returns are distinct. | Correct the two ledger notes as specified below. |

Counts: 0 FIRM, 3 SOFT.

Data fixes for the lead:

- `ledger.csv:995`, case `Ala-Gly and Ala-Val`, change `note` to `Day 96 retrieval. Invented for practice.`
- `ledger.csv:999`, case `GGA TCA missing tip`, change `note` to `E96 and day 97 correction. Invented for practice.`

For the layer above:

- `docs/courses/biology/s07.md:32` says no preceding last-day lesson or Tomorrow line exists. Replace that sentence with the actual day 94 handoff. `courses/biology/u06-4/d094.md:62-70,96-98` now supplies the assigned response, private cue, corrected model and transmission recheck.

For the layers below:

- Day 95's home comparison expects two bars without directing their construction.
- Day 101 needs the saved day 95 question board and the reserved Cross 1 comparison.
- Day 99 needs the full E98 correction route, including the unkeyed case and individual evidence cues.
- Day 97 would benefit from an explicit fourth source-table entry.

Checked / not checked:

- Checked all section pieces, the four day blocks, exit wording, error assignments, saved records, material use dates, home and shorter paths, and the relevant receiving pages.
- The published parental armor patterns and reserved modifier comparison agree with [Colosimo and colleagues, 2004, figures 1 and 3](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.0020109).
- The section identifies the ladder and need misconceptions as memory-based. No finding here depends on an unverified recollection.
- Both verbose day-shape reports had no finding for section 7.1. The structural frame check passed.
- The full lesson check stopped because the sandbox had no writable temporary directory. The read-only course check found zero failures across all nine pieces and four days. Printed fit was not checked.
- Independent timing and question-quality judgments were left to the other readers.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:biology:7.1": {"courses/biology/u07-1/alignment.md": "ad88d5218706af90", "courses/biology/u07-1/family.md": "c771f55bb606d716", "courses/biology/u07-1/fish.md": "7b7a41c4867058ad", "courses/biology/u07-1/layers.md": "b2d535b6b89bbd6c", "courses/biology/u07-1/opener.md": "84ebb98cbe262399", "courses/biology/u07-1/record.md": "a025d0997f321d75", "courses/biology/u07-1/runners.md": "30ae0d1067b84239", "courses/biology/u07-1/stages.md": "092e8fe9e8c74434", "courses/biology/u07-1/substitute.md": "059513931108d4da", "docs/courses/biology/u07-1.md": "53ebe1be886881d3"}} -->
