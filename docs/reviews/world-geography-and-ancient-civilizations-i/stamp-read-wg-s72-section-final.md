STATUS: PASS

# Section 7.2, plan and shared pieces, final read (2026-12-22)

This covers my full cold read (wg-s72-section.md) and a round 2 read of the changes made since. The one FIRM is fixed and no FIRM is open.

**One edit must land with this pass.** The day 92 row of s07.md still has the old X92b key ("Accept any one of place, time, writer or a missing voice, such as the Christians themselves."). I was told that someone else is changing it. It must read: "Accept any one of place, time or writer. Accept a missing voice only when the student says that other people or places might tell it differently."

## What I read in round 2
wg-s72-fix.diff and wg-s72-fix-rows.diff; the current network.md, the changed lines of key.md and u07-2.md, and the changed rows. The page and plan diff matches the last commit on these files line for line.

## Checked

| Change | Result |
|---|---|
| Pliny, 10.96 (the FIRM) | Fixed in all four places: network.md, key.md, u07-2.md Day 92 Teach and d092 Together step 2. The sheet now says what the letter says: those who would not give up being Christian were put to death, and those who honored the gods and the picture were let go. A search of the section finds none of the old wording. The new text does not answer X92. |
| s07-X92b key | The same words in key.md, u07-2.md, and the answer and steps in items.csv. s07.md is to follow, as above. |
| s07-P90-2 key | Agrees with its row. |
| Day 90 model in the plan | Now says Note 1, and why not the payment scene. Matches the day. |
| Second try 91, O | "Jewish people, then or now, are not to blame." Plain, and hints at nothing else. |
| Pew line | "Many of them asked a question like ..." is what the report says. It reads well alone, and day 92's talk about the survey question still works. |

## Findings

| Place | Grade | What is wrong | Exact replacement |
|---|---|---|---|
| Outside this section: After the temple (day 89) and u07-3/compare.md (day 96) | SOFT, for their own readers | Both still say that the question "was" this one, which is stronger than the report. Section 7.2 now says it more carefully. | "Many of them asked a question like "What is your religion, if any?"" On After the temple, move it to the note under the table, after the kinds of records, so that "them" has a meaning. |

## Browser checks
None new. The Pew methodology row in sources.csv is still open, and no student fact rests on it.

## Not checked
Built print pages, figure quality and classroom timing.

## After the read

After the PASS the lead made the one optional edit the reader worded in d092 ("Has it" pile).

<!-- read-hashes {"section:world-geography-and-ancient-civilizations-i:7.2": {"courses/world-geography-and-ancient-civilizations-i/u07-2/held-90.md": "4ffa00542b48fbfd", "courses/world-geography-and-ancient-civilizations-i/u07-2/held-91.md": "4ac886e03c09c962", "courses/world-geography-and-ancient-civilizations-i/u07-2/held-92.md": "7addfd0822cbde22", "courses/world-geography-and-ancient-civilizations-i/u07-2/key.md": "87cb6c2f84eecfc7", "courses/world-geography-and-ancient-civilizations-i/u07-2/network.md": "5e2fd53c9acae194", "courses/world-geography-and-ancient-civilizations-i/u07-2/opener.md": "b42b1331bac4d7e0", "courses/world-geography-and-ancient-civilizations-i/u07-2/payment.md": "1859073b9d0cae57", "courses/world-geography-and-ancient-civilizations-i/u07-2/repair-90.md": "b6b99fe48905ee1b", "courses/world-geography-and-ancient-civilizations-i/u07-2/repair-91.md": "3b028c8bd0fe4d02", "courses/world-geography-and-ancient-civilizations-i/u07-2/repair-92.md": "5291750622806b5c", "courses/world-geography-and-ancient-civilizations-i/u07-2/vocabulary.md": "bfc10ff7339796d4", "courses/world-geography-and-ancient-civilizations-i/u07-2/writings.md": "a6613fc39056be9d", "docs/courses/world-geography-and-ancient-civilizations-i/u07-2.md": "e4ca5445fec72456"}} -->
