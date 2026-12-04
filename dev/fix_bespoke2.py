#!/usr/bin/env python3
# Bespoke pass 2: link, maze, trace, feed, build
#  - sound pass: SND.no -> SND.nope on kid mistakes
#  - level-hold: two misses (in a row where a streak makes sense) hold the level
#  - per-game streak reset at start
import io
P = 'src/nabta-garden.html'
s = io.open(P, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count} of: {old[:90]!r} ... found {n}'
    s = s.replace(old, new)

# --- link (وصّل الحيوانات): soft cue + streak level-hold; correct link resets the streak
rep("function startLink(){LK={round:0,miss:0,rounds:3};Q={id",
    "function startLink(){LVLSTREAK=0;LVLHOLD=false;LK={round:0,miss:0,rounds:3};Q={id")
rep("  if(ok){LK.done.push({l:lEl,r:rEl,c:LINKC[LK.done.length%LINKC.length]});",
    "  if(ok){LVLSTREAK=0;LK.done.push({l:lEl,r:rEl,c:LINKC[LK.done.length%LINKC.length]});")
rep("  else{LK.miss++;rEl.classList.add('bad');SND.no();",
    "  else{LK.miss++;if(++LVLSTREAK>=2)LVLHOLD=true;rEl.classList.add('bad');SND.nope();")

# --- maze: wall bump is exploration, no level-hold, just the soft sound
rep("  if(MZ.W[c][dir]){SND.no();const m=$('#maze');",
    "  if(MZ.W[c][dir]){SND.nope();const m=$('#maze');")

# --- trace: off-path stroke -> soft cue; 2 off-path strokes in the game hold the level
rep("function startTrace(){const lv=glv('trace');",
    "function startTrace(){LVLSTREAK=0;LVLHOLD=false;const lv=glv('trace');")
rep("  if(near>C.tol*2.2&&!C.off){C.off=true;TR.miss++;SND.no();",
    "  if(near>C.tol*2.2&&!C.off){C.off=true;TR.miss++;if(TR.miss>=2)LVLHOLD=true;SND.nope();")

# --- feed: overfeeding -> soft cue (spoken correction already there); 2 mistakes hold the level
rep("function startFeed(){FD={round:0,miss:0};Q={id:'feed',n",
    "function startFeed(){LVLSTREAK=0;LVLHOLD=false;FD={round:0,miss:0};Q={id:'feed',n")
rep("else if(FD.need&&FD.fed>FD.n){FD.miss++;SND.no();",
    "else if(FD.need&&FD.fed>FD.n){FD.miss++;if(FD.miss>=2)LVLHOLD=true;SND.nope();")

# --- build: wrong cell -> soft cue + streak level-hold; right cell resets the streak
rep("function startBuild(){Q={id:'build',n:0,total:5,miss:0};BD={};bdNext()}",
    "function startBuild(){LVLSTREAK=0;LVLHOLD=false;Q={id:'build',n:0,total:5,miss:0};BD={};bdNext()}")
rep("  else{BD.cur[i]=BD.col;if(BD.tgt[i]!==BD.col){Q.miss++;SND.no()}else{SND.pop();",
    "  else{BD.cur[i]=BD.col;if(BD.tgt[i]!==BD.col){Q.miss++;if(++LVLSTREAK>=2)LVLHOLD=true;SND.nope()}else{LVLSTREAK=0;SND.pop();")

io.open(P, 'w', encoding='utf-8').write(s)
print('patched OK')
