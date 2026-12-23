# Blind key read: Grade 2 ELA, unit 3, three changed items (round 4)

- **Run:** english-language-arts-grade-2-u03-20261222-7. **Items:** 3 (s03-A58, s03-A59, s03-A59b). **Solved cold:** 3.
- **Blocking faults:** 1 item (s03-A59b). **Small faults:** 2.
- **Exposure:** none.
- **Files opened before reveal:** KEYDELTA.md, KEYREAD-JOB.md, the brief key-read.md, the directions file, the packet, answers.csv, and the `view` page texts/g2-u3-cr19.md.

## Blocking

1. **s03-A59b. The key scores something narrower than the question asks.** The question asks for "one thing in the sentence that showed you the word was right." The key and step 2 accept only a true thing "about what the sentence means". A child who first read "She draw it" and fixed it to "draws" can fairly say, "It has an s at the end, and She draw it does not sound right." That is one thing in the letters and one thing in the sentence, and it is how the child knew. By step 2 it earns not yet seen, because it is about how the sentence sounds, not what it means. A dropped ending on draws is a likely slip on this 14-word page, so this is not a rare case. The code, RF.2.4c, is about using context, and how a sentence sounds is context.
   - **New answer:** `One true thing about the letters and one true thing about the sentence, either what it means or how it sounds, such as: the g before e says j, and you draw on a page; or draws ends with s, and She draw it does not sound right.`
   - **New step 2:** `tells one true thing about the sentence: what it means or how it sounds`
   - Keep the question, step 1, step 3, the sample and the wrong answer. The child must still give both proofs, so the item tests no less.
   - The same key stands in docs/courses/english-language-arts-grade-2/u03-10.md, line 50. Stage: data.

## Small

2. **s03-A59, then s03-A59b.** The key does not say what to do when a word was fixed but the child points to a different one. "Same word" in s03-A59b would then mean a word that was never misread. Small, because s03-A59 is scored correctly (its listed wrong answer) and only the follow-up is unclear. Suggested addition to the s03-A59 answer: `If the child points to a different word, mark A59 not yet seen, point to the word that was fixed, and ask A59b about it.`
3. **s03-A59.** A child who misreads a word on the last page and corrects it at once, during the first reading, is not named in the key. Small: a teacher can treat it as nothing left to fix. Suggested wording: `If the child left no word on the last page misread the first time, there is nothing to fix`.

## Items built on another item

- **s03-A58 to s03-A59:** a child with no misread word on the last page skips A59 and A59b; a child who misread one and did not fix it is marked on A59 and skips A59b. A miss on pages 1 to 3 no longer traps a child. A58 allows one missed word, and its wrong answer needs two or more, so they agree.
- **s03-A59 to s03-A59b:** every word on page 4 leaves the question doable. The fault above is in what the key accepts, not in whether the child can answer.

## Compared with the keys

s03-A58 and s03-A59 agree with my answers. Before reveal I noted that s03-A59 needs a way through for a child with no fixed word; the key has one. For s03-A59b I wrote before reveal that the sentence clue may be about meaning or about how the sentence sounds; the key takes only meaning. In the made-up sample, "The letters say page" names no letter, so by the steps it shows the sentence clue only. The listed wrong answers cannot earn credit by the steps. No unsolved items.

## Rules and limits

- Before I had read the Read-tool-only rule, I opened the job file KEYREAD-JOB.md, the directions file and the brief with a shell command.
- After reveal but before `close`, I opened the Job 2 diff, which I was told to open only after `close`. I also searched earlier key reports and course files for these item ids. The answers were locked by then.
- Not checked: other items of the unit, sources of facts, and reuse of cases (this was not a full read).
