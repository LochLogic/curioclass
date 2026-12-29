STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 13.1

## Reader: clock (its own verdict: fail)

I read the section plan, all 11 supporting pieces, the unit plan, the applicable course rules and ledger rows, and days 129 through 131. The section has four timing faults. The two-minute checks leave no time for correction on the miss path, the first exit requires private checks that cannot fit, the room and seat exchanges leave no transition time, and the weekly exit loses answering time. The ordinary schedules total 20 minutes and the shortened schedules total 18 minutes before accounting for these faults.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u13-1.md:67,83,99 | FIRM | timing | The last two minutes of Together on 129 and the entire two minutes on 130 and 131 must accommodate the individual scan and the modeled response to a miss. Thirty first looks at three seconds take 90 seconds. Ten second looks take another 30. That exhausts 120 seconds before the teacher introduces the choice, replays the answer or demonstrates the correction. Day 129 also puts Nico's retrieval and the disagree frame in those same two minutes. Dropping the optional partner repeat leaves this unchanged. | On 129 divide Together into 75 seconds for rules, 45 for greetings and the display, and 180 for talk and checking. On 130 and 131 give Together 150 seconds, with 15 for introducing the choice, 90 for the scan, 15 for correction and 30 for rechecking misses. Take 30 seconds from the first Partners block on each day. On 130 retain both 90-second exchanges and give the intervening sort 90 seconds including transitions. On 131 use the revised allocation below. |
| u13-1.md:71 | FIRM | one-adult | E129 directs the teacher to check unclear gestures privately as slips come in. Two minutes of individual answering leave 60 seconds for reading, collecting, clearing and recording. At the 45 seconds per unclear response specified in d129.md:22 and handbacks.csv:129, just two private checks take 90 seconds. Even before reading and collection, 120 + 90 = 210 seconds against 180. | Replace the private collection checks with a direction to flag unclear slips during marking and hear those children privately at supervised work time before day 130 feedback. Keep the full two minutes of answering and specify the work for classmates during clarification. |
| u13-1.md:100–101 | FIRM | timing | The first Partners block assigns 180 seconds to the two rooms and 2 × 60 seconds to the rug turns. That is all 300 seconds. Restoring the two covered supports, assigning opposite positions and asking the seat question must happen between those activities. Even 10 seconds makes 310. The optional switch also promises 2 × 60 seconds after switching in a 120-second block. The first overrun remains when the switch is cut. | In the revised 270-second first block, use four 30-second room turns, 15 seconds to check the two costs, 15 seconds to restore supports and assign positions with the seat prompt, then two 60-second rug turns. In the repeat give 10 seconds to reverse positions and 55 seconds per listener. State these exceptions to the general turn lengths. |
| u13-1.md:103,105 | FIRM | timing | The weekly schedule totals 4 + 6 + 4 + 3 + 2 + 1 = 20 minutes. It gives E131 two minutes, while line 103 promises two minutes for the children's two messages alone. The teacher still has to uncover the pictures, voice the two positions and read the prompt. Even 15 seconds for this makes the exit 135 seconds against 120. The final minute is already allocated to gathering. | Give the rug exchange 2½ minutes, E131 2½ minutes and gathering one minute. Use 30 seconds to set up the opposing positions and two 60-second turns. At the exit allow 30 seconds for uncovering and reading, then the full 120 seconds alone. |
| u13-1.md:19,55,70,86 | SOFT | other | The section provides 15 pair folders and permits independent answers made with loose pictures. The sort is issued per pair, and the exits are folded and collected. The plan leaves unclear how two children independently reuse the same action cards or preserve an arrangement through collection. Individual scrap and pencils make a workable alternative possible. | Keep the shared cards for pairs. For solo sorting, have each child mark a separate copy of the day's action pictures or draw the placements on scrap. Have children trace or copy loose-symbol placements onto their slips before folding, with a private recording option for children needing a scribe. |

Counts: 4 FIRM, 1 SOFT

