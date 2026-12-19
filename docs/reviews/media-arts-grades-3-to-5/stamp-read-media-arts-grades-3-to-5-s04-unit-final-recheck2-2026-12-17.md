STATUS: PASS
Line: unit media-arts-grades-3-to-5 04 (trusted final re-check of the fixed text)

The first reader's fix (drift 0.008) touched four lines of s04.md. It rewrote the *Sigwan* summary to match the film board's wording: a shut-out girl finds comfort and advice from forest animals, ages 8 and up. It dropped the claim that the film ends in reconciliation, which no page supports. It cut "in 2005 Canada" from the Range line. It reworded the Sensitive ground note to "a gentle parable of acceptance (film board)" and removed the "students 18 or older" sentence there. It changed the Not seen line so the teacher watches *Sigwan* through before day 53, since no page states its ending. Every changed fact matches the NFB page. Nothing in the frame, the scope and sequence or days.csv conflicts with it, and the Day list still matches days.csv. Verdict: PASS, no edits.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/media-arts-grades-3-to-5/s04.md (Sources, Works studied) | SOFT | "open and free December 2026" could not be confirmed from page text alone. The page carries an embed player (embedUrl, is-unavailable false), and NFB purchase options are download copies, so free streaming is likely. This line is unchanged from the passed text. | Optional: someone confirms in a browser that the stream plays free in the US. |
| docs/courses/media-arts-grades-3-to-5/s04.md (Family note) | SOFT | "(students 18 or older decide themselves)" stays in the family note of a grade 3 unit, though the matching sentence was cut from Sensitive ground. It is harmless and does not contradict anything. | none needed |

Counts: 0 FIRM, 2 SOFT.
For the layer above: none
For the layers below: none
Checked:
- Diff lines 14 to 24 and 124 to 128 against frame.md unit 4 row (Sigwan "a girl is helped by the animals of the forest", unit plan confirms page and summary and living status), scope-and-sequence.md unit 4, and days.csv days 51 to 62 (day 53 note: sensitivity reads the film board's page and maker's words first; no retelling or imitating an Abenaki story). These all agree.
- Web, nfb.ca/film/sigwan_en: director Alanis Obomsawin. The year is 2005 (nfb_version_year). Duration is PT12M (778 s). The age line is "Ages 8 and up". The description says the girl "is comforted and counselled by the animals of the forest" and calls the film a "parable of acceptance", with nothing about the ending. So the fixed summary and the "watch it through" step are supported.
- Web: Obomsawin (Abenaki, born 1932) is living. The search found 2026 festival listings, the 2025 MoMA retrospective on NFB Media Space, and no death report.
- Cendrillon line unchanged. Sensitive ground still has look and listen only, no retelling or imitation, and sensitivity reading the NFB page and Obomsawin's words first.
Fixed and re-checked: none. unitplan.py check: 0 failures (PASS docs/courses/media-arts-grades-3-to-5/s04.md).

<!-- read-hashes {"unit:media-arts-grades-3-to-5:4": {"docs/courses/media-arts-grades-3-to-5/s04.md": "a8a085b51a7f92a2"}} -->
