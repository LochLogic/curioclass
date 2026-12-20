STATUS: FAIL
RIPPLE: yes (repair the printed materials and align the assessment and shorter schedules before the affected day pages are cleared)

# Section 5.1. What the owner and the client need

Career Exploration, grades 6 to 8. Unit 5, Money and creative work. Days 59 to 68. Independent contributor read.

## FIRM faults

1. **The printed assessment changes the question numbers.** `short.md:14–20`, `keys.md:22–26`, `u05-1.md:47–56, 234–237`.

   The source numbers the four short cases 4 through 7 and the two released answers 1 and 3. The repository's piece renderer produces ordinary numbered lists starting at 1 in both files. I reproduced this using its Markdown conversion in memory. The student receives cases numbered 1 through 4. The teacher's second released answer appears as number 2, although it answers Q3. This contradicts `items.csv:218–225` and the assessment instructions.

   **Exact fix.** Replace the numbered list markers with literal bold labels `**Q4.**` through `**Q7.**` on the cases and `**Q1.**` and `**Q3.**` on the key. Retain the existing text and answers. I verified these labels survive conversion.

2. **The printed diagrams no longer support their keyed answers.** `shelf.md:18–30`, `bar.md:18, 24`, `crest.md:14–22`, `words.md:28–36`.

   The piece renderer converts consecutive underscores into character references before processing indented code. The code block then escapes those references. The resulting visible text includes literal `&#95;` strings. On the shelf model, the second design's intended 20-character rows grow to as many as 40 characters. It no longer fits the strip as `keys.md:20` says. The first percent bar grows from 33 to 145 characters. The crest and thumbnail are distorted too. This breaks the day 64 model and affects the day 65 independent check.

   **Exact fix.** Enclose each drawing in a raw HTML `<pre>` block, removing the four spaces of Markdown indentation. Preserve the original interior spacing and boundaries. I tested this conversion in memory. It restores the intended widths, including the first shelf design's overhang and the second design's fit.

3. **The supplied drawing spaces print as instructions to the renderer.** `music.md:24, 30`, `reflection.md:20`, `groups.md:38`.

   These are `piece: blank` files. Their conversion leaves `{sketch}` and `{small}` visible as literal text. In particular, the music-night sheet provides neither of its two promised sketch boxes. The two sketches constitute required practice 8 evidence under `s05.md:61, 90` and `items.csv:213`.

   **Exact fix.** Replace each `{sketch}` with `<div class="sketch tall"></div>` and `{small}` with `<div class="sketch"></div>`. These use existing print styles. I verified that the resulting markup contains two drawing spaces on Music night and one on each other sheet.

4. **The readiness repair directs students to the wrong cells.** `readiness.md:14`, `u05-1.md:147`.

   The sheet tells students to trace across the earlier Agriculture job card to pay and box the place and year above it. The actual card in `u04-1/map.md:16–26` has jobs in columns. Median pay is on row 22 and place and date are below it on row 25. Following the directions literally takes students away from the evidence they are supposed to locate.

   **Exact fix.** Replace line 14 with “Find one job in the Job row. Follow its column down to Median pay. In that same column, box the place and year in the Place and date row.” Preserve the fresh studio and district retries.

5. **The assessment marking procedure disagrees with the unit plan.** `u05-1.md:236–237`, `mark.md:14–18`.

   `s05.md:117` requires hands up by item to establish the short-item groups for Q1 and Q3. The section substitutes optional help signals. Students who miss an item and do not request help disappear from that count. The marking strip also has no explicit instruction to retain the two original responses before the assessment papers are secured.

   **Exact fix.** During the private check, have students copy their own Q1 and Q3 results onto the strip before surrendering the assessment. After all attempts are secure, reveal only those two keys, take the required hands-up count separately for each, and verify the grouping against the collected work after class. Keep all teacher-judged responses private.

