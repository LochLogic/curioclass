STATUS: FAIL
Line: scope media-arts-grades-6-to-8 (trusted final read, align up)

I read scope-and-sequence.md and all 192 rows of days.csv against the green frame, frames.csv, the 24 grade 6 to 8 media arts progression rows, the arts lens, STANDARD and APPROACH. Structure, ids, day counts, checks, timing and the ladder all align up. One wrong fact about a studied work (day 102, Ray's Two) fails the read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
| --- | --- | --- | --- | --- |
| data/plans/media-arts-grades-6-to-8/days.csv:103 (day 102 goal) | FIRM | wrong fact about a work; contradicts frame | The goal says Ray's Two is "a wordless film of two boys at two windows". Only the rich boy watches from a window. The poor boy plays outside his hut in the slum (Wikipedia, Two (1964 film); frame unit 7: "a rich boy at his window and a poor boy playing outside in the slum below"). | Replace "a wordless film of two boys at two windows, told in picture and sound only" with "a wordless film of a rich boy at his window and a poor boy playing outside in the slum below, told in picture and sound only" |
| docs/courses/media-arts-grades-6-to-8/scope-and-sequence.md:403 | SOFT | internal inconsistency | "each mid-year check draws from the unit that ended about five weeks earlier". Unit 1 ends in week 7 and the check is in week 17, about ten weeks, as line 396 says. | Change "about five weeks earlier" to "about ten weeks earlier" |
| data/plans/media-arts-grades-6-to-8/days.csv:52 (day 51 note) | SOFT | APPROACH "Content notes to families" | Bey's Birmingham Project is about children killed in a bombing. APPROACH asks for a content note to families when a studied work's subject is a killing, even when only described. No day or scope line names one. | Add to the day 51 note: "content note to families before this day (APPROACH, Sensitive ground)" |
| data/plans/media-arts-grades-6-to-8/days.csv:80 (day 79 note) | SOFT | APPROACH "Content notes to families" | La Jetée's ending is a man shot dead. The ending is told in one sentence, but no content note to families is named. | Add "content note to families (the ending is a killing)" to the day 79 note |
| data/plans/media-arts-grades-6-to-8/days.csv:19 (day 18 note) | SOFT | cross-course reference | "returns from grades 3 and 4 (... days 80 and 146, stop-motion)": 3 to 5 day 146 is in its grade 5 year (days 129 to 192), not grade 4. | Change "returns from grades 3 and 4" to "returns from grades 3 to 5" |
| docs/courses/media-arts-grades-6-to-8/scope-and-sequence.md:432 | SOFT | once-a-week path against frame | For unit 12, the scope moves the trial showing from session 2 to session 3 (sessions 184, 186, 187). The frame's six-session screening shape puts "a trial showing" in session 2. Session counts are unchanged and Pr6.1.8b's order is kept. | Move day 186 into session 2 and day 185 into session 3. Otherwise, note the difference under For the lead as a frame call. |
| data/plans/media-arts-grades-6-to-8/days.csv:139 (day 138 goal); scope:298 | SOFT | wording | The goal asks for a "three-line values card: for each of the other values (civic, environmental, community)". With the piece's own value excluded, only two values are left, so the card has two lines, not three. | Write "for each of the three values (civic, environmental, community), how one studied work shows it" |
| data/plans/media-arts-grades-6-to-8/days.csv:103 (day 102 goal); scope:249 | SOFT | unconfirmed place | "Calcutta in 1964": the sources checked give the setting as Bengal, not a named city. | Write "Bengal, India, in 1964" unless the unit plan confirms Calcutta at source |

Counts: 1 FIRM, 7 SOFT.

Checked:
- frames.csv row: 12 units, 192 days, 40 minutes, 2 a week, 96 weeks. Days.csv has 192 rows, units of 14/18/14/14 each year and 12 C rows. frame.py check: 0 failures. Unit days are 60 a year.
- Every unit's codes in days.csv are exactly its frame-owned ids (54 in all, each in its own grade year). The 24 progression rows' standards match the units. Course-level check codes match the frame's check table (Re7.a/b plus Cn11.b mid-year; Cr2 plus Re8 year-end).
- school_day equals ceil(2.5n) on every sampled row. Checks fall on school days 83/85 and 158/160 of each year (weeks 17 and 32). Unit week spans match. frame.py calendar shows no stagger issue. stale.py: 0 failures. check_safety: clean.
- Once-a-week path: 7/9/6/6 sessions. Mid-year check in week 17, respond in 18. Year-end check in week 31, respond in 32. No merge drops a critique, revision, check or respond.
- Timing: written check days 3+5+25+5=38. Screening days 5+25+5=35 (15 one-minute pieces plus turnover). Portfolio check days 38. Production look-fors are 10 students x 1.5 min = 15 min a session on days 26-28, 90-92 and 154-156. At most two written items on every check day.
- Ladder: every scored item is taught on an earlier day (for example Pr6.1.6b on review frame day 57, Pr6.1.7b on day 121, Pr6.1.8b on days 186-187, Re9 on days 40/103/167, Cn11.1.8b case cards on days 135-136). Nothing is scored on a day a technique is first shown, and nothing is assessed on a respond day.
- Cn10 own-life tasks (days 54, 118, 182) each carry the public or class option marked the same. Cn11 identity tasks (days 8 and 137) also carry it.
- Retrieval rows on day 2 of each unit match the progression's assumes. The fold-in days and the moved baseline looks match the scope table.
- Works and dates checked against the frame and from knowledge. Ray's Two was checked at source (Wikipedia). Hine's span (1908 to 1916) is a subset of the LoC collection's 1908 to 1924 and is left as is. Grade 3 to 5 day references (3, 4, 16, 80, 146) were checked against that course's days.csv.

Not checked:
- unit plans, sections and days pages (below; align up)
- museum holding pages for the described-and-linked works (no URL is given in scope or days.csv; the frame leaves this to the unit plans)

Sources: [Two (1964 film), Wikipedia](https://en.wikipedia.org/wiki/Two_(1964_film)); [LoC NCLC collection](https://www.loc.gov/collections/national-child-labor-committee/about-this-collection)

<!-- read-hashes {"ss:media-arts-grades-6-to-8": {"data/plans/media-arts-grades-6-to-8/days.csv": "34575d148b1a9c99", "docs/courses/media-arts-grades-6-to-8/scope-and-sequence.md": "a299b6038bc30fc7"}} -->
