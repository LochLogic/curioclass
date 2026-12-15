STATUS: PASS
Line: unit media-arts-grades-3-to-5 3

Cold contributor read of `docs/courses/media-arts-grades-3-to-5/s03.md` (Unit 3: Order and stress, days 35 to 50) against `data/progressions/arts.csv` (`ma-g3-make`, `ma-g3-judge`, and assumed grade 2 rows `ma-g2-make`, `ma-g2-judge` plus same-year `ma-g3-craft`), `docs/courses/media-arts-grades-3-to-5/frame.md`, `docs/courses/media-arts-grades-3-to-5/scope-and-sequence.md`, `data/plans/media-arts-grades-3-to-5/days.csv`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live item pages for all three works studied. The read found 4 FIRM findings (an unsupported title and holding institution on Marey's work against the linked Wikimedia Commons page, a contradiction in the Carried withdrawal schedule against `days.csv` day 46, incomplete day lists on safety rules for playback/sound/supplies omitting check and practice days, and a day 48 time-budget ambiguity) plus 3 SOFT notes. All 4 FIRM findings (and 1 one-line SOFT polish on Eriyat's "As of" source) were fixed in `s03.md`, re-read, and verified with `unitplan.py check` (0 failures on `s03.md`).

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix | status |
|---|---|---|---|---|---|
| `docs/courses/media-arts-grades-3-to-5/s03.md:15,124` (and echoes on lines 8, 10, 72, 78, 118, 120) | FIRM | fact / source | Cited Marey's work as *Vol de pélican* at La Cinémathèque française, but the linked Wikimedia Commons page (`File:Marey_-_birds.jpg`) neither gives that title nor names La Cinémathèque française (it describes a flying pelican chronophotograph, circa 1882, `PD-old-100`). | Updated all references to match the checked Wikimedia Commons item page (`flying pelican chronophotograph`, circa 1882, `File:Marey_-_birds.jpg`, `PD-old-100`). | fixed |
| `docs/courses/media-arts-grades-3-to-5/s03.md:23` | FIRM | contradiction with layer above | Stated `critique-protocol` is withdrawn on day 46 (from memory 46 to 48) and `revision-log` is withdrawn on day 45, contradicting `days.csv` day 46 ("pairs apply the criteria card to two shared pieces") and day 45 (students write the "after" line on the revision log). | Changed `critique-protocol` to carried 40 to 46, withdrawn 47 (from memory 48; returns unscored day 50), and clarified `revision-log` prompts are withdrawn 45 while students write the "after" line from memory. | fixed |
| `docs/courses/media-arts-grades-3-to-5/s03.md:114` | FIRM | safety / Settled list | Safe-use day lists for headphones/loud sound and found-object sound makers omitted days 46, 47, and 48 (criteria practice on shared pieces with sound cues, check day 47 confirming/recording kept pieces, check day 48 teacher-table playback); non-toxic supplies / hand-washing omitted drawing and check days 36, 37, 42, and 47. | Expanded headphones/loud sound to days 38, 39, 41, 43 to 50, found-object sound makers to days 39, 41, 43 to 50, and non-toxic supplies / hand-washing to days 36, 37, 39, 41 to 45, 47, 49, 50. | fixed |
| `docs/courses/media-arts-grades-3-to-5/s03.md:72` | FIRM | time arithmetic | Day 48 timing implied the 5-minute self-check sat inside the 18-minute talk-group window (4 + 18 + 3 + 10 = 35), conflicting with line 109 and `days.csv` day 48 (4 + 18 + 5 + 3 + 10 = 40). | Reworded day 48 timing in field 5 to match `days.csv` and field 7 explicitly (`set-up 4`, `18` at table while waiting students work on a quiet drawing card, `self-check 5`, `clean-up 3`, `slack 10` = 40). | fixed |
| `docs/courses/media-arts-grades-3-to-5/s03.md:17` | SOFT | living maker line | Eriyat's "As of December 2026" line named festivals and *Where Were We?* (2026) without naming the checked URLs (`studioeeksaurus.com/work/desi-oon/`, `animafest.hr`). | Added both checked domains to the "As of" line while editing line 17. | fixed |
| `docs/courses/media-arts-grades-3-to-5/s03.md:20` | SOFT | vocabulary alignment | Discipline words lists 5 words (`order`, `movement`, `stress`, `setting`, `criteria`), whereas the frame's Words list names 6 (`order`, `movement`, `force`, `stress`, `effect`, `criteria`); `force` and `effect` are still taught in Parts and Technique. | Keep `force` and `effect` visible on section 3.1's vocabulary and step cards. | open (SOFT) |
| `docs/courses/media-arts-grades-3-to-5/s03.md:114` | SOFT | safety | Blunt-tip scissors list covers days 36, 37, 41 to 45, 49; if section 3.1's day 39 stress demo has students cut a close-up card, include day 39 in section 3.1's safety list. | Note for section 3.1 writer. | open (SOFT) |

Counts: 4 FIRM (all fixed), 3 SOFT (1 fixed, 2 open).

For the layer above: none. (Section 3.1 spans 16 course days in `days.csv`, days 35 to 50, which is unchanged from the green scope and sequence.)
For the layers below: none (no `u03-*.md` section plans exist yet; note the two open SOFT items above for section 3.1).

Checked:
- Agreement with progression (`ma-g3-make`, `ma-g3-judge`, `ma-g2-make`, `ma-g2-judge`, `ma-g3-craft`), frame, scope and sequence, and `days.csv` (day span 35 to 50, kinds, goals, codes, retrieval days 36 and 41, check days 47 and 48, respond day 49, showing day 50, word-for-word Day list).
- Live item pages for all three works: `https://commons.wikimedia.org/wiki/File:Marey_-_birds.jpg` (`PD-old-100`, circa 1882), `https://www.zaramella.com.ar/shorts` and `https://www.zaramella.com.ar/bio` (*Luminaris* 2011; living/active 2026), `https://studioeeksaurus.com/work/desi-oon/` (*Desi Oon* 2025, 6-minute Deccani-wool stop-motion for Centre for Pastoralism, tribute to Balumama; living/active 2026).
- Assessment coverage, error-letter mapping (A to H), scoring guide, two-level samples, unseen work separation, accommodations, and 40-minute session arithmetic (days 47, 48, 49, 50, plus 8-minute once-a-week written item note).
- Safety rules, sensitive ground (Balumama look-and-listen-only rule, permission-to-share critique, health's steps), family note (English and Spanish, 18+ rule, unclaimed ids), and word cap (under 1600 words outside fields 4, 5, 6 and day list).

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:
1. Updated Marey's work references (lines 8, 10, 15, 72, 78, 118, 120, 124) to match the checked Wikimedia Commons page (`File:Marey_-_birds.jpg`).
2. Aligned `Carried` withdrawal days (line 23) with `days.csv` days 45 and 46.
3. Expanded safe-use day lists (line 114) to cover all playback, sound-maker, check, and hands-on days.
4. Aligned day 48's 40-minute arithmetic in field 5 (line 72) with `days.csv` and field 7, and added checked URLs to Eriyat's "As of" line (line 17).
5. Replaced UK spelling "Centre" with US spelling "center" in lines 17 and 125 (`an Indian pastoralism center`, `the pastoralism center's page`) so `lint` passes with 0 UK spelling findings.
`unitplan.py check`: 0 failures on `s03.md`. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-3-to-5:3": {"docs/courses/media-arts-grades-3-to-5/s03.md": "f72fe9f1fe2c6804"}} -->
