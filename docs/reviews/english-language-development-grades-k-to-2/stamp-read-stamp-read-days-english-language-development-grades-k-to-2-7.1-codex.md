STATUS: FAIL
RIPPLE: none

# Section 7.1, days 161 to 184

**Course:** `english-language-development-grades-k-to-2`  
**Independent contributor read:** December 19, 2026

The 24 full-day schedules add up correctly. The progression from describing tools to composing a fact page is coherent, and the reserved assessment cases remain separate from instruction. The shorter schedules, missing spoken prompts, answer disclosures and adaptation credit require correction before a pass.

## FIRM faults

### 1. The 20-minute assessment path cannot run as printed

**Files and lines:** `d180.md:66`, `d181.md:34-44,68`, `d182.md:22-44,68`, `d183.md:22-42,66`, `d184.md:23-47,71`.

The unit plan, `s07.md:167`, explicitly requires the shorter path in `scope-and-sequence.md:203-207`. It spreads the 30 individual visits across days 180 to 184.

The day pages retain all ten visits on each of days 181, 182 and 183. Those visits alone consume 20 minutes each day. Preseating children and preplacing packets cannot recover the additional ten minutes. Day 180 provides no early listening group, and day 184 begins returning results before the shorter path's final visits could occur.

**Exact fix:** Replace the five abbreviated shortening suggestions with a coordinated schedule. One possible allocation for the section writer to reconcile with the upper layer is:

| Day | Individual visits | Visit minutes | Remaining minutes |
|---|---:|---:|---:|
| 180 | 5 | 10 | 10 |
| 181 | 7 | 14 | 6 |
| 182 | 6 | 12 | 8 |
| 183 | 7 | 14 | 6 |
| 184 | 5 | 10 | 10 |
| **Total** | **30** | **60** | **40** |

On 180 give the first twelve children the heard portion before beginning their visits, with the other children composing independently. On 182 give the remaining eighteen their first hearing. Preserve one administration of each item per child. On 184 finish the last five visits before returning results, then use parallel practice groups and the fresh retry.

Specify the remaining teaching, composition, dictation, collection and response minutes explicitly. The allocation above establishes visit capacity only. The shorter instructional schedule still needs an upper-layer resolution.

### 2. The short-year fold-ins are missing

**Files and lines:** `d173.md:66`, `d174.md:24-42,66`, `d178.md:66`, `d179.md:24-42,66`.

` s07.md:167` folds day 173 into the first ten minutes of 174 and day 178 into the first ten minutes of 179. The scope and sequence requires the receiving day to open with the omitted day's cards.

Instead, 174 opens by returning the sponge telling from 173, and 179 opens by returning the timer exchange from 178. Neither response exists if its day was omitted. Both receiving days already allocate all 30 minutes.

**Exact fix:** Add a short-year branch to each receiving day and identify it on the omitted day.

- On 174 open with the broom and magnifier sentence strips, rehearse the facts and closing, and give the sponge telling before returning to the watering can.
- On 179 open with the mapped watering can question chunks, rehearse questions and replies, and give the timer exchange before moving to the roller self-check.

Budget ten minutes for each incorporated round and twenty for the receiving day's remaining work. Integrate feedback from the incorporated ticket into the transition. Preserve both fresh assessment cases and remove instructions to return previously collected work that the short-year class never produced.

### 3. The teacher-page generator drops required assessment prompts

**Files and lines:** `d182.md:40`, `d183.md:34`, `d184.md:47`. Also affects `d181.md:34`, which borrows the day 182 script.

The references exist in `items.csv`, but `scripts/lesson.py:1206-1211` replaces an item reference following ordinary sentence text with its short identifier. I checked the actual substitution before Markdown rendering.

The teacher receives “then give and observe item I6” instead of the spoken folder command. Day 183 has the same problem with I6b. Day 184 loses the actual prompts for R184b, R184c and R184d.

