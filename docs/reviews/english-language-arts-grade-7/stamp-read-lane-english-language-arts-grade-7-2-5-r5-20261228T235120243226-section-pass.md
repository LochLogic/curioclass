STATUS: PASS
Line: section english-language-arts-grade-7 2.5

I read the complete section plan, `opener.md` and `trail.md` against the complete Unit 2 plan, the applicable frame and scope lines, course defaults, planning rules, engine requirements, numbered texts and relevant data rows. The section preserves the four-day writing sequence, both rounds of written feedback, the separately scored revision trail and the independent exits. It is ready for Claude's final read at the section layer. One handoff fails at the day layer.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u02-5.md:19 | SOFT | handoff | The direction to retain both readers' notes, the trial, edits and the reader benefit is scheduled with the assignment. The day 47 assignment names a dated trail but leaves its contents unspecified. The full direction first appears on the day 49 trail. Students still receive it before the scored revision. | Have the day 48 teacher read the direction from `trail.md:12` before drafting and retain it on the day 49 trail. |
| u02-5.md:29 | SOFT | key | The section asks for a synthesis preserving whose view is expressed. The `s02-X49` data key accepts any supported formal close. The sample satisfies both, but the section could be read as requiring an additional attribution in every acceptable answer. | Replace the acceptance sentence with “Accept any formal close supported by the selection. Preserve attribution when stating Bennett's view.” |
| u02-5.md:176 | SOFT | other | The unfinished-work list still calls for a reusable six-row guide. The guide already exists in `u02-4/guide.md:32-45` and is introduced on day 46. | Replace “Prepare a reusable six-row guide with room for feedback” with “Reuse the six-row guide from day 46.” |

Counts: 0 FIRM, 3 SOFT

Data fixes for the lead: none.

For the layer above:

- `s02.md:222` names the original federal history and biography editions. `ela-texts.csv:683`, `sources.csv:10-11` and `texts/g7-u2-01.md:13-15` record the alternate federal editions actually used. Update the unit's source entry to identify the registered history PDF and Rainford biography, their selection boundaries and the original access failure. Retain the numbered selections and assessed evidence.
- `DEFAULTS.md:13` prohibits invented daily exit cards, while `s02.md:290,294` expressly requires the invented day 51 field note. Clarify the course rule to permit the unit's explicitly prescribed conventions proofs with `needs_text=no`. The section reproduces the prescribed proof correctly.

For the layers below:

- Day 51's vocabulary handoff is incomplete on the receiving day. See the days report.
- The planned day 48 talk question, the home directions on days 49 and 51 and the day 50 feedback-card reference need minor clarification.

Checked / not checked:

- Checked all eleven section fields, the opener and trail, all four day blocks, the full unit plan, assessment ownership, practice shapes, error letters, handbacks, materials, vocabulary and source records.
- Checked the grade 7 writing engine, role words, four invariants, permitted partner-order exceptions and the 20-minute individual-work floor.
- Both verbose `dayshape.py` reports completed. Neither identified section 2.5 or days 48 to 51. Other sections had findings.
- `frame.py check english-language-arts-grade-7` returned zero failures.
- The full filtered `lesson.py check` stopped because the sandbox had no writable temporary directory. The scoped `lesson_course.py` check with printing disabled returned zero failures for both pieces and all four days.
- External evidence supports the account of Bennett's testimony and conservation principles in the [USDA history](https://danr.sd.gov/Conservation/docs/HistoryConservationDistricts/111%20USDA%20NRCS.pdf) and [Rainford biography](https://www.farmers.gov/blog/dr-hugh-hammond-bennett-sparked-creation-conservation-agency), the distinction between demonstration and financial assistance in the [Encyclopedia of the Great Plains](https://plainshumanities.unl.edu/encyclopedia/doc/egp.pe.022.html), and the protective effects of standing vegetation in [USDA wind-erosion research](https://www.ars.usda.gov/ARSUserFiles/30200525/02%20492%20A%20How%20wind%20erosion%20processes%20affect%20selection%20and%20performance.pdf).
- The expected errors are explicitly identified as anticipated from memory in the plan. No verdict rests on recalled project history or earlier reviews.
- Printed pagination, physical slip fit, actual classroom pacing and actual marking speed were not tested.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:english-language-arts-grade-7:2.5": {"courses/english-language-arts-grade-7/u02-5/opener.md": "cf5e80b06104d427", "courses/english-language-arts-grade-7/u02-5/trail.md": "c71e0372cfe740dc", "docs/courses/english-language-arts-grade-7/u02-5.md": "5fd6d9e49dd04321"}} -->
