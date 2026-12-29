STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 13.1

## Reader: clock (its own verdict: fail)

I read the complete section plan, its 12 supporting pieces, the three day pages, the unit plan and the relevant course rules and data rows. I traced the full, shortened and once-weekly schedules for one adult and 30 children. The individual recheck for ten children fits. The alternative that calls for scanning the whole class again exceeds the available time on all three days, including the combined weekly session.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u13-1.md:57,69,85,101,107 | FIRM | timing | The many-misses branch directs the teacher to scan the class by rows again. At three seconds per mark, 30 marks take 90 seconds. Day 129 allows 30 seconds for that recheck. Its Together part takes 75 + 45 + 30 + 90 + 30 + 90 = 360 seconds against 300. Days 130 and 131 take at least 15 + 90 + 30 + 90 = 225 seconds against 180, even before the concluding gesture. Dropping the partner repeat leaves these parts unchanged. Weekly session one inherits the 60-second overrun from day 129. | Keep the initial 90-second individual scan. For up to ten misses, retain the individual recheck. For more than ten, model for everyone, have everyone repeat the move together and check ten previously missed responses individually in 30 seconds. Use the remaining 15 seconds on 130 and 131 for the common gesture. Make the same distinction in all three day headers and the weekly directions. |
| u13-1.md:34,55 | SOFT | one-adult | The separate supervised work is possible, but its cumulative demand is easy to underestimate. Ten unclear answers require eight minutes, ten persistent single misses require another ten, and ten double misses require twenty. Five minutes of concurrent unfinished work and private returns and collection are additional. The independent reading that occupies the other children has no named reading material in the section's supply rows. | Give the teacher a combined scheduling example. Reserve five minutes for unfinished work, eight per ten unclear answers, one minute per persistent error and two per dictation appointment, plus distribution and collection. Name the ordinary independent-reading books already in use and include them in the desk-kit note. |
| u13-1.md:51,55; loose.md:7; sort.md:7; talk.md:7 | SOFT | timing | The eight-minute preparation estimate has little allowance for the first assembly of the reusable sets, especially without printing. Fifteen pairs need 15 × (14 sort cards + 14 talk cards) = 420 separate cards, before the individual duplicate adhesive marks, slips and screens. Stack cutting helps with printed sets. Sketching replacements is a different workload. | Distinguish initial kit assembly from daily preparation. Give an advance preparation allowance for cutting, sorting and packing the 15 reusable sets and 30 individual mark sets. Specify a reduced drawing list and separate preparation estimate for the no-printer route. |

Counts: 1 FIRM, 2 SOFT.

Data fixes for the lead: In `materials.csv`, row `Rules desk kit`, append to `note` that each child uses an available independent-reading book during supervised clarification and persistent-error appointments. No change to the scheduled day minutes is needed.

For the layer above: none.

For the layers below: Day 130's independent task runs out of work. Day 129's individual sign coaching is tight. The shared recheck fault above also appears in all three day headers and is counted once here.

