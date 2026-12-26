STATUS: FAIL
Line: section world-geography-and-ancient-civilizations-i 4.2

I read the full section plan, all 16 pieces, the unit plan, the relevant course rules and CSV records, and the four lessons. The section preserves the intended historical distinctions, protects the reserved assessment sources and supplies substantially appropriate evidence for the four goals. Two FIRMs remain. A guided source supplies the inference students are supposed to make, and the independently scored repair questions have no corresponding item records.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| households.md:12 | FIRM | key | The digest gives away the inference in `s04-P43-2`. Immediately after describing the court challenge it tells students “A challenge shows resistance.” The teacher then asks what challenging the status shows about resistance and expects students to supply an inference across the fold. | Replace line 12 with “People held in slavery sometimes went to court to argue that they should be released. Judges sometimes rejected their claims. A record may say little about what happened afterward.” Keep the inference about resistance in the teacher key. This is supported by [Neumann, printed page 21](https://isac-assets.s3.amazonaws.com/isac-publications/ois7.pdf?VersionId=Dc01_.QJyeviQBPD840A5LMYuvlDQVRR). |
| repair-43.md:14-16, repair-44.md:14-17, repair-45.md:14-17, repair-46.md:14-16 | FIRM | mechanical | All 14 “Try alone” questions are independent evidence the teacher collects, checks and records. None has a row in `items.csv`. The existing practice rows numbered 275-283 cover other questions. This contradicts LESSON-DAY.md, lines 53-56 and 273-276, and leaves the repairs outside the item and key checks. | Register each retry as a teacher-judged practice item on its actual return day. Preserve the printed alternatives, identify the corresponding rows in the teacher directions and give each an answer, look-for and contrasting sample. See the data changes below. |
| u04-2.md:62,98,113,130,145 | SOFT | timing | The whole-class repair branch makes the independent-work allowance ambiguous. Sixteen minutes less five minutes of whole-class instruction leaves at most 11 minutes of individual work, 22% of 50. That is three percentage points below the engine share, within the five-point SOFT allowance in ENGINES.md:81. If everybody waits through the two-minute collection, only nine minutes remain. | Have students start the new source as soon as they submit the retry. Within the five-minute comparison, limit whole-class explanation to three minutes and give two minutes for individual comparison. That leaves 2 + 3 + 2 + 6 = 13 minutes of individual work, including work during collection. |
| u04-2.md:9 | SOFT | content | The opening applies “Analyze” across all the subdivisions. `parts.csv:35-37` gives “Describe” for belief, forms and writing. The tasks cover both descriptions and analysis, but the verb mapping obscures the distinction. | Quote “Describe” for 4b, 4c and 4d and retain “Analyze” for the overarching relationships, roles and work with the epic. |
| u04-2.md:23 | SOFT | mechanical | The N example adds “The” to the wording in `wrongs.csv:253`. Its meaning is unchanged. | Use “Occupations and the power to command labor have no connection.” |
| repair-43.md:16 | SOFT | key | Only members may enter, but the case never establishes that anyone is outside the membership. A student could reasonably ask whether everyone belongs. | Write “Some households are not members. Only members may enter the store. Can every household use its extra stock?” Accept the exclusion of nonmembers as the reason. |
| edges.md:10-14 | SOFT | content | The ledger at row 607 names a cone mosaic. The page describes painted clay pieces and shows a generic square-piece pattern. The [Uruk essay](https://www.metmuseum.org/essays/uruk-the-first-city) specifically describes painted clay cones. The generic diagram is usable, but its relationship to the historical example is unclear. | Add “At Uruk, builders pressed painted clay cones into walls. The squares here model how separate pieces form a pattern.” No redraw is needed. |

**Counts: 2 FIRM, 5 SOFT.**

**Data fixes for the lead:** Add the following `items.csv` rows. Use stretch `4`, unit `4.2`, the indicated day, `check=practice`, `judged=teacher`, `practice=Independent retry`, the existing repair question as the stem, and the answer below as the look-for and meeting sample. Use the corresponding error letter for the contrasting sample and `wrongs.csv` row. Preserve the original assessment IDs.

| New item ID | Day | Code and part | Answer or look-for |
|---|---:|---|---|
| s04-P43-4 | 43 | D2.Eco.13.6-8, output | C. Both crews haul two crates per person in equal time. |
| s04-P43-5 | 43 | D2.Eco.1.6-8, choice | D. Roof patching waits. |
| s04-P43-6 | 43 | D2.Eco.13.6-8, output | L. Nonmembers lack access to the extra stock. Use the clarified stem above. |
| s04-P44-3 | 44 | MA.6.T3b.4a, roles | E. Cutting grain does not establish ownership. |
| s04-P44-4 | 44 | MA.6.T3b.4a, roles | M. The woman directs production. |
| s04-P44-5 | 44 | MA.6.T3b.4, links | N. Assigning dye can determine what or how much gets produced. Accept a supported effect. |
| s04-P44-6 | 44 | MA.6.T3b.4a, roles | AG. Soldiers could carry out a defensive patrol. |
| s04-P45-3 | 45 | MA.6.T3b.4b, belief | P. One surviving name cannot exclude other gods. |
| s04-P45-4 | 45 | MA.6.T3b.4c, forms | O. Size alone cannot establish burial use. |
| s04-P45-5 | 45 | MA.6.T3b.4c, forms | S. A repeated leaf could be decorative. |
| s04-P45-6 | 45 | MA.6.T3b.4c, forms | AF. A crew tally cannot establish voluntary participation. |
| s04-P46-3 | 46 | MA.6.T3b.4d, writing | T. Cuneiform identifies writing, not a god. |
| s04-P46-4 | 46 | MA.6.T3b.4d, writing | F. The wedges alone cannot identify Sumerian. |
| s04-P46-5 | 46 | MA.6.T3b.4d, writing | U. The recorded quantity delivered can be recovered. |

Use `ss6-surplus-specialization` for the three day 43 retries, `ss6-mesopotamia-society` for days 44 and 45, and `ss6-hammurabi-code` for day 46. Keep the displayed repair cues private and the new answers teacher-only.

**For the layer above:** In `s04.md:133`, replace “five forms” with “four forms.” The unit's own 3c item, look-fors and E44 at lines 60, 86 and 106 identify four forms plus a separate belief. The section correctly carries four forms. No fifth form should be added.

**For the layers below:** Day 44's At home directions reference an absent model and misidentify the separately held exit question. All four days need the independent-work clarification and registration of the repair evidence described above.

**Checked / not checked:**

- Read all required plan and piece files, related assessment and teaching rows, material records, handbacks, relevant ledger entries and course rules. Checked the assessment reserves against the teaching and exit cases.
- Both requested `dayshape.py report` runs returned zero off-engine plans or days. `frame.py check` returned zero failures.
- The ordinary `lesson.py check` stopped because the sandbox had no usable temporary directory. The scoped check with printing disabled returned zero failures for every section piece. Printed page count and physical slip fit remain unverified.
- Verified coercion and court challenges against [Culbertson and Neumann](https://isac.uchicago.edu/publications/slaves-and-households-near-east), women's production and direction of textile work against [Gender and Methodology in the Ancient Near East, PDF pages 132 and 145](https://diposit.ub.edu/server/api/core/bitstreams/836e5712-7869-4948-8832-42a4c9f87a8f/content), and the distinction between free obligations and slavery against [the study of Babylonian labor status](https://www.degruyterbrill.com/de/document/doi/10.1515/janeh-2024-0021/html).
- Checked the [irrigation tablet](https://www.metmuseum.org/art/collection/search/324536), [Ur ziggurat](https://www.metmuseum.org/essays/ur-the-ziggurat), [Uruk](https://www.metmuseum.org/essays/uruk-the-first-city), [cylinder seal](https://www.metmuseum.org/art/collection/search/329090), [Mesopotamian deities](https://www.metmuseum.org/essays/mesopotamian-deities), [writing essay](https://www.metmuseum.org/essays/the-origins-of-writing) and [Getty exhibition](https://www.getty.edu/art/exhibitions/mesopotamia/explore.html).
- Checked both quoted passages against [Thompson's Tablet I](https://sacred-texts.com/ane/eog/eog03.htm), including the column division, restored wording and line breaks.
- The forecast errors and classroom pacing are estimates, not observed results. No historical finding above rests solely on memory. I did not judge artistic quality or conduct a separate blind key read.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-i:4.2": {"courses/world-geography-and-ancient-civilizations-i/u04-2/edges.md": "b7643fcd5bfd63ff", "courses/world-geography-and-ancient-civilizations-i/u04-2/held-43.md": "89cc02720b2442a1", "courses/world-geography-and-ancient-civilizations-i/u04-2/held-44.md": "415af71acd1de8d2", "courses/world-geography-and-ancient-civilizations-i/u04-2/held-45.md": "032617c1fee941fd", "courses/world-geography-and-ancient-civilizations-i/u04-2/held-46.md": "5b1941317e677cbe", "courses/world-geography-and-ancient-civilizations-i/u04-2/households.md": "189e3c9a6f7065ce", "courses/world-geography-and-ancient-civilizations-i/u04-2/key.md": "f838942070065b22", "courses/world-geography-and-ancient-civilizations-i/u04-2/opener.md": "dfd803fce588358d", "courses/world-geography-and-ancient-civilizations-i/u04-2/opening.md": "a920b69b97256629", "courses/world-geography-and-ancient-civilizations-i/u04-2/repair-43.md": "1d9fa4c2f80ffa88", "courses/world-geography-and-ancient-civilizations-i/u04-2/repair-44.md": "37c2840c6896d3c5", "courses/world-geography-and-ancient-civilizations-i/u04-2/repair-45.md": "17fa5169c8074e05", "courses/world-geography-and-ancient-civilizations-i/u04-2/repair-46.md": "22e612db6412784d", "courses/world-geography-and-ancient-civilizations-i/u04-2/signs.md": "dd02b1c5f3349af7", "courses/world-geography-and-ancient-civilizations-i/u04-2/traits.md": "6fb9854b8ec1a5ae", "docs/courses/world-geography-and-ancient-civilizations-i/u04-2.md": "5115d000611e6822"}} -->
