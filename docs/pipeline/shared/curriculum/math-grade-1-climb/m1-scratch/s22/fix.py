import sys
def rep(path, old, new, count=1):
    t=open(path,encoding='utf-8').read()
    n=t.count(old)
    assert n==count, (path, old[:60], n)
    t=t.replace(old,new)
    open(path,'w',encoding='utf-8').write(t)
    print('ok',path,old[:50])
D='/home/user/curioclass/courses/math-grade-1/u02-2/'
# whole-class repair when more than a third (plan field 4)
for f,item in [('d022.md','5'),('d023.md','6'),('d024.md','6'),('d026.md','7')]:
    rep(D+f,"If more than 10 of 30 showed it, take two groups, 5 minutes each.",
        f"If more than 10 of 30 showed it, run these 5 minutes with the whole class at the board instead (item {item} together), then everyone goes back to work alone.")
rep(D+'d022.md',"If more than 10 of 30 showed it, day 23 runs two small groups.","If more than 10 of 30 showed it, day 23 runs the repair with the whole class.")
rep(D+'d023.md',"If more than 10 of 30 showed it, day 24 runs two small groups.","If more than 10 of 30 showed it, day 24 runs the repair with the whole class.")
rep(D+'d025.md',"If more than 10 of 30 showed them, take the larger letter; the other retries item 3 alone with the cue written on it.",
    "If more than 10 of 30 showed one letter, run these 5 minutes on that letter with the whole class at the board (item 3 together); children with the other letter retry item 3 on a parallel mat with its cue written on it.")
# day 23 pieces: each child needs sixteen
rep(D+'d023.md',"tray of large patterned paper pieces (sixteen for buttons)","tray of large patterned paper pieces (thirty-two, sixteen a child)")
rep(D+'d023.md',"Count sixteen paper pieces into each pair's tray.","Count thirty-two paper pieces into each pair's tray, sixteen a child.")
rep(D+'d023.md',"sixteen pieces from the pair's tray, seven more set aside, and the student page","sixteen pieces of their own from the pair's tray (for items 4 and 5 they keep seven and set nine aside), and the student page")
# days 22 and 24: enough pieces for each child alone
rep(D+'d022.md',"Fill trays with large patterned paper pieces.","Fill each pair's tray with thirty-two large patterned paper pieces, sixteen a child.")
rep(D+'d024.md',"Fill trays with large patterned paper pieces.","Fill each pair's tray with thirty-four large patterned paper pieces, seventeen a child.")
# pieces
rep(D+'opener.md',"at 45 seconds each in Synthesis","at 45 seconds each in Partners")
rep(D+'cover-cards.md',"fact by restoring two pieces.","fact by putting the five pieces back to make seven again.")
P='/home/user/curioclass/docs/courses/math-grade-1/u02-2.md'
rep(P,"sixteen with fifteen showing (one)","sixteen with eleven showing (five)")
rep(P,"Keep practice below ten on day 26.","Keep the day 26 fact practice within ten; only the small-group retry on E25 keeps a teen whole.")
