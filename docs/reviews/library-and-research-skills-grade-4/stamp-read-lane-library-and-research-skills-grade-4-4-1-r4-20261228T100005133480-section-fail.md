STATUS: FAIL
Line: section library-and-research-skills-grade-4 4.1

I read the complete section plan, all 27 non-day pieces, the unit plan, the applicable frame and scope lines, and the relevant course records. The inquiry builds coherently from choosing a question through researching, drafting, receiving screened advice, revising and sharing. The assessment preserves independent evidence alongside the student's own work. Two faults remain in the section's allocation of independent work and repeat repairs. Both originate in the section plan and are counted here once.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| u04-1.md:188,266 | FIRM | engine | The short day 25 falls below the seven independent minutes required by DEFAULTS.md:6 for students receiving coaching. The normal 13 minutes contain 5 coached, 1 exchanging, 3 reading and 4 writing. The short version cuts reading to 2. That leaves **2 + 4 = 6 minutes alone**. The exchange cannot count under lessons.txt rule 19. | Keep the five-minute repair, but specify four minutes of coaching followed by one minute independently verifying the corrected mark against a source. Then allow one minute to exchange, two to read and four to write. Independent work becomes 1 + 2 + 4 = 7. The short day remains 5 + 3 + 7 + 12 + 3 = 30. Mirror this in d025.md:58-62,90. |
| u04-1.md:85,209-212 | FIRM | handoff | The second-try schedule covers E22, E23, E24 and E26, but skips E25. A reader who again gives empty praise on the day 26 button retry receives a contrast during coaching, then spends the remaining nine minutes choosing advice and revising their own sheet. There is no subsequent attempt to produce the missed feedback. This breaks lessons.txt rule 44 for a named error, F. The same omission affects a repeatedly inaccurate takeaway, A. | Add a three-minute supervised writing interval after day 26 and before day 27, following the other second tries. Use a fresh invented draft, “Where do boots go? Leave them on the mat.” Show two mats. Allow one minute to read, one to supply the missed takeaway or wish and one to check privately. Add the follow-up to day 26 Tomorrow and the rows specified below. |
| u04-1.md:3 | SOFT | other | The header omits the course, day range and breakdown by kind required by UNIT-PLAN.md:237-238. The body supplies the information. | Add the course ID, days 22 to 28, two Understanding, three Application, one Check and one Respond day. |
| u04-1.md:81 | SOFT | content | The instruction to add E and F before using them in data is already overtaken by errors.csv:43-44 and the corresponding wrong-answer rows. The unit's prose register still ends at D. The meanings and repairs are otherwise identifiable. | Have the lead reconcile unit field 6 with the existing E and F records, then replace the prospective instruction with a reference to that register. |

**Counts: 2 FIRM, 2 SOFT.**

**Data fixes for the lead:**

- `items.csv` add `s04-P26-6`, stretch `4`, unit `4.1`, day `26`, check `practice`, n `26-6`, code `AASL.I.C.3`, part `revise`, practice `Follow-up`, judged `teacher`, path `spoken`, skill `g4-revise-from-advice`. Stem “Where do boots go? Leave them on the mat. There are two mats. Give your missed note.” Require an accurate takeaway or a kind, specific suggestion as assigned. Accept “Boots go on a mat” or “Could you tell us which mat?” respectively.
- `wrongs.csv` add `s04-P26-6` examples “Boots go on a shelf” under A and “Great!” under F, with their corresponding explanations.
- `handbacks.csv:126,138` append the repeat-miss routing to `s04-P26-6` during classroom writing before day 27. Retain the existing shared three-minute return on day 26.
- `ledger.csv` add the invented two-mat case for day 26 using the established ledger procedure.
- `parts.csv:17` change the `text` cell to “Use the advice you get to revise your own research product.” This matches `data/standards/aasl-words.txt:13`, s04.md:55 and u04-1.md:8.

**For the layer above:**

Add E and F to s04.md field 6 using the meanings, sources and distinctions already recorded in errors.csv:43-44. The section explicitly requests this reconciliation. No change to the assessment demand or owned standards is needed.