Data fixes for the lead: In days.csv rows 130 and 131, synchronize `check_min` and `opens_min` with the revised Together and Partners allocations. If the ledger requires whole minutes, use Together 3 and the first Partners block 4, with a corresponding whole-minute revision to the section and day instructions. Keep both five-minute hand-backs and the three-minute independent blocks. No change to exit items or handbacks.csv is needed.

For the layer above: none. The unit's 20-minute limit and once-weekly arrangement can accommodate the work through reallocation.

For the layers below: Apply the Together changes to d129.md:43–51, d130.md:41–55 and d131.md:41–53. Apply the room and rug revisions to d131.md:49–57. Retain day 129's existing later clarification route. The separate day-level supervision finding below also needs repair.

Checked / not checked:
- Checked each full schedule, shortened schedule, weekly combination, home alternative, observation rotation, return, repair, collection and marking allocation for one adult and 30 children where applicable.
- Checked the supporting pages, the inherited talk turn card, the individual and pair material quantities, and the paper exit generation rules.
- Ran the read-only course shape command. Mechanical reports and lesson checks were left to the other readers as assigned.
- Checked seated movement, handling of pieces, private participation and disclosure arrangements. No additional unsafe action found.
- Timing figures are calculated estimates using the brief's assumptions and the pages' stated durations. No classroom trial or outside source was used. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: questions (its own verdict: fail)

I read the full section plan, all twelve supporting pieces, the carried talk turn card, the unit plan and the relevant course and data records. I solved the questions against the spoken scenes and inspected the SVG drawing code. The section needs revision before the final read. Two independent tasks repeat rehearsed cases, two practice questions supply their own answers, one pictured rule makes a keyed wrong answer defensible, and the first exit does not require the consequence its evidence record claims.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u13-1.md:21, items.csv:677 | FIRM | key | `days.csv:130` assigns “what goes wrong without each” to `s13-X129`. The key accepts a question about placement alone. A child can draw umbrellas on the floor and then in pots and ask “Can the pots go by the doors?” That earns credit without identifying anything that could go wrong. The scene itself supplies both placements. | Keep the two pictures and Pip's proposal. Ask “Make Pip a before-and-after picture question about a problem the pots might prevent.” Require a plausible problem linked to the change and a question about it. Accept a pictured problem with a questioning gesture. |
| sort.md:11, u13-1.md:84,109 | FIRM | key | `s13-P130-2` asks “Which group uses the bags?” The puppet card and town picnic card contain the identical handled bag drawing. The student page repeats both at `d130.md:116`. `wrongs.csv:861` explicitly rejects “Everyone in town,” although the town cleanup picture supports that answer. The spoken rule also supplies “Our class” immediately before the question. | Distinguish the pictured actions and ask about the puppet rule explicitly. Give the situation “Only the children in Room 4 put their puppets in bags.” Ask “Does the puppet rule belong to one class, the whole school or the town?” Use a cleanup cloth or cleared table on the picnic card. |
| u13-1.md:67, opener.md:10 | FIRM | key | “Who might miss borrowing without a card?” and “Who could miss out without a card?” contain the answer required by `s13-P129-3`, “Someone without a card.” The day itself has a better question at `d129.md:43`. | Use the existing item wording “Who might miss out on borrowing?” in both places. Keep Jo's card and the explanation of the loan record. |
| u13-1.md:82, items.csv:722 | FIRM | key | The puppet suggests low clouds. “What could you reply about?” accepts the cloud detail just spoken. Pointing to the clouds or repeating “low clouds” satisfies the key without producing the reply required by `s13.md:49`. | Ask “What could you say back to the puppet about that idea?” Require a related reply that adds a comment or asks a question. Accept gestures that communicate a reply. Update the home version too. |
| u13-1.md:67-70 | FIRM | content | Every placement and risk in the day 129 independent sort has already been supplied in the model and rehearsed with a partner. “Sort the actions again” explicitly repeats those cases. Hiding them leaves a memorized answer available. This breaks `lessons.txt:43`, which requires a new independent case. | Reserve three new rule pictures for independent work. For example, one room caps its markers, every classroom returns lunch trays, and visitors at every town park put litter in bins. Have each child sort the new actions and show one possible loss. Use them at home too. |
| u13-1.md:84-86 | FIRM | content | Day 130 independently repeats both the easel guidance and a disputed placement from Partners. A child can repeat the precise gesture and placement just seen. Neither independent task meets the new-case requirement in `lessons.txt:43`. | Reserve a newcomer looking for a place at a puzzle table, with an open place and an occupied place. Supply a fresh rule to sort, such as every classroom returning playground ropes after recess. Require an independent helpful gesture and placement. |
| talk.md:7,11, u13-1.md:100 | SOFT | content | The rug cards distinguish a single square from three dots. They communicate the two positions, but the drawing code contains no separate explanation of why someone prefers either position. “Cover reasons until asked” leaves the adult to supply the explanation. | Give each position a separate revealable reason picture and a spoken line. For fixed seats, use “I can find my place quickly.” For daily choice, use “We can take turns sitting near the front.” |

