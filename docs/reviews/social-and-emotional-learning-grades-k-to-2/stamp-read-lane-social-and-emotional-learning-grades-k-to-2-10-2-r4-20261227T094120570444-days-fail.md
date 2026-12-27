STATUS: FAIL
Line: days social-and-emotional-learning-grades-k-to-2 97-99

I read days 97 through 99 in full, the section plan and all ten supporting pieces, the unit plan, the relevant course rules and ledger rows, and the adjoining pages for hand-offs. The regular sequence teaches the intended care and thanks skills, and all three days have genuine retrieval, independent practice and an all-child exit. The once-weekly sequence loses a required return and the combined rehearsal. That hand-off needs repair before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d097.md:35-65,81-91 | FIRM | handoff | The once-weekly path is missing. `scope-and-sequence.md:122` combines Understanding and Fluency. `u10-1.md:102` sends E94 and the grin retrieval to this combined opening. `u10-2.md:101` specifies their return, the combined arch and paper-chain rehearsal, and E97 for the next combined opening. Day 97 instead requires E96, which this path has not administered, and sends E97 only to day 98 or short-year day 99. `handbacks.csv:97` explicitly promises the once-weekly return in 10.3. The regular lesson already occupies 5 + 4 + 3 + 2 + 3 + 3 = 20 minutes, leaving no time to add the missing rehearsal. | Add the once-weekly replacement under Shorter or longer. Use the plan's five-minute E94 opening, four-minute arch model and card check, five minutes of combined partner work (90 + 30 + 90 + 90 seconds), three minutes of independent wall work with the E94 group, and three minutes for E97. List the additional pictures and return slips. Name the E97 return in the next combined opening and reserve the yarn and independent note for shared application. |
| d097.md:78 | SOFT | content | After the child asks, the adult voices the builder's request and is then told to step back. This leaves unclear who moves the helper. The opener at line 10 keeps the builder stationary so the child's response demonstrates listening. | Replace “Step back” with “Keep the builder still. Let your child move the helper back.” |
| d097.md:91 | SOFT | handoff | Tomorrow names asking and waiting but omits the two distinct signs of difficulty required by `LESSON-DAY.md:145-148`. Day 98 does address both, so the repair itself survives. | Add “For taking over (error D), match the move to the reply. For acting without asking (error J), pause for the question first.” |
| d098.md:19,64 | SOFT | one-adult | The exit uses loose pictures on a blank board that children hold up. The print line says to secure loose answers but gives no practical method. A displaced picture could look like a missing act or effect during the 90-second scan, which allows three seconds per child. | Have children keep their boards flat behind folders, then lower the folders and leave the pictures in place while the teacher scans the rows. Keep the private oral follow-up. |
| d098.md:50 | SOFT | lost | The planned question “What can the puppet do now?” in `u10-2.md:109` is conveyed indirectly through the partner direction. The intended explanation survives, but there is no corresponding explicit practice question in the day’s item rows. | Add the spoken practice question and its row, with a look-for connecting the new room to spreading or repairing the links. Use it during the existing second exchange. |
| d099.md:45-47 | SOFT | engine | The teacher checks every pointing response, but the page leaves the two speaker positions implicit. `links.md:11` pictures the helper and the links, without a separate worker figure. The available paper figures make this easy to resolve. | Place the helper and worker figures in distinct positions before asking `s10-P99-2`. Keep them still while scanning, then voice the worker’s answer. |
| d099.md:95 | SOFT | handoff | Tomorrow names the sorting example without identifying the two possible omissions. Day 100 lines 37 and 62 do pick up both errors. | Add “If the benefit is missing (error E), show what sorting made possible. If the act is missing (error K), trace back to the sorting hand.” |

Counts: **1 FIRM, 6 SOFT.**

| Day | FIRM | SOFT |
|---|---:|---:|
| 97 | 1 | 2 |
| 98 | 0 | 2 |
| 99 | 0 | 2 |

**Data fixes for the lead:**

- `handbacks.csv`, row `94,95,s10-X94`, append to `note` “Once weekly return in the five-minute combined opening for days 97 and 98.”
- `days.csv`, day 97, add the once-weekly use of The Paper Sail and Paper links to `supplies` and their existing paths to `leans_on`. Add day 97 to their `materials.csv` `used_days` entries with a once-weekly qualification in `note`. Preserve the regular day’s minutes and exit.
- For the optional day 98 practice clarification, add `s10-P98-3` to `items.csv`, section 10.2, day 98, practice 3, `~CASEL.Social Awareness.5`, part `thanks`, teacher judged, spoken, skill `g1-soc-thankful`. Stem “What can the puppet do now?” Accept spreading the links out or another fitting use of the freed space. Add the corresponding `wrongs.csv` example “The helper stepped back” with error `x` and the note “Names the act without its effect.”

