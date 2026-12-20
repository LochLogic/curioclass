STATUS: PASS
Line: days physical-education-grades-k-to-2 24-34

I read the section plan u03-1.md and s03 in full and all 11 day pages (days 24-34, teacher and student pages) in full, in order. I checked each day against the plan block, its days.csv row, its exit item ids and its piece names (every [[...]] tag on every page matches the days.csv exit column). I also checked part minutes, the one-adult arithmetic, the exit set numbers and the next-day returns, and I weighed the Codex contributor's findings. The page carried three FIRM faults, all from the Codex read. All three are fixed, and the mechanical checks are clean.

| file:line | FIRM or SOFT | kind (engine, content, key, timing, one-adult, rule4, handoff, safety, ladder, mechanical, other) | what is wrong | the exact fix |
|---|---|---|---|---|
| d028.md:58 | FIRM | engine | The exit repeat covered only a missed reachable roll. Plan E28 (u03-1.md line 57) also repeats the turn when the receiver moves needlessly, with no error given to the sender. | Now reads: "If the receiver moves needlessly or misses a reachable roll, repeat the turn without coaching. Give the sender no error for the receiver's action." |
| d028.md:72 | FIRM | engine | The same omission in the At home exit. | Now reads: "If you move needlessly or miss a reachable roll, repeat without coaching. Give the sender no error for it." |
| d029.md Shorter or longer | FIRM | handoff | When day 28 drops, the folded-in partner rolls did not name the receiver's position. That could rehearse the seated receiving the plan reserves for E31a (u03-1.md lines 25, 57, 71). | Added: "Practice those rolls to standing partners who may adjust within their bays. For seated access, reserve a different partner and distance for day 31." |
| d030.md Shorter or longer | FIRM | handoff | The same fault on the day 29 drop path. | Added "to standing partners" and "Keep seated receiving for day 31." The wording is kept short to stay under the 450-word cap. |
| d031.md Before class | FIRM | handoff | Nothing told the teacher to change the receiver and distance for children who had a seated-access turn earlier. | Added: "Check earlier seated-access turns. Change both the receiver and the approach distance for those senders." |
| d024.md Teach | SOFT | timing | The 2 minute Teach holds two asks, equipment mimes and a standing and seated model. It is tight but follows the plan's minutes. | none needed |
| d025.md, d027.md, d028.md, d029.md Words and supports | SOFT | other | The sentence frames are not on the student pages. | Optional: add the incomplete frame to Side 1. |
| d030.md On your own | SOFT | one-adult | Watching ten children at 20 s each fills 200 of the 220 seconds in a round, so there is no spare adult time. This is the plan's own budget (u03-1.md line 118). | Trial it in a room before relying on it. |
| d031.md Home | SOFT | handoff | Home permits skipping day 31 but day 32 needs its evidence. | Optional: say the combined judgments stay pending. |
| d034.md Words and supports | SOFT | other | The frame is not on the student page. | Optional, as above. |

Counts: 3 FIRM faults (5 table rows: d028 two lines, d029, d030, d031 are separate rows; d029-d031 are one fault), 5 SOFT. By day:
- Day 24: 0 FIRM, 1 SOFT.
- Day 25: 0 FIRM, 1 SOFT.
- Day 26: 0 FIRM, 0 SOFT.
- Day 27: 0 FIRM, 1 SOFT.
- Day 28: 1 FIRM (two lines), 1 SOFT.
- Day 29: 1 FIRM, 1 SOFT.
- Day 30: 1 FIRM, 1 SOFT.
- Day 31: 1 FIRM, 1 SOFT.
- Days 32 and 33: 0 FIRM, 0 SOFT.
- Day 34: 0 FIRM, 1 SOFT.
Items whose printed task or key changed: none
Data fixes for the lead: none
For the layer above: Day 26 still reads as a balloon task in days.csv row 27, source-map.csv and s03.md lines 17 and 100. The plan, materials.csv and the day pages use the light latex-free ball, so the goal text should say light ball. The parts.csv rows 11 and 20 share one equipment code across units 3 and 5, and the paddle text shows in the generated teacher headers. That is a generator or data scope fix. I did not verify either claim.
For the layers below: none
Checked / not checked:
- Checked: part minutes on all 11 days; the exit set numbers and returns on days 24-31; days 32 and 33 against the plan's check rotation (180 s physical plus a 7 minute reserve across three groups, which comes to the 960 s of the 16 minute block); the day 34 rounds; the keys-never-printed rule; the disclosure wording.
- Not checked: art, rendered pagination, real room trials, and the items.csv and wrongs.csv keys beyond the id match (no key looked wrong from the page text).
The read found 3 FIRM faults. Fixed and re-checked: 1. d028 exit and home repeat condition. 2. d029 and d030 replacement rolls kept to standing receivers. 3. d031 prep check of earlier seated-access turns.
Checks after fixes: clean (daycheck 0 FAIL; dayshape triage ok)

<!-- read-hashes {"day:physical-education-grades-k-to-2:24": {"courses/physical-education-grades-k-to-2/u03-1/d024.md": "090b7f71f0ecaeee"}, "day:physical-education-grades-k-to-2:25": {"courses/physical-education-grades-k-to-2/u03-1/d025.md": "df790a674c256a46"}, "day:physical-education-grades-k-to-2:26": {"courses/physical-education-grades-k-to-2/u03-1/d026.md": "32bc5aae0f1b7892"}, "day:physical-education-grades-k-to-2:27": {"courses/physical-education-grades-k-to-2/u03-1/d027.md": "a027394230cdb0e8"}, "day:physical-education-grades-k-to-2:28": {"courses/physical-education-grades-k-to-2/u03-1/d028.md": "de8e603dd37a2c48"}, "day:physical-education-grades-k-to-2:29": {"courses/physical-education-grades-k-to-2/u03-1/d029.md": "0c421eb8ff2b5868"}, "day:physical-education-grades-k-to-2:30": {"courses/physical-education-grades-k-to-2/u03-1/d030.md": "2df4abdf76ae5c2b"}, "day:physical-education-grades-k-to-2:31": {"courses/physical-education-grades-k-to-2/u03-1/d031.md": "f34f2a74c18938e0"}, "day:physical-education-grades-k-to-2:32": {"courses/physical-education-grades-k-to-2/u03-1/d032.md": "81f46460e2c86c92"}, "day:physical-education-grades-k-to-2:33": {"courses/physical-education-grades-k-to-2/u03-1/d033.md": "d1a848c63cbc2933"}, "day:physical-education-grades-k-to-2:34": {"courses/physical-education-grades-k-to-2/u03-1/d034.md": "edb39ef4405ac229"}} -->
