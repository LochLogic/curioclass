STATUS: FAIL  
Line: days library-and-research-skills-grade-3 21-28

I read all eight days in order, including classroom, home, short-session, support, student and Tomorrow instructions. I checked their questions against the ledger, inspected the evidence students retain, and traced the handoffs through the available pages. Four additional FIRM findings stand. The day 21 release order and day 23 observation schedule are counted in the section report only. I found no independently disqualifying answer giveaway or scoring-key error.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d022.md:83 | FIRM | handoff | The short session reduces the five-minute Warm-up to three minutes of return, matching and retry plus one minute of underlining. `handbacks.csv:100` assigns five minutes to the day 21 speaker repair in Warm-up. `DEFAULTS.md:10` requires the receiving part to hold those minutes. The shortened block supplies four. | Preserve five minutes for returning, matching, replaying and underlining. Prewrite the drum example and search headings. Use one minute in Teach for recalling the example, showing the animal word, scanning and redirecting. Retain 19 inquiry minutes and the five-minute meeting. The short total is 5 + 1 + 19 + 5 = 30. |
| d026.md:88 | FIRM | timing | `scope-and-sequence.md:188-191` specifies the short gallery sequence of 5 minutes modeling, 4 pair practice, 12 independent notes and 5 collection/self-check, with the written reflection dropped and the faces retained. The day instead uses 5 Warm-up + 4 Teach + 6 Together + 12 On your own + 3 Exit = 30. It retains the written response, cuts the model and cuts the collection/reflection allocation. | Use the last minute of the five-minute return and retelling to model how to express one supported finding. Continue that model for four Teach minutes, including the specific request. Give Together four minutes for the scan, one minute per speaker and feedback. Preserve 12 independent minutes. Give the last five to collection, the faces and an oral or signed success and change. Omit the written reflection on this route. Total 5 + 4 + 4 + 12 + 5 = 30, with five minutes of modeling across the opening and Teach. |
| d028.md:52-58 | FIRM | mechanical | The required lesson check reports `FAIL turn-time` on the five-minute Together part. It interprets “15 seconds each” as 30 × 15 = 450 seconds in five minutes. The actual schedule correctly splits the papers. Collection takes 60 seconds and 16 × 15 = 240 seconds, totaling five minutes. The remaining 14 × 15 = 210 seconds plus 30 seconds of closing fits four minutes. The brief requires every FAIL to be reported. | Replace the relevant sentence with “Children read quietly or study pictures. Check the first 16 papers in four minutes, allowing 15 seconds per paper. Mark unclear remedies privately for a second look.” Keep the remaining 14 in the closing block. This wording cleared the turn-time function in an in-memory check. |
| d028.md:15-18, 28, 54-58 | FIRM | lost | The only assigned work for the class while the adult marks is quiet reading or picture study. The teacher is told to set out a book per child, but neither the materials nor print line lists books. `materials.csv:58,74` supplies no books either. The brief requires an indispensable material to appear on the materials or print line. This work occupies 4 + 3.5 = 7.5 minutes of the adult's marking time. | Add “one familiar reading or picture book per child, already at the seat” to the materials line and day 28 supply record. Retain the quiet-reading directions and both marking batches. |
| d024.md:47-51 | SOFT | timing | The first Together minute contains the conclusion reminder, search improvement, list reminder, covering the model, a 30-board scan and a possible retrace and rescan. A simultaneous response makes this possible, but 60 ÷ 30 gives only two seconds per board even before the other actions. | Move the three model reminders into the end of Teach. Prepare the four-place boards before class. Reserve the opening Together minute for the response, scan and correction. |
| d027.md:80 | SOFT | other | The short path introduces a table tray that the materials header does not name. The existing folders and paper supply make the collection possible without a tray. | Have writers stack their closed folders face down at the table edge as they finish, or list the reusable tray. |

Counts: 4 FIRM, 2 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 21 | 0 | 0 |
| 22 | 1 | 0 |
| 23 | 0 | 0 |
| 24 | 0 | 1 |
| 25 | 0 | 0 |
| 26 | 1 | 0 |
| 27 | 0 | 1 |
| 28 | 2 | 0 |
| **Total** | **4** | **2** |

The counts exclude the two shared findings already assigned to the section report.

**Data fixes for the lead:**

- `days.csv:29`, day 28, `supplies`: append `One familiar reading or picture book per child, already at the seat.`
- `materials.csv`: add `quiet reading book,28,28,class library,student,One familiar reading or picture book at each seat during private marking.,no`
- The day 23 timing correction is recorded in the section report.
- No change to a scored stem, answer, error letter or assessment standard is needed.

