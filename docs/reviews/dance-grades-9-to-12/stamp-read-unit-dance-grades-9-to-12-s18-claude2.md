STATUS: PASS
Line: unit dance-grades-9-to-12 18

Fix pass 2 on s18. The FIRM from the final read was 25 scored led-rehearsal turns on days the data called practice. The plan's rota stands: five leaders' 5-minute turns on each of days 587, 589, 591, 593 and 595, and the last five on day 596. The plan uses exactly those days (goal map rows 587 to 595 and the check line). Each of the five days now carries a days.csv note naming the turns, with marks closing on day 596. Re-read as contributor: field 2 and field 10 cited the Pina Bausch Foundation home page as checked, with "direct page needs browser check", and the safety guides as checked though they were not opened. Both are FIRM under this pass's source rule. I opened pinabausch.org/work/cafe: premiere 05/20/1978, Opernhaus Wuppertal, set and costumes Rolf Borzik, music Henry Purcell. Wikipedia Pina Bausch gives 1940 to 2009. Wikipedia Café Müller supports the chairs, tables and closed eyes. Those three pages are now cited, and the safety guides are marked not read. I also took the final read's one-adult SOFT: whose dancing is marked in the 90-second excerpt. Timing holds: 5 × 5 = 25 of the 28 teaching minutes on the rota days; day 596 runs 3 + 7 + 25 + 7 + 3 = 45.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s18.md:60, :94 | FIRM | data-agreement | 25 scored turns on days 587 to 595, which days.csv treats as practice | notes on days 587, 589, 591, 593 and 595 (done) |
| s18.md:20, :164 | FIRM | source | home page marked checked; safety guides marked checked but not opened | work page, Wikipedia Bausch and Café Müller cited; safety marked not read (done) |
| s18.md:94 | SOFT | one-adult | whose dancing is marked in the excerpt was not said | each student in their own excerpt; a directing-only student names a peer excerpt (done) |
| s18.md:51, :154 | SOFT | other or safety | the final read's SOFTs: second retrieval row, venue check for day 603 | left |

Counts: 2 FIRM, 3 SOFT.

The read found 2 FIRM (1 from the final read, 1 found on re-read). Fixed and re-checked:
1. data/plans/dance-grades-9-to-12/days.csv days 587, 589, 591, 593 and 595 `note` (were empty): "Five leaders' 5-minute led turns watched live for the day 596 checkpoint look-for (DA:Pr6.1.IIIa); marks close on day 596."
2. docs/courses/dance-grades-9-to-12/s18.md:182, :184, :186, :188, :190: day-list rows match the new notes.
3. s18.md:20: the Rights clause now points to field 10 (the "home page, browser check" wording is gone).
4. s18.md:94: marking line for Pr4.1.IIIa and Pr5.1.IIIa added to the showing check.
5. s18.md:164: Sources: pinabausch.org/work/cafe, Wikipedia Café Müller, Wikipedia Pina Bausch (all opened). Safety guides not yet read.
6. s18.md:166: "Not seen" no longer lists the foundation page.

Checks after fixes:
- unitplan.py check: PASS for s18.
- days.csv re-read: the five rows changed in their notes only. Day 596's note is unchanged (the optional addition was not made).

<!-- read-hashes {"unit:dance-grades-9-to-12:18": {"docs/courses/dance-grades-9-to-12/s18.md": "550698c60028c339"}} -->
