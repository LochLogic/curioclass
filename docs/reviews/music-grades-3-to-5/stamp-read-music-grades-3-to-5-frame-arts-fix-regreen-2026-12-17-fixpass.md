STATUS: PASS
Line: delta frame:music-grades-3-to-5
RIPPLE: none

Three changes: the end-of-unit timetable now keeps each excerpt on a two-excerpt card to about 30 seconds; unit 6 now reads Ulali's singers' nations from a library or museum record, since the group has no page of its own; unit 11 now hears only Scene 4, "Clans", of Lowak Shoppala', with the candidate answered. The 6-minute written slot still holds. The scene facts check out on the web, but the source was wrong: the composer's page lists the scene titles and does not call any scene a stomp dance. That word comes from a published review of the album. I fixed the attribution here, in days.csv and in s11. No FIRM remains.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| frame.md:315 (candidate cell) | FIRM | "the composer's page shows a stomp dance in scenes 2 and 8": jerodtate.com/?p=2257 lists scene 2 and 8 as "Double Header" and scene 7 as "Hymn" but never says stomp dance; the review (icareifyoulisten.com, 2021) calls "Double Header" a traditional Chickasaw stomp dance | now "the composer's scene list and a review of the album show a stomp dance" |
| frame.md:315 (Works) | SOFT | "Clans" given as "(orchestra and narration)", but the review notes a vocal call over brass in its last tableau (Minko), and no source assigns forces to the scene | leave; the unit plan's sensitivity read can name the forces |
| frame.md:314 (unit 6 Works) | SOFT | the work is to be "linked to a library or museum record", but s06 links the work to Wikipedia and the NYU HIDVL record (a 1996 Ulali video, it does not name "Mahk Jchi") only for the nations | see lower layers |

Counts: 1 FIRM (fixed), 2 SOFT.
For the layer above: none
For the lower layers: s06 Sources could put the HIDVL library record first as the group's link (SOFT).
Checked:
- 6-minute slot: two excerpts of about 30 seconds, each played twice, is 2 minutes of listening, leaving about 4 minutes to write; the 39-minute total is unchanged.
- jerodtate.com/?p=2257: eight scenes; 2 "Double Header (vocables throughout)", 4 "Clans", 7 "Hymn", 8 "Double Header/Finale"; premiere November 21, 2009, Ada, Oklahoma.
- icareifyoulisten.com review: "Double Header" is a traditional Chickasaw stomp dance; the hymn is a re-orchestrated Choctaw Hymn 138; "Clans" is eight tableaus of the clan animals, not called ceremonial.
- sites.dlib.nyu.edu/hidvl/80gb5mtg: Pura Fé Tuscarora, Soni Moreno Apache and Mayan, Jennifer Kreisberg Tuscarora.
Fixed and re-checked:
1. frame.md unit 11 candidate cell: the attribution changed as above. sequence.py, unitplan.py and plan.py check: PASS.

<!-- read-hashes {"frame:music-grades-3-to-5": {"docs/courses/music-grades-3-to-5/frame.md": "23f84fb7a932d6c8"}} -->
<!-- read-kind delta -->
