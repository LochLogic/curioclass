STATUS: PASS
RIPPLE: none

Small-change read of section 1.1 (diffs in /tmp/ss-sec/delta-1.1-diff.txt). The section's own diff is one line of courses/social-studies-kindergarten/u01-1/record.md: the End columns are now "the unit assessment (the pair step on day 9, the picture step opening day 10)". The parent diff (s01) moves items 1, 3, 4 and 7 to a picture step opening day 10, makes day 8 teach-only with no response row, adds item 2's asking and answering to the day 9 pair step, and redoes day 10's minutes. The record line now matches s01 field 5. Nothing else in section 1.1 names day 9 as the only assessment day. Item 1, owned by 1.1, is scored in the picture step; that is recorded in the same End column and needs no change to the 1.1 days (days 1 and 2), which only take practice evidence. No hard fault. Nothing below 1.1 (d001, d002) is affected. The day 9 and 10 days below 1.3 are covered by that section's read.

| file:line | FIRM or SOFT | kind | what is wrong | the exact fix |
|---|---|---|---|---|
| courses/social-studies-kindergarten/u01-1/record.md:17 | SOFT | format | The changed line runs well past the wrap width of its neighbors. | Rewrap the paragraph. |
| courses/social-studies-kindergarten/u01-1/record.md:20 | SOFT | stale reason | "since day 10 repeats a part" no longer covers day 10's picture step, which is a first scored attempt. Dating it is still right. | "since day 10 holds the picture step and repeats parts". |
| courses/social-studies-kindergarten/u01-1/record.md:21 | SOFT | clarity | End column 2 is "Y or N, never a 2, 1 or 0", but item 2 also has asking and answering look-fors (lookfors 2=3) heard in the day 9 pair step. Where to mark them is not said. | Add "the asking and answering cells of item 2 take 2, 1 or 0 from the pair step". |

Counts: 0 FIRM, 3 SOFT.
For the lower layers: none.
For the layer above: days.csv rows 8 to 10 still put the whole check on day 9 (see the 1.3 report).
<!-- read-kind delta -->

<!-- read-hashes {"section:social-studies-kindergarten:1.1": {"courses/social-studies-kindergarten/u01-1/cards-exits-1-2.md": "036f44793b518097", "courses/social-studies-kindergarten/u01-1/cards-room.md": "5f834489cb080dc5", "courses/social-studies-kindergarten/u01-1/family.md": "e4e103d2ceb2bb08", "courses/social-studies-kindergarten/u01-1/key-exits-1-2.md": "0484d6399d40c77d", "courses/social-studies-kindergarten/u01-1/opener.md": "f39bbcb208f4006f", "courses/social-studies-kindergarten/u01-1/readaloud-everyone-has-a-place.md": "86dc9dfdf3de2368", "courses/social-studies-kindergarten/u01-1/readaloud-two-drawing-tables.md": "8459877ccf22651e", "courses/social-studies-kindergarten/u01-1/readiness.md": "f29ddbf441c62513", "courses/social-studies-kindergarten/u01-1/record.md": "0cd2a4fec60ebbc0", "docs/courses/social-studies-kindergarten/u01-1.md": "ad7e7bbe54f093be"}} -->
