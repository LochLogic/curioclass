STATUS: PASS
Line: delta unit:english-language-development-grades-k-to-2:3
RIPPLE: none

The change moves the talk visits to three groups of ten over days 82 to 84, adds the echo turn We and the reason turn Wf to every visit, and gives the two needs named sources (blue jug, lamp) so the answer has to come from the hearing. The file on disk matches the packet. The minutes close, the answers are right, and both new turns are taught before they are checked. The section, days 82 to 84 and the rows already carry the change. Two error letters no longer line up with the unit's own register. I kept both SOFT because no right answer is wrong and the section and errors.csv define the letters, but they steer the day 85 groups, so they are worth fixing first.

| Where (file:line) | FIRM or SOFT | Finding | Exact fix |
|---|---|---|---|
| docs/courses/english-language-development-grades-k-to-2/s03.md:61 | SOFT | I3 now offers rain, sunlight, jug and lamp pairs, and says mixing in another source is C. Field 6 (line 131) defines C as naming a part the plant has, such as leaves, as a need. No I3 choice shows a part, so the C repair (move leaves to "has") does not fit this miss. | In field 6 row C, change the error to: "Offers a part the plant has, such as leaves, or a source the report did not give, as what supplies the need." Add to its response: "For a wrong source, reread the needs line and point to each source." |
| docs/courses/english-language-development-grades-k-to-2/s03.md:68 and 137 | SOFT | We names error L, but the unit register stops at I. L is defined only in the section and errors.csv. | Add a row after I: "L, Returns a different detail from the one the speaker named. The child may be attending to another picture. Stop after one detail and return it before looking at the strip. From memory." |
| docs/courses/english-language-development-grades-k-to-2/s03.md:143 | SOFT | The day 85 sort sends E, F and H to chart strips and gives a We miss (L) no group. | Change "chart strips for E, F and H" to "chart strips for E, F, H and L". |
| docs/courses/english-language-development-grades-k-to-2/s03.md:123 (also 55) | SOFT | The day 82 row says the first ten are heard on "their T and N". Lines 68, 69 and 95 have all four turns at every visit. | Line 123: "then hears their T, N, We and Wf". Line 55: "T, N, We and Wf are heard by the teacher". |
| docs/courses/english-language-development-grades-k-to-2/s03.md:68 | SOFT | We asks for a day "that the child did not just point to", but N has the child point along all three squares, so no day fits as written. The line also does not say that the teacher speaks the weather, which the key needs. | "Say one day of the reserved strip with its weather, such as 'The middle day was windy.' Do not use the last square the child pointed to. Then ask 'What did I say about one day?'" |
| docs/courses/english-language-development-grades-k-to-2/s03.md:73 to 83 | SOFT | The entry point samples cover T, N and W only. We and Wf have none in the unit. | Add We and Wf sample rows from items.csv, after the Wf levels 1 and 2 sample is fixed (see the day 84 report). |

Counts: 0 FIRM, 6 SOFT.

## For the layer above

days.csv day 85 leaves out ~WIDA.ELD-SI.K-3.Explain, though Wf now feeds that day's groups (E). Row owner's call.

## For the lower layers

- u03-1.md:27, 29 and 35 word I1, I2 and N differently from the unit's quoted prompts. The tasks and answers are the same. Align the section or let the unit point to it.
- u03-1.md:31 and wrongs.csv (s03-I3) carry the same C tag and follow whatever is decided for line 61.
- u03-1.md:39 repeats the "did not just point to" wording.

## Checked

- Visit: 10 + 40 + 5 + 35 + 8 + 12 + 10 = 120 seconds. Ten visits = 20 minutes. Three groups of ten = 30 children, each heard once.
- Day 82: 2 + 5 + 20 + 3 = 30. Small group 1.5 + 3.5 = 5.
- Day 83: 2 + 7 + 20 + 1 = 30. Listening 1.5 + 3 x 1.5 + 1 = 7.
- Day 84: 2 + 20 + 6 + 2 = 30. Day 85: 3 + 4 x 5 + 5 + 2 = 30.
- Marking: 20 minutes for 30 is 40 seconds each, 15 for 30 is 30 seconds each.
- Taught first: echo on day 67, "because" on day 68, three-part telling on days 66 and 67.
- The frame's end-of-unit rule (up to two minutes a child, first ten hear the text in a small group, about four minutes) is met.
- Day list rows 82 to 85 match days.csv. Weather version keeps the same groups and minutes.

<!-- read-kind delta -->
<!-- read-hashes {"unit:english-language-development-grades-k-to-2:3": {"docs/courses/english-language-development-grades-k-to-2/s03.md": "12b4bae26383b867"}} -->
