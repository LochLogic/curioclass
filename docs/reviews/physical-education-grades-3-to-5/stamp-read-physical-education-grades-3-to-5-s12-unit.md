STATUS: FAIL
Line: unit physical-education-grades-3-to-5 12

I read the full unit plan with its rendered facts, the frame and scope passages for unit 12, the ten day rows, the two grade 4 progression rows and their grade 3 and 5 handoffs. The plan teaches and scores the overhead set with open, separated hands. Its required day list tells children to put their hands together, and its rendered facts omit the model the frame assigns. I fixed two timing faults in the plan. The two source conflicts keep the contributor read at FAIL.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| s12.md:108 (day 113), frame.md:294, days.csv:114 | FIRM | Overhead set cue | The frame and day goal say “hands together” for the overhead set. The progression reserves joined hands for the bump, and item 1 treats clasped hands overhead as an error. A teacher following the day list could teach the error the check records. | In the frame's unit 12 row and the day 113 goal, replace “get under it, hands together, push up” with “get under it, hands open and apart, push up.” Refresh the unit day list from the corrected goal. |
| s12.md:8 (rendered field 2), frame.md:268 | FIRM | Carried model | The rendered field says the frame names no model. The frame explicitly includes unit 12 in the motor units carrying `cue-words`, and both grade 4 progression rows carry it in and out. | Correct the model lookup used by `plan_facts.py` so unit 12 renders `cue-words` from the frame's “Models carried” table. |
| s12.md:76 | FIRM | Serve watch in a small room | The original 15-minute closure used five lanes. With only two lanes, 30 servers need 15 groups at 2½ minutes each, or 37½ minutes for the closure alone. | Use one short lane and five balls per turn. Allow 20 seconds for five serves and 10 for signaled retrieval and changeover. Thirty individual turns take 15 minutes. |
| s12.md:78 | FIRM | Short-period check | The original day 121 rotation took 24 minutes. Even dropping the focus block leaves 24 + 2 for warm-up + 2 for cool-down = 28 minutes before setup or closure. The scope permits a 25-minute period. | Use a floor line, allow 3 minutes for equipment including closure, 2 each for warm-up and cool-down, and 18 for six observed groups. Keep the movement, height choices and conduct evidence. |
| s12.md:50 | SOFT | Day 115 exit | Both contacts receive practice, but a high feed samples only the overhead volley at closure. Both skills have separate checks on day 121. | Give each child one fresh feed, varying high and low across the group, and score the cue for the contact performed. |

Counts: 4 FIRM, 1 SOFT.

For the layer above: In frame.md:294 and days.csv:114, change the day 113 overhead cue to “get under it, hands open and apart, push up,” as specified in physical-education.csv:72. Then refresh the day list. Correct the shared model lookup so the rendered unit plan carries `cue-words` from frame.md:268.
For the layers below: none.

Checked:

- All ten printed day rows matched days.csv word for word. Section 12.1 owns days 113 to 122 and all five assessment items. The high catch returns on day 113 and paddle contact on day 116.
- Checked the three owned S1 indicators and the reviewed S3 indicator against their local standards entries. The teacher watches the first solo tries. The cue card goes away on day 118 before the changing-height practice and both watches.
- Traced the teaching exits and assessment prompts to their cues, sample performances and error letters. The baseline cue is watched again. Day 120 supplies the serve mark, day 121 separates the volley and bump, and day 122 uses the marks for response. The unit record carries at mid-year, day 143 samples all three skills, and day 188 retrieves the volley and serve.
- Checked both class-size rotations on paper, shortened-year practice, space, equipment, partner boundaries, retrieval signals, weather and water breaks, injury and medical adaptations, privacy and the empty-hand rehearsal. The plan provides a bilingual home activity and names its safety source for checking. The unit includes no water activity or cultural-origin claim.

Not checked: section plans, days, items.

The read found 4 FIRM. Fixed in the unit plan and re-checked:

1. At s12.md:76, changed the day 120 serve watch to fit one lane for 30 children while preserving five observed serves per child and the three-of-five target.
2. At s12.md:78 and s12.md:80, kept the full-period rotation and added the 25-minute schedule. Each short-period group has 180 seconds: five movement watches at 25 seconds leave 55 seconds for individual picture responses, retrieval and changeover.

unitplan.py check: 0 failures on s12.md. Result after fixes: FAIL. The overhead cue and rendered model still require corrections outside the unit plan.
<!-- read-hashes {"unit:physical-education-grades-3-to-5:12": {"docs/courses/physical-education-grades-3-to-5/s12.md": "0c3fa7cd848aa7c0"}} -->
