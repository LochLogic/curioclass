STATUS: PASS
Line: unit theater-grades-6-to-8 11 (trusted final re-check of the fixed text)

The first reader's fixes replaced home-page links with item pages (the Globe's third-Globe page, Arena Stage's history page, ILBIJERRI's About page) and added the founders. They also corrected ILBIJERRI's founding to the company's own 1991, noting that other sources give 1990, and added the "As of December 2026" status. They added `script-markup` to Carried (the frame names unit 11 as placing cues on it as review), split the mixed error letters into A to H with every item re-lettered, moved the baseline look to day 170 to match days.csv, rewrote the day 176 response time to 3 + 3 + 25 + 5 + 4 = 40, and listed the walking, acting, light and sound, and making days with their safe-use lines from days.csv. Every changed fact was checked on the web and is right. Nothing the change depends on breaks. Verdict: PASS.

| file:line | FIRM or SOFT | what is wrong | the exact fix |
|---|---|---|---|
| docs/courses/theater-grades-6-to-8/s11.md:24 | SOFT | The touring work for day 168 is still "to be named". The About page lists BIG NAME, NO BLANKETS (2026 PAC Australia APAX Impact Award) as a candidate | Name the work once the section writer has read its page to the end |
| docs/courses/theater-grades-6-to-8/s11.md:115 | SOFT | Safe use repeats the floor, light and making lines twice (once by day, once as the old summary) | Drop the trailing summary sentence |
| docs/courses/theater-grades-6-to-8/s11.md:109 | SOFT | Error A (an element clash on the cue sheet) is grouped with the cue re-run, though its fix is on the sheet | Put A with B and F, or say "re-run and re-plan" |

Counts: 0 FIRM, 3 SOFT.
For the layer above: none
For the layers below: the section 11.1 writer names the day 168 ILBIJERRI touring work from the company's page.
Checked:
- ILBIJERRI About page (fetched): "formed in 1991"; tours to country halls, community spaces, prisons and major venues; lists the 2026 PAC Australia APAX Impact Award; keeps the deceased-persons warning.
- Globe third-Globe page (fetched): opened officially 1997, one street nearer the river than the original.
- Arena Stage: founded 16 August 1950 by Zelda Fichandler, Tom Fichandler and Edward Mangum in the Hippodrome, a converted movie house, in the round (official history via search; the page itself redirects for automated reads).
- Baseline day 170 and the safe-use day lists match the days.csv notes; response arithmetic is 40.
Fixed and re-checked: none. unitplan.py check: 0 failures.

<!-- read-hashes {"unit:theater-grades-6-to-8:11": {"docs/courses/theater-grades-6-to-8/s11.md": "cd9af1c53a327d50"}} -->
