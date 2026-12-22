STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-i 55

I read Day 55 in full, all five section pieces, the section and unit plans, the relevant course rules and CSV records, and the preceding action and feedback handoffs. The lesson runs the sources engine and gives students a meaningful opportunity to judge their class action. One FIRM remains. The central written judgment is missing from the item records, leaving the lesson without the required practice item for its completed organizer.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d055.md:39,98 | FIRM | lost | Students complete a dated judgment on Looking back, and the teacher gives individual feedback on four criteria. Neither practice row represents that judgment. P55-1 asks when stopping would make sense and P55-2 retrieves the earlier action. LESSON-DAY.md:428 explicitly requires a completed organizer to have a practice row. | Add `s03-P55-3` as specified below. Reference it in On your own on both pages. Keep the existing organizer, four feedback criteria and independent writing time. |
| d055.md:21,31,39 | SOFT | content | The section plan at u03-4.md:53 says each student holds the original evidence and separate follow-up. The print directions provide a personal organizer, but the Class Decision Record is one per room and the separate observation has no explicit copying direction. | Add to the print directions, “Give each reader a copy of the two dated public entries, 90 words total.” Keep individual predictions private. |
| d055.md:33 | SOFT | engine | The teacher accepts an accurate finding that nothing matches, then uses a true match as the condition for avoiding reteaching. A student who correctly identifies incompatible records could be placed in the repair group. | Count an accurate match or a justified finding of no match as successful. Reteach when students claim an unsupported match or cannot identify the gap. |

Counts: 1 FIRM, 2 SOFT. Day 55: 1 FIRM, 2 SOFT.

**Data fixes for the lead:**

- In `items.csv`, add `s03-P55-3`, stretch `3`, unit `3.4`, day `55`, check `practice`, n `3`, code `D2.Geo.8.6-8`, part `access`, practice `Looking back`, judged `teacher`, skill `ss6-mena-settlement`. Stem “Compare the dated result with your prediction and condition. Explain a possible effect on travel or homes. What remains uncertain? Choose to continue, alter or end the step and explain why.” Answer and steps “An accurate dated comparison, a plausible access mechanism, an evidence limit and a justified next step. Accept an unknown prediction or missing reply when documented.” Samples “The guide was still visible on Friday, but we cannot tell who used it. Clearer directions could shorten a walk. Keep the guide and check its use. | We displayed the guide, so everyone has better water access.” Leave computed fields blank.
- In `wrongs.csv`, add `s03-P55-3` with shown `We displayed the guide, so everyone has better water access.`, error `H`, note `Separate sharing from observed use and service change.` Leave compute and value blank.

**For the layer above:**

`days.csv:56` maps “what the class would do next” to `s03-X55a`. Its current stem in `items.csv:148` asks for a settlement question without identifying it as the class's proposed next inquiry. The actual class decision is recorded on Looking back and the Class Decision Record. Make the transfer explicit by changing the X55a stem to “Friday or Monday. What settlement question should the class ask next? Include the limited outcome this reply confirms in your question.” Synchronize u03-4.md:20,24 and the item and day versions. Preserve both scoring components, both reply forms and the separate judgment of the actual class decision.

**Checked / not checked:**

- Both verbose dayshape reports returned no finding for Day 55 or section 3.4. The course shape specifies sources, a 13-minute independent-work floor and Together as the Show location.
- The original lesson check stopped because the sandbox had no writable temporary directory. The read-only rerun with print checks disabled returned zero failures for Day 55 and all five pieces, with an overall exit code of 1 outside the filtered scope. The frame check returned zero failures.
- I1 through I4 are present in substance. Retrieval precedes opening the records. Every student marks the page before independent work. The teacher checks the marks and selects repair work. Everyone completes the exit independently.
- Classroom timing totals 50 minutes. Warm-up allows 180 seconds for recall and scanning, then 120 seconds for returns. Together allows 600 seconds for the short reading, comparison, marking and inspection. On your own provides ten minutes of concurrent repair and independent work, followed by ten minutes for everyone's judgment. The repair includes a fresh individual attempt.
- Partners uses 15 simultaneous pairs at 45 seconds each way, leaving 270 seconds for the question, ballot, tally and recording, including a possible 60-second runoff. The exit uses 240 + 40 + 90 + 20 + 120 + 30 = 540 seconds. It fits exactly with staged materials and simultaneous row distribution. After-class marking and comments total 30 × 60 + 30 × 40 = 3,000 seconds, or 50 minutes. These are feasibility calculations, not classroom observations.
- The home sequence totals 39 minutes. The checker counted 730 teacher words, 97 student-page words and 117 home words.
- Verified the fictional notices, West gate caption, repair strip, corresponding keys, private voting, missing-evidence fallback and protection against household disclosure. The day uses original materials. No external factual source needed verification. The H and O error forecasts are identified in the course records as coming from memory.
- Verified the Day 36 records, Day 38 action cues and Day 54 private return. Day 56 is unwritten, so its receipt of the handoff remains unchecked. Both relevant handback rows allocate zero Day 56 minutes.
- Printed pagination and slip fit were not checked. No rendered-image judgment was needed.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-i:55": {"courses/world-geography-and-ancient-civilizations-i/u03-4/d055.md": "3b3b774416034601"}} -->
