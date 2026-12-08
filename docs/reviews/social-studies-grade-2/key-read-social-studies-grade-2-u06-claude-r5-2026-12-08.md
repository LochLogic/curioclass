# Key read: social-studies-grade-2 unit 6, items s06-E6 and s06-E15 (Claude, read 5, 2026-12-08)

Run: social-studies-grade-2-u06-20261208-6. Recheck of named items, not a full read.
Items: 2. Solved cold: 2. Unsolved: 0.

## My own error first: a stray run

Before reading the whole job file I ran `keyread.py pack social-studies-grade-2 6 --ids s06-E3,s06-E10` by mistake
(wrong ids). It made run social-studies-grade-2-u06-20261208-5. I did not open its packet, answers.csv or anything
else from it, and I did not reveal or close it. I then read the job file in full and packed the right ids as run -6.
Run -5 is left open with no answers: the lead should decide how to clear it. This broke the brief's "read all of it
before step 1".

## Exposure

None. Project files opened before reveal (run -6): the job file and brief, packet.md, answers.csv, and through
`keyread.py view`:
- courses/social-studies-grade-2/u06-3/packet-assessment.md (--for none, then --for s06-E15)
- courses/social-studies-grade-2/u06-3/d080.md (--for s06-E6,s06-E15; student page; neither item prints there)
- courses/social-studies-grade-2/u06-1/d075.md (--for s06-E6; student page)
- courses/social-studies-grade-2/u06-1/blank-interview-sheet.md (--for s06-E6)
- courses/social-studies-grade-2/u06-3/d079.md (--for s06-E6; student page)
- courses/social-studies-grade-2/u06-1/cards-fact-day-75.md (--for none)
- courses/social-studies-grade-2/u06-1/cards-tellers-73-74.md (--for none, then --for s06-E6)
- courses/social-studies-grade-2/u06-3/cards-repairs-79.md (--for none)
No pictures were named. s06-E6 scores a child's earlier record, so I made up a sample labeled "Sample for checking keys
only. Not class data."

After reveal I opened reveal.md, AGENTS.md, and courses/social-studies-grade-2/u06-3/d079.md and
courses/social-studies-grade-2/u06-1/d075.md in full.

## Results

### s06-E15: matches the key

I gave the rug she wove in Canada, with French (le salon) as a second right answer. The key credits French or the
rug, and credits mill work only in E14. Match. Wrong answer F cannot earn credit.

### s06-E6: matches in substance; one blocking fault in the scoring step

My full credit: a follow-up written on the "My day 75 follow-up question" line that builds on the teller's answer,
like the model "Could you explain that part?". The key: a question about something the teller said; the bare model
prompt counts only "when the record shows it right after a teller's answer" or when it names the part; wrong answer D
includes the bare prompt with no part named. d079 asks children to revise the day 75 interview record and says the
revision is scored and both versions kept, so the task is asked and the evidence is kept.

Fault (blocking, key and page; stage: data, the key's answer and steps, and page, blank-interview-sheet.md): the
day 75 section of the interview sheet has three lines (topic circled, "The question I asked on day 75", "My day 75
follow-up question"). There is no line for what the teller said on day 75; d075 has children write only their question
and follow-up there, and their notes go on a separate exit card (s06-X75c). So the record never shows the follow-up
"right after a teller's answer", and a teacher cannot tell whether a bare "Could you explain that part?" earns credit
or is wrong answer D. d075 station (b) and the at-home part teach children to ask exactly that bare prompt, so many
children will write it. This could change a score.
Suggested change: on blank-interview-sheet.md, between the two day 75 lines, add "The teller said: ______", and have
d075's "Record and reflect" say to write it. In the key, change "right after a teller's answer" to "when the record's
'The teller said' line shows what it asks about". If the lead prefers no page change: key "the bare model prompt
counts when the child's day 75 note box (s06-X75c) shows the teller's answer it follows", and say the note box is read
with the record.

## Small faults

1. s06-E6: the interview sheet has two follow-up lines ("My follow-up question" from days 73 and 74, and "My day 75
   follow-up question"). The stem names day 75, so a careful teacher finds the right one. Suggested change (data,
   stem): "find the line 'My day 75 follow-up question' in the child's day 79 revised record".
2. s06-E6 has `path: spoken`, but the teacher reads it from the child's written record after class (judged: teacher).
   Suggested change (data): set the path to the written or teacher-read value the course uses.

## Open points

None given, none added.

## Not checked

Step 6 (rule 4 reuse, source rows for Memory M and the Langlois interview, held passages) is for full reads only and
was not done. I did not open key-assessment.md, the s06-X75 exit cards or the record sheet. Rule broken: the stray
pack above, before I had read the whole job file.
