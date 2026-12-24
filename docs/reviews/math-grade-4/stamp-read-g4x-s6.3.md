STATUS: FAIL
Node: section:math-grade-4:6.3, its diff (opener, three exit sheets, section plan) and parent diff.

## FIRM
FIRM A. P7, the unit mark. `courses/math-grade-4/u06-3/opener.md`, Marking.
The day 91 sheet prints "feet" under the scale and nothing beside "In all:". The question says "Write an equation and the unit." The opener counts a unit that "is on the scale", so one teacher marks yes for every child, even "1 7/8" with no unit. The look-for printed on the Unit 6 Record says "Unit: feet with the answer", so another teacher marks no.

FIRM B. P3, the unit mark and the board question. Same paragraph and the board list.
"$470" is the named wrong answer (D). Its equation, 2 x 235 = 470 cents, is right. The opener makes the unit a yes, because "Total in dollars" is printed. The look-for wants $4.70, so it is a no. The child who gets the circle reads "Which unit does the question ask for?", sees dollars, has written a dollar sign, and cannot find the miss.

Exact fix for A and B, `u06-3/opener.md`:
- Old: "The unit is a yes when the unit asked for is written or printed with the answer, or is on the scale."
- New: "The unit is a yes when the unit asked for is written or printed with the answer, or is on the scale. On day 91, feet must be written with the answer. On day 89, the unit of problem 3 is a yes only when the dollars match the student’s own cents, such as $4.70 for 470 cents."
- Old: "- **Unit:** Which unit does the question ask for?"
- New: "- **Unit:** Which unit does the question ask for? Does your number fit that unit?"
(The opener is 693 words; its cap is 1,200.)

FIRM C. P5, equation or unit. `data/plans/math-grade-4/items.csv`, s06-P5, steps.
A child writes 3 pounds = 300 ounces and 300 ÷ 8 = 37 packets (the plan's own error E). By the opener the equation is a no (its answer is not right) and the unit is a yes ("Ounces" and "Full packets" are printed). By the look-fors the unit needs "48 ounces", so it is a no, and "judge the later parts by the student’s own number" can make the equation a yes. The two teachers circle different parts.
- Old: "Equation: 48 ÷ 8 = 6, a division equation. | Unit: 48 ounces, and 6 packets."
- New: "Equation: 48 ounces, and 48 ÷ 8 = 6, a division equation. | Unit: ounces and packets, written or printed with the answers."
This matches P3, where the change to cents already sits under the equation. Nothing is dropped.

## SOFT
- Part (b) of P7 has no board question. Day 92 tells the child what to do, but a child who gets the sheet back on day 93 has only the scale question.
- Day 92's "less than 2 feet" line, also in the plan: see g4x-d92.md.

## Checked
- P6 gives one set of marks: "Hours in all" is printed, and 3 5/12 is a no for the equation.
- One circle for both day 89 problems is the same in the plan and on the page.
- Marking after class: day 89, 10 + 12 = 22 (32 with none in class); day 90, 3 + 12 = 15 (25); day 91, 3 + 13 = 16 (26); day 92, 13 (18); day 93, 2 + 13 = 15 (24). Pages and plan agree.
- SAF is explained in the opener, which days 89 to 92 name, and on the record used on day 93.

## For the lower layers
- d091.md needs the P7 unit rule: g4x-d91.md.
- Key reads of s06-P5 may need a refresh after the items.csv edit.

RIPPLE: yes (day 91 must state the P7 unit rule; days 89, 90, 92 and 93 need no edit)

<!-- read-kind delta -->
<!-- read-hashes {"section:math-grade-4:6.3": {"courses/math-grade-4/u06-3/around-the-edge.md": "cf64ce0a674f9718", "courses/math-grade-4/u06-3/exit-89.md": "94bde933ac308b33", "courses/math-grade-4/u06-3/exit-90.md": "5c970db100b364ad", "courses/math-grade-4/u06-3/exit-91.md": "03f86375428ef374", "courses/math-grade-4/u06-3/exit-92.md": "51215c9a2fb36def", "courses/math-grade-4/u06-3/exit-93.md": "1bf4b7fe21298f66", "courses/math-grade-4/u06-3/fraction-lengths-and-yards.md": "7599c0a8d1d45a5d", "courses/math-grade-4/u06-3/key-practice.md": "11c4da39f6ad8cc1", "courses/math-grade-4/u06-3/opener.md": "41dead175efec0ee", "courses/math-grade-4/u06-3/rectangles-in-smaller-units.md": "394e85a78674c2b9", "courses/math-grade-4/u06-3/time-and-price-stories.md": "0a11fefadc734218", "courses/math-grade-4/u06-3/weight-and-volume-problems.md": "cf094e2a0f685197", "docs/courses/math-grade-4/u06-3.md": "7c8a378205db196c"}} -->
