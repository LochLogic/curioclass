STATUS: FAIL
RIPPLE: none

# Computer Science Kindergarten, section 5.1, days 29 to 32

## FIRM faults

### 1. Day 32 cannot fit the retries into the shorter period

**`d032.md`, lines 68, 78–84 and 108.**

The shorter path gives six minutes for both retries. Each retry already requires two 45-second speaking turns and 90 seconds of independent drawing or marking. Those activities alone consume all six minutes. A child who missed both skills has no time to circle devices, plan a use, build either timeline or secure the cards.

This defeats the requirement in `s05.md`, lines 70–74, to protect the fresh attempts in a 20-minute period.

**Exact fix.** Replace line 108 with the following shorter schedule, retaining the full-period instructions elsewhere.

> In 20 minutes, retrieve for two, finish for eight and repair for three. Give each retry three minutes. Allow 90 seconds for independent choices and placements, 15 seconds per speaker and 60 seconds for drawing or marking. Use prepared pockets. Collect in one minute. Extend with another difference.

Shorten the wording of the original-turn instructions at line 38 to keep the teacher page within 450 words. Preserve the rule that unfinished original answers receive no feedback.

### 2. Days 29 and 30 lack workable shorter teaching paths

**`d029.md`, line 105. `d030.md`, line 125.**

Both pages tell the teacher to shorten demonstrations. The course's `scope-and-sequence.md`, lines 180–187, provides for periods as short as 20 minutes, with two-minute retrieval.

- On day 29, retrieval, independent work, partners and the exit already require 19 minutes. That leaves one minute for both office calls, the two kitchen demonstrations and the checks of every child's answers.
- On day 30, those same parts require 21 minutes before either demonstration begins.

**Exact fix.** Supply explicit shorter allocations in the existing part order.

| Part | Day 29 | Day 30 |
|---|---:|---:|
| Warm-up | 2 | 2 |
| Teach | 2 | 2 |
| Together | 2 | 2 |
| On your own | 6 | 6 |
| Partners | 2 | 1 |
| Exit ticket | 6 | 7 |
| **Total minutes** | **20** | **20** |

On day 29, allow one minute for introductions and 75 seconds per independent match. Test each partner match for 20 seconds and pack for 40 seconds. Keep the existing exit.

On day 30, switch partner roles after 30 seconds. For the exit, use prepared pockets, allow 45 seconds for placement, 15 seconds for each of the four heard speakers and 15 seconds for collection. Retain the five-minute feedback block. Keep the five-minute day 29 return inside independent work.

These are proposed shorter timings. They need a classroom trial. Trim surrounding prose to maintain the teacher word cap.

### 3. The day 32 At home view omits the independent use prompt

**`d032.md`, lines 64–68, 103–104 and 128–141.**

A child who missed only the use question needs `s05-R1b`. The parent is told to read the needed prompts and listen to a use before the drawing. That question appears only in the classroom instructions.

The student page contains the three circle prompts and two ordering prompts. The At home block names only `s05-R2b`. Under `scripts/lesson.py`, lines 2189–2193, automatic inclusion of every assessment question applies to Check days. Day 32 is a Respond day. The parent therefore receives neither the use prompt nor its look-fors.

**Exact fix.** Add `4. [[s05-R1b]]` after line 130, immediately before the new-scenes picture. Remove the generic scored-work sentence at line 141. Replace the relevant sentence at line 103 with:

> For a missed use, ask [[s05-R1b]]. Keep all three pictures available. Let your child draw the action alone.

Keep masking unneeded prompts. This change puts the student page at 60 words under the repository's counting method and supplies the parent with the original question and key.

## SOFT notes

1. **Damaged punctuation.** `d030.md`, lines 31, 39, 53, 57, 67, 91, 95, 118 and 133, `d031.md`, lines 29 and 79, and `d032.md`, lines 30, 50 and 102 contain literal question marks where quotation marks belong. Restore the quotation marks. Change `30 ? 5 seconds` to `30 children at 5 seconds each`. These characters are present in the source files.

2. **Screen identification.** `d030.md`, line 95. Give the teacher the exact mapping supplied by `u05-1.md`, line 26. The deep screen belongs beside the bell and the thin screen beside the clock. Read the location labels in displayed order without mentioning the depth or age.

3. **Language and sequence errors.** `d031.md`, lines 65 and 91, and `d032.md`, lines 42–52. Carry forward the section's direction to check understanding of *device*, *left*, *difference* and action words before attributing a miss to the computing concept. This matters particularly when a child correctly describes a change after reversing a strip.

