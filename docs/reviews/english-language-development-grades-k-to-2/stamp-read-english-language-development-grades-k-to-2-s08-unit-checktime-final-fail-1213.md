STATUS: FAIL
RIPPLE: yes: section and day files for days 194 to 206 (u08-1) need the day-203 small group and visits, the reworded item 2 (a link to an event is required), the new level 3-4 sample, the exits on 194 to 196 and the short-year path over 202 to 206.

Line read: delta unit:english-language-development-grades-k-to-2

## Findings
| Where (file:line) | FIRM or SOFT | What is wrong | The fix (made, or proposed) |
|---|---|---|---|
| s08.md:100 | FIRM | Day 203 minutes summed 2+4+1+20+2 = 29 but the line claimed (30). | Made: "3 to close", so 2+4+1+20+3 = 30. |
| s08.md:63 | SOFT | Item 2 marks "a repeated moral alone" with error C, which the register defines as "a lesson the events do not support"; the fable's moral is supported, the child just gives no link. The register's move (ask which event supports it) still fits. | Name the case in C's row, or give it its own letter. |
| s08.md:79-80, 154 | SOFT | Marking scale "shown," "shown with help" or "not yet seen" (and the Shown / Not yet seen table heads) now differ from the days.csv check notes and frame.md (bar item 7), which say "seen" or "not yet"; the plan follows the course DEFAULTS.md ("One marking scale: shown, shown with help, not yet seen"), so it is not a contradiction that misleads the teacher, but the two spellings sit in the same file (the copied day-list notes). | As for the layer above. |

Everything else checked holds: the day list (185 to 206) matches days.csv word for word; the code table line 19 now says the retell is once on 203, 204 or 205; section 5 follows frame.md (item 3 retells the new fable, so the 203 ten hear it twice and take items 1 and 2 in a small group first, then do only item 4 on 204); item 2 now requires a link to an event, which tests more, not less, than the days.csv goal ("order its parts with its lesson") and matches the code table ("work out what its closing teaches from the events"); the new level 3-4 sample links an event to the lesson; the 205 rows of item 3 key the same fable. Minutes: visit 10+50+10+25+25 = 120 s; day 203 2+4+1+20+3 = 30 (after the fix); day 204 7+1+20+2 = 30; day 205 3+20+5+2 = 30; short-year 202: 4+5+10+1, 203: 2+16+2, 204: 8+10+2, 205: 2+16+2 (all 20), visits 5+8+5+8+4 = 30.

## Fixed and re-checked
- s08.md:100, day 203: "and 2 to close (30)" became "and 3 to close (30)". Re-added: 2+4+1+20+3 = 30. No other line names the day-203 close time; the day list and ids are unchanged.

## For the layer above
- The days.csv check notes and frame.md say "seen" or "not yet"; DEFAULTS.md and the plan use the three-mark scale.

## For the layers below
- u08-1: the day-203 small group and visits, item 2's new prompt and link requirement (and the C letter for a repeated moral), the new exits on 194 to 196 (a new character reaching the sky, a new rooftop decision), the short-year path.

## Checked / not checked
Checked: every hunk of the delta in context; the day list against days.csv; the error register rows A to J; frame.md check rule; minute sums. Not checked: unchanged lines, section and day files, the sky tale's text for the new 194/195 exits.

## Late leans
None of the flagged late leans fall in the changed lines. (The unit-level leans listed for this unit sit on skill rows and unchanged day-list notes, not on the lines this delta touched.)


(Filed as FAIL on the text it read: the FIRM above was found there; the fixed text is filed next as a fix pass.)

<!-- read-kind delta -->

<!-- read-hashes {"unit:english-language-development-grades-k-to-2:8": {"docs/courses/english-language-development-grades-k-to-2/s08.md": "df78defe10fabcbc"}} -->
