STATUS: FAIL
Line: section math-grade-6 7.1

I read the complete section plan, all 13 non-day pieces, the unit plan, the applicable course rules and the relevant data rows. The mathematical sequence, signed-number models, assessment ownership and exit designs are sound. One required cross-course connection is missing. The section needs that repair before the final read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| `u07-1.md:99-102`, `s07.md:204` | FIRM | lost | The day 120 note in `days.csv:121` directs the teacher to label a reference event on the earlier social studies timeline, preserve the absence of year zero and avoid subtracting BCE labels. Temperature alone is the fallback when social studies runs later. Neither the section nor day 120 carries the earlier-course branch. | Within the existing three-minute reference explanation, briefly mark a familiar timeline event as the reference for earlier and later events. Explain that this reference does not create a calendar year zero. Do no date arithmetic. Retain the thermometer-only fallback and mirror the direction in `d120.md:44`. |
| `opener.md:10-21` | SOFT | content | `LESSON-DAY.md:32-33` calls for the mathematical explanation and error register in plain words. The opener gives procedures and follow-up letters but leaves the teacher to reconstruct what B, P, L and C mean. | Add a short explanation of the fixed reference, equal units, equal distances under reflection and increasing direction after turning. Name each of A, B, P, L and C beside its misconception and repair. |
| `u07-1.md:33`, `insert-120.md:14` | SOFT | content | The unit's E120 diagram specifies “bridge deck, zero meters” at `s07.md:232`. The insert labels only the bridge deck. The prompt still establishes the reference, so the task remains solvable. | Restore “Bridge deck, zero meters” on the diagram and in the section's description of the printed labels. Keep the question about whether zero must mean sea level. |
| `u07-1.md:61,163`, `opener.md:16-21` | SOFT | handoff | The combined route points the teacher to day 123's reflection and scale questions even though that teaching day is omitted. The opener does not identify the three prompts individually. | Name `s07-P123-11`, `s07-P123-12` and `s07-P123-13` beside B, P and L in the carry-forward directions. Include their teacher copy in combined-calendar preparation. The missing receiving instructions are counted in the days report. |

Counts: 1 FIRM, 3 SOFT

Data fixes for the lead: none for the section findings. The day 120 timeline instruction already exists in `days.csv:121`.

For the layer above:

- `s07.md:13,87,277` requires the hook's four degrees in each direction while reserving assessment values from demonstrations. F2 subsequently uses the same pair, −4 and +4. Resolve this upstream by retaining the required hook and changing F2's starting integer to −35, its opposite to +35 and its double opposite to −35. Update `s07.md:87,112`, `items.csv:1346` (`s07-F2`, including the stem, answer, look-fors and samples), `wrongs.csv:1347` and `ledger.csv:1654`. Increment the item's version. The new integer was unused in the current unit 7 item stems and answers. This is a reservation conflict in the unit plan, not an additional section failure.

For the layers below:

- Carry the day 120 timeline repair into the teacher page.
- Complete the receiving instructions for the combined and persistent-error handoffs on days 124 and 125, detailed below.

Checked / not checked:

- Checked all eleven section fields, the four day blocks, standards and practices, assessment ownership, error letters, retrieval, supplies and the regular and shortened calendars.
- Checked the family note in both languages, component record, opener, four practice sheets, three retry sheets and three exit inserts. The supplied drawing coordinates agree with the intended locations and intervals.
- Verified the adaptation sequence and license against the [unit overview](https://im.kendallhunt.com/MS/teachers/1/7/index.html) and the preparation pages for [lesson 1](https://im.kendallhunt.com/MS/teachers/1/7/1/preparation.html), [lesson 2](https://im.kendallhunt.com/MS/teachers/1/7/2/preparation.html), [lesson 3](https://im.kendallhunt.com/MS/teachers/1/7/3/preparation.html) and [lesson 4](https://im.kendallhunt.com/MS/teachers/1/7/4/preparation.html). [NIST's temperature reference](https://www.nist.gov/pml/owm/si-units-temperature) supports the freezing reference.
- The plan identifies its predicted errors as from memory. No outside factual finding in this report rests on memory.
- `dayshape.py report --course math-grade-6 --plans --verbose` found zero plans off their engine. The fallback frame check found zero failures.
- The filtered `lesson.py check` stopped because the sandbox had no usable temporary directory. Direct in-memory `check_piece` checks returned no failures for all 13 pieces. Printed pagination and physical classroom performance remain unverified.

Fixed and re-checked: none (a contributor read; the lane's fix round acts on the FIRMs)

<!-- read-hashes {"section:math-grade-6:7.1": {"courses/math-grade-6/u07-1/family.md": "e5071a85299c73bd", "courses/math-grade-6/u07-1/insert-120.md": "0fafab3b64d5db1f", "courses/math-grade-6/u07-1/insert-121.md": "b81835059ff7f069", "courses/math-grade-6/u07-1/insert-122.md": "4695bf5a0b3b04e9", "courses/math-grade-6/u07-1/opener.md": "c12429ea66d9349d", "courses/math-grade-6/u07-1/practice-120.md": "722e68da62322efa", "courses/math-grade-6/u07-1/practice-121.md": "1320fdfcabd9edbc", "courses/math-grade-6/u07-1/practice-122.md": "54754bc64a1158a3", "courses/math-grade-6/u07-1/practice-123.md": "c506a2a2e7052647", "courses/math-grade-6/u07-1/record.md": "b882337244ccc4f2", "courses/math-grade-6/u07-1/route-121.md": "3d9fe8e83b945125", "courses/math-grade-6/u07-1/route-122.md": "a5b4ec0f08a93b89", "courses/math-grade-6/u07-1/route-123.md": "06a9513554c83160", "docs/courses/math-grade-6/u07-1.md": "3cacb672d672df25"}} -->
