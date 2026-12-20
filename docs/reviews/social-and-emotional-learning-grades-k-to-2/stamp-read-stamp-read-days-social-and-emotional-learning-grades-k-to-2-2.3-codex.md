STATUS: FAIL
RIPPLE: none

# Independent day read: Kindergarten SEL, days 15 to 22

## FIRM faults

### 1. Days 18 to 20 cannot deliver the short-path assessment as written

**Location:** `d018.md:47-55,78`, `d019.md:33-49,72`, `d020.md:27-57,76`.

The full path works arithmetically. Five groups of five complete item 1 on day 18, and the remaining five children complete it on day 19.

The short path has a different requirement. `s02.md:71` requires all six groups to complete item 1 in session 5. Session 6 combines the pictured assessment and response in 20 minutes. The shorter directions leave the five-group arrangement intact, retain the deferred assessment turns and provide no combined response schedule. Day 19 also assumes 15 minutes of marking before the response.

**Exact fix:** Add a separate short-path run to these three pages.

- Session 5 uses four minutes for opening and setup, two for choosing and starting, six for all six watched tables while the other children work, five for tidying and voting, and three for private checks and closing. Move table six's coaching into its free working minutes.
- Session 6 uses four minutes for opening and setup, ten for the complete pictured assessment, three for rehearsal feedback and independent corrections, and three for cleanup and the family note. Use the existing watched record to select the rehearsal repair. Give page feedback after everyone has committed their answers, preserving first marks.
- Complete the remaining individual marking afterward. Retain only the calm strip through the midyear response.

### 2. The midyear check and response have no runnable shared session

**Location:** `d021.md:27-44,61-63`, `d022.md:27-57,74-76`.

The once-weekly path requires one shared check and response session (`frame.md:165`, `scope-and-sequence.md:122`). Day 21 alone consumes all 20 minutes. Its fifteen 48-second visits occupy exactly twelve minutes, and the teacher calculates helper results after class. Day 22 then requires those results to select its repair.

Preseating pairs and preplacing cards do not provide the missing response time or the necessary results.

**Exact fix:** Supply a combined 20-minute run with materials already placed. One possible allocation is:

| Work | Minutes |
|---|---:|
| Opening and reused calm record | 1 |
| Independent clay choice | 1 |
| Fifteen watched pair visits, checking each pair's covered helper marks during the visit | 12 |
| Total the step marks and return feedback | 1 |
| Model the most missed camp move | 1 |
| Paired rehearsal, 45 seconds each way | 1.5 |
| Fresh matching retry | 1.5 |
| Collect and discard records | 1 |
| **Total** | **20** |

Keep all three check items, withhold feedback until every pair has finished and preserve the unit leave-out branches. This proposed allocation needs a timed classroom trial.

### 3. Day 19 distributes a spoken-only question to children

**Location:** `d019.md:12,37-41`, `page.md:31-34`.

`s02-E5a` is explicitly `spoken` in `items.csv:52`. `LESSON-DAY.md:103-104` says spoken items are never printed for the child. The assessment master nevertheless prints the puppet's line and the entire performance prompt. Day 19 distributes both panels and directs the teacher to uncover that prompt.

The question itself does not disclose the correct action. The fault is the direct conflict with the required delivery format.

**Exact fix:** Mask the 5a text on the copying master before distribution. Give the marker line and performance prompt orally from `key-page.md:24`. Keep 5b and 4 concealed through all six table observations. Retain the existing item and look-fors.

### 4. Day 17 specifies incompatible observation counts

**Location:** `d017.md:13,24,54`.

The print instructions specify a rotating six across practice and paired exits. The exit requires a different pair in each of four rounds. With the fifteen established pairs, that requires eight children heard during the exit alone.

The section plan distinguishes the practice rotation (`u02-3.md:117`) from the four exit observations (`u02-3.md:155`).

**Exact fix:** Replace the rotation sentence with “Hear six during practice. At the exit hear a different pair in each of four rounds. Record only the step heard in that round.” Retain the six-minute exit and blank unwitnessed cells.

## SOFT notes

1. **`d015.md:88`, `d016.md:86`, `d017.md:86`.** Tomorrow names the next activity without spelling out enough diagnostic signs. Name waiting for another signal, reversed or incomplete cleanup, switching before finishing and delegating the choice. The keys already supply these distinctions.

2. **`d018.md:25,47-55`.** Make table six's initial membership provisional. Day 17 samples different children on different steps. Explicitly scan everyone's independent first attempt before settling coaching needs, as `u02-3.md:113` directs.

3. **`d019.md:49`.** Specify that live sky-start observations remain in the class sheet's day 18 exit column. `marks.md:11` has no separate sky-start column. Its column 6 belongs to Lio's pictured start.

4. **`d016.md:67-74`.** The home preparation makes one sun, but the vote determines how several suns are arranged. Provide three additional finished paper suns so both arrangements are possible.

5. **`d020.md:69-72`.** The home repair menu needs explicit start and tidy rehearsals. Add “Start the leaves on one signal. For cleanup, put the leaves away before the mat.” This makes the matching retry clear for H, I and J.

6. **`d022.md:39,51-57`.** Use the recognized wording `Show: try it on the signal.` Stagger the three sampled pairs' starts within each 45-second round so the teacher can witness a complete handoff for each.

## For the layer above

