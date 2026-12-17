STATUS: PASS
Line: delta unit:music-grades-6-to-8:12
RIPPLE: none

Unit 12 now teaches "Sambalele" from Mario de Andrade's 1928 print as printed: one unaccompanied voice, numbered verses each followed by the refrain, no call and response, the first verse (spanking) still cut as in unit 9, and the class adds group verses, an all-together refrain and a steady clap at a set level. The supporting question, the Pr6.1.8a part, the technique step, the day 189 item, the samples, the error register (F), the day 184 baseline and the family notes were all moved off call and response, and the day list copies days.csv days 181 and 184 word for word. The change matches the frame, scope and days.csv; no hard fault.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| s12.md:9 | SOFT | "from its named source (verses and refrain as printed, a steady clap, ...)" lists the clap inside the source's parenthesis, though field 2 says the class adds it. | "(verses and refrain as printed, with a steady clap the class adds, never costume or accent)". |
| s12.md:16 | SOFT | Same: "practice taken from its named Brazilian source (verses and refrain as printed; a steady clap at a set level)". | "(verses and refrain as printed; the class adds a steady clap at a set level)". |
| s12.md:24 | SOFT | The `authentic` frame "Our source teaches ___." is fine for verses and refrain, but a student may fill it with the clap. | "Our source prints ___." |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Field 2 fact against IMSLP: Ensaio sobre a Musica Brasileira, Sao Paulo, 1928, "Collected in Laranjal (S. Paulo)", voice, alternative title "Roda", public domain; and the given print fact (unaccompanied voice, numbered verses, refrain "Pisa, pisa, pisa" bis, no call and response or solo/chorus marking). Field 2 states it correctly; first verse stays cut; field 25 "no content note" holds with that verse cut.
- Frame unit 12 row (works, Pr6.1.8a wording, sensitivity) and scope unit 12 paragraph agree with s12.
- Day list rows 181 and 184 match days.csv text word for word (unitplan.py check passes); header counts (understanding 4, fluency 1, application 5, check 1, respond 1 = 12) match days.csv; one section 12.1 of 12 days.
- Day 189 timing: 3 + 6 groups x 4 + 5 + 3 = 35 of 40 minutes; one teacher hears one group at a time.
- Day 181 retrieval prompt ("where Sambalele was collected and printed") is taught on day 134 per its days.csv note.
- Words: five, matching the frame.
Fixed and re-checked: none. unitplan.py check: PASS.

<!-- read-hashes {"unit:music-grades-6-to-8:12": {"docs/courses/music-grades-6-to-8/s12.md": "a48d3483d47ce7c1"}} -->
<!-- read-kind delta -->
