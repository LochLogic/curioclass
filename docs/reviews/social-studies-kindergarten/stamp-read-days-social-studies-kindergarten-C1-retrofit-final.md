STATUS: PASS
Line: days social-studies-kindergarten 31-33

I read course check 1 in full: days 31 and 32 (Check) and 33 (Respond). They are in courses/social-studies-kindergarten/u03-4/ and have no section plan. I also read their pieces: cards-day31-32, key-cards-31-32, cards-day33-fresh-tries and key-cards-33 (the last two are shared with days 34 and 35, so I did not edit them). I judged them against the days.csv rows, the items, wrongs, errors and handbacks rows, scope-and-sequence "Course-level checks", ENGINES.md (the check and respond engines and the four invariants) and DEFAULTS.md, for one adult with 30 children (five tables of six) in a 25-minute day. As found, the retrofit is sound. Each check day has every child build a private picture answer behind a folder, and the teacher hears 15 children on each of the two days. Day 33 runs return and sort (`Show: cards`, with a scan and a retry), three groups, an 11-minute fresh try alone, and a ledge exit that every child answers. I found one FIRM timing fault on day 32: four world-map items were given 3 minutes 45 seconds. I fixed it. Verdict as found: FAIL on that one FIRM. After the fix: PASS.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u03-4/d032.md:35-37 (Hearing) | FIRM | timing | The whole class gets 3 min 45 s for sc1-E7, E7b, E8 and E8b. Four prompts read aloud (about 15 s each, 1 min) plus revealing and naming two map centers (20 s) leave about 2 min 25 s. That is about 36 s for each child to build a picture answer. "Secure each response before continuing" also needs a walk past five tables for each item (about 25 s x 4 = 1 min 40 s). The total runs past 3:45. The private turns had 15 x 45 s = 11:15. | Fixed. "First 6 minutes, everyone." Private turns are now "15 x 36 seconds = 9 minutes, including movement and notes". 6 + 9 = 15, the days.csv Hearing minutes. That gives 1.5 min per world item, the same pace as day 31. |
| u03-4/key-cards-31-32.md:16 | SOFT | other | The E3 line says "the other three on day 32" without saying on what. Day 32 hears that half on the E4 shelf sentence, not the song. | Fixed. "Hear the first three seats at each table on E3 today; the other three give the E4 shelf sentence on day 32." |
| u03-4/d033.md:33 (Groups) | SOFT | one-adult | "Others rehearse in pairs" does not name the work. For the first group's 2 minutes, the other groups have not yet been taught a move. | Fixed. "Others redo their returned row in pairs." |
| u03-4/d032.md:30-33 (Picture rows) | SOFT | timing | sc1-E5 and sc1-E5b get one minute: two token placements and a scan of 30 mats. Tight but doable, because it is tokens only. | none |
| key-cards-31-32.md:24 | SOFT | key | "H" means "shown with help" in the record and is also error letter H (different Earths) on E8. The key separates them by column, but a teacher can mix them up. | none (the letters are data) |

Counts: 1 FIRM, 4 SOFT. Day 31: 0 FIRM, 0 SOFT (its key line is counted under day 32's pair). Day 32: 1 FIRM, 3 SOFT. Day 33: 0 FIRM, 1 SOFT.

Retrofit verdict per day:
- Day 31, check: better than a plain lesson. The days.csv "one-to-one" format would need 30 x about 2 min = 60 min. Here every child gives a private picture answer, half are heard (15 x 45 s + 45 s = 12 min), and the others have named drawing work.
- Day 32, check: better once re-timed. It asks ten items with the same private format and hears the other half.
- Day 33, respond: better. Return and sort has a real scan and retry, three error-letter groups at 3 x 2 min + 2 min of transitions, solo work at 11/25 = 44% (floor 25%), and an exit every child answers that leads into days 34 to 36.

Items whose printed task or key changed: none.

Data fixes for the lead:
- days.csv day 33 `shows`: sc1-X33g (items.csv, day 33, exit 7) is used by the day but not listed. The cell also maps "position words" to sc1-X33c and sc1-X33c2, which are the map-or-globe items. Suggested: "position words = sc1-X33a sc1-X33a2 sc1-X33b sc1-X33g; map or globe = sc1-X33c sc1-X33c2; the because = sc1-X33d sc1-X33d2 sc1-X33e sc1-X33f; ending with a brief fresh task = all of these".
- handbacks.csv rows 31->33 and 32->33 for the fresh try: "sc1-X33a to sc1-X33f" should read "sc1-X33a to sc1-X33g".

For the layer above:
- days.csv day 31 goal: "(one-to-one or small groups, talk and point)" cannot run with one adult. 30 children x about 2 min = about 60 min against a 25-minute day (ENGINES "One adult"). The day runs it whole class, with half heard privately each check day. Suggested wording: "(each child alone behind a folder, pointing and building a picture answer; half the class heard privately on each check day)".

Checked / not checked:
- Checked: every part's minutes against days.csv check_min (31: 2/9/12/2; 32: 2/6/15/2), with the arithmetic redone. Respond engine order and role words; IW share; `Show:` with a teacher move; exit for every child; Tomorrow hand-offs both ways against handbacks.csv; the keys for E1 to E8b and X33a to X33g against items.csv; map facts (the shelf between chart and sink, hooks left of the door, the land did not move); safety and privacy (folders, invented scenes, no family questions); At home minutes.
- Not checked: printed sides (no Chrome); days 34 to 36 beyond their use of the day 33 pieces; source 22C beyond its sources.csv row.

The read found 1 FIRM. Fixed and re-checked:
1. d032.md Hearing: whole-class world items 3:45 to 6:00; private turns 15 x 45 s to 15 x 36 s = 9 min. Teacher prose is 366 words, under the 375 cap.
SOFT fixes also made: key-cards-31-32.md E3 hearing line; d033.md Groups "Others redo their returned row in pairs".

Checks after fixes: clean. lesson.py has 0 FAIL on d031 to d033 and the pieces; the d031 and d032 NOTEs about a respond group are information only, since day 33 names the groups. dayshape report and --plans name none of these days.

<!-- read-hashes {"day:social-studies-kindergarten:31": {"courses/social-studies-kindergarten/u03-4/d031.md": "26177a1bcc61d369"}, "day:social-studies-kindergarten:32": {"courses/social-studies-kindergarten/u03-4/d032.md": "f089c36a6e7466d6"}, "day:social-studies-kindergarten:33": {"courses/social-studies-kindergarten/u03-4/d033.md": "82c47028e25d6697"}} -->