Counts: 6 FIRM, 1 SOFT

Data fixes for the lead:
- `items.csv:677`, `s13-X129`, change the stem and required evidence as above. Keep the current puddle example. Add a sample showing that placement alone does not establish a possible loss. Update `wrongs.csv:802-803` to carry the revised look-fors.
- `items.csv:722`, `s13-P130-1`, change the stem as above. Use “Could we draw one near the roof?” as a meeting sample. Require an on-topic response beyond naming the subject. Update `wrongs.csv:860` accordingly.
- `items.csv:723`, `s13-P130-2`, specify the puppet rule in the stem and use “One class” as the answer. Update `wrongs.csv:861` to refer specifically to the puppet rule.
- Add the new independent cases to `ledger.csv`, their corresponding practice questions and look-fors to `items.csv`, and the revised picture descriptions to `materials.csv:582-584` and `sources.csv:465-467`. Preserve existing item IDs and increment changed item versions.

For the layer above: none. The unit plan permits fresh independent cases and already requires the rule consequence and a same-topic reply.

For the layers below: Apply the six findings to the corresponding classroom and home instructions in `d129.md` and `d130.md`. Carry the separate rug reasons into `d131.md`. The days report counts only additional faults originating on the day pages.

Checked / not checked:
- Checked all section questions against the unit's goal map, the practice and exit keys, wrong-answer records, source records and original illustrations.
- Checked `sources.csv:460,462-472`, `source-map.csv:122-124` and the relevant invented-case records in `ledger.csv:1467-1495`. The scenarios are original fictional situations. No outside factual source was required. Error L is marked from memory in the plan and `errors.csv:167`.
- Checked the two assessment questions owned by this section against the unit plan and their recorded keys. Their reserved stories remain distinct from these three days.
- No mechanical gates, timing or handoff review, as assigned to the other readers. No files changed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)


## Reader: promises (its own verdict: fail)

