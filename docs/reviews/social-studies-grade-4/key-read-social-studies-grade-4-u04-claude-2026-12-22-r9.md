STATUS: FAIL

# Blind key read, social studies grade 4 unit 4, 2026-12-22 (Claude, r9)

Run: social-studies-grade-4-u04-20261222-1. Eight items, all solved and locked before the reveal. No key, record, teacher page, plan or earlier report was opened first. Exposure before the reveal: none. My example for s04-X60-1 happens to use fishing, as the key's does. Mine came from the fisheries note on the day 60 student page.

| Item | Blind answer in short | Verdict | Fix |
|---|---|---|---|
| s04-X60-1 | A question of the child's own on how arrivals changed one named part of life, such as where people could fish. Not a lesson question, and not "how did life change?" with no part. | Agrees | None |
| s04-X64-1 | The plan shows remains of people staying at the camp. The later stories tell of meetings elsewhere. | Agrees | None |
| s04-X64-2 | Whether a meeting happened at this camp, and who was there. | Agrees | None |
| s04-X66-2 | They would live far away in Spain, apart from their families and community. | **Bad look-for** | Below |
| s04-X67-2 | Three boats, or the red shed. No, because B copied A. | Agrees | None |
| s04-X68-1 | People in Europe gained a new food crop to grow and eat. "Maize went to Europe" is only the movement. | Agrees | None |
| s04-E2a | Seafarers from northern Europe, by Iceland and Greenland to Atlantic North America, around 1000. | Agrees | None |
| s04-X68-2 | Many people in the Americas became very ill or died. | Agrees | None |

## s04-X66-2: a right answer would be marked wrong

The look-for ends "does not add feelings or a fulfilled return". Read as written, it fails "They would live in Spain and miss their families" or "They would live far from their community and be sad". Both answer where and with whom, and both show the separation the look-for asks for. A child of 9 or 10 is likely to write one of them. A feeling alone ("They would be sad") should still not count.

Exact fix, in the item's `steps` in items.csv and in the s04-X66-2 row of courses/social-studies-grade-4/u04-1/record.md:

> Links the relocation order to separation from home or community, or loss of control over where they go. A feeling added to that link does not count against it; a feeling alone is not enough. Does not claim that they returned home.

Then rebuild the printed key. The stem and the answer line stay as they are.

## Open point on the unit record: settled

The point: "The unit record credits incomplete work as shown with help even when no prompt was given or the required evidence is still missing."

courses/social-studies-grade-4/u04-1/record.md now says: "Shown means independently supported evidence. Shown with help means work completed with a content prompt. Not yet seen means incomplete, absent or contradictory evidence." So "shown with help" needs both completed work and a content prompt, and incomplete work is "not yet seen" whether or not a prompt was given. Access supports are recorded apart from content help. The unit's five openers, five teacher keys and day pages name the same three labels and none gives "shown with help" to partial work. The point is settled.
