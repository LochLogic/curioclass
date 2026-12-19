STATUS: PASS
Line: unit english-language-development-grades-k-to-2 08

Read cold: docs/courses/english-language-development-grades-k-to-2/s08.md in full with its plan_facts output, against the frame (unit 8 row, carried story map, cross-subject lines 330 to 333, course-level checks), the scope and sequence (unit 8 section, course-level checks, shorter path), days.csv rows 185 to 206 (and 246, 247, 258, 259, 296, 297, 457 to 461 for the claimed handoffs), the progression rows g1-si-narrate, g1-la-narrate, k-si-narrate, k-la-narrate, g2-si-narrate, g2-la-narrate, the ELD APPROACH unit fields, DEFAULTS.md, the lens and the WIDA words file. The day list matches days.csv word for word (checked by script). Header counts, codes, assessed days, retrieval day, seams, course-level checks, withdrawal by entry point and sensitivity controls agree with the layers above. Timing fits: visit 10+50+10+25+25 s = 2 min, ten visits 20 min; 203: 1+5+1+20+3 = 30; 204: 7+1+20+2 = 30; 205: 3+20+5+2 = 30; 206: 3+4x6+3 = 30; 20-minute path 5+8+5+8+4 = 30 visits, each day 20. Host text facts (Kofi and Gran in the shed; the Water's warning and the repeated "yes" in the sky tale; Dayrell tale XVI, ebook 34655; Townsend 1867, ebook 21) check out against the files. One FIRM found: the spoken stem of item 5 was ungrammatical English, a wrong model in an ELD item. Fixed. Verdict as found: FAIL on one FIRM; after the fix PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:64 | FIRM | wrong content | Item 5 stem "Tell me what we saw me do with the paper." is ungrammatical English, read aloud to English learners as the model stem. | "Tell me what you saw me do with the paper." (done) |
| s08.md:62 | SOFT | error letter | "A repeated moral alone lacks support (C)": C is "a lesson the events do not support", but the fable's moral is supported; the fault is the missing link to an event. Same respond group (closings), so no misrouting. | Optional: give a missing event link its own letter or say "lacks a linked event (C remedy)". |
| s08.md:58 | SOFT | wording | "On both days offer a neutral reread" while talk visits run on three days (203 to 205). | "On each day". |
| s08.md:58 | SOFT | feasibility | Item 2 dictation relies on "prebooked concurrent access scribes"; with one teacher this may not exist. | Name the fallback (marks or picture pieces) as the default. |
| s08.md:98 | SOFT | time | 50 seconds for a full item 3 retell (who, where, three events, lesson) is tight at levels 5 and 6 (sample about 60 words). | Optionally 60 s retell, 15 s item 6 turn. |
| s08.md:106 | SOFT | time | 20-minute path on 202: 5 minutes covers two readings, items 1 and 2 and the paper demonstration with no reread reserve (30-minute path gives 6). Fits without the reserve. | Optionally note the reread moves to the start of 203. |
| s08.md:63 | SOFT | stem | Items 3 and 4 each pack several asks into one stem (DEFAULTS "Stems are spoken"); acceptable as one retell or story task. | none needed |
| s08.md:171-182 | SOFT | APPROACH field 10 | Sources do not say what, if anything, is from memory. | Add "Nothing here is from memory." if true. |

Counts: 1 FIRM, 7 SOFT.

For the layer above:
- days.csv day 203: codes list only LA Narrate (Interpretive; Expressive) and skills g1-la-narrate, but its note sends the next day's check talk task (which includes the SI items 5 and 6) to about ten students that day and its goal tells a class event. Suggested change: add `~WIDA.ELD-SI.K-3.Narrate` to day 203 codes and `g1-si-narrate` to its skills. The plan follows the note, so this is not a fault in s08.md.

For the layers below:
- The ELA host text g1-u2-03 lists its first whole reading on ELA day 35, a day after ELD's 194 (grade 1 day 34); s08.md already says to read the whole tale first if not yet heard. The section plan should keep that line.
- unitplan.py: u08-1.md PASS (layer below, not read).

Late leans:
- g1-la-narrate leans on ela:e1-narrative (ELA week 13, after the unit): (d) stands. The unit says it models the short story itself ahead of ELA ("We model the oral recount and short story ourselves ahead of e1-describe-present and e1-narrative"), and the full writing process stays in ELA.
- g1-si-narrate leans on ela:e1-describe-present (ELA week 11, after the unit): (d) stands. The oral recount is modeled in the ELD period, and unit 7 already modeled describing aloud (frame line 331).
- g1-la-narrate overlap-lean on ela:e1-retell-lesson (ELA week 8, during the unit): (d) stands. Day 194 reads the whole tale first if ELA has not yet read it.

Checked:
- Day list against days.csv by script: no differences.
- Kinds count 8/5/6/2/1; codes and items per day; assessed days 204 and 205; respond 206; retrieval 186 in the first ten minutes (2+4+4).
- Entry-point frames and withdrawal against both progression rows and the day 199 and 202 notes.
- Handoffs: 246, 258, 259, 296, 297, 457, 459, 460 against days.csv.
- Items: one ask each, new fable and new class event, keys and wrong-answer letters, look-fors and two samples per level; taught before 203.
- Time for 203, 204, 205, 206, the 20-minute path and the visit.
- Host facts and sources (Kofi, sky tale, Picnic Plan, Dayrell, Townsend).
- APPROACH unit fields 1 to 10 present; family note in English and Spanish.
- Sensitivity: invented character always allowed, home language welcome, bear scene kept on the page, tale credited aloud.
- unitplan.py check.

Not checked: section plans, days, items.

The read found 1 FIRM. Fixed in the unit plan and re-checked:
1. s08.md line 64, item 5 stem: "Tell me what we saw me do with the paper." changed to "Tell me what you saw me do with the paper."

unitplan.py check: 0 failures on s08.md. Result after fixes: PASS.

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:8": {"docs/courses/english-language-development-grades-k-to-2/s08.md": "1207e9133cbf3905"}} -->
