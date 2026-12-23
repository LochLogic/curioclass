STATUS: PASS
Line: delta frame:physical-education-grades-k-to-2

RIPPLE: none

No hard fault. The unit 10 exception is true, safe and fits its minutes, and it agrees with the unit 10 row and the progression. The other changes are mark names only.

| file:line | FIRM or SOFT | what is wrong | exact fix |
|---|---|---|---|
| docs/courses/physical-education-grades-k-to-2/frame.md:74-75 against :70-71 and :241 | SOFT | The general rule says conduct is "recorded during practice, with no extra rotation". The unit 10 row lists the feeling named from a face card under conduct, while the exception puts it in the check visit. The exception settles it for unit 10, but the row still files it under conduct. | In the unit 10 row, change "conduct: an encouraging word or gesture, and a partner's feeling named from a face card" to "a partner's feeling named from a face card, asked in the check; conduct: an encouraging word or gesture". |

Counts: 0 FIRM, 1 SOFT.

**Changes read**
- Lines 74 to 75: the unit 10 exception, "about five minutes a group while the others step on personal spots in view, because each child tosses five times, shows the stepping foot and names a feeling".
- Lines 67 to 68: marks become "shown, shown with help, not yet seen; shown with help covers both partial and prompted performance in K to 2".
- Line 81 and the unit 20 row: "not yet" becomes "not yet seen".
- Parent: the packet's diff shows only the CSV header line dropped from the kindergarten and grade 1 parts. No progression row shows as changed.

**The exception**
- True: the unit 10 row asks for a toss, three of five, the stepping foot and the named feeling. The exception names the same three.
- Progression: g1-send-receive asks for an underhand toss to a partner, three of five tries. g1-kind-teammates asks children to notice how classmates feel. Both match.
- Minutes: unit 10 has two check days, so three groups a day. 3 x 5 = 15 minutes, or 3 x 5:15 = 15:45, inside the 17 left from 30 after 3 set-up, 3 instant activity, 4 warm-up, 2 cool-down and 1 closure. All six groups on one day would need 30 minutes and could not work, but the sentence is about units with two check days.
- Safe: one tossing lane, with the other 25 children stepping on personal spots in the one adult's view.
- The two to three minute rule still stands for every other unit.

**For the layer above (not a fail):** the progression notes for k-catch and k-bounce-throw-tries still say "met, partly or not yet". The meaning is the same. Changing them is the owner's call.

**For the lower layers:** days.csv days 110 and 111 now agree with the frame.

Not checked: frame text the packet does not show as changed, except the unit 10 row and the Assessment paragraph.

<!-- read-kind delta -->
<!-- read-hashes {"frame:physical-education-grades-k-to-2": {"docs/courses/physical-education-grades-k-to-2/frame.md": "56b4e5f455efb64a"}} -->
