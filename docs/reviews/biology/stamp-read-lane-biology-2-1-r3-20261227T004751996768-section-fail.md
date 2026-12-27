STATUS: FAIL  
Line: section biology 2.1

I read `u02-1.md` and all 15 non-day pieces in full, against the unit plan, relevant course rules, ledger rows and day engines. The investigation has a coherent progression from visible observations to explanations about molecular structure. One fault prevents a pass. The observation strip cannot accurately record the mixed-source evidence that the section explicitly permits when a recording fails.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `strip.md:11-18`, `u02-1.md:85` | FIRM | content | The strip requires students to mark **one** source for the entire sequence. The plan directs them to replace a failed view with the illustrated log. A student who sees the bag and filter on the recording but needs the illustrated upper layer cannot accurately identify both sources using the prescribed field. This breaks `materials.csv:27`, which requires simulated and recorded observations to remain separate. | Replace the single source choice with a source column on each frame row. Use R for recording and P for paper replay. Retain an unreadable mark beside any failed recording and identify its replacement separately. Carry that convention into the day 15 directions and key. |
| `u02-1.md:26` | SOFT | key | “Allow either label twice” is ambiguous in the teacher instructions. The key in `items.csv:61` correctly distinguishes Violet from Amber. | State that students may choose either label independently, but credit requires coding evidence for Violet and visible-material evidence for Amber, each supported by the relevant detail. |
| `backward.md:19`, `u02-1.md:28` | SOFT | content | The strip supplies the entire end-contact description, including identifying the ring as the loop. The student still has to connect reading direction and DNA order to the placement of the units, so the complete explanation cannot simply be copied. The contact reasoning is nevertheless unusually well cued. | Describe the two units' capacities separately. For example, a hook can catch a ring when they meet. Leave students to establish why this sequence places them at opposite ends. |
| `runs.md:26-30`, `u02-1.md:123` | SOFT | engine | The first and third folded feedback lines give further directions instead of confirming the evidence classification. The exposed records and teacher checks make the activity workable, but the paper feedback is weaker than the named tool job. | Under the fold, identify the chain as recorded, the proposed contact as modeled, and the current attachment as measured only after its reading is uncovered. Reveal each after the corresponding attempt. |

Counts: 1 FIRM, 3 SOFT.

Data fixes for the lead: `items.csv`, row `s02-P15-3`, replace “Mark your source” with “Mark the source of each frame.” Add to its answer and corresponding look-for and meeting sample, “Keep an unreadable recording marked and identify any illustrated replacement separately.” Preserve the existing order and observation requirements.

For the layer above: none. The recorded or illustrated route is authorized by `days.csv:16`. The unit plan's practical instructions do not require running a live extraction on these pages.

For the layers below: day 16 needs the structure-to-job repair described in the days report. Day 15 must carry the corrected source notation. The latter is counted once here.

Checked / not checked:

- Checked the complete unit plan, relevant frame and scope lines, course defaults, required engine and lesson rules, section fields, and applicable CSV records. Checked the four reserved exit cases against the unit assessment and practice cases.
- Verified the scientific background against the [NHGRI DNA fact sheet](https://www.genome.gov/about-genomics/fact-sheets/Deoxyribonucleic-Acid-Fact-Sheet), [NHGRI transcriptome fact sheet](https://www.genome.gov/about-genomics/fact-sheets/Transcriptome-Fact-Sheet), [NHGRI strawberry extraction demonstration](https://www.genome.gov/about-genomics/teaching-tools/strawberry-dna-extraction), [protein structure reference](https://openstax.org/books/microbiology/pages/7-4-proteins), and [Tank, Carlson and Connelly's axolotl regeneration study](https://ambystoma.uky.edu/genetic-stock-center/documents/Tank%20et%20al%201976.pdf).
- Verified the published comparison in both versions against [Heredity at the Molecular Level, section 1.4, page 19](https://www.math.rutgers.edu/images/academics/course_materials/338/16chapter1.pdf#page=19). The coding triplets, corresponding amino acids and mature-chain position agree.
- The constructed animal, plant, extraction and pond records are examples for practice. The anticipated misconceptions rest on memory, as the unit and error register acknowledge. No classroom frequencies were established.
- Both `dayshape.py` reports completed. Neither named section 2.1 or days 14 to 17. `frame.py check biology` reported zero failures.
- The normal lesson check stopped because the sandbox provided no usable temporary directory. Direct non-print piece and gate checks returned zero failures for all 15 pieces. Printed fit, a locally supplied recording, live practical conditions and classroom performance were not verified.
- Checked picture content against the text and keys. Artistic quality was outside this read.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs).

<!-- read-hashes {"section:biology:2.1": {"courses/biology/u02-1/backward.md": "ecab47ae4705cd58", "courses/biology/u02-1/comparison1.md": "765ba57a5dbc962e", "courses/biology/u02-1/comparison2.md": "ee58333aaacc6809", "courses/biology/u02-1/family.md": "729f66ba7b1f044e", "courses/biology/u02-1/feeler.md": "5603e65ea98d6cbe", "courses/biology/u02-1/limb.md": "a120ff05cc68bf1e", "courses/biology/u02-1/log.md": "a05979bf912e0c98", "courses/biology/u02-1/notes.md": "dddfd9b8f7cb1d63", "courses/biology/u02-1/opener.md": "1ba5d01c0a36a528", "courses/biology/u02-1/pond.md": "7c6ed79f7b5c0aa9", "courses/biology/u02-1/probes.md": "3b785166763df762", "courses/biology/u02-1/record.md": "536e0768a1329816", "courses/biology/u02-1/runs.md": "65c7273c410212d2", "courses/biology/u02-1/strip.md": "b88d9568b5219371", "courses/biology/u02-1/views.md": "3b6fe9a6efc2857d", "docs/courses/biology/u02-1.md": "2da106b9ab2be92c"}} -->