The separate key contains the words. The teacher script required by the day does not. This violates the stand-alone rule in `LESSON-DAY.md:295-296` and compromises the identical administration of the three conference groups.

**Exact fix:** End the setup sentence before each reference and place the reference at the beginning of a new paragraph. For example, on 182 use:

```md
In 25 seconds hide both views, reset the card in the tray and put the folder away from the tray. Give this direction and observe both actions.

[[s07-I6]]
```

Use `[[s07-I6b]]` on 183 with the existing instruction to omit the roster heading. On 184 put all six retry references on separate lines beneath their respective setup instructions. Keep answers on the teacher copy.

Apply the same sentence break before `[[s07-P163-3]]` at `d163.md:38`. Its piece note currently supplies the missing question, so that occurrence alone would be SOFT.

### 4. Two student-page labels disclose the answers to practice questions

**Files and lines:** `d162.md:38,94` and `d167.md:30,90`.

- On 162, `s07-P162-3` asks which part of the broom people hold. The student's response space is already labeled **The handle**, the keyed answer in `items.csv:487`. The teacher must read all print aloud.
- On 167, `s07-P167-1` asks children to identify the referent of *they*. The response space says **Two wagons**, which supplies the object and number required by `items.csv:494`.

These are practice disclosures. The subsequent eraser and marker exit tickets remain fresh. The student-page rule in `LESSON-DAY.md:217` nevertheless prohibits printed answers.

**Exact fix:** Replace **The handle** with **The part I chose** and **Two wagons** with **What they means** or **My picture**. Keep the questions, keys, drawings and gestures unchanged.

### 5. The home version requires missing oral practice material

**Files and lines:** `d162.md:54-58`, `d163.md:54-58`, `d176.md:54-58`.

On 162 the adult is told to speak three broom lines but receives only the question. On 163 the adult must read the two picture rows, but `questions.md` prints question marks and pictures. Its actual questions are in the teacher note and practice rows. The generated home view pulls only the referenced exit question. On 176 the adult is asked to trade and repeat both steps after being given only the first one.

A parent following the prescribed home view must invent missing instructional language.

**Exact fix:** Supply the practice exchange or commands directly in the parent-facing **Say** and **Try** instructions.

- **162:** “Our broom has a handle.” “What does the broom move?” “It moves dust.”
- **163:** Ask “What sweeps dust?” for the first row and “What catches the dust?” for the second. Expect the broom and dustpan respectively.
- **176:** “First get the pad. Then put it on the rug.” Have the listener repeat both steps before acting.

Keep the exit pictures covered during these demonstrations. All three home blocks have room under the 170-word cap.

### 6. Day 166's adaptation credit contradicts its header

**File and lines:** `d166.md:11,84`.

The header says `credit: ours`. The teacher credit identifies an adapted sentence-study routine but omits the license link and change statement. Consequently the generated foot treats the day as wholly original.

The adaptation is explicitly recorded in `days.csv:167`, `sources.csv:190`, `s07.md:181` and `u07-1.md:200`. The required credit format is in `LESSON-DAY.md:280-294` and `docs/sources/BASE-TEXTS.md:86-96`.

