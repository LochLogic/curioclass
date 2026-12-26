STATUS: FAIL
Line: section world-geography-and-ancient-civilizations-i 4.3

I read the complete section plan and all 14 pieces against the unit plan, course requirements, applicable ledgers and sources. The historical sequence, treatment of unequal penalties, separation of teaching and assessment sources, and progression toward an independent argument are sound. Two FIRM findings prevent a pass. The whole-class repair schedule leaves insufficient independent work, and one chronology retry supplies its own answer.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-3.md:57,87,102,117,132 | FIRM | engine | The instruction to teach the comparison to everyone when more than a third miss converts six minutes of independent work into whole-class teaching. Even counting every independent retry, days 48, 49 and 50 then offer respectively 3 + 7 = 10, 3 + 9 = 12 and 3 + 9 = 12 solo minutes. Day 47 has a further five-minute repair. The course requires 13. | Retain the ten-minute hand-back. Specify two minutes of teacher-led contrast, four minutes of individual comparison on paper, three minutes of independent retry and one minute of collection. On 47 split the additional five minutes into one minute of modeling, two of silent label comparison and two of independent retry. Preserve the remaining source work. |
| repair-48.md:16 | FIRM | key | The H retry asks which is earlier after explicitly calling the fragment older and the full rule later. The student can repeat the supplied answer without comparing chronology or recognizing that completeness does not establish priority. | Replace the retry with the dated fictional evidence specified under Data fixes. Keep the comparison cue folded away from the retry as directed. |
| u04-3.md:25,43 | SOFT | content | Three quoted wrong responses differ from their corresponding `wrongs.csv` entries. Their intended errors agree, but the copies are not exact. | Use “All residents agreed the king helped them.” and “Royal praise has no value as evidence.” for E47, and “Fair because I say so.” for E50. |
| prologue.md:28-33 | SOFT | content | The governor's label establishes the intention to impress visitors, but never claims completion. The P47-4 key expects students to test completion against the crew record. A student could reasonably question what the governor commissioned instead. | Make label A say “At the end of a term a governor called this monument complete to impress visitors.” Keep the independent crew record and the existing comparison question. |
| u04-3.md:150 | SOFT | other | Enlarged clauses, written cues and neutral reading are useful, but the support instructions do not explain how a student unable to manipulate the folds receives the same staged release. | Add “Supply separate numbered cards and reveal one at a time for anyone who cannot manage the folds.” |

**Counts:** 2 FIRM, 3 SOFT.

**Data fixes for the lead:**

- `items.csv:316`, `s04-P48-4`, `stem` → “A rule survives in a fragment dated 2070 BCE. A complete rule dates to 1820 BCE. Which gives earlier evidence of law? Explain using the dates.”
- Same row, `answer` → “The fragment gives earlier evidence because 2070 BCE comes before 1820 BCE. Completeness does not establish priority.”
- Same row, `steps` → “Check the BCE order and the distinction between earlier evidence and completeness.”
- Same row, `samples` → “The fragment is earlier because 2070 BCE precedes 1820 BCE even though the rule is incomplete. | The complete rule must be earlier.”
- Retain the item ID, error H, standard and practice designation. Increment the item and affected day versions. Synchronize `repair-48.md:16`. The invented dates are item-level choices.

**For the layer above:** None. The course and unit requirements can be met without reducing the goals, assessment demands or hand-back allocations.

**For the layers below:** Days 47 through 50 need the independent-work repair described below. Day 47 also differs from the section's stated repair subdivision. Day 50 needs its reading and transition time accounted for. Preserve all four fresh exits.

**Checked / not checked:**

- Read `s04.md` in full, the applicable frame and scope lines, `DEFAULTS.md`, the specified engine and planning rules, all section pieces, relevant CSV rows and the incoming and outgoing hand-offs.
- Both verbose `dayshape.py` reports showed zero engine exceptions. The course shape specifies 50 minutes, the sources engine, 13 independent minutes and a Together check.
- The filtered `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. The fallback `frame.py check` reported zero failures. Direct read-only lesson checks on all 14 pieces returned no failures. Printed pagination was not verified.
- Verified the prologue and teaching and held provisions against [L. W. King's translation of Hammurabi](https://avalon.law.yale.edu/ancient/hamcode.asp). Checked chronology against [Bodleian Libraries' Mesopotamian law guide](https://libguides.bodleian.ox.ac.uk/law-menat/mesopotamia) and [the Louvre's account of the inscription](https://www.louvre.fr/en/the-code-of-hammurabi).
- Checked the distinction between rank categories against [Martha Roth's discussion and translations](https://palimpsest.stmarytx.edu/thanneken/th6314/content/Roth%281995%29LegalTraditionsLawsHammurabi.pdf#page=27), and status challenges against [Slaves and Households in the Near East](https://isac.uchicago.edu/publications/slaves-and-households-near-east), including Neumann's printed page 23. The household evidence supports the stated caution about enforcement.
- Checked the historical argument indicator against the [C3 Framework](https://www.socialstudies.org/sites/default/files/c3/C3-Framework-for-Social-Studies.pdf). Checked section verbs against the course parts ledger.
- No factual finding rests solely on memory. The plan's predicted student errors remain forecasts from memory. Classroom timing is an arithmetic review, untested with students. No rendered art was assessed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-i:4.3": {"courses/world-geography-and-ancient-civilizations-i/u04-3/claim.md": "22c6a0d1ea741978", "courses/world-geography-and-ancient-civilizations-i/u04-3/clauses.md": "57304d8073775b10", "courses/world-geography-and-ancient-civilizations-i/u04-3/criteria.md": "82b457b1eef713bb", "courses/world-geography-and-ancient-civilizations-i/u04-3/held-47.md": "3c0814fa7751c64f", "courses/world-geography-and-ancient-civilizations-i/u04-3/held-48.md": "f5125985c993729d", "courses/world-geography-and-ancient-civilizations-i/u04-3/held-49.md": "b966a5b1fb0913ea", "courses/world-geography-and-ancient-civilizations-i/u04-3/held-50.md": "c7f20eda43d9a9d5", "courses/world-geography-and-ancient-civilizations-i/u04-3/key.md": "c6e89f4037c051e1", "courses/world-geography-and-ancient-civilizations-i/u04-3/opener.md": "55821d9dd9347886", "courses/world-geography-and-ancient-civilizations-i/u04-3/prologue.md": "f7756af250eda5fe", "courses/world-geography-and-ancient-civilizations-i/u04-3/repair-47.md": "15ace6db26cf3081", "courses/world-geography-and-ancient-civilizations-i/u04-3/repair-48.md": "3e98b21ee3adcef9", "courses/world-geography-and-ancient-civilizations-i/u04-3/repair-49.md": "c0968b10a2fdbce3", "courses/world-geography-and-ancient-civilizations-i/u04-3/repair-50.md": "987069d6ecce76dc", "docs/courses/world-geography-and-ancient-civilizations-i/u04-3.md": "090847bb97bba273"}} -->