**For the layer above:** The once-weekly plan itself supplies a workable combined session. No change to its goals or minutes is needed. Coordinate the matching day-page branches in 10.1 and 10.3. `d094.md:93` currently sends E94 only to day 95, and `d100.md:37` opens with E99 instead of including the combined E97 return specified in `u10-3.md:167`.

**Checked / not checked:**

- Both verbose `dayshape.py report` runs found no fault on days 97 through 99 or section 10.2. The unrelated plan finding is on day 27.
- `lesson.py check` stopped because the read-only sandbox had no usable temporary directory. No target-section FAIL appeared before termination. `frame.py check` completed with zero failures.
- All three days follow the `people-skill` role order. Retrieval and the teacher’s response to every child's showing appear on day 97 lines 37-49, day 98 lines 36-44 and day 99 lines 37-47. Each has five regular partner minutes, three minutes of independent activity with a flexible exit group, and an exit followed by Tomorrow. Day 99’s additional minute for exchanging notes was excluded from solo time.
- Regular totals are 20 minutes each. Removing the named two-minute partner repeat leaves 18 minutes each. The day 99 short-year replacement retains 5 + 2 + 3 + 2 + 4 + 4 = 20 minutes. Fifteen simultaneous pairs at 45 seconds per child take 90 seconds per exchange. The day 99 shortened observation schedule preserves three separate pair exchanges.
- E97 takes 60 + 20 + 80 + 20 = 180 seconds. E98 takes 30 + 120 + 90 + 60 = 300 seconds. E99 takes 180 + 60 = 240 seconds. Paper marking takes 30 × 20 seconds = 10 minutes. Board-note sorting takes 30 × 10 seconds = 5 minutes. Private follow-up is separately scheduled at 45 seconds per unclear response, outside the teaching block.
- Home versions total 16, 18 and 17 minutes. Student-page counts using `lesson.words()` are 41, 48 and 28 words respectively. Directions and stems are read aloud.
- Checked fictional roles, public passing, disclosure instructions, privacy, paper materials, pictured actions, assessment reservations and the regular returns through day 100. No unsafe activity or required personal disclosure found.

**Question-by-question teaching and answer check:**

| Item | Teaching evidence | Answer exposure checked |
|---|---|---|
| s10-X97, care | `d097.md:45-57` models asking, waiting and changing the helper’s action to fit the reply. | Checked Arch builder, Care and thanks, the wall task, Story 97, student page and spoken reply. The question is secured before the request. Following the request is the assessed action. No completed response supplied. |
| s10-X98, spoken thanks | `d097.md:47,53` and `d098.md:48-58` connect the act to its effect and rehearse both halves. | Checked the arch, paper links, student task, Story 98, spoken narration and blank Message board. The scene supplies the events. The child must compose the speaker’s thanks. No completed thank-you message supplied. |
| s10-X99, written or drawn thanks | `d097.md:47`, `d098.md:50` and `d099.md:37-41,59-63` teach the two parts and reconstruct a missing part. | Checked Paper links, Elbow room, Counter notes, Story 99, student page and printed stem. The labeling act is given. Kai’s use of the labels and the complete note remain for the child. |
| s10-E4 and s10-E5, reserved for day 103 | Care is practiced on days 97-99. Thanks progresses from the model to the independently composed E99 note. | Checked the reservations against `d103.md:57-58` and the section pieces. Neither the rolling model with two wishes nor the scoop and birdseed case is rehearsed here. |

The practice prompts also have supporting instruction in `d031.md:43`, `d034.md:37`, `d065.md:33-49`, `d083.md:49-55` and the current models. The teacher-judged keys allow equivalent fitting responses. The stories and pictures are original Curio Class material, as recorded in `sources.csv` and `source-map.csv`. The error examples are identified in the plans as from memory. No outside factual source was required for these three days. I did not assess artistic quality, render pages, conduct a classroom trial or perform a separate blind key read.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:97": {"courses/social-and-emotional-learning-grades-k-to-2/u10-2/d097.md": "d1c93a6f3348547c"}, "day:social-and-emotional-learning-grades-k-to-2:98": {"courses/social-and-emotional-learning-grades-k-to-2/u10-2/d098.md": "e5ea40d89d66e877"}, "day:social-and-emotional-learning-grades-k-to-2:99": {"courses/social-and-emotional-learning-grades-k-to-2/u10-2/d099.md": "84389e76044c902b"}} -->