**For the layer above:**

The day 23 allocation and day 24 readiness-repair wording are described in the section report. No additional change to a higher-layer goal is needed.

**Checked / not checked:**

- All eight regular classroom schedules total 35 minutes. All eight short schedules total 30 minutes on paper. The particular allocation problems are identified above and in the section report.
- The normal lesson check stopped at the sandbox's unavailable temporary directory. The complete rerun with printing disabled finished with one in-scope FAIL, the day 28 turn-time line. The separate `lesson_course.py` check confirmed that result.
- Both `dayshape.py` reports found zero engine exceptions. `frame.py check library-and-research-skills-grade-3` returned zero failures.
- All 43 section item rows have references on their assigned days. The relevant wrong-answer rows and handbacks were checked. The lesson check's NOTE lines were treated as information.
- Day 20's return promise agrees with day 21. Days 29 and 30 are unwritten, so their receiving instructions could be checked against the plans and data only.
- Checked student reading across the supplied pieces with `lesson.py`'s `words()` rule. The full pond set is 218 words, the short set 180 and the boxes 74. Day 22 reads the student directions and labels aloud. Day 23 limits rereading to the marked headers and relevant observations. The supplied fixed text fits the 350-word independent-reading limit under those directions. Individual student products and actual reading speeds remain untested.
- Checked paper-only safety, protected responses, nonpublic participation, private correction of copying, note screening and disclosure instructions. No unsafe activity or compulsory personal disclosure found.
- No physical classroom trial, print rendering or independent blind key read was performed. No outside facts or conclusions from memory were needed.

### Engine and timing audit

| Day | Regular minutes in page order | Short minutes in page order | Substance and handoff |
|---|---|---|---|
| 21 | 5 + 6 + 5 + 10 + 4 + 5 | 5 + 6 + 4 + 10 + 5 | Park-question retrieval, 10 solo minutes with the day 20 group, individual drawing recall and day 22 speaker replay. The board check comes too late, counted in the section report. |
| 22 | 5 + 2 + 19 + 4 + 5 | 4 + 2 + 19 + 5 | Three-speaker retrieval and checked index-word jot. The ten-minute repair leaves nine independent inquiry minutes. Five simultaneous team reports take 5 × 45 = 225 seconds, leaving 75 seconds for collection. Early evidence returns on day 23. |
| 23 | 3 + 29 + 3 | 3 + 24 + 3 | Check-day exception applies. Two live scores remain separate. The short route fits six classroom visits because it moves five children outside the session. The common scheduling fault is counted above. |
| 24 | 5 + 6 + 5 + 10 + 4 + 5 | 5 + 6 + 4 + 10 + 5 | Credit retrieval, board scan before pair work and independent evidence matching. The readiness group gets one coached minute and nine independent minutes in the work block. E24 returns on day 25. |
| 25 | 4 + 4 + 20 + 4 + 3 | 4 + 3 + 20 + 3 | Sound-word retrieval and checked evidence jot. Five minutes of credit repair leave 15 minutes of individual drafting. Draft and cue return on day 26. |
| 26 | 5 + 5 + 6 + 12 + 4 + 3 | 5 + 4 + 6 + 12 + 3 | Checked shadow comparison precedes pairs. Passing uses one minute, leaving 11 individual writing minutes. The two slips are screened at 60 × 15 seconds = 15 minutes. Short allocation finding above. |
| 27 | 5 + 4 + 17 + 5 + 4 | 5 + 17 + 5 + 3 | Respond-day opening retrieves evidence and checks the proposed change. The five-minute combined repair includes three minutes with screened notes. Revision and verification total 22 minutes. Thirty products at one minute each require the declared 30 minutes after class. |
| 28 | 4 + 8 + 2 + 12 + 5 + 4 | 4 + 8 + 2 + 12 + 1 + 3 | Check-day exception applies. The independent sitting retains 22 minutes. The short path checks 12 × 15 seconds = 3 minutes, leaving 18 × 15 seconds = 4.5 minutes after class. Both prior observations and the product cells carry unchanged. |

### Exit and assessment evidence