6. **The shorter schedule reallocates minutes reserved by the unit plan.** `u05-1.md:259–262`, against `s05.md:94`.

   The seven-meeting day 62 totals 45 minutes, but the section removes five of the unit's 17 sorting and totaling minutes for a hiring-strip retry, then removes three of the eight owner-note, card and plan minutes for E62. On day 63 it takes five of the 15 arts-card minutes for the accounts repair. These are different tasks from those specified in the unit's folded budget.

   **Exact fix.** Preserve the unit's named work blocks. Integrate the day 62 retry into the receipt audit by having students classify an actual business entry while retrieving the clerk's duty, teller route and chosen habit. Count the independent second owner note as part of the reporting block. On day 63 use the opening bookkeeper comparison to repair the income-and-cost error before moving to the arts cards. Keep the separate exit papers and final collection time.

7. **The real-data sheets omit their intended school year.** `finance.md:12–14`, `arts.md:12–14`, `industry.md:12–14`, `nurse.md:12–14`.

   The course frame at line 13 requires each data sheet to name the school year it was built for. The sheets give a creation year and the wage observation date, but neither identifies the intended school year. `s05.md:135` supplies it.

   **Exact fix.** Add “Prepared for school year 2026 to 2027.” beside the existing annual verification reminder. Keep May 2025 as the wage observation date.

## SOFT notes

- **Practice 8 recording.** `record.md:8, 15–33`. The manual record can be copied for each feature, but the automatically generated end-item table gives P4 one cell by default. Add `lookfors: P4=3` to the record header so the three decisions required by `items.csv:213` are visible together.
- **Repair specificity.** `groups.md:16–22`. The Jobs retry directly tests geographic coverage and table reading. It gives less evidence about choosing by pay alone, assuming a degree is necessary or discounting an accessible workplace. Add one brief alternative retry for each of those errors, selected by the student's cue.
- **Teacher workload.** `u05-1.md:98, 175, 212, 237`. The stated after-class commitments total at least 435 minutes for 30 students across nine exit tickets, the two field-task feedback rounds and the assessment. That excludes readiness marking and additional filing feedback. Publish the combined estimate so a teacher can plan for it.
- **Class-size threshold.** `u05-1.md:98, 147`. Eleven misses is correct for 30. State “more than one third” alongside the example so smaller classes use the same rule.

## For the layer above