4. **Grade 1 handoff.** `d032.md`, line 116. Change the instruction to “Send gains, remaining needs and unclear evidence with day 28 notes to grade 1.” The present wording expressly sends gains and unclear parts but leaves confirmed remaining needs implicit.

## For the layer above

The section and unit plans require both a fresh library-screen comparison on day 32 and explicit feedback on the deep-versus-thin school screens on day 30 (`u05-1.md`, lines 26–30, 49–52 and 98).

The two settings are distinct, but the same depth distinction and ordering rule recur. The library retry consequently provides weaker evidence of transfer than the reception-phone retry. Keep this consideration with the section and unit assessment design. The day follows the prescribed cases, so I have not counted it as a separate day fault.

The full-period allocation for collecting day 31 spoken evidence is arithmetically sound. Sixty answers at 20 seconds require 20 minutes, leaving four minutes of the 24-minute visit block for moving and recording. The shorter combined schedule leaves three minutes for that overhead across both days. Its feasibility remains untested.

## What I checked

I read the four day files in order, the section and unit plans, all 20 non-day pieces, the applicable course defaults and shorter-path rules, and the relevant rows of the requested CSVs. I also checked `handbacks.csv`, `sources.csv`, the relevant ledger entries and the day 28 handoff.

| Day | Distinct item IDs | Class minutes | Home minutes | Teacher prose words | Student words |
|---|---:|---:|---:|---:|---:|
| 29 | 8 | 30 | 18 | 438 | 1 |
| 30 | 12 | 30 | 20 | 443 | 1 |
| 31 | 7 | 30 | 20 | 410 | 45 |
| 32 | 9 | 30 | 20 | 449 | 59 |

Word counts follow the repository's source-counting method, including its treatment of headings, item references and markup.

- **Match.** All 36 distinct item references resolve to the intended day. All 40 associated wrong-answer rows resolve to registered errors or the general `x` category. The full-period part minutes, materials and safety headers agree with `days.csv`. Every named dependency exists.
- **Teaching.** Checked practice against the exit, assessment and retry cases, the two-sided handoffs, role changes, individual evidence, the rotating six and the one-adult timing. The full-period schedules fit the stated arithmetic.
- **Pages.** Checked student-page text, card titles and teacher notes, printed and spoken item assignments, the record sheet, and the generator's handling of home questions and answer keys. I found no answer disclosed in the student-facing text.
- **Sensitivity.** All four days identify the situations as invented for practice. The questions concern the pictured people and do not solicit personal disclosures. The examples avoid identifying a child as the mistake, ranking devices by worth or introducing named products.

**Gates.** `python -X utf8 scripts/frame.py check computer-science-kindergarten` returned zero failures and two existing pending-source markers. The full course gate writes output files, so I used the read-only fallback. The day-shape report flagged only days 9 and 10, outside this review.

### Outside sources checked

The credited historical examples are supported by the following references.

- The [1967 telephone instruction sheet, section 502-510-121](https://www.telephonecollectors.info/index.php/browse/bsps-bell-system/most-popular/502-sets-cb/10431-502-510-121-i1/file#page=1) documents desk and wall sets with twelve-button dialing.
- The [Computer History Museum's 2007 timeline](https://www.computerhistory.org/timeline/2007/) supports the portable touch-screen phone example.
- The museum's [1984 timeline](https://www.computerhistory.org/timeline/1984/) and [2010 timeline](https://www.computerhistory.org/timeline/2010/) support mouse-based drawing and tablet art respectively.
- [Video Displays in All Sizes](https://www.computerhistory.org/revolution/input-output/14/349) supports the historical transition from bulky displays to widespread flat panels. The day appropriately limits the comparison to particular examples.

### What I did not check

I did not render or judge images, build print files, test physical card fit, conduct a classroom trial or verify actual response speeds with children. The proposed shorter timings are calculated estimates. The anticipated error patterns are curriculum-author predictions, including error E explicitly identified in the section plan as memory-based. No historical finding in this report rests solely on memory.

No files were changed.

<!-- read-hashes {"day:computer-science-kindergarten:29": {"courses/computer-science-kindergarten/u05-1/d029.md": "3b94fd261b937091"}, "day:computer-science-kindergarten:30": {"courses/computer-science-kindergarten/u05-1/d030.md": "c069487dbc7dfb95"}, "day:computer-science-kindergarten:31": {"courses/computer-science-kindergarten/u05-1/d031.md": "8060728e7dd02a1f"}, "day:computer-science-kindergarten:32": {"courses/computer-science-kindergarten/u05-1/d032.md": "417f00975e2095e1"}} -->
