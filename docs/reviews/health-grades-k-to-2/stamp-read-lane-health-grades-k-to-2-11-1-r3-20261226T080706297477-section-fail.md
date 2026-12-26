STATUS: FAIL  
Line: section health-grades-k-to-2 11.1

I read the complete section plan, all ten pieces, the unit plan, the applicable course rules and the supporting CSV rows. The section teaches the intended family and friendship skill, protects personal information and supplies independent evidence on fresh situations. Two FIRM findings remain on day 53. The plan loses a question explicitly assigned by the unit plan and allocates the entire exit period before allowing for the transition between its two prompts.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u11-1.md:64,99-100` | FIRM | lost | `s11.md:107` explicitly asks children to propose what Eli could put on a sign for all the families. The section instead asks them to identify the words already printed on Eli's finished sign (`items.csv:517`). Its production task concerns Jo and Grandma only. The unit requires both the recognition question at `s11.md:8` and the proposed message at line 107. | Keep the recognition question. During the model, cover Eli's sign and ask for another message that would welcome all three families. Accept a gesture or spoken suggestion. Add the practice row specified below and carry it into day 53. Keep Alba's situation unseen. |
| `u11-1.md:68` | FIRM | timing | The five-minute exit allocates 30 seconds for covering and introducing Alba, 90 seconds for the sign, 120 seconds for the effect and 60 seconds for collection. That is 300 seconds. The instruction to cover the completed sign and ask the second question comes **between** the two independent drawing intervals and has zero seconds. Even a 10-second transition requires 310 seconds. The shortened partner path retains this same five-minute exit. | Allocate 30 seconds for the introduction and first prompt, 90 for the sign, 10 to cover it and ask the second prompt, 110 for the effect and 60 for collection. Total 300 seconds. Carry these intervals into `d053.md:78-80`. |
| `u11-1.md:61,81` | SOFT | content | Both preparations reuse face cards, while `materials.csv:271` specifies a fresh copy each time. The day files provide fresh scrap for writing, so the activity can run, but the intended supply count and privacy procedure differ. | Specify an unmarked reusable face card and a fresh private scrap for each reflection. Align the materials row with that procedure. |
| `record.md:12-24` | SOFT | other | The individual record distinguishes the invitation and effect and combines the two marks for item 4 correctly. The generated class table defaults to 28 rows and one E53 column (`scripts/lesson.py:3705-15,3750`). That makes the quick record less useful for the planned 30 children and two independently recorded exit components. | Add `rows: 30` and `exitlooks: 53` to the record header. Retain the instruction to score 4a and 4b together. |
| `u11-1.md:123-125`, `sources.csv:124` | SOFT | content | The supporting kinship source is linked to page 11. That page discusses housing and education. The explicit examples of relatives including aunts are on page 4 of the current PDF. The underlying fact is supported. | Change source 11F's URL fragment to `#page=4` and identify page 4 in its rationale. |
| `u11-1.md:43`, `retry.md:15` | SOFT | content | The C repair says to cover the decoration. The repair panels show the door, Grandma and the puzzle, without identifying a decoration or the red box in the wrong example. The teacher can still demonstrate the relevant connection. | Replace the decoration direction with “Point away from the puzzle's color. Trace the invitation to the space where Jo can put a piece.” Use the same direction in the error row and day 54. |

Counts: 2 FIRM, 4 SOFT

Data fixes for the lead:

- `items.csv`: Add `s11-P53-14`, `check=practice`, `day=53`, `stretch=11`, `unit=11.1`, `n=14`, `code=~NHES.S4.2.5`, `part=a`, `practice=Art show`, `judged=teacher`, `path=spoken`, `skill=g1-sh-families-and-respect`. Stem “What else could Eli put on a sign for all three families?” Answer and steps “A message that invites all three families to the show.” Samples “Shown. Everyone can come see the pictures! | Not yet seen. Only dads can come.” Leave the other fields empty.
- `wrongs.csv`: Add `s11-P53-14` with shown “Only dads can come.”, error `x`, note “A message that invites all three families to the show.” Leave compute and value empty.
- `handbacks.csv:245`: Append `s11-P53-14` to the existing practice item list. Keep its shared repair allocation.
- `materials.csv:271`: Replace the note with “faces.md. Reuse an unmarked card with fresh private scrap each time. Hide before evidence.”
- `sources.csv:124`: Change the URL fragment to `#page=4` and begin `why` with “PDF page 4.”
- `errors.csv:117`: Replace “Cover the decoration.” with “Point away from the puzzle's color.”

