STATUS: FAIL
RIPPLE: none

# Computer science kindergarten, section 4.1, days 23 to 28

## FIRM faults

### 1. Day 27 assigns the adult two simultaneous jobs

**`d027.md`, lines 53–65.** The first three paper blocks finish at minute 13 (2 + 4 + 3 + 4). The adult must then introduce Return cups and Parcel label, name the choices and read two separate prompts. The first private visit also starts at minute 13. Its six responses and movement allowance consume all 240 seconds. The adult cannot deliver the remaining class directions during that visit.

**Fix.** Give the final two paper prompts during minutes 13 to 15. Hear two children from the first table during minutes 15 to 17, then three complete tables starting at 17, 21 and 25. Save the remaining ten children for day 28. Their 350 seconds of responses plus two 30-second movement allowances fit the seven-minute interview block. Preserve the marked votes and withhold feedback.

### 2. Day 27 cannot establish the collection score from the evidence it checks

**`d027.md`, lines 33–39.** `s04-E2g` requires gathering all six cards singly. Checking for leftovers establishes completeness only. A child who sweeps all six cards off the tray together leaves precisely the same evidence as a child who takes them individually. Day 28 explicitly recognizes this distinction in `s04-P28-X2`.

**Fix.** Within the four-minute tray block, use six simultaneous pickup rounds. Each child lifts one picture and holds it apart before setting it down. Scan the room each round. Check leftovers before releasing remaining cards. Leave unobserved pickups open, record an omission once and judge grouping separately.

### 3. The four teaching days lack a runnable shorter path

**`d023.md:97–99`, `d024.md:99–101`, `d025.md:97–99`, `d026.md:103–105`.** The course's `scope-and-sequence.md:180–187` specifies 20 to 25 minutes, a two-minute retrieval and shortened teaching work. Precutting strips or cards, preplacing labels and presetting trays remove preparation already assigned before class. The timed work still takes 29 minutes after shortening retrieval.

Day 24 alone requires two minutes of retrieval, five of assigned repair and ten of exit and cleanup. That leaves three minutes in a 20-minute period for teaching, both observation panels and the independent wind match.

**Fix.** Replace all four preparation-only suggestions with timed alternate sequences. On day 23 compare on the floor graph only, as the scope specifies. On day 24 shorten the panel rehearsal, on day 25 combine the recount and scheduled choice, and on day 26 shorten the table rotations. Preserve individual evidence, the assigned repairs and cleanup. Resolve the hearing-time constraint identified below before claiming a 20-minute version.

### 4. Day 28 excludes children whose evidence was never observed

**`d028.md`, lines 53–57.** “Retry misses alone with full sequences. Others draw” excludes a child whose pickup or response was unseen and therefore left blank. `record.md:18` and `handbacks.csv:126–140` explicitly include unheard children in the retry. An unobserved response is not a recorded miss.

**Fix.** Replace the opening directions with “Everyone retries the fresh sequences independently, including children whose earlier answers were unseen. Save each attempt before partner help. Record gains only where the earlier evidence supports a comparison.” Provide flag strips for everyone.

### 5. All six days omit the required standards credit

**`d023.md:109–111`, `d024.md:111–113`, `d025.md:109–111`, `d026.md:115–117`, `d027.md:110–112`, `d028.md:143–145`.** The course frame, lines 40–41, and scope and sequence, lines 52–54, require the standards credit on lessons using the statements. All six use their standards. Neither the existing Credit sections nor the generated header and footer supply that line.

