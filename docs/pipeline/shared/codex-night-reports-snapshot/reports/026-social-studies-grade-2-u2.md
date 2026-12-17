STATUS: EXPOSED
Run: social-studies-grade-2-u02-20261201-2
Course: social-studies-grade-2  Unit: 2

All 14 locked answers agree with the item keys. Four items pass as written. Ten have a problem with what the student sees, what the student can mark, or what the teacher is told to count.

## Opened before reveal

1. Ran the requested `pack` command for the 14 IDs. It showed no pages automatically.
2. Read `_scratch/keyread/social-studies-grade-2-u02-20261201-2/packet.md`.
3. Used `view` on `courses/social-studies-grade-2/u02-3/cards-exits-24-25.md` for all 14 IDs.
4. Used `view` on `courses/social-studies-grade-2/u02-3/cards-harbor-street.md` for `s02-X25h`.
5. Read the blank `answers.csv` in the run folder, filled it, then read it back to verify 14 distinct IDs with an answer and method for each. Ran `reveal` after that check.

## Exposure before reveal

Line numbers below refer to the source files. Both card files are in `courses/social-studies-grade-2/u02-3/`. Packet line numbers refer to this run's `packet.md`.

| Item | File and line | What was visible |
| --- | --- | --- |
| s02-X24 | `packet.md:25`; `cards-exits-24-25.md:15,17` | The follow-up names the trees as the thing that changed. The caption also says the trees grew back. Either identifies what to circle. |
| s02-X24b | `cards-exits-24-25.md:14` | “the same hill and path” supplies both accepted responses. |
| s02-X24c | `cards-exits-24-25.md:15` | The caption gives the wetter-years explanation. Finding those printed words is the requested task. |
| s02-X24f | `packet.md:11`; `cards-exits-24-25.md:12,14` | The continent is named as Europe. The student still has to locate it on a globe. |
| s02-X25 | `cards-exits-24-25.md:21` | “a new footbridge” names what to circle. |
| s02-X25b | `cards-exits-24-25.md:21` | “the same stall and path” supplies both accepted responses. |
| s02-X25c | `packet.md:53`; `cards-exits-24-25.md:19,21` | The continent is named as South America. The pointing task remains. |
| s02-X25d | `packet.md:81`; `cards-exits-24-25.md:21,22,24` | The caption and the follow-up identify the smaller pond, the full response the scoring step accepts. |
| s02-X25e | `cards-exits-24-25.md:22` | “Less rain fell” is the evidence the student is asked to retrieve. |
| s02-X25g | `cards-exits-24-25.md:21` | The description calls the footbridge new. The student still has to identify which change people made. |
| s02-X25h | `cards-harbor-street.md:22` | Pip's “changed” column includes the lamps, buildings and bus. Any one supplies an accepted example. The chart also contains deliberate mistakes. |

## Item results

| item | my answer | key | PASS or FAIL | why |
| --- | --- | --- | --- | --- |
| s02-X24 | Circle the trees in 2015. | Trees, with more in 2015. | FAIL | The caption and the printed follow-up identify the target before the child marks it. The view supplies prose to read but no tree drawing to circle. |
| s02-X24b | The path. | Hill or path. | FAIL | The picture description explicitly calls the hill and path the same. |
| s02-X24c | “Wetter years let young trees grow back across the hill.” | The printed wetter-years explanation. | FAIL | My spoken answer supplies the exact words. The scoring step requires pointing and could also credit a bare point to the whole caption. |
| s02-X24d | Physical. | Physical. | PASS | The caption describes tree growth after wet years. The child must classify that change. |
| s02-X24e | The 2015 picture. | The one dated 2015. | FAIL | A child can correctly show which picture by pointing and saying “this one.” The scoring step requires saying the date. |
| s02-X24f | Point to Europe. | Points to Europe. | PASS | The card names the place and the scoring step checks whether the child locates it. |
| s02-X25 | Circle the footbridge beside the stall. | The footbridge. | FAIL | The description labels the bridge new. The view supplies no bridge drawing to circle. |
| s02-X25b | The path. | Market stall or path. | FAIL | The description says exactly which two things stayed the same. |
| s02-X25c | Point to South America. | Points to South America. | PASS | Pointing to the named continent satisfies the location task. |
| s02-X25d | The pond got smaller. | The pond is smaller. | FAIL | The follow-up singles out the pond and states its change on the same card. Repeating it satisfies the scoring step. |
| s02-X25e | Less rain fell. | Less rain fell. | FAIL | The answer is sound. A child who hears the caption read and accurately reports its reason meets the prompt, but the scoring step requires the child to read it. |
| s02-X25f | The 2020 picture. | The one dated 2020. | FAIL | Pointing to the 2020 panel correctly identifies the picture. The scoring step requires saying the date. |
| s02-X25g | People built a footbridge. | The footbridge is new. | PASS | Both the bridge and pond changed. Selecting the bridge as the change people made shows the distinction. |
| s02-X25h | Gas lamps changed to electric lamps. | Buildings, lamps, travel or signs. | FAIL | The two dated cards support this answer, but the pairs chart on the same page already lists lamps under “changed.” The exit prompt does not specify which parts to show. |

