STATUS: FAIL
Line: section social-and-emotional-learning-grades-k-to-2 9.2

I read `u09-2.md`, all nine non-day pieces, the complete unit plan, the relevant course rules and ledger rows, and the adjoining handoffs. The three new exit situations preserve the distinction between rehearsal and assessment. The shortened day 86 plan falls below the partner practice floor. One timing correction is needed before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u09-2.md:54,61-62` | FIRM | engine | The first cut removes the two-minute desk swap. The remaining day is 18 minutes with just 3 minutes of Partners. That is 16.7%, against the 25% minimum in `ENGINES.md:103` and the course shape. The shortfall exceeds the five-point allowance at `ENGINES.md:81`. Two 90-second exchanges also consume all 180 seconds, leaving no third partner exchange for the promised six heard. | On the 18-minute path keep five minutes of Partners, with three 90-second exchanges and 30 seconds for changes. Use the three-minute combined chair and screen model already specified at line 98, retaining the check of every child. The split becomes 5 + 3 + 5 + 3 + 2 = 18. Change `drop_first` and the corresponding day instructions together. |
| `u09-2.md:59` | SOFT | content | The second retrieval is described as pointing to where the piece can be found. `items.csv:438`, version 2, asks what will be easier when the puppet plays again. A location alone need not show a prediction. The day page supplies the missing prediction. | Say that each child predicts a later benefit of putting the piece away, then points to where it can be found. |
| `u09-2.md:63,79,95` | SOFT | timing | The three-minute independent block gives the repair group 180 minus 60 = 120 seconds alone on each day. That is 10% of the day, five points below the 15% share. `ENGINES.md:70,81` provides for the group during this block and treats a share within five points as SOFT. The rest have genuine independent work. | Finish the targeted replay within the existing five-minute return when possible. Give the group the full three minutes alone, with the teacher checking its first independent attempt. |
| `u09-2.md:110` | SOFT | content | The Spanish gloss for the noun **need** is the verb *necesitar*. `opener.md:10` uses the noun *necesidad*. | Use **need** (*necesidad*) for the noun. Keep *necesitar* for the verb in the sentence frame if desired. |
| `ledger.csv:904` | SOFT | content | The day 87 case is recorded as “class banner colors.” The actual disagreement in `u09-2.md:77` and `wishes.md:7,11` is stripes versus spots. The lesson and picture agree. | Record the case as “class banner patterns” and specify stripes and spots in its note. |

Counts: 1 FIRM, 4 SOFT

Data fixes for the lead: In `ledger.csv`, the `u09-2`, day 87, `case` row at line 904, change `entry` from `class banner colors` to `class banner patterns` and `note` to `Day 87 settle stripes versus spots on the banner.` Use the ledger writer. The regular 20-minute `days.csv` rows need no timing change.

For the layer above: `DEFAULTS.md:5` and `LESSON-DAY.md:432-436` specify 15 teacher words per minute. `scripts/lesson.py:602-606` explicitly allows kit 21 a ceiling of 24 per minute. All three days declare kit 21. State the kit 21 exception in the written cap rule and generated defaults so readers and the checker apply the same limit. The measured teacher counts are 478, 429 and 479 against 480 under the implemented exception.

For the layers below: Carry the shortened day 86 correction into `d086.md:11,83`. The home teaching omission and the thin Tomorrow directions are detailed in the days report.

Checked / not checked:

- Read the kit lessons first, then the section, pieces, unit, relevant frame and scope lines, defaults, engine rules, lesson rules, section-plan requirements and corresponding CSV records.
- Verified the local standard verbs and the links to assessment items 3, 7 and 8. The chair teaches sizing, three-part speech, listening and a fair arrangement. The screen and artists teach separate consequences before a choice. The assessment's pencil, ruler, punch, tape, stencil and labels remain reserved.
- Checked the original SVG content against the prompts and keys, including the two separate actors, available objects and answer spaces. No incorrect picture content found. Visual finish was outside this read.
- Checked the weekly combination at `u09-2.md:98`. Its 5 + 3 + 6 + 3 + 3 = 20 minutes preserve the incoming drawing repair, guided check, three rounds, independent work and E87. The next combined opening takes L at `u09-3.md:181`.
- The course shape and both verbose shape reports produced no finding against 9.2. The plan report's sole exception concerns day 27.
- The full filtered `lesson.py check` stopped because the sandbox provided no usable temporary directory. The frame check returned zero failures. Direct read-only piece checks and additional piece gates returned no failures. Printed page counts were not verified.
- All section scenes are original according to `source-map.csv:81-83`. No outside factual source was required for these cases. No finding rests on memory.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:social-and-emotional-learning-grades-k-to-2:9.2": {"courses/social-and-emotional-learning-grades-k-to-2/u09-2/86.md": "91028a77264879af", "courses/social-and-emotional-learning-grades-k-to-2/u09-2/87.md": "757cb9e6ea10b0c3", "courses/social-and-emotional-learning-grades-k-to-2/u09-2/88.md": "5192a1940a3931ac", "courses/social-and-emotional-learning-grades-k-to-2/u09-2/artists.md": "24edb34cc30f3867", "courses/social-and-emotional-learning-grades-k-to-2/u09-2/desks.md": "2ca36ae6d6c26736", "courses/social-and-emotional-learning-grades-k-to-2/u09-2/key2.md": "aadb84374935bd01", "courses/social-and-emotional-learning-grades-k-to-2/u09-2/opener.md": "157d24aeaee07535", "courses/social-and-emotional-learning-grades-k-to-2/u09-2/talk.md": "66732aab1e5d70f9", "courses/social-and-emotional-learning-grades-k-to-2/u09-2/wishes.md": "8afd7333039cc8c9", "docs/courses/social-and-emotional-learning-grades-k-to-2/u09-2.md": "4d9b9a1ff455a976"}} -->