- **Day 19 assessment master.** `page.md:14-66` contains approximately 295 words of printed prompts and option readings, excluding item labels. The course limit is 60 words including everything printed for students (`DEFAULTS.md:7-9`). `u02-3.md:19` assigns the exact readings to the teacher. Produce a picture-and-label child master, retaining the complete script in the separate teacher copy. The day file's 18-word cover obscures the actual reading load from the ordinary day count.
- **Earlier short-path sessions.** `s02.md:112` and `scope-and-sequence.md:122` require SM6 and SM5 in session 3, with SM3 and SM7 introduced at the beginning of session 4 and first scored in session 6. The section plan supplies only the full-path day blocks. Provide the combined teaching schedule and distinguish formative rehearsal from scored evidence explicitly.
- **Family leave-out wording.** `u02-1/family.md` contains both languages and the intended bedtime activity. It lacks the alternative omitted-unit declaration and skill IDs supplied in `s02.md:130`. Supply the alternative note for schools exercising that choice.
- **Print defaults.** `scripts/lesson.py:1060,1073` specifies 14-point standard student text and 12-point slips. Days 21 and 22 explicitly override paragraph size to 18 points. The earlier days lack that override. Reconcile the shared print defaults with the kindergarten requirement.

## What I checked

| Day | Check case and handoff | Full-path minutes |
|---|---|---:|
| 15 | Tipped cup return, book practice, Bea and mail tiles | 20 |
| 16 | Book return, turned sun, Ren's socks and job choice | 20 |
| 17 | Sun return, pattern practice, four garden directions | 20 |
| 18 | Center feedback, watched Pip rehearsal, sky start | 20 |
| 19 | Remaining Jo turns, pictured assessment, separate component marks | 20 |
| 20 | Four repairs, independent lantern retry, family note and disposal | 20 |
| 21 | Reused calm record, owl, clay and fishing check | 20 |
| 22 | Camp repair, water, scarf or bowling retry, disposal | 20 |

I read all eight days in order, the section and unit plans, all 21 non-day section pieces, the referenced earlier pieces, and the applicable ledger and handback rows. Days 21 and 22 are course-level pages, so I checked them against the frame and scope and sequence as well.

- All 45 applicable item rows resolve. Their 59 wrong-answer rows have corresponding error entries or the permitted `x` classification.
- All eight materials lists, dependencies, exit lists and timed part allocations match their day rows.
- Every home block meets its word and minute limits. The full-path teacher prose counts meet the applicable teaching or assessment limits.
- The practice and check situations are distinct. I found no explicit correct-answer marks on child pages.
- The cases are identified as invented. The adult voices distress. The private self-check stays with the child. I found no required personal disclosure, child behavior rating, forced breathing, or prohibited product name.

**Structural checks:** `python -X utf8 scripts/frame.py check social-and-emotional-learning-grades-k-to-2` passed with zero failures. The read-only day-shape report found zero of sixteen teaching days off their engine.

**Gate limitation:** The repository gate writes reports and baselines. I did not run it in the read-only workspace. The available Python installations also lack the Markdown dependency for the lesson checker. I independently checked the source-level counts and ledger matches without writing files.

### Sources and limits

The general skills correspond to the [CASEL framework](https://casel.org/what-is-sel/). The imagined balloon cue is supported by [UNICEF's breathing guidance](https://www.unicef.org/parenting/mental-health/how-reduce-stress-parents), and the comfortable, unforced breathing direction agrees with [NHS guidance](https://www.nhs.uk/mental-health/self-help/guides-tools-and-activities/breathing-exercises-for-stress/). The disclosure instructions retain the reporting duty described in the [Children's Bureau reporting reference](https://artifacts.childwelfare.gov/public/documents/making-screening-reports-child-abuse-neglect_0.pdf). Local reporting procedures were not verified.

**From memory:** The anticipated error patterns are identified as memory-based in the unit's register. I have no classroom evidence of their frequency. The timing judgments and proposed replacement allocations are desk estimates.

I did not render or evaluate artwork, test physical page fit, conduct a classroom trial, or edit any file.

<!-- read-hashes {"day:social-and-emotional-learning-grades-k-to-2:15": {"courses/social-and-emotional-learning-grades-k-to-2/u02-3/d015.md": "3b0d46915dfe7ce5"}, "day:social-and-emotional-learning-grades-k-to-2:16": {"courses/social-and-emotional-learning-grades-k-to-2/u02-3/d016.md": "6b18504fe6dfa164"}, "day:social-and-emotional-learning-grades-k-to-2:17": {"courses/social-and-emotional-learning-grades-k-to-2/u02-3/d017.md": "6780c39dda308a89"}, "day:social-and-emotional-learning-grades-k-to-2:18": {"courses/social-and-emotional-learning-grades-k-to-2/u02-3/d018.md": "fefa1943938ff415"}, "day:social-and-emotional-learning-grades-k-to-2:19": {"courses/social-and-emotional-learning-grades-k-to-2/u02-3/d019.md": "739661983bacda25"}, "day:social-and-emotional-learning-grades-k-to-2:20": {"courses/social-and-emotional-learning-grades-k-to-2/u02-3/d020.md": "1c893da1427e9b06"}, "day:social-and-emotional-learning-grades-k-to-2:21": {"courses/social-and-emotional-learning-grades-k-to-2/u02-3/d021.md": "42172795f54f0280"}, "day:social-and-emotional-learning-grades-k-to-2:22": {"courses/social-and-emotional-learning-grades-k-to-2/u02-3/d022.md": "f1c95b65d638612b"}} -->
