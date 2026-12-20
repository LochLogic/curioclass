STATUS: PASS
Line: days computer-science-kindergarten 29-32

I read d029 to d032 in full, in order, with the section plan, days.csv rows, items.csv rows, handbacks.csv, DEFAULTS.md, and the Codex day read. Part minutes sum to 30 on every day and match days.csv. One adult with 30 children works at full length. Day 29 exit: 90 s planning plus three 90 s hearings is 6 min. Day 30 exit: 1.5 + 3 + 0.5 + 5 = 10 min. Day 31: two passes, each 30 answers at 20 s plus 2 min moving, is 12 min each, 24 min total. Day 32: 3 + 7 + 5 + 6 + 7 + 2 = 30. The invariants hold in substance on each day. One FIRM was found (day 32 At home lacked the use prompt) and fixed. No answer is printed on a child page.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d032.md At home, "Try again" bullet | FIRM (fixed) | other | The parent page got R2b only. The missed-use prompt R1b is not on the student page and is not auto-added on a Respond day, so the parent never saw the question or what counts. | The bullet now says: for a missed use ask "What could a person in one new picture do with the device?" (inline text, not an id, so no raw id prints). Words kept under the 450 cap by trimming other lines. |
| d030.md 31,39,53,57,67,91,95,118,133; d031.md 29,79; d032.md 30,50,102 | SOFT (fixed) | other | Quotation marks were literal "?" characters; "30 ? 5 seconds" was damaged. | Restored curly quotes; "30 children at 5 seconds each". |
| d029.md, d030.md Shorter or longer | SOFT (fixed) | timing | "Shorten demonstrations" gave no 20-minute allocation. Codex called this FIRM. A 20-minute path is a course option, not a full-length part, and the full periods fit. | Day 29: 2, 3, 2, 5, 2, 6 (matches three scenes, partners test two). Day 30: 2, 3, 2, 3, 2, 8 (cook contrast with the small group only). Both sum to 20. |
| d032.md Groups: finish the sitting | SOFT (fixed) | other | The page did not say what to do when no original answers are open. | "Start returns as soon as all answers are in." |
| d032.md Warm-up | SOFT (fixed) | engine | Trimming for the word cap removed the only "scan"; restored as "Scan drawings." | Done. |
| d029.md Exit ticket | SOFT | engine | The teacher hears 6 of 30 children; the other 24 answer to a partner without a recorded teacher mark. This is the plan's rotating-six design. | None; day 31 gives every child full evidence. |
| d030.md Exit ticket (bell and clock names) | SOFT | other | The cue words can order the strip without reading depth. The unit plan requires them. | None. |
| d032.md retry R1a3 and repair | SOFT | other | The repair shows a code-reading scanner, then the delivery-office retry key is a handheld scanner. A new scene, but a rehearsed answer. | None. |
| d032.md library pair (againpairs.md) | SOFT | other | Mirror of day 30 profiles; see the section report. Art left for the image pass. | None here. |

Counts: 1 FIRM (fixed), 8 SOFT. Per day: d029 0 FIRM, 2 SOFT; d030 0 FIRM, 3 SOFT; d031 0 FIRM, 1 SOFT; d032 1 FIRM (fixed), 4 SOFT.
Codex findings weighed. Rejected as FIRM: day 32 short-period overrun (the page's own line 2+8+3+6+1 sums to 20; a child needing both strands fits in about 5.7 minutes by combining talk); the day 29 and 30 short paths (kept as SOFT and fixed above); the mirrored library pair (art). Upheld: R1b missing from At home. Codex's suggested student-page line "4. [[s05-R1b]]" was not used: it would add about 12 words and break the 60-word student-page cap.
Items whose printed task or key changed: none
Data fixes for the lead: optional: set s05-R1b path to spoken in items.csv (it is asked aloud, with a drawing beside the scene), so the At home view can name it as an id-free question.
For the layer above: none.
Checked / not checked:
- Checked: part minutes against days.csv; Show lines and teacher moves; I3 floors; handbacks 29 to 30 and 30 to 32; safety and dignity (adult cutting, paper only, private returns); item references against items.csv.
- Not checked: keys by solving (none looked wrong); art; classroom trial; no network use.
The read found 1 FIRM. Fixed and re-checked:
1. d032.md At home now carries the R1b prompt.
Checks after fixes: clean (daycheck 0 FAIL on all four days; word caps respected).

<!-- read-hashes {"day:computer-science-kindergarten:29": {"courses/computer-science-kindergarten/u05-1/d029.md": "b47d18f0746161d1"}, "day:computer-science-kindergarten:30": {"courses/computer-science-kindergarten/u05-1/d030.md": "5429cb86fac8f955"}, "day:computer-science-kindergarten:31": {"courses/computer-science-kindergarten/u05-1/d031.md": "94e91d1d6acdc95d"}, "day:computer-science-kindergarten:32": {"courses/computer-science-kindergarten/u05-1/d032.md": "c1b3953146a32d38"}} -->