I read the complete section plan, all 12 accompanying pieces, the unit plan, the relevant course rules and ledger rows, and the receiving pages in section 13.2. The regular schedule carries the three exits forward, but the section loses a required retrieval retry, combines distinct repairs without reserving separate places for them, and promises pictured reasons that its talk sheet does not supply. These faults need correction before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u13-1.md:67,82` | FIRM | handoff | `s13.md:43,48-49` requires a child who misses a retrieval to see the earlier move and then try it with a different picture. The sign gets its desk retry at line 66. Sal gets supplied voices without another greeting picture, and an off-topic cloud reply gets no new topic retry. Repeating the waiting routine does not repair an unrelated reply. | After modeling Sal's voices, have the child try a greeting at the reading desk and the bus stop. After modeling an on-topic cloud reply, have the child reply about the pictured farm fence. Name these retries in the corresponding day blocks and pages, including when the optional farm exchange is cut. |
| `u13-1.md:34,38-41,82,86,98,102` | FIRM | handoff | The plan expressly gives C and J one shared replay and D and L another. The register distinguishes predicting a consequence from asking before adding, and noticing a chance to help from controlling volume. `lessons.txt:9,26` requires a free repair slot for each miss and a second place if it persists. The small-group instructions again combine the first two errors or check only who can see after the gesture. A child with both misses has no separately assigned second repair. | Keep the five-minute returns. Assign C to the clay-change repair on 130 and D to finding the blocked visitor's opportunity on 131. Reserve the first minute of the respective On your own blocks for J, asking before adding, and L, changing a disruptive offer into a silent signal. Give each persistent miss its own guided minute at supervised work time that day. Preserve the whole-class contrasts for widespread misses and specify both routes in the day blocks and handback notes. |
| `talk.md:7,11` | FIRM | lost | `u13-1.md:100` and `d131.md:22,53` require the speaker to reveal a pictured reason after the listener asks. The last two views on Ideas to trade depict one rug spot and multiple choices. Neither supplies a separate reason for the position. The teacher note says to cover reasons that the sheet does not provide. | Add two separable reason pictures beside the existing rug positions, one showing how a familiar spot is easy to find and one showing how choosing lets a child sit somewhere different. Identify both in the teacher note and keep them covered until the listener asks. |
| `u13-1.md:105` | SOFT | handoff | The weekly route retains E131 and expressly removes the other two returns. The receiving plan gives session two four minutes for retrieval at `u13-2.md:169`, but does not explicitly identify E131's return within those four minutes. The ordinary day 132 opening does contain it. | State that the first minute of weekly session two returns E131 and replays the kite question, leaving three minutes for puzzle club. Name View X131 and the two-bubble ticket in the weekly instruction. |

Counts: 3 FIRM, 1 SOFT

Data fixes for the lead:

- `handbacks.csv:129` (`129,130,s13-X129`) retain `Warm-up,5`. Replace the opening sentence of `note` with “Return the picture question and repair C with the clay change. Repair J in the first minute of On your own. Give each persistent miss a separate guided minute at supervised work time today.” Retain the existing unfinished and unclear response instructions.
- `handbacks.csv:130` (`130,131,s13-X130`) retain `Warm-up,5`. Replace the opening sentence of `note` with “Return the greeting and repair D by finding the blocked visitor's opportunity. Repair L in the first minute of On your own with a silent signal. Give each persistent miss a separate guided minute at supervised work time today.” Retain the existing unfinished and unclear response instructions.
- `materials.csv:584` and `sources.csv:467` update the Ideas to trade note to identify the two separate rug-reason pictures added to `talk.md`. Keep the existing days and quantities.

For the layer above: none

For the layers below: Days 129 to 131 need the retrieval and repair changes above, the missing support and evidence instructions, and complete home material directions. See the days report. The regular day 132 return and day 136 talk repair are present.

Checked / not checked:

- Checked the unit's section ownership, goals, retrieval promises, carried supports, alternate calendar, private records, family note, and assessment handoffs against the frame and scope and sequence.
- Traced all eight practice rows, three exit rows, their wrong-answer rows, the nine assessment prompts for items 1 and 2, and the later T1 and response routes.
- Verified that the section's material `used_days` agree with the days that list those materials, including reuse in section 13.2.
- Both dayshape reports identify only the unrelated `u03-2.md` day 27 issue. The filtered lesson check reports zero failures for all 12 pieces. The repository-wide command exited 1 outside this section. The course frame check reports zero failures.
- Print rendering was disabled to keep the check read-only. I did not assess illustration quality, independently solve the keys, or audit the complete classroom timing.
- No outside source was required for this handoff read. The section identifies its added error L as from memory. The findings above rest on the supplied files.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:13.1": {"courses/social-and-emotional-learning-grades-k-to-2/u13-1/family.md": "553076d1c575328b", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/frame.md": "e0bdda5d32f4fc56", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/library.md": "422ebc5c694871e0", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/loose.md": "19da26f9524f9c6f", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/opener.md": "038f25ae0c000f07", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/record.md": "1ae8fc4c5737e80f", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/rooms.md": "bea551e2d36d4f5f", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/sort.md": "0bdc52d1fe04ab88", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/talk.md": "8e7fb336bc628307", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/viewx129.md": "8324535a2b91976f", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/viewx130.md": "9502a20feff11d06", "courses/social-and-emotional-learning-grades-k-to-2/u13-1/viewx131.md": "da241706fe96ef0d", "docs/courses/social-and-emotional-learning-grades-k-to-2/u13-1.md": "f6b5918917969458"}} -->