For the layer above:

- `s11.md:102` assigns 5 + 8 + 7 + 3 + 5 + 2 = 30 minutes, leaving no distinct independent production interval. The three-minute self-check alone cannot meet the current five-minute independent-work floor. `days.csv:54` also fixes Teach and Together at seven minutes combined. Reconcile U6 with the current engine by specifying 5 minutes Warm-up, 5 Teach, 2 Together, 8 Partners, 5 On your own including the two private reflection minutes, and 5 Exit ticket including collection. Retain the unit's evidence requirements.
- `scope-and-sequence.md:45` labels unit 11 sensitive. Remove “(sensitive)” from that row. Lines 59, 127 and 288, `frame.md:85,253`, and `days.csv:54` explicitly establish ordinary treatment.

For the layers below:

- Carry the restored sign question and corrected exit intervals into day 53. These are counted above.
- Align the day 54 C repair cue with the available picture. The days report identifies additional classroom directions worth clarifying.

Checked / not checked:

- Read `u11-1.md` and `concert.md`, `drawing.md`, `faces.md`, `family.md`, `library.md`, `opener.md`, `record.md`, `retry.md`, `steps.md` and `story.md` in full. Checked the SVG content against the scenarios and keys. Visual polish was outside this read.
- Checked the two day rows, all 20 section item rows, corresponding wrong answers, parts, errors, materials, handbacks, ledger, hard-to-see and source rows. The English and Spanish family tasks match unit field 9.
- Checked both day-shape reports. Both returned zero exceptions. The frame check returned zero failures. The ordinary lesson check stopped because the sandbox had no usable temporary directory. The read-only run without browser printing reported zero failures for all ten pieces and both days. Printed dimensions were not verified.
- Verified family diversity, peer relationships and communicating care against [CDC HECAT 2021, Module SH, pages 1, 3 and 32](https://www.cdc.gov/healthy-youth/hecat/pdfs/hecat_module_sh.pdf). Verified the practice indicators against [National Health Education Standards, 2024](https://shapeamerica.org/standards/health/new-he-standards/).
- Verified the disclosure directions against [Oregon guidance, page 18](https://www.oregon.gov/oya/ResourcesProviders/What%20You%20Can%20Do%20About%20Child%20Abuse.pdf#page=18). Local reporting procedures remain a school-specific check.
- Checked inclusive group language and privacy against [Family Equality](https://familyequality.org/resource/advocating-for-your-family-in-the-classroom-starting-the-conversation/), [Pact](https://pactadopt.org/resources-for-teachers-creating-an-adoption-inclusive-learning-environment/) and the [Grandfamilies and Kinship Support Network, page 4](https://www.gksnetwork.org/wp-content/uploads/2022/07/General-Grandfamilies-Fact-Sheet-2022-FINAL-UPDATE.pdf#page=4). The separate [2024 Grandfamilies Report](https://www.gu.org/app/uploads/2024/09/2024GrandfamiliesReport-FullReport-Final.pdf#page=40) named in the unit plan was inaccessible through the web tool and remains a browser check.
- The anticipated errors are explicitly memory-based in the plan. The timing estimates are planning judgments, untested in a classroom. No outside factual conclusion here rests solely on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:health-grades-k-to-2:11.1": {"courses/health-grades-k-to-2/u11-1/concert.md": "4b6a7a1c7ec4e999", "courses/health-grades-k-to-2/u11-1/drawing.md": "aa0a3c279fda4e9f", "courses/health-grades-k-to-2/u11-1/faces.md": "b87626bb793c4baa", "courses/health-grades-k-to-2/u11-1/family.md": "b78943bb8ec8fe83", "courses/health-grades-k-to-2/u11-1/library.md": "8e031cc38120c355", "courses/health-grades-k-to-2/u11-1/opener.md": "9b5b2e5135f447e7", "courses/health-grades-k-to-2/u11-1/record.md": "58b56e0c4dc45a56", "courses/health-grades-k-to-2/u11-1/retry.md": "bb0cfb436aa38a3f", "courses/health-grades-k-to-2/u11-1/steps.md": "8d930dd0502d32af", "courses/health-grades-k-to-2/u11-1/story.md": "1f5d889dc22c79d8", "docs/courses/health-grades-k-to-2/u11-1.md": "f5c7e57dd19d37cf"}} -->
