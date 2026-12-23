# Blind key read, english-language-arts-grade-3-uC, recheck of 4 changed items (2026-12-22)

Run english-language-arts-grade-3-uc-20261222-2. 4 items, all 4 solved cold. Reader: Claude, who wrote and fixed none of this unit.

## Exposure

None. Opened before reveal: docs/pipeline/briefs/key-read.md, the two job files, the three directions files and packets, answers.csv and, through `view`, texts/g3-c1-x80.md, texts/g3-c2-pair1.md and texts/g3-c2-pair2.md. I also listed the files of the three run folders (packet, answers, run.json only); nothing in them showed an answer. No key, report, opener or diff was opened.

## Result

No blocking fault. Every key accepts the answers I gave and each listed wrong answer is wrong. No partly sample fully answers its printed question.

## Small faults

- c1-P80-11 (data): the second sample is the two sentences unchanged, which earns no credit, yet it stands in the partly place. Its wrongs row already says it has no linking word, so scoring is safe. Possible partly sample: "The corner has a rug but a lamp."
- c2-A157L6 (data): "The girls are running" is right but not listed. A teacher will see that it agrees. Possible addition to the first step: "or another verb that agrees".

## My errors, unsolved items and what was not checked

None. Unsolved: none. Not checked: items of the unit outside this run, any class trial, and how pictures look.
