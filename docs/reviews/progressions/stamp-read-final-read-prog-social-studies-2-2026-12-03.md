STATUS: PASS
Line: prog social-studies 2
Reader: Claude final read (lead), 2026-12-03, under the "layers align up" rubric (PR 436).

Read: data/progressions/social-studies.csv, the 18 grade 2 rows in full, with the grade 1 rows they grow from and the grade 3 rows that receive them; the C3 K-2 indicators; `progression.py check social-studies` (0 failures); the latest Codex read v46 and the fixes merged since (PR 399).

Verdict: All 18 grade 2 skills have one owning unit, and the incoming and outgoing links resolve both ways. The row-level FIRM items in v46 are fixed on main: ss2-nation-of-immigrants no longer claims families came "from every continent, by choice", ss2-climate-regions separates low equatorial places from high mountains and defines weather and climate by time span, ss2-trade-world adds a service bought from abroad (D2.Eco.14.K-2), and the grade 3 receiver now says grade 2 maintains opportunity cost. The rows sit at grade 2 depth.

Earlier findings: v46 listed 16 FIRM. Four were row text and are fixed. Twelve are course items, below; most are source and key faults in units 1, 4, 5 and 7.

| file:line | skill_id | FIRM or SOFT | kind | what is wrong | the exact fix | ripple |

For the lower layers:
- docs/courses/social-studies-grade-2/s05.md:57, :65-66 | item 7: an invented dock worker cannot confirm Mary Antin's arrival as a second witness.
- docs/courses/social-studies-grade-2/s05.md:51, :63 | Antin A gives a reason for going; it cannot show whether the family was free to stay.
- docs/courses/social-studies-grade-2/s05.md:55, :68, :77, items.csv:602-603 | day 70 key says Tao; the packet names Koon T. Lau.
- docs/courses/social-studies-grade-2/s07.md:54, :65, :130, frame.md:50 | D4.3.K-2 allows print, speech or digital; a child with no device must not be scored "unseen".
- docs/courses/social-studies-grade-2/s07.md:62, :51, items.csv:805 | error G lists reading a symbol against the key, which the task asks for.
- docs/courses/social-studies-grade-2/s07.md:56, :58, items.csv:811 | Postcard P is invented; do not treat its sender as a real source maker.
- docs/courses/social-studies-grade-2/s06.md:46, :50, u06-1.md | the school interview route cannot give every child their own question and follow-up in groups of six.
- docs/courses/social-studies-grade-2/scope-and-sequence.md:22, days.csv:16, :29, :45, :47, :57, :95, :96 | the short route promises 30-minute assessments that run 32 to 36 minutes. Owner call on keeping the 30-minute promise.
- docs/courses/social-studies-grade-2/s01.md:64-65 | the row joins the picture graph and the map to answer one question; the unit scores them apart.
- docs/courses/social-studies-grade-2/s01.md:66, :69, :77 | a publisher's address does not prove where a map was drawn.
- data/plans/social-studies-grade-2/items.csv:447 | the treaty item does not show a reason people trade; it cannot carry whole D2.Eco.14.K-2.
- docs/courses/social-studies-grade-2/s04.md:52, :65, :74, u04-2.md:126 | the map spec and look-for name a plateau; the item asks for the Kalahari.

Counts: FIRM 0. SOFT 0. Lower-layer items 12.

<!-- read-hashes {"prog:social-studies:2": {"data/progressions/social-studies.csv#2": "c3c6a08e4d148457"}} -->