**Fix.** Add `Standards: 2026 CSTA PK-12 Computer Science Standards (CC BY-NC-SA 4.0)` under each Credit heading. Keep the original-material declaration and the relevant grouping references. Trim other prose where necessary to retain the word caps. The [published standards FAQ](https://csteachers.org/pk12standards/about/standards-faq/) confirms the license.

## SOFT notes

1. **`d023.md:103,113–124`.** The spoken “First we ___, then we ___” frame never reaches the student page. Add the frame under the vote boxes and read it aloud.
2. **`d023.md:113`, `d024.md:115`, `d025.md:113`, `d026.md:119`, `d027.md:114`, `d028.md:147`.** The student-worded goals are present in the source headers. The student-page builder prints the title and sides without that goal field. Supply a short goal on each child-facing page or correct the shared builder. Day 27 already uses 57 of 60 student words.
3. **`d026.md:113`, `d028.md:46`.** Make the return of the observed puppet decision explicit alongside the paper graph. Keep unheard decisions blank.
4. **`d028.md:129–131`.** The six-minute retry needs a stated cut. Move the 90-second flag partner exchange to follow-up and shorten the nose-row response by 30 seconds. Preserve the independent flag strip, five pickup observations and separate rack choice and reason.
5. **`d023.md:87–95`, `d024.md:89–97`.** Name the exact picture sheets the parent needs. Specify that the bell and drum rows retain their misleading spacing when copied and that the weather views retain their original order.

## For the layer above

- **Short periods.** `u04-1.md:21,85,91–129` protects three 90-second interview rounds on days 23 to 25, the assigned repair minutes and four minutes of cleanup. The scope promises 20-minute teaching periods without explaining which of those durations may change. Set explicit short-period hearing and rehearsal allocations in the section plan. The day writer should not silently discard evidence to meet the shorter period.
- **Collection evidence.** Add the simultaneous pickup procedure to `u04-1.md:45` and `key-year.md:19`, including the rule that an empty tray cannot establish single pickups.
- **Materials.** `d026.md:14` correctly supplies a pencil for the required individual graph. `materials.csv:112` currently assigns check pencils only to days 27 and 28. Include day 26 and reconcile its supplies row.
- **Source status.** The archived grouping summaries support the stated instructional sequence. The source-store dependency remains pending, as the frame acknowledges. Keep the distinction between original activities informed by public summaries and an adaptation of downloaded teaching materials.

## What I checked

- Read the repository rules, lesson-day specification, course defaults, section plan, unit plan, all 33 non-day pieces and all six day files in order.
- Compared the six day rows, 55 item rows, 61 wrong-answer rows, error registers, materials and applicable handbacks. All 55 referenced items exist on their assigned days. All declared dependencies exist.
- Checked the day 22 handoff and day 29 pickup. Checked the teaching cases against the reserved exits, assessment and fresh retries. Found no substantive reuse of a taught check case.
- Independently checked the comparisons, puppet counts, tie rules and robot movements. Exhaustive enumeration of the three-command routes confirmed the unique day 27 solution of left turn, forward, forward and day 28 solution of forward, right turn, forward.
- Checked the student-page text, card titles, teacher notes and separation of keys. Found no additional answer disclosure in the child-facing text when the stated covers are used.
- Checked anonymity, invented-practice language, physical setup, accessible response options and the disclosure instructions against `docs/courses/health/APPROACH.md:80–83`. Neither privacy task requests a real personal detail.

| Day | Class minutes | Home minutes | Teacher words | Student words |
|---|---:|---:|---:|---:|
| 23 | 30 | 16 | 435 | 18 |
| 24 | 30 | 16 | 440 | 4 |
| 25 | 30 | 16 | 445 | 10 |
| 26 | 30 | 16 | 444 | 12 |
| 27 | 30 | 20 | 445 | 57 |
| 28 | 30 | 20 | 447 | 4 |

All six existing pages meet their numerical prose caps.

**Gates.** `python -X utf8 scripts/frame.py check computer-science-kindergarten` returned zero failures. The full course gate writes files and the standard plan check encountered a missing `markdown` dependency. The non-rendering plan, day and piece check functions ran in memory with the unavailable renderer disabled and returned zero failures.

**Outside sources.** I checked the public [Grouping data unit](https://www.raspberrypi.org/curriculum/archived/key-stage-1/data-and-information-grouping-data) and its [Group and count](https://www.raspberrypi.org/curriculum/archived/key-stage-1/data-and-information-grouping-data/group-and-count), [Comparing groups](https://www.raspberrypi.org/curriculum/archived/key-stage-1/data-and-information-grouping-data/comparing-groups) and [Answering questions](https://www.raspberrypi.org/curriculum/archived/key-stage-1/data-and-information-grouping-data/answering-questions) summaries. For sensitivity, I consulted a [parent's account of school assignments exposing family circumstances](https://www.pbs.org/parents/thrive/navigating-family-heritage-assignments-with-adopted-children). I checked the purposes of the home support services against [Childhelp's guidance](https://childhelphotline.org/how-it-works/) and [SAMHSA's crisis-support FAQ](https://www.samhsa.gov/mental-health/988/faqs).

**Limits and memory.** The error register identifies its anticipated misconceptions as memory-derived. Their prevalence and all classroom timings remain untested. I did not inspect sign-in-only downloads, render or judge artwork, verify physical print fit, or conduct a classroom trial. No files were changed.

<!-- read-hashes {"day:computer-science-kindergarten:23": {"courses/computer-science-kindergarten/u04-1/d023.md": "c6ada8bac5f6545b"}, "day:computer-science-kindergarten:24": {"courses/computer-science-kindergarten/u04-1/d024.md": "5e265635c5a8252a"}, "day:computer-science-kindergarten:25": {"courses/computer-science-kindergarten/u04-1/d025.md": "e20713bfae4b4ba5"}, "day:computer-science-kindergarten:26": {"courses/computer-science-kindergarten/u04-1/d026.md": "f1615f92140176b5"}, "day:computer-science-kindergarten:27": {"courses/computer-science-kindergarten/u04-1/d027.md": "7cae9050d09b5478"}, "day:computer-science-kindergarten:28": {"courses/computer-science-kindergarten/u04-1/d028.md": "e4b6fecf31d91363"}} -->