- **Protect the two-week habit interval on the 86-session path.** `scope-and-sequence.md:267–274`, `s05.md:5, 41`, `u05-1.md:259–262`. Folding days 61 and 64 leaves four meeting intervals between launch on 60 and closure on 66. At three uninterrupted meetings a week, this does not yield the full ten-school-day interval. The calendar needs to preserve the launch and closure dates explicitly, or assign an earlier launch with an equivalent independent first trial. Additional practice between closely spaced meetings cannot create the missing elapsed days.
- **Gentler handling of the register boundary.** `wrongs.csv:257` assigns `x` to the day 59 guided-practice answer that both payments went into the shop. `scripts/plan.py:881–883` permits `x` for an isolated slip that sorts to no group. This particular response could also indicate a persistent misunderstanding of payment direction. Consider registering that misconception if it is intended to guide reteaching. Every exit and end-of-unit wrong answer has a registered letter.
- **Source maintenance.** The [Department of Labor accommodation link](https://beta.dol.gov/policy-regulations/pay-benefits/employment-rights/nondiscrimination/reasonable-accommodations-disabilities) in `s05.md:150` did not open in this read. The [Equal Employment Opportunity Commission guidance](https://www.eeoc.gov/laws/guidance/enforcement-guidance-reasonable-accommodation-and-undue-hardship-under-ada) already listed in `sources.csv:128` supports the claim. Use that working reference or verify the older link in a browser.

## For the lower layers

These observations do not contribute to the section verdict.

- `d067.md:33, 118` permits an invented learner speaking in the first person for Q8. The section, `items.csv:225` and `data/progressions/cte.csv:81` ask for the student's own private learning experience. Preserve the neutral choice of a small event from today's work, with no personal details required. Remove the substitution of an invented learner for the assessed reflection.
- `d067.md:37–41` collects the responses before the silent comparison and repeats the optional help signal. Carry the corrected marking sequence into this page.
- `d062.md:78` and `d063.md:76` refer teachers to the folded schedule. Recheck those instructions after the minute allocations are reconciled.

## What I checked

### Assessment

I read all 34 named section pieces and the section plan in the requested order. I compared them with the unit plan, frame, scope and sequence, daily rows, item rows, materials, error register, wrong answers, handbacks and source records.

All 14 owned codes appear in the assessment rows. The portfolio choice preserves both clusters' independent assessment and the required design attachment. The new framing, pickup-sign and industry cases are distinct from the worked cases. I found no additional answer disclosure.

| Check | Independently calculated result |
|---|---|
| Missing slip model | $90 income, $40 costs, $50 profit |
| Percent retrieval and retry | 25%, 20% |
| April bike shop | $195 income, $125 costs, $70 profit |
| E62 | $18 loss |
| Q1 | $232 income, $123 costs, $109 profit |
| Q3 | $11,300 annual difference |
| Bakery repair | $27 profit |
| Unit 6 readiness | 9 bookings and United States, May 2025 |

### Sequence and classroom

All ten full-length days total 45 minutes. The shorter schedules also total 45 minutes per retained meeting, subject to the allocation and elapsed-time findings above. The five Understanding, three Application, one Check and one Respond days match `days.csv`. Counted section prose is 1,335 words against the 1,600-word cap.

The section names observable daily evidence, incoming models, withdrawal points, feedback returns and onward use. Paper, pencils, private folders and ordinary classroom seating suffice. Both room configurations have workable directions once the print defects are corrected. The masking, oral response, large-print, tactile and scribe alternatives preserve the intended work.

### Sensitivity and outside sources

The business cases avoid household finances. The family note allows invented or public workers, voluntary sharing and direct choice for students 18 or older. Jo and Val make work decisions. The section avoids assigning fixed learning styles or requiring disclosure of family circumstances.

I verified the five and six sub-cluster groupings against [Financial Services](https://careertech.org/career-clusters/financial-services/) and [Arts, Entertainment, & Design](https://careertech.org/career-clusters/arts-entertainment-design/).

The federal handbook supports the printed May 2025 wages, typical entry routes and industry figures for [bookkeeping clerks](https://www.bls.gov/ooh/office-and-administrative-support/bookkeeping-accounting-and-auditing-clerks.htm), [tellers](https://www.bls.gov/ooh/office-and-administrative-support/tellers.htm), [accountants and auditors](https://www.bls.gov/ooh/business-and-financial/accountants-and-auditors.htm), [graphic designers](https://www.bls.gov/ooh/arts-and-design/graphic-designers.htm), [printing press operators](https://www.bls.gov/ooh/about/data-for-occupations-not-covered-in-detail.htm), [art directors](https://www.bls.gov/ooh/arts-and-design/art-directors.htm) and [nursing assistants](https://www.bls.gov/ooh/healthcare/nursing-assistants.htm). The [federal copyright statement](https://www.bls.gov/opub/copyright-information.htm) supports reuse of the credited text and data.

I also consulted [Working with the Machine](https://www.afb.org/research-and-initiatives/ai-series/working-machine) and [Jessica Oddi's account of disabled design practice](https://www.jessicaoddi.com/index.html). The worker scenes remain identified as inventions.

### Gates and limits

- `frame.py check`, `plan.py check`, `unitplan.py check` and `skills.py check` passed for the course. The plan check covered 330 items and 361 wrong answers.
- The aggregate `gate.py --course` writes and replaces output directories, so I did not run it under the read-only instruction.
- I tested the affected Markdown conversions and proposed replacements in memory. I did not build PDFs, test physical print dimensions, conduct a classroom trial or perform a separate blind key read.
- Anticipated student errors and judgments about classroom pace remain from memory and professional judgment. The arithmetic, source figures and rendering findings were independently checked.

No files were created, edited or deleted.

<!-- read-hashes {"section:career-exploration-grades-6-to-8:5.1": {"courses/career-exploration-grades-6-to-8/u05-1/arts.md": "78e5de45a8936d2c", "courses/career-exploration-grades-6-to-8/u05-1/bar.md": "4e396eec5186b850", "courses/career-exploration-grades-6-to-8/u05-1/bike.md": "fb88f527dabf66b3", "courses/career-exploration-grades-6-to-8/u05-1/branch.md": "3e5d3765050320ef", "courses/career-exploration-grades-6-to-8/u05-1/coaching.md": "0c9b51920e34b682", "courses/career-exploration-grades-6-to-8/u05-1/crest.md": "3b357a94c6f39043", "courses/career-exploration-grades-6-to-8/u05-1/entry.md": "d6a3f19bd82e171d", "courses/career-exploration-grades-6-to-8/u05-1/family.md": "5c8b9c51cc9c8d48", "courses/career-exploration-grades-6-to-8/u05-1/festival.md": "0bf43bc37e93a0ae", "courses/career-exploration-grades-6-to-8/u05-1/finance.md": "0507883e8a30eb0a", "courses/career-exploration-grades-6-to-8/u05-1/folder.md": "ad9d2970fa57fda8", "courses/career-exploration-grades-6-to-8/u05-1/frame.md": "b69415b7a8543cec", "courses/career-exploration-grades-6-to-8/u05-1/groups.md": "84427b0a9e321285", "courses/career-exploration-grades-6-to-8/u05-1/habit.md": "5e7dea5e294cc25d", "courses/career-exploration-grades-6-to-8/u05-1/industry.md": "43435873a60056c1", "courses/career-exploration-grades-6-to-8/u05-1/keys.md": "c89bf75d9fd8bf51", "courses/career-exploration-grades-6-to-8/u05-1/map.md": "0a61f2202b3357a0", "courses/career-exploration-grades-6-to-8/u05-1/mark.md": "c33140c22a979d7e", "courses/career-exploration-grades-6-to-8/u05-1/model.md": "730f1ba1fb07f432", "courses/career-exploration-grades-6-to-8/u05-1/music.md": "2ec19fbff6e9cc6c", "courses/career-exploration-grades-6-to-8/u05-1/nurse.md": "86e9388701c1d7a0", "courses/career-exploration-grades-6-to-8/u05-1/opener.md": "2310f26e1aea7743", "courses/career-exploration-grades-6-to-8/u05-1/parcel.md": "cc33b34d4318d11c", "courses/career-exploration-grades-6-to-8/u05-1/pay.md": "07a6f04d68b1fee3", "courses/career-exploration-grades-6-to-8/u05-1/pickup.md": "549cf2d603e97180", "courses/career-exploration-grades-6-to-8/u05-1/plan.md": "b5e2bc620f7fc37e", "courses/career-exploration-grades-6-to-8/u05-1/readiness.md": "63b1238e740bffb5", "courses/career-exploration-grades-6-to-8/u05-1/record.md": "122b7d1f6b6248db", "courses/career-exploration-grades-6-to-8/u05-1/reflection.md": "6b88696f35d12efb", "courses/career-exploration-grades-6-to-8/u05-1/shelf.md": "cfbf0e6c15eddd92", "courses/career-exploration-grades-6-to-8/u05-1/short.md": "eccf803a00680ec9", "courses/career-exploration-grades-6-to-8/u05-1/strips.md": "8eee67e326069f5e", "courses/career-exploration-grades-6-to-8/u05-1/ticket.md": "7c4009aa0a0ab244", "courses/career-exploration-grades-6-to-8/u05-1/words.md": "74b3b96d5f4ff033", "docs/courses/career-exploration-grades-6-to-8/u05-1.md": "6390a34b6b498b9d"}} -->
