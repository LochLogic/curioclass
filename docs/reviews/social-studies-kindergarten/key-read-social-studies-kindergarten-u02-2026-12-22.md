STATUS: FAIL

# Key read: social-studies-kindergarten unit 2, 2026-12-22

Run social-studies-kindergarten-u02-20261222-1. Blind reader: Claude (Opus 5.6).

Three items are good. s02-E5 is bad: the prompt lets a right answer be marked wrong.

## Items

### s02-E1

- Blind answer: Observed twice on days 13 to 17: child accepts and finishes own job, treating others respectfully. Spoken: names own job, who counts on it, and the finished look (line leader: class counts on me, line at the door and all in place; plant: can back on shelf, floor dry; door: closed softly, nothing in the way). Not enough: job name only, day 12 as one of the two, or finished = 'I did it'.
- Verdict: Agrees with the key. Good.

### s02-E4

- Blind answer: Fair: 3b, Mo (Sam should go first, it is Sam's turn). Caring: 2, Rae (invites Bo). Responsible: Jo, scene 5, says and folds the cloth; also Pat or Bo in 4, or Kim in 7, finishing a job. In charge: 1, Teacher Lena. Puts unfair right: 3b, Mo. Not enough: 3a or Pat for fair or for putting right; Pat for in charge.
- Verdict: Agrees with the key. Good.

### s02-E5

- Blind answer: Made: 6, the class agrees to put the puppets back in the basket. Followed: 7, Kim puts them back. Also defensible: 1, Teacher Lena says where the stage goes, followed in 4 by Pat. Not enough: the made and followed marks swapped, or no who.
- Verdict: BAD. The key and I agree on scene 6 (made) and scene 7 (followed). The key also says scene 1 does not count for made because it is 'not a rule the class made', but the child is only asked 'Where is a rule made?' Day 4 taught that a rule can be decided by those in charge of a place (the town, the library people, the park office), not only by a class, so a child who dots scene 1 and says Teacher Lena made the rule that the stage goes by the window has answered the question asked and is marked wrong. FIX (prompt, not key): in the s02-E5 stem in items.csv, change 'Where is a rule made? Where is it followed? Who does each?' to 'Where does the class make a rule together? Where does someone follow that rule? Who does each?' Make the same change in the Say line of u02-4/d018.md: change 'Where is a rule made? Followed?' to 'Where does the class make a rule together? Where does someone follow that rule?' With 'that rule' in the prompt, the key's allowance for scene 3 (the turn line) no longer fits: remove it from the s02-E5 key, the key text of u02-4/cards-response-rows.md and u02-4/readaloud-puppet-basket.md, or keep 'Where is a rule followed?' as the second question and leave the allowance.

### s02-E6

- Blind answer: I think we can (a real helping act), because (reason it helps the class), and points to a scene or chart line that shows it, e.g. do our jobs, because others count on us; Kim put the puppets back. Not enough: a claim with no because, or evidence that does not match.
- Verdict: Agrees with the key. Good.

## Seen before the reveal

Nothing seen before the reveal exposed a key: no items.csv, wrongs.csv, key page, plan, earlier report, item-reads.csv, git diff or git log was opened. Only the packet and `keyread.py view` were used, plus a folder listing of file names in u04-1 and u04-2.
