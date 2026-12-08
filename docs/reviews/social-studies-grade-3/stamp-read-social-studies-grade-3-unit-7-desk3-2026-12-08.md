STATUS: PASS
RIPPLE: yes (section 7.5: the R4c wording now says the day 149 questions are judged as revised again with the day 150 notes on day 158 after written feedback; u07-5.md:32 and the key are compatible and were read in this job)

Small-change read of docs/courses/social-studies-grade-3/s07.md; parent diff none. The owner's answers are applied. Day 159 adds D1.1.3-5 (R1) and D2.His.1.3-5 (R3, R3b), and the generated day row matches days.csv. Day 159 keeps two questions about a person (Q3 and R4c). Card B's dated photograph is U7HP (NPS, 2018, public domain), and its sources.csv row agrees. As found, there was one FIRM in how the R4c fix was applied. The row judged the day 149 questions "from that revised record", the day 150 revision. The days.csv day 159 note scores only revised earlier records after written criterion feedback, and day 150's note puts that feedback before the day 158 revision. It is fixed without changing what R4c asks. Days.csv day 159 goal, quoted: "two questions about a person who shaped a change".

| file:line | FIRM or SOFT | what | fix |
|---|---|---|---|
| docs/courses/social-studies-grade-3/s07.md:59 | FIRM | R4c judged from the day 150 revision, before any written feedback, against the days.csv day 159 rule | Fixed: "judged from that record as revised again with the notes on day 158 after written criterion feedback" |
| docs/courses/social-studies-grade-3/s07.md:51 | SOFT | "How day 159 runs" omitted the person questions from the work scored from revised records (earlier SOFT) | Fixed with the FIRM: "... the day 148 timeline and the day 149 person questions kept with the day 150 notes" |

Fixed and re-checked:
- s07.md:59 and :51 (Edit). unitplan.py check PASS for s07.md and u07-5.md. gate.py --course social-studies-grade-3: 0 failing findings, no new failing line.

<!-- read-kind delta -->

<!-- read-hashes {"unit:social-studies-grade-3:7": {"docs/courses/social-studies-grade-3/s07.md": "c867b154ba9c81eb"}} -->