**For the layers below:**

Carry the first finding into day 25's short path and the second into day 26's follow-up. The days report lists additional day-specific observations.

### Late leans

None in section 4.1. The supplied late and overlapping links belong to units 1 and 2. The unit 4 writing-process host precedes this section, and day 26 also models revision independently.

**Checked / not checked:**

- Read all eleven section fields and all 27 pieces, including both family-note languages, teacher keys, the private record, the four assigned exhibits and the SVG content.
- Verified the four classroom source texts and both family-note paragraphs against the unit plan. The source cases are explicitly invented. No outside factual source was required, and no finding rests on memory.
- Checked the 52 section item rows, associated wrong answers, materials, handbacks, error register, source records, source map, skill and routine records, and standards wording.
- Both requested `dayshape.py` reports returned zero exceptions. The section plan and all seven day pages have matching timed headings.
- `frame.py check` returned zero failures. The original `lesson.py check` stopped because the sandbox had no usable temporary directory. The read-only course check with rendering disabled returned zero failures across all seven days and 27 pieces.
- Did not inspect rendered page fit, judge visual polish, run a classroom trial, or open earlier reviews.

**Fixed and re-checked:** none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:library-and-research-skills-grade-4:4.1": {"courses/library-and-research-skills-grade-4/u04-1/art.md": "54f74b84dd95521e", "courses/library-and-research-skills-grade-4/u04-1/button.md": "ad2454e30c917d09", "courses/library-and-research-skills-grade-4/u04-1/card.md": "eb33c25d46e8a948", "courses/library-and-research-skills-grade-4/u04-1/comparisons.md": "0b711c0cf5114cf1", "courses/library-and-research-skills-grade-4/u04-1/drum.md": "41900ee8ea30e660", "courses/library-and-research-skills-grade-4/u04-1/family.md": "1fece3fc85e410e1", "courses/library-and-research-skills-grade-4/u04-1/gallery.md": "f3289b09c15e5dda", "courses/library-and-research-skills-grade-4/u04-1/hall.md": "b048a07ee9227797", "courses/library-and-research-skills-grade-4/u04-1/keys.md": "2674a7a0d7b12bf3", "courses/library-and-research-skills-grade-4/u04-1/log.md": "f999f4a8dcbf8aa7", "courses/library-and-research-skills-grade-4/u04-1/opener.md": "f0886d79c8a21a92", "courses/library-and-research-skills-grade-4/u04-1/path.md": "98c8f637441a0e4a", "courses/library-and-research-skills-grade-4/u04-1/plan.md": "0ac7654067806f6b", "courses/library-and-research-skills-grade-4/u04-1/record.md": "b434c575c45431cc", "courses/library-and-research-skills-grade-4/u04-1/reflection.md": "438a6fa796d15034", "courses/library-and-research-skills-grade-4/u04-1/replay.md": "6208c448fa2a13a9", "courses/library-and-research-skills-grade-4/u04-1/retrya.md": "1c76883ac0c408d9", "courses/library-and-research-skills-grade-4/u04-1/retryb.md": "b9bc084b163f882e", "courses/library-and-research-skills-grade-4/u04-1/retryc.md": "76eca1e39c12253c", "courses/library-and-research-skills-grade-4/u04-1/retryd.md": "bdc9201483efa169", "courses/library-and-research-skills-grade-4/u04-1/rubric.md": "7728fd7f577a72a3", "courses/library-and-research-skills-grade-4/u04-1/search.md": "9d7bdb4a840ba44a", "courses/library-and-research-skills-grade-4/u04-1/sheet.md": "dc02e9db5df55a50", "courses/library-and-research-skills-grade-4/u04-1/sitting.md": "446df3edb6bec850", "courses/library-and-research-skills-grade-4/u04-1/slip.md": "bd18afd75e8fd696", "courses/library-and-research-skills-grade-4/u04-1/stage.md": "02fef52dfa308fd6", "courses/library-and-research-skills-grade-4/u04-1/wonder.md": "c51d76200dc76407", "docs/courses/library-and-research-skills-grade-4/u04-1.md": "3f0b860542012480"}} -->
