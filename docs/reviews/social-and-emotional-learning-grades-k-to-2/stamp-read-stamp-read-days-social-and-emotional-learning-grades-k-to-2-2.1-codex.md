STATUS: FAIL
RIPPLE: none

# Full read of days 9 to 11, section 2.1

**Course:** Social and Emotional Learning, Grades K to 2  
**Unit 2:** Naming my feelings  
**Section 2.1:** Feelings faces

The full classroom sequence teaches the intended skills and reserves fresh situations for all four exit items. Three implementation faults prevent a pass.

## FIRM faults

### 1. The home lessons require pictures that their print instructions omit

**Locations:** `d009.md:68-77`, `d010.md:60-69`, `d011.md:63-72`.

The home lessons tell the adult to reveal Liv, show Uma's two scenes and have the child mark Kit's face. None of these pictures is on the corresponding student page. The generated home print instructions in `scripts/lesson.py:2205-2210` name the student page and, for day 11, the paper ticket. The ticket contains the questions and answer spaces. Kit's portrait and bubble are a separate insert.

The cards exist, but a parent following the home instructions does not receive the necessary picture list or sufficient directions to reconstruct the scenes. Day 11 is decisive. The child cannot mark a face on the supplied ticket without the separate picture.

**Exact fix:** Add the following directions to the respective home Swap blocks, retaining the present exit prompts.

- **Day 9:** “From the section print list take Nico and the Paper Kite, Feelings faces and Liv. Tell how the kite goes up, the puppet takes the paper, the window rattles and the kite comes down. Keep Liv covered until the exit.”
- **Day 10:** “Use Jo at the show, Nico and the Paper Kite, Feelings faces, Story words and Uma. Keep Uma covered until the exit. Show both changes and Uma looking at the pinwheel.”
- **Day 11:** “Use Jo at the show and Under the lid. Cut the puzzle panels apart. Put them away before the exit. Print Kit and fit it over the ticket's answer spaces. Mark and draw on Kit.”

Use the corresponding sheet references in the home text so the site can link the pieces. All three additions fit the 170-word home cap.

### 2. Day 11 requires an independent arrangement and check without providing an independent turn

**Location:** `d011.md:14,51-53,98`.

The print line supplies two puzzle panels per pair, exactly as `materials.csv:45` specifies. The independent part directs each child to put both panels on their own page back and silently retell both links. Thirty children have fifteen sets. No switch, reset or protection from seeing the other child's solution is specified.

The teacher must also check the repair group's independent puzzle links. Correctly ordering the panels alone cannot establish that the child connected each feeling to its cause. A silent retelling supplies no observable evidence of that connection.

Section plan `u02-1.md:97` requires both individual ordering and a check of the repaired links.

**Exact fix:** Keep the existing quantity of panels and replace line 53 with a timed rotation.

> Replay bird versus curtain with the group (30 seconds). Behind covers, one orders and points from each face to its event while the other silently retells. Shuffle and swap after one minute. Scan the group's links. Clear panels (30 seconds).

Give both children one minute with the panels. Keep the chart and sentence frame away. This preserves the three-minute part and the independent application.

### 3. The shorter classroom route does not implement the unit's shorter path

**Locations:** `d009.md:79-81`, `d010.md:71-73`, `d011.md:74-76`.

The once-weekly path in `s02.md:112` and `scope-and-sequence.md:122` combines days 9 and 10 into one 20-minute session. Day 11 shares a later application session with the calm skill and the first modeling of two center routines.

The instructions supplied are “Trim repeats,” “Trim echoes in practice” and “Shorten setup.” Day 10 has no prescribed practice echoes. Its exact echo belongs to the assessed dictation. Day 11 has no separately timed setup to shorten.

The teacher is left with 40 minutes of directions for the first shared session. Trimming the two-minute retry on day 9 still leaves 38 minutes. The 15-minute home lessons do not resolve this classroom scheduling problem.

**Exact fix:** Give days 9 and 10 one coordinated shorter-session sequence. A workable allocation to test is:

| Part | Minutes | Retained work |
|---|---:|---|
| Warm-up | 1 | Explain the listening turn |
| Teach | 4 | Nico's four events, faces and reason frame |
| Together | 1 | Everyone identifies the gust |
| Partners | 5 | Combine face matching, clue pointing and reason speaking in each turn |
| On your own | 3 | Individual display and ending matches |
| Exit tickets | 6 | Liv and Uma, three minutes each |
| **Total** | **20** | |

Retain the listener's exact echo, both unseen cases and the private decisions. Specify the combined Jo replay at the next opening. Replace day 11's setup instruction with its timed share of application session 4, coordinated with the other participating days. The hand-back schedule needs the upstream clarification below.

## SOFT notes

1. **The Tomorrow sections omit the diagnostic signs.** `d009.md:87-89`, `d010.md:79-81`, `d011.md:82-84`. The receiving days do carry out the appropriate repairs. Strengthen the outgoing directions by naming happy for Liv, the flag for Uma, and the bench as either Kit's face clue or cause. This would satisfy the instructional purpose of `LESSON-DAY.md:145-149` more fully. Keep unheard responses blank.

2. **Day 11 supplies Sol's feeling before the partner turn.** `d011.md:43-49`, `items.csv:74`. The Together question asks what made Sol sad. Partners subsequently name Sol's feeling. This is supported rehearsal, and the assessed Kit case stays unseen. Treat Paz as the fresher opportunity to hear independent naming during practice.

3. **Day 11 needs a clearer limit on simultaneous dictation requests.** `d011.md:57,80`. Three minutes permits four consecutive 45-second turns with no transition time. The drawing option works in parallel. Specify that children needing more private scribing time receive the opener's extra-time accommodation, with their evidence left blank until observed.

