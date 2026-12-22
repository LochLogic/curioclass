# Unit 10 cold key read, health grades K to 2

Run `health-grades-k-to-2-u10-20261220-1` on December 20, 2026. Full read. I solved all five items separately before reveal. Zero exposed, zero unsolved. I found no blocking fault or open unit point.

## Findings

1. **Small, s10-E1, unit plan field 5, carried into the stem.** I read "next" as the next helper, but a child could hear it as the next attempt to talk to the same trusted teacher. A point to that teacher alone cannot show the new helper the unit asks for. The key properly accepts either of the other two adults. To make the situation clearer without identifying a helper, follow "The teacher kept hanging pictures" with "The teacher is still busy and can't help right now." Keep the question, both choices and the separate reason score.
2. **Small, all five items, page directions supplied for the read.** The packet paraphrases the classroom setups. For example, it says the reader started the next story where day 51 says "Another story starts." It omits showing the Secret scrap for s10-E2 and lists space.md after the first fair picture although the first mark goes directly on fair.md. The spoken secret, roles and mark were all clear. No answer changed. For the next packet copy the spoken setups from d051.md and d052.md word for word, show the Secret scrap with track.md, and list space.md only for 2 and 3 on day 52. Reopen the marked fair sheet for 3.

## Answers and scoring

- **s10-X51a.** Telling the librarian works. The adult across the room, a signal or a route to another available trusted adult also works. Waiting because Bo told once shows no new attempt (A). The teacher secures the move before the reason.
- **s10-X51b.** Listening and helping Bo stay safe explains the move. An unmet need alone also works. Liking the desk (D) gives no such reason. The half slip and private record separate the two judgments even if the move missed.
- **s10-E1.** My point to Aunt matches the sample. The librarian also works. Waiting with the first adult (A) or stopping with a peer (E) misses this step. A companion is allowed. Preserve the mark for 3.
- **s10-E2.** My message names the unwanted touch and asks the coach for help. My cold scoring note was too broad. I used "or" for full credit. The unit and key require both ideas and allow an implied appeal. A bare "Help me!" earns the appeal only (C). Keeping the secret (B) fails to communicate the concern. The record has separate rows for both parts. No details or exact wording are required.
- **s10-E3.** My aunt could listen and go with Sol for help. A friend fetching an adult also earns the reason, even when 1 missed. Liking a bag (D) gives no support reason. A fresh reference point after a blank leaves 1 unchanged.

The short spoken questions, labeled pictures, mixed symbols and exact dictation allow grade 1 responses. The teacher keeps independent marks apart from retries and face ratings. The day 51 choice and reason and day 52 helper and reason practice NHES.S3.2.2. Lee's message practices NHES.S4.2.3. These fit the two day goals and unit objectives. No page was withheld or flagged as printing an answer choice. I found no marked answer in the pictures.

## Reuse, timing of release and sources

I checked rule 4 against both day pages, practice materials and the health-pe ledger filtered before health-grades-k-to-2 for library, fair, track meet, Lee, touch and coach. My first ledger query used the invalid subject health. The script listed health-pe, which I used for the checks.

- **Numbers.** No numerical task or reused number set. The count of adults describes the portraits.
- **Objects and pictures.** Library and fair settings recur, including Dev in unit 5 and Rafi in unit 7. The librarian role, portrait features and communication symbols recur. No complete practice picture supplies a marked choice. The same fair picture deliberately carries evidence from 1 to 3.
- **Stories and cases.** Kit and Ren rehearse the skill with supplied lines. Bo's quiet request stays sealed until the exit. Sol's roster and Lee's secret stay covered until their turns. The teacher clears scripts and earlier marks before the check and saves the club retry for after collection. No early reading or reuse of a whole case found. Unit field 5 places Lee at a community center. The section specifies a track meet, consistent across the actual check, home version and picture. The setting does not affect credit.

I opened the local NHES file `data/standards/nhes-2024.txt` and the course's `sources.csv`. Rows 10A and 10B cover the practice codes and V.HBO8. I judged the facts from the row descriptions for 10C and 10E (touch and secrets), 10D (continuing to another trusted adult) and 10F (listening and support). The roles and trust relationships are given in the invented scenes. Rows 10G and 10H concern adult resources outside scoring. I did not open external publications, test a live class or inspect rendered print layouts. No blocked source or browser check arose.

## Exposure and file record

**Exposure: none.** The job and repository instructions appeared in the user message. I opened AGENTS.md on disk only after reveal. Before reveal I opened the following files.

- `docs/pipeline/briefs/key-read.md`
- Under `_scratch/keyread/health-grades-k-to-2-u10-20261220-1/`, `packet.md`, `answers.csv` and these files in `pictures/`:
  - `fe7e5e40ef95716c.png`, `44010a64623e1e0e.png`, `bf11b5acf8a60520.png`, `0e4028bce5aed37b.png`, `f7ec021a5bfc813d.png`, `f456ed0572ed68d2.png`
  - `5678055604c34c43.png`, `649a341be764fee6.png`, `f95f5878d1507771.png`, `4c2b26ff48f5efad.png`, `ab822afa9a1838f0.png`, `cd36b3c22f5779db.png`, `305ef18047d4d1ca.png`
- Through the packet, `_scratch/keyread/directions-health-grades-k-to-2-u10.md` and the student portion of `courses/health-grades-k-to-2/u10-1/d052.md`. I checked the directions path for existence only and passed it to pack.
- Through view in `courses/health-grades-k-to-2/u10-1/`, `cover.md`, `symbols.md` and `space.md` for all five, `bo.md` for both exit items, `fair.md` for 1 and 3, and `track.md` for 2.

I read back the saved CSV before running reveal separately. No rule violation known. I made no course edits.