The [2017 curriculum licensing terms](https://www.eleducation.org/terms-of-use) confirm the applicable license. The [supporting guide, pages 6 to 7](https://el-education-production.s3.amazonaws.com/media/documents/CurriculumTools_SupportingEnglishLanguageLearners_0119.pdf#page=6) describes the sentence routine.

**Exact fix:** Use the following identical credit in the header and teacher Credit section, with the source name confined to the credit.

> Sentence study adapted from EL Education K-5 Language Arts Curriculum (2017), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changed by Curio Class.

Use the literal license URL in the header so the generated foot carries it. Keep the original wheelbarrow recast and the existing item IDs.

### 7. The mixed-grade teaching instruction is absent

**Files and lines:** All 24 days, **Other rooms**. Lines 50 on 161, 164, 166, 168, 169 and 172, lines 48 on 181 and 182, line 51 on 184, and lines 46 on the remaining days.

`frame.md:120-123` expressly requires the teacher page to state which year a mixed-grade group uses. `u07-1.md:451` confirms the youngest grade's year. Neither the day pages nor the opener gives that direction.

This matters particularly in this section, which opens the grade 1 year inside a three-year course.

**Exact fix:** Replace the repeated Other rooms sentence with “Sketch on paper. Project practice only. Mixed grades use the youngest grade’s year.” Trim a few repeated setup words where necessary to retain the teacher prose cap.

## SOFT notes

1. **Spoken-ticket rotation.** `d161.md:46`, `d166.md:46`, `d167.md:42`, `d168.md:46`, `d169.md:46`, `d172.md:46`, `d173.md:42`, `d176.md:42`. Six 45-second observations consume the entire 4½-minute observation window. Specify that collection starts with finished pairs while the final listener echoes. Otherwise the last echo extends into collection without an explicit plan.

2. **Direction timing.** `d170.md:42` gives 45 seconds for speaking and 45 for following, then allocates 4½ minutes to six observed turns. The instruction to act during the direction makes a concurrent interpretation possible. State explicitly that each observed turn is one shared 45-second window. Six sequential 90-second turns would consume nine minutes.

3. **Picture words.** `d162.md:38`, `d167.md:38`, `d175.md:38`. The mixed bank names tools. It does not print separate handle, movement or spout words. The kit includes blank symbols, so these activities can run. Tell adults to prepare the needed loose symbols from those blanks and name them aloud.

4. **Removable frames.** Days 164, 166 to 169, 172, 174, 176 and 177 name sentence frames under Words and supports. The frames exist on `frames.md` rather than on the student sheets themselves. Describe placing the appropriate removable strip beside the student's work space, then withdrawing it on the scheduled day. This preserves the planned differentiation while addressing `LESSON-DAY.md:207-208`.

5. **Final roster numbering.** `d183.md:28-34`. The last-visit items have `n` values 1, 2 and 3 in `items.csv:480-482`, although they represent assessment items 4, 5 and 6. Add “Use record columns 4, 5 and 6” beside the instruction to skip the roster heading. This prevents accidental overwriting of the earlier evidence.

6. **Unheard cloth responses.** `d184.md:43`. Day 181 observes only one pair. Replace “Return day 181 tickets including unheard pairs” with “Replay the invented cloth contrast for everyone. Give private feedback only on observed turns.” Leave unheard cells blank.

7. **Repair for error L.** `d184.md:43,47`. Require a fresh two-step broom direction incorporating its use during the workshop. A successful badge-placement retry demonstrates direction and location, but cannot independently establish that the child now communicates a tool's use.

## For the layer above

- **Shorter schedules.** `u07-1.md:379-431` supplies only the full-period conference and workshop schedules. The unit delegates the 20-minute version to the scope, which establishes the distribution without allocating the visits or the compressed response workshops. Reconcile the proposed shorter path before treating it as teachable. In particular, day 180's early assessment access and day 184's delayed return affect the materials schedule and handbacks.
- **Level 1 and 2 withdrawal.** `scope-and-sequence.md:26-28` describes losing the cloze at independent production. `s07.md:19`, `u07-1.md:114` and the day 180 row retain it through day 180. Day 180 follows its immediate references. Clarify the scope wording upstream.
- **Day 205 handback.** `handbacks.csv:191` sends the day 184 retries to a three-minute return on 205. The existing section 8.1 plan at `u08-1.md:349` already assigns those minutes to returning its own assessment work, explaining feedback and offering a reread. Reconcile the receiving slot before writing day 205. Day 184 accurately reports the current ledger, and day 185 correctly receives no repair.
- **Picture bank during assessment.** `bank.md` contains nine familiar tool names and blank alternatives. Confirm that the intended level 1 and 2 support is functional for the reserved assessment without introducing its answers into practice. Preserve access aids and the restriction on revealing the assessment content early.

## Late leans

| Link | Ruling | Evidence |
|---|---|---|
| `g1-la-inform` → `e1-main-topic` | **(d) Stands** | Day 164 teaches heading and caption on the class's own page. Day 165 models the topic map. No independent host reading lesson is assumed. |
| `g1-la-inform` → `e1-sentences` | **(d) Stands** | Day 166 explicitly models the pronoun, modal and action phrase. Days 171 and 172 teach the closing. |
| `g1-si-inform` → `e1-describe-present` | **(d) Stands** | Days 161 to 163 establish the exchange. Days 168 to 170 model and rehearse ordered directions with a listener. |
| `g1-la-inform` → `e1-informative` | **(d) Stands, overlapping link** | Early work supplies its own oral model. The shared fact-page construction on 171 occurs after the host's reported introduction. |

None of these links independently blocks the section.

## What I checked

- Read all 24 day files in order, including teacher, student, home, support, extension and handoff sections.
- Read both plans, all 50 non-day pieces, the five requested CSVs, the handback and source records, relevant scope and frame provisions, and the two host passages.
- Compared all 124 timed parts against the section blocks and day rows. Every full day totals 30 minutes. Home totals are 20 minutes except day 182, which totals 25.
- Matched 90 item references to 60 distinct rows, comprising 24 practice rows, 27 exit or retry rows and nine assessment rows. Every referenced item exists and has a corresponding wrong-answer record.
- Verified all 295 listed file dependencies exist. Checked the printed text and teacher notes of the cards, including the reserved listening and response pieces.
- Confirmed the two host extracts match `g1-u1-02.md:24,36`. The binder-clip article and both final direction setups remain reserved. The roller judgment uses the child's newly made page as planned.
- Checked the full-period conference arithmetic. Ten two-minute visits fit the allotted twenty minutes, with no additional transition reserve. The first ten receive the listening items before their telling.
- Found no required disclosure of family work, finances, migration, religion, personal experiences or home-language identity. The invented-case statements, voluntary language use, private turns and adult handling of working tools are present.

**Gate result:** The course gate stopped before creating its output directory under the read-only restriction. `python -X utf8 scripts/frame.py check english-language-development-grades-k-to-2` passed with **0 failures**.

The required school-year pack ran. I also ran the section's source-level day and piece checks in memory with rendering disabled because the installed Python lacks the Markdown package. They returned no structural failures and four notes about unwritten receiving days. Teacher prose ranged from 409 to 445 words, student prose from 12 to 39, and home prose from 99 to 152.

### Outside sources

- The [University of Delaware's Spanish subject-pronoun reference](https://www1.udel.edu/leipzig/Assistant/prosujeto.htm) supports the understood subject in *Pueden mover ladrillos*.
- The [Royal Horticultural Society's watering guidance](https://www.rhs.org.uk/get-involved/grow-with-it/pdfs/grow-to-eat-zine.pdf#page=13) supports the watering rose terminology and gentle watering example.
- The [federal eligibility rule](https://www.law.cornell.edu/cfr/text/34/300.306) and [multilingual communication guidance](https://www.asha.org/practice-portal/professional-issues/multilingual-service-delivery) support the distinction between learning English and evidence of a disability.
- The [national child abuse support service](https://childhelphotline.org/) confirms its counseling role. The classroom directions separately retain school reporting procedures.
- The curriculum licensing terms and sentence-study guide are linked under finding 6.

### Limits and memory

Ordinary classroom-tool functions and everyday English examples were judged from general knowledge. The substantive outside claims listed above were checked against linked sources. No previous review verdict was used.

I did not judge artwork, inspect rendered print pagination, conduct a separate Spanish-language review, or observe children completing the lessons. Timing findings are based on the written schedules and arithmetic, not classroom trials.

No files were changed, created or deleted.

<!-- read-hashes {"day:english-language-development-grades-k-to-2:161": {"courses/english-language-development-grades-k-to-2/u07-1/d161.md": "88c616f94a0ff868"}, "day:english-language-development-grades-k-to-2:162": {"courses/english-language-development-grades-k-to-2/u07-1/d162.md": "b228a609bc652c8f"}, "day:english-language-development-grades-k-to-2:163": {"courses/english-language-development-grades-k-to-2/u07-1/d163.md": "746e0f9de9e6c965"}, "day:english-language-development-grades-k-to-2:164": {"courses/english-language-development-grades-k-to-2/u07-1/d164.md": "c0d605e63c884f40"}, "day:english-language-development-grades-k-to-2:165": {"courses/english-language-development-grades-k-to-2/u07-1/d165.md": "4a24f3ae2d3eb480"}, "day:english-language-development-grades-k-to-2:166": {"courses/english-language-development-grades-k-to-2/u07-1/d166.md": "ee6fcbe481cad1be"}, "day:english-language-development-grades-k-to-2:167": {"courses/english-language-development-grades-k-to-2/u07-1/d167.md": "9209a9dd3d40446e"}, "day:english-language-development-grades-k-to-2:168": {"courses/english-language-development-grades-k-to-2/u07-1/d168.md": "6418326b3be6589f"}, "day:english-language-development-grades-k-to-2:169": {"courses/english-language-development-grades-k-to-2/u07-1/d169.md": "544cd23b326135ce"}, "day:english-language-development-grades-k-to-2:170": {"courses/english-language-development-grades-k-to-2/u07-1/d170.md": "0466307ec25f87e4"}, "day:english-language-development-grades-k-to-2:171": {"courses/english-language-development-grades-k-to-2/u07-1/d171.md": "3bc6563b5a8c54ae"}, "day:english-language-development-grades-k-to-2:172": {"courses/english-language-development-grades-k-to-2/u07-1/d172.md": "e4698775973f0ec7"}, "day:english-language-development-grades-k-to-2:173": {"courses/english-language-development-grades-k-to-2/u07-1/d173.md": "b655cac606953b7d"}, "day:english-language-development-grades-k-to-2:174": {"courses/english-language-development-grades-k-to-2/u07-1/d174.md": "5576332e2332d00d"}, "day:english-language-development-grades-k-to-2:175": {"courses/english-language-development-grades-k-to-2/u07-1/d175.md": "0a8178431473f1b4"}, "day:english-language-development-grades-k-to-2:176": {"courses/english-language-development-grades-k-to-2/u07-1/d176.md": "050a9859b7696b95"}, "day:english-language-development-grades-k-to-2:177": {"courses/english-language-development-grades-k-to-2/u07-1/d177.md": "e3dda509a68c0d8f"}, "day:english-language-development-grades-k-to-2:178": {"courses/english-language-development-grades-k-to-2/u07-1/d178.md": "619d85008b0d67ea"}, "day:english-language-development-grades-k-to-2:179": {"courses/english-language-development-grades-k-to-2/u07-1/d179.md": "613a4f4ca60b6710"}, "day:english-language-development-grades-k-to-2:180": {"courses/english-language-development-grades-k-to-2/u07-1/d180.md": "e32fbbeb187d2534"}, "day:english-language-development-grades-k-to-2:181": {"courses/english-language-development-grades-k-to-2/u07-1/d181.md": "29b56ffb75e11897"}, "day:english-language-development-grades-k-to-2:182": {"courses/english-language-development-grades-k-to-2/u07-1/d182.md": "b77c6502d9fc2e62"}, "day:english-language-development-grades-k-to-2:183": {"courses/english-language-development-grades-k-to-2/u07-1/d183.md": "aee87943f9dfe3c7"}, "day:english-language-development-grades-k-to-2:184": {"courses/english-language-development-grades-k-to-2/u07-1/d184.md": "d3c2ee3e0de04140"}} -->
