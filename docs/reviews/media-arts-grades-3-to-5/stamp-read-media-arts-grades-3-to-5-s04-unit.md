STATUS: PASS
Line: unit media-arts-grades-3-to-5 4

Read cold `docs/courses/media-arts-grades-3-to-5/s04.md` (Unit 4: Our class screening, days 51 to 62) via `plan_facts.py` against `frame.md`, `scope-and-sequence.md`, `data/plans/media-arts-grades-3-to-5/days.csv`, `data/progressions/arts.csv` (`ma-g3-present`, `ma-g3-sources`, `ma-g2-present`, `ma-g2-sources`), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source pages for both studied works. As found, the plan had 5 FIRM faults (home-page URLs cited for Obomsawin's living status instead of an item/profile page, missing discipline word `role` from the frame's six-word list, misleading `Comes back` reference to the Year 3 year-end check, `Carried` not matching the frame's Models carried phrasing and describing kept cards as withdrawn rather than their prompt scaffolds, and day 57 omitted from the sound-level safety line along with the frame's flashlight/laser rule). All 5 FIRM faults were fixed in `s04.md`, word count trimmed to fit the 1600-word cap, and `unitplan.py check` passed with 0 failures on `s04.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s04.md:16,124 | FIRM | source | Cited bare home pages (`momaps1.org`, `canada.ca`) to verify Alanis Obomsawin's living status; Settled rule forbids home pages where the frame asks the plan to record a checked page. | Fixed: cited the live NFB filmmaker profile `https://www.nfb.ca/directors/alanis-obomsawin/` (200 OK, active profile, no death report) alongside `https://www.nfb.ca/film/sigwan/` and the 2025 MoMA PS1 retrospective. |
| s04.md:19 | FIRM | alignment | Dropped `role` from the Discipline words list; `frame.md` Unit 4 and `arts.csv` (`ma-g3-present`) name six words (`blend, form, share, role, source, popular media`). | Fixed: added `**role** (badge card: "My role is ___.")` to the Discipline words line. |
| s04.md:23 | FIRM | alignment | `Carried` omitted the frame's Models carried descriptions and stated that the kept `screening-plan` and `source-log` cards are withdrawn on day 59 (when day 59 finishes both kept cards for day 61 scoring). | Fixed: aligned `Carried` to the frame's Models carried descriptions (`screening-plan` and `source-log`), clarified that prompt scaffolds are withdrawn day 59 while the step card is withdrawn day 59, and listed `media-ethics-check`, `production-roles`, and `critique-protocol` continuing as review. |
| s04.md:28 | FIRM | alignment | `Comes back` listed `Year 3 year-end check (day 63; Unit 4 is assessed days 60 and 61)`, contradicting `frame.md` and `scope-and-sequence.md` which exclude Unit 4 from day 63. | Fixed: stated explicitly that Unit 4 is not sampled on the Year 3 year-end check (day 63; assessed days 60 and 61) and returns in Year 4 unit 8 (day 114, `ma-g4-present`, `ma-g4-sources`). |
| s04.md:114 | FIRM | safety | Safe-use sound-level/found-object clause omitted day 57 (whose `days.csv` note explicitly sets sound level in the screening corner), and omitted the frame's flashlight/laser rule for screening-corner lighting. | Fixed: updated the sound/found-object clause to `days 52, 56 to 60, 62` and added the frame's flashlight and laser-pointer rule (`days 57 to 60, 62`). |
| s04.md:15,124 | SOFT | source | Wikimedia Commons `File:Cinderella_(1899_film).webm` reports `Public domain` (`pd`, 5 min 41 s) rather than a `PD-old` template tag. | Updated to `Public domain` while editing lines 15 and 124. |
| s04.md:62 | SOFT | assessment | `MA:Pr6.1.3b` talk item maps error letters E (missing audience result) and F (missing improvement) without a separate letter for omitting the screening experience description (covered in the Not yet sample). | Optional for section writer: keep as-is or note that a missing experience sentence is marked not yet under the look-for. |
| s04.md:75,109 | SOFT | timing | Day 60's 40-minute screening leaves 2 minutes slack (`5 + 24 + 5 + 4 = 38`) across six crews of five. | Section 4.1 should stage the next crew's frames while the current crew finishes. |

Counts: 5 FIRM, 3 SOFT.

For the layer above: none.
For the layers below: Section 4.1 should stage the next crew's frames during day 60 transitions to stay inside the 2-minute slack, and confirm that the chosen *Cendrillon* excerpts have no optical flicker or flashing before day 51.

Checked:
- Agreement of day span (51 to 62), section (4.1), day kinds, goals, codes, notes, and Day list with `days.csv`, `frame.md`, and `scope-and-sequence.md`.
- Progression rows `ma-g3-present`, `ma-g3-sources`, `ma-g2-present`, `ma-g2-sources` in `data/progressions/arts.csv` and all five NCAS words lines in `data/standards/ncas-performance-standards-words.txt`.
- Field 4 retrieval tasks (day 52 with 10-minute reteach; day 56 same-year warm-up) and Field 5 assessment items, error register A to I, scoring guide, two-level samples, unseen work rule, baseline look, portfolio piece, and 40-minute arithmetic for days 60, 61, and 62.
- Live URL checks: `https://archive.org/details/cendrillon-georges-melies-1899-film-muet` (200 OK, Public Domain Mark 1.0), `https://commons.wikimedia.org/wiki/File:Cinderella_(1899_film).webm` (200 OK, Public domain, 5 min 41 s), `https://www.nfb.ca/film/sigwan/` (200 OK, 12 min, 2005, Alanis Obomsawin, open and free), `https://www.nfb.ca/directors/alanis-obomsawin/` (200 OK, living status confirmed with web check showing no death report).
- Family note in English and Spanish (dates by work, no content note, consent and chosen name, students 18 or older, all five unclaimed ids), UTF-8, LF, no em dashes, US spelling, no company or product names.

Not checked: section plans, days, items.

The read found 5 FIRM. Fixed in the unit plan and re-checked:
1. Replaced bare home-page URLs (`momaps1.org`, `canada.ca`) on lines 16 and 124 with the checked NFB filmmaker profile `https://www.nfb.ca/directors/alanis-obomsawin/` (and updated Wikimedia license wording to `Public domain` on lines 15 and 124).
2. Added missing discipline word `role` to line 19 to match the frame's six words.
3. Aligned `Carried` on line 23 to the frame's Models carried descriptions and clarified prompt-scaffold withdrawal on day 59.
4. Clarified `Comes back` on line 28 so Unit 4 is explicitly not sampled on day 63.
5. Added day 57 to the sound-level/found-object safety rule and added the frame's flashlight/laser rule on line 114; trimmed redundant wording in fields 2, 3, and 8 to stay under the 1600-word cap.

unitplan.py check: 0 failures on s04.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-3-to-5:4": {"docs/courses/media-arts-grades-3-to-5/s04.md": "9dfd4be42e597f1a"}} -->
