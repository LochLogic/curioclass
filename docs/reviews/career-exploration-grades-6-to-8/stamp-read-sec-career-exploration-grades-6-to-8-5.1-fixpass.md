STATUS: PASS
Line: section career-exploration-grades-6-to-8 5.1

I read the section plan docs/courses/career-exploration-grades-6-to-8/u05-1.md in full and all 34 non-day pieces in courses/career-exploration-grades-6-to-8/u05-1/. I judged them against s05, the days.csv rows and exit items, DEFAULTS.md, ENGINES.md and the Codex report. I did not read the day files. The plan's part minutes add up to 45 on every day 59 to 68 (59: 5+8+6+15+6+5; 60: 5+6+6+10+5+3+5+5; 61: 6+8+8+5+9+5+4; 62: 5+5+5+12+5+4+9; 63: 5+7+7+15+6+5; 64: 5+8+8+13+6+5; 65: 5+4+2+14+4+8+8; 66: 5+3+5+4+7+7+9+5; 67: 5+13+17+5+5; 68: 5+15+10+5+10). They match the days.csv `opens_min` and `check_min` values and the s05 budgets. The plan's own figures check out: 30 tickets at 30 seconds is 15 minutes, the 60, 90 and 150 minute feedback totals, and 15 simultaneous pairs. I found seven FIRM faults, from Codex and from my own read, and fixed them in my own files. Two more Codex FIRMs held as SOFT or were rejected. Nothing FIRM remains.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| short.md:14-20, keys.md:22-26 | FIRM | other | Rendered with the repo's markdown, the numbered lists restart at 1. Cases 4 to 7 print as 1 to 4, and key Q3 prints as 2. The item ids are s05-Q4 to Q7, Q1 and Q3. | Replaced the list markers with bold `**Q4.**` to `**Q7.**` and `**Q1.**` and `**Q3.**`. Rendered and confirmed. |
| bar.md, crest.md, shelf.md, words.md | FIRM | content | Indented drawings go through `typed_lines()`, then the code-block escape. Every underscore prints as the literal text `&#95;`. The percent bars, crest and shelf strip widths no longer match the keys. | Each drawing is now a raw `<pre>` block with the indent removed, spacing kept and `>` escaped. Rendered and confirmed, with the shelf's 20-character rows and the 4-box and 5-box bars intact. |
| music.md:24,30; reflection.md:20; groups.md:38 | FIRM | content | `{sketch}` and `{small}` are only replaced on day pages, not in blank pieces, so they print as literal text. Music night gets no sketch boxes, and practice 8's two sketches need them. | Replaced with `<div class="sketch tall"></div>` (music x2, reflection) and `<div class="sketch"></div>` (groups). Other courses' pieces use the same markup. |
| readiness.md:14 | FIRM | content | Told students to "trace a job across to its pay" and box the place and year "above" it. On the u04-1 card, jobs are columns, Median pay is row 22 and Place and date is row 25, below it. | Now: "Find one job in the Job row. Follow its column down to Median pay. In that same column, box the place and year in the Place and date row." The fresh studio and district retries are kept. |
| finance.md, arts.md, industry.md, nurse.md, entry.md; u05-1.md line 125 | FIRM | content | The frame says every data sheet names the school year it was built for. s05 field 10 gives 2026 to 2027, but no sheet printed it. entry.md also claimed "Handbook, 2026", which no layer supports. | Added "Prepared for school year 2026 to 2027." to all four sheets, to the plan's sheet line and to entry.md. Reworded entry.md's credit to remove the unsupported edition year. May 2025 stays the wage date. |
| u05-1.md:237, mark.md | FIRM | other | s05 field 7 says hands up by item sets the short-item groups for 1 and 3. The plan had an optional help signal instead, so a child who missed an item and asked nothing was never counted. The marking strip also had no place for the child's own answers. | The private check now copies the child's answers to 1 and 3 onto the strip. After the key reveal, each child marks met or missed on the strip. Then, heads down and eyes closed, hands go up by item and the teacher counts and names no one. A help request is still allowed. The strips are collected and checked after class. mark.md now has Answer and Met or missed lines for items 1 and 3. This fits 5 minutes: reveal and marking about 2.5, two counts 1, collection 1.5. |
| shelf.md:12, u05-1.md:193 | FIRM | content | "Deliver before opening on Monday" never says when the library opens. The key says only Sunday works, but "Monday afternoon" could be before opening. A child who reasons that way is marked wrong. | The piece now says "The library opens Monday morning." The plan tells the teacher to say it. The key stands. |
| u05-1.md:261 | SOFT | timing | The seven-meeting E60 gets "the last three habit minutes" with no split. | Added "one to try on the parcel code, two to write". |
| u05-1.md:261 | SOFT | timing | The minutes taken for E62 and E64 repair on 63 could read as taken from the students' blocks. | Added that these are teacher small-group pulls inside the blocks and every other child keeps working the same minutes. |
| u05-1.md:98 | SOFT | other | Codex asked for the class-size rule to be stated. | Added "(more than a third)" beside "more than ten misses in 30". |
| record.md:7 | SOFT | other | P4 shows one cell by default, but item P4 has three look-fors. | Added `lookfors: P4=3` to the header. |
| family.md | SOFT | other | The family note was reworded from s05 field 9. | Restored s05's wording in both languages, with the 18-and-older sentence kept. |
| keys.md:18 | SOFT | other | "Day 60 retry, 10 afternoon frame orders..." was terse. | Reworded to "frames afternoon orders 10; area North district, year 2024". |
| u05-1.md:98,175,212,237 | SOFT | other | Teacher after-class load is not totaled (Codex). | Left as is. The per-task times come from s05 and are stated. A combined figure is for the lead's teacher-page work. |

