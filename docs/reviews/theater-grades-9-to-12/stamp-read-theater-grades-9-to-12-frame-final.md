STATUS: FAIL
Line: delta frame theater-grades-9-to-12 (trusted final read, small change)

The trusted final read of the contributor's change (docs/reviews/theater-grades-9-to-12/stamp-read-fix456-frame-theater-grades-9-to-12.md) found 1 FIRM: the Laterna Magika company history. Fixed in the same change; re-checked in theater-grades-9-to-12-frame-final-recheck.md. The read follows.


The only change from origin/main is unit 4's Works sentence (docs/courses/theater-grades-9-to-12/frame.md:308), which now credits Laterna Magika to the director Alfred Radok and the designer Josef Svoboda instead of to Svoboda alone. I checked it on the web against the English Wikipedia articles on Laterna Magika (Magician's Lantern) and Alfred Radok, and against a Prague news account of the company's history (expats.cz). Radok (1914 to 1976) and Svoboda (1920 to 2002) created it together, its dates are right, and it was first shown in the Czechoslovak pavilion at Expo 58 in Brussels in 1958. One claim was wrong: "a Prague company of the National Theatre since 1959". The company did start in 1959 as an independent company within the National Theatre, at the Adria Palace. It left the National Theatre in 1992 and rejoined it in 2010, so it has not been part of the National Theatre continuously since 1959. That was a FIRM fault, and I fixed it with the smallest wording change. The rest of the row is unchanged. It still matches the rest of the frame: the ids, the th-g9-design and th-g9-judge models, the hazards and the "Projections: no flashing images" control. It also matches the data/progressions/arts.csv rows th-g9-design and th-g9-judge, neither of which names a work. frame.py check gives 0 failures for this course. gate.py reports 1 lint line ("Curio" not followed by " Class", frame.md:174). That line already exists in HEAD: "Curio Class" is split across a wrapped line, and it is not part of this change.

| file:line | FIRM or SOFT | what | fix |
| --- | --- | --- | --- |
| docs/courses/theater-grades-9-to-12/frame.md:308 | FIRM | "a Prague company of the National Theatre since 1959" says the company has been part of the National Theatre without a break since 1959. It was independent from 1992 and rejoined the National Theatre in 2010. | Now reads: "first shown at Expo 58 (Brussels, 1958) and a Prague company since 1959, founded within the National Theatre and part of it again since 2010". The same edit moved the Expo and company facts out of Svoboda's life-dates parentheses, where they read as facts about him. |
| docs/courses/theater-grades-9-to-12/frame.md:308 | SOFT | "Curio Class writes the Svoboda and Rosenthal readings" still names only Svoboda, though the work is now credited to Radok and Svoboda. | Optional: "the Laterna Magika and Rosenthal readings". |
| docs/courses/theater-grades-9-to-12/frame.md:174 | SOFT | Lint false positive: "Curio" at the end of a wrapped line. This line is in HEAD too and is not part of the change. | Optional reflow so "Curio Class" sits on one line. |

Counts: 1 FIRM, 2 SOFT.

RIPPLE: yes. data/plans/theater-grades-9-to-12/days.csv day 83 (the unit 4.1 hook) copies the old wording "a Prague company of the National Theatre since 1959". The scope-and-sequence read (job 2) has fixed it there, using the same wording as the frame. No progression row or standard id is affected.

Fixed and re-checked:
1. frame.md:308: the National Theatre claim is corrected as described in the table. frame.py check gives 0 failures for theater-grades-9-to-12, with unit days and totals unchanged: 20 units, 640 days.

<!-- read-kind delta -->
<!-- read-hashes {"frame:theater-grades-9-to-12": {"docs/courses/theater-grades-9-to-12/frame.md": "d2c93b446157ae50"}} -->