4. **The no-printer substitute should preserve the setting.** `d011.md:59-61`. Add the bench and flash to the instruction to sketch the face and divided bubble. This preserves the distinction between a face clue, a nearby object and a cause.

5. **The day 9 optional review could be more self-contained.** `d009.md:30-34`. Add “Show the listening face, then the waiting hand. Signal when my voice stops.” This makes the warm-up usable when unit 1 was omitted.

## For the layer above

- **Short-path hand-backs.** `handbacks.csv:11-14` assigns two separate five-minute returns after days 9 and 10, followed by a three-plus-two-minute return after day 11. The shorter path combines or separates those teaching days differently. Specify where these returns land in the six-session version, including the time available for the feelings work in application session 4. Keep the assessed skills and the private retry opportunities.

- **Retrieval inconsistency.** `scope-and-sequence.md:27` says nothing earlier in the course is used. `days.csv:10` explicitly retrieves `k-rel-talk-listen`, and `u02-1.md:15,69` uses the optional unit 1 materials. Clarify that unit 2 assumes no earlier mastery and offers optional listening review. The day follows its immediate plan and data.

- **Shared print and home templates.** `site/templates/courses/section.html:85,96` describes every exit sheet as four tickets and every home lesson as 30 to 40 minutes. Day 11's `exit: half` produces two tickets per sheet. All three home lessons take 15 minutes. Generate these labels from the actual day settings. Also check `scripts/lesson.py:1060,2301-2304`, where the standard student page uses 14-point type and the large version uses 18-point type. The kindergarten default requires 18-point type.

- **Printable discovery.** `scripts/day_pages.py:190-193` matches filenames against the print line. Applying that comparison to these headers finds only `faces` on days 9 and 10 and no section sheet on day 11. The section-wide print list remains available. Make the daily print list resolve the actual dependencies.

## What I checked

### Match and teaching

I read `AGENTS.md`, `LESSON-DAY.md`, the course defaults, the section and unit plans, every non-day piece in section 2.1, and all three day files in order. I checked the relevant rows of the five requested CSVs, plus the hand-back, source, source-map and standard-part records. I also checked the adjacent day 8 and day 12 hand-offs.

| Day | Classroom minutes | Home minutes | Teacher words | Student words | Home words |
|---|---:|---:|---:|---:|---:|
| 9 | 20 | 15 | 283 | 17 | 104 |
| 10 | 20 | 15 | 277 | 19 | 104 |
| 11 | 20 | 15 | 270 | 24 | 122 |

Counts use the lesson script's prose-counting convention. All are within the applicable caps. The full classroom part names, order and minutes agree with the section plan and `days.csv`. Each day has a whole-class response and teacher scan before independent work. The paired spoken turns fit their allocated full-path minutes when run concurrently.

All 11 named item IDs resolve uniquely to the correct day. The seven practice rows and four exit rows agree with their intended prompts, keys and wrong-answer records.

| Exit | Expected evidence | Error checked |
|---|---|---|
| `s02-X9` | Sad or an equivalent for Liv | D, happy |
| `s02-X10` | Uma's happiness linked to the pinwheel spinning | E, the flag rising |
| `s02-X11a` | Kit's eyes, brows or mouth | C, the bench |
| `s02-X11b` | Fright linked to the sudden noise | E, the bench as cause |

The kite, bird and puzzle practice cases precede different exit situations. The reserved Tali and Ben assessment cases remain separate. The spoken exits require every child to answer, with the teacher recording only directly heard evidence. Day 12 picks up the Kit tickets and the question saved on day 9.

### Pages, sensitivity and sources

All named dependencies exist, including the earlier Mina and talk-turn pieces. The student pages contain no printed keys. The blank backs can serve as work surfaces for loose cards. Day 11's classroom print instruction correctly calls for a separate Kit insert.

The stories are identified as invented. Children discuss fictional characters, receive private participation options and are not asked to disclose personal circumstances. The opener reserves distress for adult voices and includes a disclosure procedure. I found no product promotion, clinical labeling, personal behavior scoring or sensitive disclosure demand.

The original-work credits agree with the source records. The broad competency reference is consistent with [What Is SEL?](https://casel.org/what-is-sel/). The opener's caution about interpreting a real person's face is supported by the evidence summarized in [Emotional Expressions Reconsidered](https://www.psychologicalscience.org/publications/emotional-expressions-reconsidered-challenges-to-inferring-emotion-from-human-facial-movements.html?pdf=true). The general reporting guidance is consistent with the federal reference [Making and Screening Reports of Child Abuse and Neglect](https://artifacts.childwelfare.gov/public/documents/making-screening-reports-child-abuse-neglect_0.pdf).

**Memory basis:** The unit and error register identify the anticipated errors as drawn from memory. I treated them as proposed instructional responses, with no claim about their observed frequency. The timing judgments are based on the written allocations and turn arithmetic.

### Structural checks and limits

`python -X utf8 scripts/frame.py check social-and-emotional-learning-grades-k-to-2` completed with **0 failures**. The course shape query and the three individual `people-skill` block checks also returned no structural findings.

The full course gate writes output and baselines, so it was excluded under the read-only instruction. I did not build or print pages, judge images, conduct a classroom trial, verify local reporting procedures or perform a separate blind key read. No files were changed.

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:10": {"courses/social-and-emotional-learning-grades-k-to-2/u02-1/d010.md": "c677443b21259407"}, "day:social-and-emotional-learning-grades-k-to-2:11": {"courses/social-and-emotional-learning-grades-k-to-2/u02-1/d011.md": "a28421b229653863"}, "day:social-and-emotional-learning-grades-k-to-2:9": {"courses/social-and-emotional-learning-grades-k-to-2/u02-1/d009.md": "dcb5d1dffc8c3b7a"}} -->