| Item | Teaching evidence | Answer search and conclusion |
|---|---|---|
| `s04-X21` | `d021.md:45-53` models speaker attribution and links marks to speakers. | Checked the puddle records, team sheet, student page and `key-read.md:12-14`. The fresh tracks account is hidden before response. Recovering Lu's detail is the assessed listening move. |
| `s04-X22` | `d022.md:35-53` reviews search terms, index routes, source purpose and matching times. | Checked both pond sets, `boxes.md`, the displayed directions and private key. The child must locate and record a supported morning detail. The spoken rehearsal follows closure of that record. |
| `s04-E1` | `d021.md:45-53` and `d022.md:49-61` teach and rehearse reporting a sourced finding. | Checked the morning rehearsal, folded noon box, source sets, waiting card and meeting script. Personal notes are expressly allowed. The reserved report remains separate from rehearsal. |
| `s04-E2` | `d021.md:47-53` and `d022.md:35,51` teach matching a contribution to a speaker. | Checked `team.md`, response paper, recorder directions and `key-meeting.md:24`. The listener must independently match an actual turn. The recorder's sheet stays covered. |
| `s04-X23` | `d021.md:47-53`, `d022.md:35` and `d023.md:40-42` establish speaker attribution. | Checked the stamp account in `key-read.md:20-22` and the lower slip. The story is hidden. The correction and filing belong to different speakers. This is unscored recall. |
| `s04-X24` | `d024.md:41-51` teaches the four-field sequence and reconstruction. | Checked `model.md`, `strips.md`, `sand.md` and the exit script. The cover supplies the information needed to repair the entry. No correctly ordered answer remains visible. |
| `s04-X25` | `d024.md:41-57` teaches the four product tests and honest use. `d025.md:41-53` applies them to individual notes. | Checked the model, boxes, draft master and retained sheets. The shared example concerns puddles. The independent product concerns the assigned animal. The main-point check is unscored. |
| `s04-X26a` | `d026.md:42-50` models a particular finding and rehearses a fresh restatement. | Checked the button and shadow cases, assigned draft, substitute route and `learn.md`. No supplied response states what the assigned peer's work taught. |
| `s04-X26b` | `d026.md:44-50` models a specific, attainable request and distinguishes it from praise. | Checked `change.md`, the coaching example and substitute directions. A real communication problem must be identified on the assigned work. |
| `s04-E3` | `d024.md:41-57`, `d025.md:47-53` and `d027.md:34-58` teach the answer, supporting notes, conclusion and ordered credits. | Checked the retained draft, notes, screened messages, student reminder and list model. The unit expressly allows the model during verification. The same product is scored once. The two-source sample clarification is in the section report. |
| `s04-E4` | `d024.md:41-51,65`, `d025.md:49-53` and `d027.md:54` establish and revisit field order. | Checked `covers.md:12-18` and `d028.md:104-116`. The three columns present different field orders. No model or completed list remains available. All three keyed entries match. |
| `s04-E5` | `d024.md:43`, `d025.md:51` and `d026.md:36-38` teach independent wording with credit. | Checked both assessment faces, the covered question and the reading script. The new situation supplies no completed remedy. The key requires both elements. |
| `s04-E6` | `d026.md:42-56` teaches a finding expressed for a maker in fresh words. | Checked both copies of the spinner display, its maker's sentence and the oral directions. The tally counts are four, two and one. The sample comparison is correct and is absent from the student materials. |
| `s04-E7` | `d026.md:44-56` and `d027.md:34-38` teach specific, kind, useful feedback. | Checked the spinner display, the first-note prompt and previous coaching examples. The chart already gives its year. The suggested leading-place sentence is a feasible improvement, and the key permits other useful changes. |

### Late leans

None in days 21-28. The two reported late links belong to units 1 and 3.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:library-and-research-skills-grade-3:21": {"courses/library-and-research-skills-grade-3/u04-1/d021.md": "5f68566c6a3a2e10"}, "day:library-and-research-skills-grade-3:22": {"courses/library-and-research-skills-grade-3/u04-1/d022.md": "afe3bd35814d5b60"}, "day:library-and-research-skills-grade-3:23": {"courses/library-and-research-skills-grade-3/u04-1/d023.md": "ab924eb35aaaffa1"}, "day:library-and-research-skills-grade-3:24": {"courses/library-and-research-skills-grade-3/u04-1/d024.md": "2ff5bcfae7a5da7e"}, "day:library-and-research-skills-grade-3:25": {"courses/library-and-research-skills-grade-3/u04-1/d025.md": "11d807fa2bb889ec"}, "day:library-and-research-skills-grade-3:26": {"courses/library-and-research-skills-grade-3/u04-1/d026.md": "e75ecf41cbf6bf8a"}, "day:library-and-research-skills-grade-3:27": {"courses/library-and-research-skills-grade-3/u04-1/d027.md": "c4139decc1e50bdf"}, "day:library-and-research-skills-grade-3:28": {"courses/library-and-research-skills-grade-3/u04-1/d028.md": "feeba37e16a2cffc"}} -->
