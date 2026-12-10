STATUS: FAIL
Line: unit physical-education-grades-3-to-5 8

I read the Unit 8 plan and its generated facts against the frame, scope and sequence, eight day rows, progression handoffs, three named standards and the shared PE planning requirements. The day list matched verbatim. The cold read found four hard faults. Three were corrected in the unit plan. The generated model statement still contradicts both the frame and the unit's teaching directions.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s08.md:6, field 2 in the merged view, line 20 | FIRM | Generated fact | “The frame names no model for this unit” conflicts with the `cue-words` row at frame.md:268, the model in and out of `g3-dance-steps`, and the demonstration at s08.md:10. | Have the shared renderer return `cue-words` for Unit 8 from the frame's “Every motor unit” list. The unit's prose already names the correct model. Open. |
| s08.md:67 | FIRM | Check timing | Five groups of six at five minutes each used all 25 minutes of the shorter period before warm-up, cool-down or closure. The frame calls for six groups of five at three to four minutes per group. | Assess one facing line of five at a time. Use six four-minute turns in the full period and six three-minute turns in the shorter one. Fixed. |
| s08.md:43 | FIRM | Growth record | A child who walked all four beats of the second dance using the first dance's steps got the same whole-phrase result as a child who missed every beat. That result could not show whether timing changed since day 73. | Record the same four-beat timing mark at baseline and in each checked phrase. Keep the pattern result for response grouping. Fixed. |
| s08.md:91 | FIRM | Dance substitution | A school could use a documented substitute on day 76 yet still be instructed to look for a stamp on that day's exit. The plan also allowed invented practice phrases while requiring sourced dances for the check. | Select each documented dance by its teaching day. Carry its four-count excerpt, steps and formation through instruction, scoring and response. Reserve the classroom inventions for warm-up. Fixed. |
| s08.md:8 | SOFT | Movement words | The grade 3 row lists “hop,” but the opening demonstration did not distinguish a hop from a step. | Show a step and a hop when introducing the movement words. Added on the baseline line already being edited. |
| s08.md:53 | SOFT | Coaching sample | “Nice shoes” shows off-topic feedback, but gives the teacher little help interpreting a child who hears the timing error backward. | For an early last step, use “Take that last step sooner” as the unsuccessful coaching sample. Left for the next revision. |

Counts: 4 FIRM, 2 SOFT.

For the layer above: The frame and progression already agree. The lead should correct the shared model lookup so the generated field for Unit 8 reads `cue-words`, then rerun the merged view and request a reread.

For the layers below: none.

Checked:

- Days 73 to 80, section 8.1, school days 146 to 160, kinds, goals, codes, skill and assessment cells. All eight printed rows matched the corresponding CSV cells word for word. Day 73 retrieves both the earlier sequence and pathway work. The grade 3 course-level check and response end on day 65. The short year drops day 75 and keeps day 77.
- The grade 2 sequence leads to the grade 3 phrase, then to the two grade 4 dance skills. Unit 13 retrieves the phrase on day 126, Unit 15 on day 146. Unit 22 revisits the grade 4 skills on days 215 and 217. The two motor indicators are begun here and kindness is reviewed.
- Each new figure has a watched first try. Students work alone, with a partner and in formation, then perform after the card goes away on day 78. I checked all six teaching exits and each check component for its ask, fresh setting, observable response, look-fors, samples and section ownership.
- The day 79 goal calls for “a four-count pattern to the beat in each dance, watched in rotating groups.” The frame asks for “a four-count pattern to the beat in each dance” and “one way the two dances differ in formation or step.” Both remain in the same visit. Full period: 5 + 6 × 4 + 3 + 3 = 35 minutes. Short period: 1 + 2 + 6 × 3 + 2 + 2 = 25. The teacher sees all 30. Day 80 provides 20 minutes of response practice before students mark their private sheets for grade 4.
- All PE unit fields, including the two family notes, disability and injury options, private feedback, voluntary contact, clear space, dry surface, warm-weather water and shade, wet-day and no-equipment paths. The unit stays on dry land. The course has no DEFAULTS.md.
- The Virginia Reel guide documents the eight-step two-hand turn for its circle version. Popa's indexed account supports regional variants and circle formation. The longways version, the particular children's stamping version, openness to teaching and suitability of adaptations are still assigned to the sensitivity reader. [Hallum and Glass, dance 6](https://folkways-media.si.edu/docs/folkways/artwork/EA00057.pdf#page=3) and [Popa, page 26](https://www.cnr-unesco.ro/uploads/media/UNESCO_ro_pledoarie.pdf#page=26).
- The checker printed `PASS docs/courses/physical-education-grades-3-to-5/s08.md`. It printed no lines naming Unit 8 section files. The merged view still prints the false model statement.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. Fields 7 and 8 now distinguish practice sets from check groups and fit the full assessment into either period.
2. Fields 2 and 5 now record comparable timing evidence even when the child performs the wrong pattern on the beat.
3. Field 10 now carries a documented substitute from its first lesson through its check and response.

unitplan.py check: 0 failures on s08.md. Result after fixes: FAIL.

<!-- read-hashes {"unit:physical-education-grades-3-to-5:8": {"docs/courses/physical-education-grades-3-to-5/s08.md": "51b43152eab258c2"}} -->
