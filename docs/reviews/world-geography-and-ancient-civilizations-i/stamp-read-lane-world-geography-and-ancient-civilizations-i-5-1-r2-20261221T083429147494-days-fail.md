STATUS: FAIL
Line: days world-geography-and-ancient-civilizations-i 56-59

I read days 56 through 59 in order, including teacher, home and student pages, all associated questions, the held materials, and the incoming and outgoing handoffs. All four use the appropriate sources engine and total 50 minutes. Each provides genuine retrieval, individual source work and a fresh daily exit. Two FIRMs remain across the days. Day 56 needs a direction-sensitive all-student check, and day 58's home version discloses day 59's succession retry in advance.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| d056.md:41,99 | FIRM | engine | The teacher checks completed pencil trails to detect reversed movement. Tracing the channel from mouth to cataract or cataract to mouth produces the same line. The mark does not establish upstream direction for every student. | Change the student instruction to “Trace against the current. Add an arrowhead showing which way you traveled.” Have the teacher check every arrowhead, restart reversed ones at the mouth and recheck before the pair exchange. |
| d056.md:9,19 | SOFT | other | Printing one full private record per student could duplicate the automatically generated 30-student grid 30 times. The material record specifies a room copy. | Specify one private class grid and 30 individual evidence logs. Identify which pages to duplicate. |
| d057.md:25 | SOFT | engine | The returned E56 work contains the branching mouth students must sketch from memory. The instruction to keep the map closed does not explicitly cover that returned work. | Return E56 face down. Collect the memory sketch first, then uncover the returned work and begin the rotation contrast. |
| d057.md:31,43 | SOFT | content | “People could use the cycle to plan work on a calendar” leaves the historical relationship between the flood cycle and Egyptian calendar divisions implicit. The goal says the flood cycle sets the calendar. | Add “Egyptians divided their year into seasons of flooding, growing and harvest.” Have students connect their planting choice to one of those seasons. The [Kelsey Museum guide](https://prod.lsa.umich.edu/content/dam/kelsey-assets/kelsey-documents/education/teacher-resource-guides/EDU_curriculum_AEgypt_webready.pdf#page=7) supports the connection. |
| d058.md:65 | FIRM | handoff | At home, students explain why a new ruling family could use the same palace. The following day's supposedly fresh J retry, `s05-P59-6`, gives precisely that situation and asks what changed. A student can repeat the rehearsed distinction. This breaks the fresh-retry requirement in `s05.md:166` and `u05-1.md:55`. | Replace the final home instruction with “Group the ruler notes by family. Explain why the two Reed rulers belong together.” Reserve the unchanged palace and replacement family for day 59. Keep the existing retry and its standard intact. |
| d058.md:29,41,97-101 | SOFT | mechanical | The source log and the questions about the Theban painting sit outside the item links. The student page links only the rank banner at this point. | Use the two suggested practice rows in the section report. Place the log prompt with the model and the painting prompt after the banner comparison. |
| d059.md:45 | SOFT | handoff | The C retry uses an enlarged leader on a banner immediately after day 58's enlarged official on a banner. The festival setting changes, but very little changes in the evidence a student must interpret. | Keep the festival retry. Change the day 58 practice comparison to an invented wall relief of an official and aide beside the measured silhouettes. Update the corresponding practice answer, source label and references together. |

Counts: 2 FIRM, 5 SOFT.

| Day | FIRM | SOFT |
|---|---:|---:|
| 56 | 1 | 1 |
| 57 | 0 | 2 |
| 58 | 1 | 1 |
| 59 | 0 | 1 |

**Data fixes for the lead**

- Add `s05-P58-7` and `s05-P58-8` and their wrong-answer rows as specified in the section report.
- If adopting the day 59 SOFT recommendation, change `items.csv:400`, `s05-P58-2`, answer and successful sample from “The official fills more of the banner even though the measured figures are equal” to “The official fills more of the wall relief even though the measured figures are equal.” Raise the item's version and the day version. Retain `s05-P59-5` unchanged.
- The two FIRM corrections require no changes to the existing assessment items, skills or handback minutes.

**For the layer above**

- The day 56 direction-check correction also belongs in `u05-1.md:83`, as recorded in the section report.

**Checked / not checked**

- `dayshape.py shape` confirmed the 50-minute sources engine, 13-minute individual-work floor and Together check. Both verbose reports returned zero exceptions, including 59 written teaching days and 126 planned teaching days.
- The filtered `lesson.py check` stopped because the sandbox provided no usable temporary directory. The fallback `frame.py check` returned zero failures. Running the checker's read-only `check_day` function separately on all four files returned no failures or notes. Printed side counts and exit-slip fit remain unverified.
- All four days reference every applicable practice and exit ID. Every listed dependency exists. The held exits match their intended cases, and the four teacher-key answers match `items.csv`. Checks remained separate from the reserved day 69 royal works and other assessment materials.
- **Timing, days 56 to 58.** Each totals 5 + 12 + 15 + 13 + 5 = 50 minutes. Day 56 leaves eight minutes after the five-minute teacher group for those students' independent map claim. Day 57 allocates five minutes in Warm-up and three supported plus two independent minutes in On your own, leaving eight minutes including the final board minute. Day 58 likewise leaves eight minutes after the three-plus-two repair.
- **Timing, day 59.** The day totals 5 + 10 + 15 + 15 + 5 = 50 minutes. The three-plus-two repair leaves ten minutes for the paragraph and evidence notes. Days 56 and 59 use simultaneous pairs, so 15 pairs taking 45 seconds per speaker consume 90 seconds of class time. At an estimated three seconds per visible mark, scanning 30 papers takes 90 seconds. Together can accommodate both within its 15 minutes. No sequential hearing of 30 students is required.
- **Distribution and marking.** With materials prepared beforehand, the five-minute exits allow four minutes to respond and one minute for release and row collection. The stated after-class allowance is 30 × 40 seconds = 1,200 seconds, or 20 minutes. This is a tight estimate for several components and retries, but I found no demonstrated impossibility. All four home schedules total 38 minutes.
- Verified the day 55 private closure and the day 60 receipt of K and W. The intervening repair groups have named independent work for classmates. Checked public-pass alternatives, religious neutrality, handling of paper materials and the absence of compelled personal disclosure.
- Verified the historical references listed in the section report and the royal self-presentation in [Hammurabi's prologue](https://avalon.law.yale.edu/ancient/hamcode.asp). No finding depends on a historical assertion recalled solely from memory.
- No classroom trial, full blind key read, rendered-image quality review or print test was performed.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"day:world-geography-and-ancient-civilizations-i:56": {"courses/world-geography-and-ancient-civilizations-i/u05-1/d056.md": "41364070e8b32381"}, "day:world-geography-and-ancient-civilizations-i:57": {"courses/world-geography-and-ancient-civilizations-i/u05-1/d057.md": "debec2ab4bdea410"}, "day:world-geography-and-ancient-civilizations-i:58": {"courses/world-geography-and-ancient-civilizations-i/u05-1/d058.md": "5f2c644ebb9acc7f"}, "day:world-geography-and-ancient-civilizations-i:59": {"courses/world-geography-and-ancient-civilizations-i/u05-1/d059.md": "cd7a5aa974844350"}} -->
