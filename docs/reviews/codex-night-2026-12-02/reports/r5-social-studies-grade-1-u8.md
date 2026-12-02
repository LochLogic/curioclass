STATUS: EXPOSED
Run: social-studies-grade-1-u08-20261201-1
Course: social-studies-grade-1  Unit: 8

## Opened before reveal

1. Ran `python -X utf8 scripts/keyread.py pack social-studies-grade-1 8 --ids s08-E8`.
2. Read `_scratch/keyread/social-studies-grade-1-u08-20261201-1/packet.md`.
3. Ran `python -X utf8 scripts/keyread.py view social-studies-grade-1-u08-20261201-1 courses/social-studies-grade-1/u08-4/packet-day-92.md --for s08-E8`.
4. Read `answers.csv` in the run folder, reopened it to fill the row, and read it back to confirm both fields were filled.

For s08-E8, the view of `courses/social-studies-grade-1/u08-4/packet-day-92.md` showed teacher-only directions on line 10, a reference to the item ledger on line 40, and a scoring note on line 42. The student hears the kite price and Robin's ranking on lines 18 and 22. Those details support a choice and leave room to argue for saving.

| item | my answer | key | PASS or FAIL | why |
|---|---|---|---|---|
| s08-E8 | Buy the kite now. Robin wants the kite most and has 11 dollars. The kite costs 6 dollars. I say get the kite and keep the 5 dollars left. | Either choice earns credit with a packet detail as a reason and a closing that follows from it. | FAIL | My three boxes meet the rule. The key's buy example stops after the reason, although the key requires a closing. The scoring steps also ask the child to say the claim, although the prompt accepts a drawing or a word. |

## Blocking faults

1. `data/plans/social-studies-grade-1/items.csv`, line 241, `answer` field. The buy example models only two of the three required boxes. Replace the text from “Another:” through the end of the field with “Robin should buy the kite. Robin wants it most, and it costs 6 dollars. So Robin can get the kite now and still have 5 dollars left.”
2. `data/plans/social-studies-grade-1/items.csv`, line 241, `steps` field. A child who draws a kite in the first box can show a clear choice, but the first scoring step requires speech. Replace the field with `shows or states a choice | uses a detail from the packet to support that choice | shows or states a closing that follows from the reason`.

## Small faults

At line 241, “Mark:” adds an extra command before the response options. The stem reads more clearly if “Mark: in three boxes” becomes “In three boxes”.

## Refused by keyread

None.

## Held back

None listed in reveal.md.

## Not checked

Other items, other days, and the printed layout of the three boxes.