## Blocking faults

1. **s02-X24 and s02-X24b, day 24 comparison.** In `cards-exits-24-25.md:14`, replace the picture description with: “Place the two labeled panels beside the small map of Europe. Print these words with the pictures. **1995:** A hill. A path. A few small trees. **2015:** A hill. A path. Rows of trees.” At line 15 replace the caption line with: “**Separate caption strip. Give this strip after the child circles a change and tells what stayed the same.** Wetter years let young trees grow back across the hill.” At line 17 replace the mark instruction with: “**On the 2015 panel, circle a picture or a word for one thing that changed.**” Put the existing spoken questions on a separate teacher strip headed “Ask one question at a time. Keep this strip with the teacher.” In `data/plans/social-studies-grade-2/items.csv:109`, replace the final instruction in the stem with “In the 2015 panel, circle a picture or a word for one thing that changed.” The two word panels provide markable targets even in the text version.
2. **s02-X25, s02-X25b and s02-X25d, day 25 comparison.** In `cards-exits-24-25.md:21`, replace the picture description with: “Place the two labeled panels beside the small map of South America. Print these words with the pictures. **1980:** A market stall. A path. A wide pond. **2020:** A market stall. A path. A small pond. A footbridge beside the stall.” At line 22 use: “**Separate caption strip. Give this strip after the child identifies the physical and cultural changes.** Less rain fell, so the pond is smaller.” At line 24 replace the mark instruction with: “**On the 2020 panel, circle a picture or a word for one thing that is new.**” Put the existing spoken questions on a separate teacher strip headed “Ask one question at a time. Keep this strip with the teacher.” In `data/plans/social-studies-grade-2/items.csv:115`, replace the final instruction in the stem with “In the 2020 panel, circle a picture or a word for one thing that is new.” These changes preserve the rain clue for the later caption question.
3. **s02-X24c and s02-X25e, scoring source use.** In `data/plans/social-studies-grade-2/items.csv:111`, replace the steps field `points to the printed caption` with “says or points to the words about wetter years, or gives the same reason in their own words.” At line 119 replace `reads the printed caption` with “gives the caption's reason in their own words, reads it, or points to the words ‘Less rain fell.’”
4. **s02-X24e and s02-X25f, identifying a panel.** In `data/plans/social-studies-grade-2/items.csv:113`, replace the steps field `says the later date` with “points to the 2015 picture or identifies it in words.” At line 120 replace the same field with “points to the 2020 picture or identifies it in words.”
5. **s02-X25h, separating practice from the exit.** In `cards-harbor-street.md:20`, replace the heading with “## Separate pairs-work sheet: Six label cards and Pip's chart” and put a print break before that heading. In `data/plans/social-studies-grade-2/items.csv:122`, replace the stem with “Heard from the day 25 six at the globe, one at a time: Show the child only the 1925 and 2025 Harbor Street cards. Ask: Say one thing that changed on Harbor Street between these two dates.” This keeps Pip's mistakes available for the pairs activity.

Small faults: None beyond the wording covered above.

Held back: None listed in reveal.md. The Harbor Street view showed the pairs chart. Its teacher-key section was absent from the view.

Not checked: Printed or built artwork, classroom globes, actual handout separation, live student responses, or items outside the 14 requested. The two missing markable drawings are findings about the material shown by `view`.