Checked / not checked:
- Checked the 20-minute schedules, the 18-minute versions, the weekly combination, the repair branches, the rotating observations, the private appointments and the physical materials.
- Weekly Partners fits its five minutes exactly. Its actions take 60 + 30 + 40 + 20 + 30 + 120 = 300 seconds. The weekly exit also fits its stated 30 + 120 + 30 seconds.
- Verified the referenced talk and calm cards exist and the day material names match the applicable `materials.csv` rows.
- Checked the seated activities, paper crossing, adult roles and disclosure arrangements for immediate safety problems. None found.
- Ran the course shape lookup. Mechanical gates, question quality, keys and general hand-off review were outside this reader's assignment. No outside source or memory-derived factual claim was needed. Timing estimates are desk calculations, not classroom measurements.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the section plan, all 12 non-day pieces, the unit plan, the applicable course rules and the supporting data. I traced the questions through the three days, including the home versions and the once-weekly route. Two FIRM findings concern answers available before children respond. The three exit situations themselves are fresh. The section needs revision before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u13-1.md:69, 107 | FIRM | key | The teacher says “Ask, then add” immediately before checking which move comes first. The only choices on `talk.md:11` are a question mark and a plus sign. Showing the question mark reproduces the answer just supplied. This breaks `lessons.txt` 50 and 55. The same sequence reaches `d129.md:47–51`. | Teach the two moves on a separate example earlier in Together. Present the low-kite proposal without repeating the ordered cue. Ask which card comes next, collect all choices, then say the cue and model the exchange. Use that order on the weekly route too. |
| u13-1.md:102–104, 109–111 | FIRM | key | `s13-P131-3` returns children to the identical seat decision they just discussed. The key at `items.csv:742` excludes only the pictured reason. A child can hear a partner defend daily choice because someone can move closer to see, then draw exactly that reason for daily choice. It even matches the keyed sample. Hiding the pictures leaves the spoken answer available. This breaks `lessons.txt` 46 and the brief's independent-case rule. | Give an unseen seating problem for solo work. For example, “In another class, two readers share one book. Choose a seat rule. Draw why it helps both readers.” Require the reason to explain how those readers can share. Update the weekly route, `d131.md:61,81` and the item row together. |
| u13-1.md:69, 115 | SOFT | content | The borrowing question expects recognition of a barrier. The story establishes that Jo shows a card to help track loans, but leaves the requirement to show one implicit. A child could reasonably imagine another way to record the loan. | Establish the invented condition before asking. “At this library, borrowers have to show a card so the desk can track each loan.” Keep the question about who might miss out. |
| u13-1.md:85 | SOFT | key | The finger check expects adding after the cloud reply. Neither the plan nor `d130.md:43–47` explicitly assigns a meaning to one finger and two fingers. The question and plus symbols on `talk.md:11` have no numbers. | Before the exchange say “One finger means ask. Two fingers mean add.” Point to the corresponding symbols, then present the exchange and collect the choice. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead:

- `items.csv:742`, `s13-P131-3`. Retain the ID, raise `version` to 2 and replace `stem` with “In another class, two readers share one book. Choose a seat rule. Draw why it helps both readers.” Set `answer` to “Partners sit side by side so both can see the pages.” Set `steps` to “Needed for has it: Show a seat rule and a reason explaining how it helps both readers share one book. Accept other workable arrangements and reasons.” Set `samples` to “Shown: Partners sit side by side so both can see the pages. | Not yet seen: I want that seat. (K)”
- `ledger.csv`, add the invented solo case for `u13-1`, day 131, kind `case`, entry `two readers sharing one book`, note `Independent seating decision with a reason tied to sharing the book. Invented.` Use the course's ledger writer.
- Retain the existing `wrongs.csv:883` example and error K. Its explanation still applies.

For the layer above: none

For the layers below: Apply the two section findings to days 129 and 131, including the home version of the independent seating question. Day-specific key findings appear below.

Checked / not checked:

- Checked section questions, practice cases, exit prompts, assessment items 1 and 2 as specified in the plan, answer keys, wrong-answer examples, supports and SVG drawing code.
- Checked the original case records in `source-map.csv:122–124`, `sources.csv:460–472,498` and the applicable `ledger.csv` entries. The questions use invented situations. No outside factual source was needed. Error L is explicitly marked from memory in `u13-1.md:45` and `errors.csv:167`.
- Checked for unsafe questions and required personal disclosure. Found none.
- Left mechanical checks, timing and hand-offs to the other readers as directed. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the section plan, all 12 pieces, the unit plan, the relevant course rules and ledger rows, and the receiving pages for its handoffs. The ordinary sequence carries the three exit goals forward. The once-weekly version lacks the preparation instructions needed to assemble its combined lesson, and the section still has a promised retrieval question missing from the item ledger.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u13-1.md:107-111 | FIRM | lost | The weekly session starts from day 129 but also requires day 130's individual painter pictures, day 131's bare room and rug pictures, solo drawing space and E131 ticket. Day 129's print instructions prepare E129 instead. The combined version never names the additional student sheets or tells the teacher to substitute the E131 ticket. This breaks the brief's alternative-calendar requirement. | Add a weekly preparation line naming the day 129 practice set, day 130 student page, Places to notice, Ideas to trade, talk turn card, Disagree frame, day 131 student page, Loose story marks and View X131. Prepare 30 numbered two-bubble E131 slips instead of E129 and E130. |
| s13.md:48, u13-1.md:69, items.csv:718-721,736-737 | FIRM | lost | The unit promises the spoken Sal library and bus greeting question. The section assigns it 45 seconds and day 129 calls for both responses, but none of the six day 129 practice rows holds it. LESSON-DAY.md:54-56 requires every question children answer to have an item row. | Add the spoken Sal practice item described below and reference it at d129.md:45. Keep the desk and bus-stop retry. |
| u13-1.md:10, opener.md:10-12 | SOFT | content | The before-teaching note distinguishes a town library's rules from a school library's rules. The opener uses both settings but leaves that distinction implicit. | Add “The town library and the school library can have different rules. Use the rule in each picture.” to the opener. |
| u13-1.md:111, u13-2.md:169 | SOFT | handoff | The weekly plan sends E131 onward, but the next weekly session calls its first four minutes only “retrieval.” The ordinary day 132 opening supplies the actual return and kite replay. | Specify that weekly session two keeps day 132's first minute for returning E131 and replaying the low-kite exchange, followed by three minutes for puzzle club. |

Counts: 2 FIRM, 2 SOFT

Data fixes for the lead:

- Add `items.csv` row `s13-P129-7`, stretch `13`, unit `13.1`, day `129`, check `practice`, n `7`, code `CASEL.Social Awareness.7`, part `place`, judged `teacher`, path `spoken`, version `1`, skill `g2-soc-read-situation`. Stem “How could Sal greet someone at the library? On the bus?” Answer “A quiet greeting at the library and a regular greeting on the bus.” Require a fitting greeting in each setting and accept equivalent gestures.
- Add the corresponding `wrongs.csv` row for `s13-P129-7`, shown “Shout a greeting in the library and on the bus.”, error `x`, with the two-setting look-for above.

For the layer above: none.

For the layers below: Correct the handback allocations, home supports and day 129 partner instructions identified in the days report. Reference the new Sal item on day 129.

Checked / not checked:

- Checked the section's day blocks, routines, contrasts, carried and withdrawn supports, cuts, supplies, exits, error routes, weekly sequence and family note against the named layers.
- Verified the receiving assessment items at d134.md:56-58 and d135.md:36-55, the response work at d136.md:21,44-70, and the later talk sample in days.csv:149.
- Both verbose day-shape reports ran. Neither identified section 13.1 or days 129-131. The single course plan finding concerns section 3.2.
- The full filtered lesson check stopped because no writable temporary directory was available. The frame check returned zero failures. The scoped lesson checker with printing disabled returned zero failures for all 12 pieces and three days.
- No independent timing audit, blind key solve or rendered print inspection. No outside source was needed for this assignment. Error L is expressly marked from memory in the section and register.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:13.1": {"courses/social-and-emotional-learning-grades-k-to-2/u13-1/family.md": "553076d1c575328b", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/frame.md": "e0bdda5d32f4fc56", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/library.md": "422ebc5c694871e0", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/loose.md": "19da26f9524f9c6f", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/opener.md": "0e547908394d069c", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/record.md": "1ae8fc4c5737e80f", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/rooms.md": "7713474a8d86135e", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/sort.md": "853027b6826c5b9a", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/talk.md": "3da3dc74ddadba3d", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/viewx129.md": "8324535a2b91976f", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/viewx130.md": "9502a20feff11d06", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/viewx131.md": "da241706fe96ef0d", "docs/courses/social-and-emotional-learning-grades-k-to-2/u13-1.md": "8340b2702459977d"}} -->
