STATUS: PASS
Line: unit media-arts-grades-3-to-5 5

Cold contributor read of `docs/courses/media-arts-grades-3-to-5/s05.md` (Unit 5: Real or made?, days 65 to 78, grade 4) against `data/progressions/arts.csv` (`ma-g4-read`, `ma-g4-society`, `ma-g3-read`, `ma-g3-society`), `docs/courses/media-arts-grades-3-to-5/frame.md`, `scope-and-sequence.md`, `data/plans/media-arts-grades-3-to-5/days.csv`, `data/standards/ncas-performance-standards-words.txt`, `docs/courses/arts/APPROACH.md`, `docs/agents/lenses/arts.md`, and live source pages for Chomón's *El hotel eléctrico* (1908) and Aïda Muluneh's *The Departure* (2016) and *All in One* (2016). As found, the plan had 6 FIRM faults (wrong Wikimedia Commons license tag, an active company name in the plan body, "fair use" instead of "fair play" in the ethics discipline-word frame, `speed` and `music cue` listed as options on a printed unseen still in the talk item, an unverified MoMA work URL, and two hands-on days missing from two safe-use lines) and 4 SOFT notes. All 6 FIRM faults were fixed in `s05.md`, re-checked, and `unitplan.py check` passed with 0 failures on `s05.md`.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s05.md:15,115 | FIRM | fact / rights | Cites `PD-old-auto-expired` for Wikimedia Commons `File:L%27Hotel_%C3%A9lectrique_(1908).webm`, but the live Commons page carries `PD-old-95-expired`. | Changed `PD-old-auto-expired` to `PD-old-95-expired` on lines 15 and 115 (fixed). |
| s05.md:15 | FIRM | house rule | Names `Pathé Frères` (an active film company) in the plan body; `frame.md` deliberately writes "a French studio". | Replaced `Pathé Frères` with `a French studio` (fixed). |
| s05.md:19 | FIRM | content | Discipline word `ethics` uses `"Fair use means ___."`, conflating copyright fair use (which `ma-g4-society` says is explained, not relied on) with `MA:Cn11.1.4b` fair play. | Changed `"Fair use means ___."` to `"Fair play means ___."` (fixed). |
| s05.md:52 | FIRM | check item | `MA:Re7.1.4b` talk item asks students to name `(angle, light, color, speed, or music cue)` on a printed unseen still, which cannot show speed or music. | Changed `(angle, light, color, speed, or music cue)` to `(angle, light, color, or staging)` (fixed). |
| s05.md:105 | FIRM | safety | Capture-consent rule and hand-washing after found objects omitted days 67 and 68 when students handle viewfinders, optional shared devices, and desk props. | Added days 67 and 68 (`66 to 68, 72, 74 to 78` and `67, 68, 72, 74 to 76, 78`) (fixed). |
| s05.md:115,117 | FIRM | sources | Lists `https://www.moma.org/collection/works/207435` (403), which does not match an indexed MoMA record for Muluneh; the artist's own page is already open and verified. | Removed the unverified `works/207435` URL and noted that MoMA returns 403 while `https://aidamuluneh.com/the-world-is-9/` is opened and verified (fixed). |
| s05.md:11 | SOFT | wording | Teaching moves lists self-check inside "(72 to 76)", while self-check runs on day 77. | Keep in mind for the section plan: self-check is on day 77. |
| s05.md:16 | SOFT | precision | Describes *The Departure* and *All in One* together as "staged studio photographs"; *The Departure* was shot on location at Leghar train station in Addis Ababa. | When writing the day 70 work card, call them staged photographs and note Leghar train station for *The Departure*. |
| s05.md:73,93 | SOFT | style | Uses slash shorthand `front/side` (line 73) and `fair/unfair` (line 93). | Spell out "front and side" and "fair or unfair" in the section plan and day pages. |
| s05.md:100 | SOFT | clarity | Day 78's `4 + 26 + 6 + 4` does not label the four segments (set-up, group retries, portfolio revisit, clean-up). | Label the four segments explicitly in the section 5.1 plan. |

Counts: 6 FIRM, 4 SOFT.

For the layer above: none.
For the layers below: none.

Checked:
- Agreement with `frame.md`, `scope-and-sequence.md`, `days.csv` (14 rows, Day list table matches word for word), `data/progressions/arts.csv` (`ma-g4-read`, `ma-g4-society`, `ma-g3-read`, `ma-g3-society`), and `data/standards/ncas-performance-standards-words.txt`.
- Making arc, technique progression (angle and light), carried models and step-card withdrawal before the check, and showing on day 76 (40 minutes: 5 + 20 + 7 + 4 + 4; family yes and chosen name).
- Field 4 retrieval on day 66 (no readiness check; matches `days.csv` `retrieves` and skeleton last-use day 64).
- Field 5 end-of-unit assessment items (all 4 owned ids covered, unseen works distinct from studied works, scored work revised before scoring, 40-minute check arithmetic 4 + 10 + 18 + 3 + 5 slack with concurrent 5-minute self-check, look-fors, two-level samples, Goal map, error letters A to H).
- Live spot-check of `commons.wikimedia.org/wiki/File:L%27Hotel_%C3%A9lectrique_(1908).webm` (`PD-old-95-expired`), `archive.org/details/ElHotelElectrico` (`CC0`, 9:31), `aidamuluneh.com/the-world-is-9/` (*The Departure* and *All in One* present), and `aidamuluneh.com/exhibitions/` (2026 solo shows *This Bloom I Borrow* and *A Real Fiction*).
- Field 8 safe-use rules copied from `frame.md` with full day coverage, Field 9 English and Spanish family notes (content note, family yes, 18+ rule, unclaimed ids), UTF-8/LF, no em dashes, US spelling.

Not checked: section plans, days, items.

The read found 6 FIRM. Fixed in the unit plan and re-checked:
1. Updated `PD-old-auto-expired` to `PD-old-95-expired` on lines 15 and 115.
2. Replaced company name `Pathé Frères` with `a French studio` on line 15.
3. Changed `"Fair use means ___."` to `"Fair play means ___."` on line 19.
4. Changed `(angle, light, color, speed, or music cue)` to `(angle, light, color, or staging)` on line 52.
5. Added days 67 and 68 to capture-consent and hand-washing safe-use lines on line 105.
6. Removed the unverified `moma.org/collection/works/207435` URL on line 115 and tightened the note on line 117 to keep the plan under the 1600-word cap.

unitplan.py check: 0 failures on s05.md. Result after fixes: PASS.

<!-- read-hashes {"unit:media-arts-grades-3-to-5:5": {"docs/courses/media-arts-grades-3-to-5/s05.md": "e6a8dd604a4d4df6"}} -->