Counts: 7 FIRM found and fixed, 0 FIRM remaining, 7 SOFT (6 fixed, 1 left; Codex's repair-specificity SOFT was not taken, see below).

Items whose printed task or key changed: none. The Q labels on short.md and keys.md are only the print numbering, and the stems and keys are unchanged.

Data fixes for the lead: none.

For the layer above:
- s05 field 5's folded budgets for days 62 and 63 leave no minutes for the E61 and E62 returns or for E62 and E64 repair. The plan runs them as small-group pulls inside independent blocks (see the table), so this is not a fault, but the budget does not show them.
- Codex says the DOL link in s05 line 150 did not open for it. I did not verify this. If it is dead, s05 could use the EEOC guidance already in sources.csv:128.
- Codex raised the 86-session habit interval (launch on 60, plan on 66). School days 100 to 110 are fixed in days.csv, so the interval holds on school days. Whether folding to seven meetings affects it is the scope-and-sequence owner's call. I made no change.
- Codex noted wrongs.csv:257 uses `x` for a payment-direction answer. I did not check it. It is a data question for the lead.

For the layers below:
- The day files were not read. Carry these into the day rewrite:
  - The day 67 marking sequence: copy answers, mark on the strip, then count hands with heads down.
  - Day 62 and day 63 timings as small-group pulls.
  - Day 64's "library opens Monday morning" line.
  - The Q8 reflection must stay the child's own private experience. Codex noted an invented-learner substitution in d067.
  - The Q-numbering is already in the plan and pieces.

Checked / not checked:
- Checked: every piece rendered through the repo's `build_piece` markdown path (`typed_lines`, `markdown`) before and after the fixes.
- Checked: the arithmetic of every plan part, the practice and key figures ($195/$125/$70, $232/$123/$109, $90/$24/$16/$50, $84/$57/$27, $11,300, 25% and 20%) and the pay figures against s05. The exit stems and samples against items.csv, days.csv `opens`, `holds` and `check_min`, and the Show/teacher-move wording. Dignity, one-adult and safety rules.
- Not checked: the BLS figures against the live handbook. Per the brief they are checked against s05 field 10 only, and they match. Day files. The wrongs.csv rows. Images.
- Not taken: Codex's repair-specificity SOFT, which is a taste point. Codex's fault 6 (the seven-meeting minutes reallocated) is rejected. The plan's 5+12 for day 62 equals s05's 17 for sorting and totals, and its 5+3 equals s05's 8 for the owner note, card and plan. Day 63's repairs are group pulls, not removed student time. I added a clarifying sentence only.
- One slip: I ran `git status` once while chaining a command. It was read-only and changed nothing.

The read found 7 FIRM. Fixed and re-checked:
1. Q numbering on short.md and keys.md.
2. The four diagrams as raw `<pre>`.
3. The sketch boxes on music.md, reflection.md and groups.md.
4. The readiness.md row and column directions.
5. The school year on the four data sheets and entry.md, plus the plan line.
6. The day 67 mark procedure and mark.md.
7. The library opening time in shelf.md and the plan.

Checks after fixes: daycheck 0 FAIL lines; dayshape triage shows no line naming 5.1 or its days. Clean.

<!-- read-hashes {"section:career-exploration-grades-6-to-8:5.1": {"courses/career-exploration-grades-6-to-8/u05-1/arts.md": "5591a0fe1cc2ce15", "courses/career-exploration-grades-6-to-8/u05-1/bar.md": "7bf87131a9301347", "courses/career-exploration-grades-6-to-8/u05-1/bike.md": "fb88f527dabf66b3", "courses/career-exploration-grades-6-to-8/u05-1/branch.md": "3e5d3765050320ef", "courses/career-exploration-grades-6-to-8/u05-1/coaching.md": "0c9b51920e34b682", "courses/career-exploration-grades-6-to-8/u05-1/crest.md": "a7ef1defbff98f59", "courses/career-exploration-grades-6-to-8/u05-1/entry.md": "63be85e87801d4e3", "courses/career-exploration-grades-6-to-8/u05-1/family.md": "b1da2c7de8b869f9", "courses/career-exploration-grades-6-to-8/u05-1/festival.md": "0bf43bc37e93a0ae", "courses/career-exploration-grades-6-to-8/u05-1/finance.md": "ad6fa9c1eab1fed2", "courses/career-exploration-grades-6-to-8/u05-1/folder.md": "ad9d2970fa57fda8", "courses/career-exploration-grades-6-to-8/u05-1/frame.md": "b69415b7a8543cec", "courses/career-exploration-grades-6-to-8/u05-1/groups.md": "711ccba16648c3b1", "courses/career-exploration-grades-6-to-8/u05-1/habit.md": "5e7dea5e294cc25d", "courses/career-exploration-grades-6-to-8/u05-1/industry.md": "2850d901cba53dfe", "courses/career-exploration-grades-6-to-8/u05-1/keys.md": "c2d3748c92ddabc1", "courses/career-exploration-grades-6-to-8/u05-1/map.md": "0a61f2202b3357a0", "courses/career-exploration-grades-6-to-8/u05-1/mark.md": "63bcc8e7f4d19a67", "courses/career-exploration-grades-6-to-8/u05-1/model.md": "730f1ba1fb07f432", "courses/career-exploration-grades-6-to-8/u05-1/music.md": "edf0e174694f34c0", "courses/career-exploration-grades-6-to-8/u05-1/nurse.md": "83e2914a22dc2775", "courses/career-exploration-grades-6-to-8/u05-1/opener.md": "2310f26e1aea7743", "courses/career-exploration-grades-6-to-8/u05-1/parcel.md": "cc33b34d4318d11c", "courses/career-exploration-grades-6-to-8/u05-1/pay.md": "07a6f04d68b1fee3", "courses/career-exploration-grades-6-to-8/u05-1/pickup.md": "549cf2d603e97180", "courses/career-exploration-grades-6-to-8/u05-1/plan.md": "b5e2bc620f7fc37e", "courses/career-exploration-grades-6-to-8/u05-1/readiness.md": "4e8ebe4df895e256", "courses/career-exploration-grades-6-to-8/u05-1/record.md": "9087cb510e98091c", "courses/career-exploration-grades-6-to-8/u05-1/reflection.md": "1c9f9fd810c6d812", "courses/career-exploration-grades-6-to-8/u05-1/shelf.md": "c68185da41156cbc", "courses/career-exploration-grades-6-to-8/u05-1/short.md": "1abc802ba584db5b", "courses/career-exploration-grades-6-to-8/u05-1/strips.md": "8eee67e326069f5e", "courses/career-exploration-grades-6-to-8/u05-1/ticket.md": "7c4009aa0a0ab244", "courses/career-exploration-grades-6-to-8/u05-1/words.md": "801db06289269f7a", "docs/courses/career-exploration-grades-6-to-8/u05-1.md": "04ca9c8fd8e4f3f8"}} -->
