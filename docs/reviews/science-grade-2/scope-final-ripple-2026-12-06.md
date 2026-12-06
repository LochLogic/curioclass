# science-grade-2: ripple check after the scope final read, 2026-12-06

Day 42's file was edited and now waits for its own day re-read. Its mark was restamped (read, 2026-12-06) under the owner's restamp call (Lemay, 2026-12-06).

Only one days.csv row changed upstream: day 42 (the open FIRM from the scope final read, applied by the lead's call). The gate listed one new changed-upstream line, day 42.

- Day 42: supplies and safety changed. The adult warm-water bath, adult eye protection and in-class heating with observers behind a boundary are gone; an adult heats and freezes samples outside the classroom before class, only cool sealed samples or pictures come into class with no flame, hot plate or hot water near students, and the chocolate is double-sealed, kept cold and discarded unopened that day. Goal unchanged. FIXED: courses/science-grade-2/u04-1/d042.md. The materials line no longer lists the bath in the room and names the cool double-sealed chocolate bag made outside the classroom before class; Before class now has the adult warm the double-sealed bag outside the classroom before class, with the adult warm-water bath and splash goggles; Safety and set-up now reads "Only cool sealed samples or pictures come in: no flame, hot plate or hot water near students ... The chocolate stays double-sealed and cold, and is thrown away unopened that day." The day had set a warm tub in the room before children entered, which contradicted "outside the classroom".

Left for later (not changed here): data/plans/science-grade-2/materials.csv row 146 keeps the bath with kept_in "teacher desk"; its note ("adult only, used before class") still holds, but the day 42 re-read should check that the kept_in place fits "outside the classroom".

Gate: `python -X utf8 scripts/gate.py --course science-grade-2`: 0 failing findings, 1 new note line (day 42 word count, 600 of 600), exit 0.
