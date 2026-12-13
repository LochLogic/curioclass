STATUS: PASS
Small-change read of unit:english-language-arts-kindergarten:3
## unit:english-language-arts-kindergarten:3
**What changed.** The F1 RF.K.3d pair moved from pen/pin to pep/pop in the days 110 to 116 rows and in the F1 note. The F1 dictation moved from bed/sun to bet/lug (s03.md:228). P3 now names Q and q separately on day 94, and day 105 keeps that record and fills only gaps. The P4 substitution changed from fin to pin into lob to mob, with error "lob to mop" (s03.md:242). The foundations note changed from "map to and do" to "retrieve to and do from unit 2" (s03.md:500).
**Checked and sound.** The pep/pop answer "e to o, short e to short o" is correct and needs only earlier teaching: short o from day 102 and short e from day 107, both before day 110. bet and lug use taught consonants and short vowels, so the spelling key is unchanged. The lob to mob key and the AG error example are consistent. P3 dates 94 and 105 lie within its listed days 82, 89, 94 and 105. days.csv maps "to" on days 41 to 45 and "do" on days 53 to 58, so the "from unit 2" claim is true. unitplan.py check: PASS.
Verdict: PASS. No hard fault was found in the changed parts.

| file:line | FIRM/SOFT | issue | fix |
|---|---|---|---|
| s03.md:500 | SOFT | "retrieve to and do from unit 2" uses different wording from days.csv days 80 to 84, "Map high-frequency words to do". The meaning agrees, since re-mapping a taught word is retrieval, but the words differ. | Write "map again (retrieve) to and do, first mapped in unit 2". |
| s03.md:242 | SOFT | The error "changes lob to mop" alters two sounds. A single-sound miss would make the AG example clearer. | For example, "changes the last sound instead, lob to lom". |

RIPPLE: none
## For the layer above
None.
## For the lower layers
None checked; the day pages were not read in this pass.
## Fixed and re-checked
None.

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-arts-kindergarten:3": {"docs/courses/english-language-arts-kindergarten/s03.md": "55e413c2eb9387c2"}} -->
