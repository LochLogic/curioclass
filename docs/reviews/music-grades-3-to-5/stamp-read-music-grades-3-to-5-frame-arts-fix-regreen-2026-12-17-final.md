STATUS: PASS
Line: delta frame:music-grades-3-to-5
RIPPLE: none

Three changes: the end-of-unit timetable now keeps each excerpt to about 30 seconds when a card holds two excerpts; unit 6's Ulali row now reads the singers' nations from a library or museum record and links the song to one (the group has no current page of its own); unit 11 now hears only Scene 4, "Clans", of Lowak Shoppala', with the candidate answered from the composer's scene list. The arithmetic holds and the facts check out against the composer's page and the NYU library record. The days.csv rows (29, 81, 159), the scope and units 6 and 11 all agree. PASS.

| Where (file:line) | FIRM or SOFT | Finding | Fix |
|---|---|---|---|
| frame.md:315 | SOFT | "(orchestra and narration)" for "Clans": the composer's scene page credits the narrator and the orchestra for the whole work and gives the clan animals' voices to speakers. A review notes a vocal call in the last tableau ("Minko"). So "narration" covers it loosely. | Optional: "(orchestra and spoken voices)". |
| frame.md:310 | SOFT | "since the group has no page of its own": ulali.com is gone, but purafe.com has an "Ulali Project" page for the later lineup. The claim is fair for the original trio. | Optional: "no current page of its own". |
| frame.md:119-120 | SOFT | About 30 seconds is short for a "feature of its form" prompt on the unit 5 and unit 9 samples. It is workable with a phrase-level form feature. | None needed. |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the lower layers: none
Checked:
- Timetable: two excerpts x about 30 s x played twice = about 2 min of listening, leaving about 4 of the 6 minutes for writing. The total is still 3+6+3+24+3 = 39 of 40.
- Lowak Shoppala' scene list (jerodtate.com/?p=4098): 1 Fire and Light, 2 Double Header, 3 Shell Shaker, 4 Clans, 5 Removal, 6 Spider Brings Fire, 7 Hymn, 8 Double Header/Finale. That is eight scenes, Clans is scene 4, and scene 7 is a hymn.
- The review (icareifyoulisten.com) confirms "Double Header" is a stomp dance and "Hymn" reworks Choctaw Hymn 138.
- The "Clans" page holds clan-animal speeches framed by Minko and describes no ceremony.
- NYU HIDVL record 80gb5mtg (a 1996 Ulali video) gives Pura Fé Tuscarora, Soni Moreno Apache/Mayan and Jennifer Kreisberg Tuscarora, so it is a library record as the row says.
- Row 6 and row 11 wording matches days.csv rows 81 and 159 and scope units 6 and 11.
Fixed and re-checked: none. unitplan.py check: PASS (no edit); sequence.py and plan.py check: 0 failures.

<!-- read-hashes {"frame:music-grades-3-to-5": {"docs/courses/music-grades-3-to-5/frame.md": "23f84fb7a932d6c8"}} -->
<!-- read-kind delta -->
