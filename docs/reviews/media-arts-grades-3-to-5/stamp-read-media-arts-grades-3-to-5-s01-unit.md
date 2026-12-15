STATUS: PASS
Line: unit media-arts-grades-3-to-5 1

Cold contributor read of `docs/courses/media-arts-grades-3-to-5/s01.md` (Unit 1, days 1 to 14, grade 3 year of Media Arts, grades 3 to 5) against `frame.md`, `scope-and-sequence.md`, `data/plans/media-arts-grades-3-to-5/days.csv`, `data/progressions/arts.csv` (`ma-g3-read`, `ma-g3-society`, `ma-g2-read`, `ma-g2-society`), `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source checks. As found, the plan was well aligned with the layers above and passed `unitplan.py check`, but had 3 FIRM findings (misattribution of e-Museum item `101318`, missing safety rule clause and hallway day 11, and missing source location on the living maker "As of" line) and 4 SOFT notes. All 3 FIRM findings were fixed in `s01.md`, trimmed to stay under the 1600-word cap, re-read, and verified against `unitplan.py check` (0 failures on `s01.md`).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix | status |
|---|---|---|---|---|---|
| docs/courses/media-arts-grades-3-to-5/s01.md:15,116 | FIRM | fact | Tokyo National Museum e-Museum `101318` was cited alongside Volume 1 (*Kō-kan*) bathing and wrestling scenes as a rights source, but `101318` is a detached segment (TNM A-8, five animals in procession) whose entry gives Volume 1 provenance and Kōzan-ji context. | Clarify in lines 15 and 116 that the bathing and wrestling images come from the Wikimedia Commons PD-Japan scans of Volume 1 and that e-Museum `101318` is the detached Volume 1 segment page used for museum provenance context. | fixed |
| docs/courses/media-arts-grades-3-to-5/s01.md:106 | FIRM | safety | Field 8 omitted the frame's Unit 1 hazard clause "no capturing a person without their yes and, for a student, the family's yes" and omitted making day 11 (finishing school media-map frames) from the hallway safe-use day list. | Add the frame's full consent clause to days 2, 9, 11, 12, 13, 14 and include day 11 in the hallway safe-use list (days 9, 11, 12). | fixed |
| docs/courses/media-arts-grades-3-to-5/s01.md:16,116 | FIRM | source | The living-maker "As of" line for Gabriel Osorio stated what was found (June 2026 Annecy award for *Brave Cat*) without naming where it was checked, and Field 10 gave no source URL for that check. | Name `annecyfestival.com` in the "As of" line (line 16) and include `https://www.annecyfestival.com/` in Field 10 (line 116). | fixed |
| docs/courses/media-arts-grades-3-to-5/s01.md:19 | SOFT | words | Lists five discipline words (`parts`, `message`, `technique`, `audience`, `values`), meeting `APPROACH.md` (3 to 5), while `frame.md` lists six (`style` is also named in `MA:Re7.1.3b`). | Consider adding `style` with a card and frame when writing section 1.1. | open |
| docs/courses/media-arts-grades-3-to-5/s01.md:9 | SOFT | alignment | Supporting question "How do we use tools safely? (2, 9, 11, 12)" omits day 3, which also carries `MA:Cn11.1.3b` for adult-cut viewfinders. | Include day 3 in the supporting question list if edited later. | open |
| docs/courses/media-arts-grades-3-to-5/s01.md:101 | SOFT | clarity | Day 14 respond minutes are listed as `5 + 25 + 6 + 4` without labeling each block (set-up, second-try groups, portfolio revisit, clean-up). | Label each time block in section 1.1. | open |
| docs/courses/media-arts-grades-3-to-5/s01.md:22 | SOFT | carried | `critique-protocol` says "modeled day 10, carried 11" without noting that it stays on the card (not assessed on day 13) and returns in unit 2. | Note in section 1.1 that the critique card stays out on day 11 and returns in unit 2. | open |

Counts: 3 FIRM (3 fixed), 4 SOFT.

For the layer above:
- `docs/courses/media-arts-grades-3-to-5/frame.md` (Unit 1 row) and `data/plans/media-arts-grades-3-to-5/days.csv` (day 1 goal and note) describe the studied *Chōjū-giga* scenes as "racing and wrestling scenes". The opening public domain scene of Volume 1 (`File:Chouju_1st_scroll-01.jpg`) depicts animals bathing and swimming, and `File:Chouju_1st_scroll-05.jpg` depicts rabbit-and-frog wrestling. Suggest updating "racing" to "bathing" in `frame.md` and `days.csv` day 1 on the next lead pass so the layers align with the scroll's actual opening scene.

For the layers below:
- Section 1.1 (`u01-1.md`, not yet written) should label day 14's `5 + 25 + 6 + 4` blocks explicitly and ensure `style` is supported alongside the five discipline words taught in depth.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv`, `data/progressions/arts.csv`, and `ncas-performance-standards-words.txt` (day span, kinds, goals, codes, seams, models carried, readiness/retrieval, course-level checks, showing, safety and sensitivity).
- Making arc, step-card withdrawal before assessment, assessment items and error register (A through I), look-fors and two-level samples, day 12/13/14 minute budgets, family note (English and Spanish, 18+ rule, unclaimed ids).
- Live web checks on Wikimedia Commons (`File:Chouju_1st_scroll-01.jpg`, `File:Chouju_1st_scroll-05.jpg`), e-Museum `101318`, Punkrobot (*Historia de un oso*), and Annecy 2026 (*Brave Cat*, Gabriel Osorio living status).
- Formatting: UTF-8, LF line endings, no em dashes, US spelling, "Curio Class" in full.

Not checked: section plans, days, items.

The read found 3 FIRM. Fixed in the unit plan and re-checked:
1. Clarified in lines 15 and 116 that Volume 1 bathing and wrestling images are Wikimedia Commons PD-Japan scans and e-Museum `101318` is a detached Volume 1 segment used for provenance context.
2. Added the frame's full consent clause ("no capturing a person without their yes and, for a student, the family's yes") and making day 11 to the hallway safe-use rule in line 106.
3. Named `annecyfestival.com` in Gabriel Osorio's "As of December 2026" line (line 16) and added `https://www.annecyfestival.com/` to Field 10 (line 116), trimming redundant wording in lines 10, 11, 105, 117, and 118 to stay under the 1600-word cap.

unitplan.py check: 0 failures on s01.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-3-to-5:1": {"docs/courses/media-arts-grades-3-to-5/s01.md": "325813a256284506"}} -->
