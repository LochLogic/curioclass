# Job: expert cold read of the unit {unit} plan of {course} (days {first} to {last})

You are the curriculum expert. Read docs/agents/EXPERT.md first and act as it says. Read cold the unit plan
docs/courses/{course}/s{uu}.md and any section plans docs/courses/{course}/u{uu}-*.md. You did not write them.

Judge, before a single day is written:
- does every goal have an item that measures it (each exit, each end-of-unit assessment item), and does the
  assessment cover the whole standard (rule 19);
- is anything used before it is taught (check the scope and sequence and the progression);
- do assessment numbers collide with taught ones;
- are the errors real, and can some item tell each error apart from the others;
- is the readiness check right: given before the unit opens (the last ten minutes of the previous unit's last day or
  of the respond day between; unit 1 by the start-of-year check in the last ten minutes of day 1, after the hook),
  never on the first day of any other unit, only for rows last used two or more grades back, with rows used the year
  before or earlier the same year opened as a retrieval task instead (sequence-write.md rule 2; timing settled
  2026-11-14, see DESK-ANSWERS); in math, ELA and science the skeleton's field 4
  table gives each row's last use and rule: the plan follows it, or lists the disagreement under "For the lead";
- is evidence gathered one child at a time collected once (no second round within ten days unless the later day
  reuses the first record), and does every assessed code have teaching before the assessment day;
- do the minutes, materials and tools hold;
- does the unit pick up what the unit before promised (its last day file's Tomorrow line and its plan's carried
  list) and hand on cleanly to the next.

**Layers align up** (AGENTS.md). The layers above this one (the progression, the frame, the scope and sequence) are the reference: where this plan disagrees
with them, that is a finding on this plan, and its fix changes this plan. A day that disagrees with the plan is never a reason to fail it: list
it under "For the lower layers". Where this plan cannot honestly
fit a layer above (unreachable in its time, beyond the grade, a false fact), say so in a section "For the layer
above" with the evidence: it is an owner call on the higher layer, never fixed from here.

Write docs/reviews/plan-s{uu}-{date}.md: what you read; a verdict (2 to 4 sentences); findings, most serious
first, each with what is wrong, why it matters and the exact fix; a table "Settled by the expert" for item-level
choices you decide; a short list "For Cory" (scope, money, people or audience only). Tag each finding LAYER (plan
or process) and REPEAT (yes if the same kind as an earlier read in docs/reviews/, else new).

Edit no file but your report. Last message: the verdict, the finding count, the report path.
