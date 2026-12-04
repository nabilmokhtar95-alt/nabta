#!/usr/bin/env python3
# Bespoke pass 1: simon, dots, spot, xo, balloons
#  - sound pass: harsh SND.no -> softer SND.nope on kid mistakes (same family as the pilots)
#  - level-hold: two misses in a row hold the level where a streak exists (or 2 total misses for simon/spot/dots)
#  - simon wrong tap also says the retry line out loud (it already replays the tune)
import io
P = 'src/nabta-garden.html'
s = io.open(P, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count} of: {old[:90]!r} ... found {n}'
    s = s.replace(old, new)

# per-game streak reset (startQuiz does this for quiz games; these start their own Q)
rep("function startSimon(){const lv=glv('simon');SM={seq:[],target:[4,5,6,7,8][lv-1],miss:0,inp:0,busy:true};Q={id:'simon',n:0,total:SM.target,miss:0,say:'نسمع اللحن ونعيده'};",
    "function startSimon(){LVLSTREAK=0;LVLHOLD=false;const lv=glv('simon');SM={seq:[],target:[4,5,6,7,8][lv-1],miss:0,inp:0,busy:true};Q={id:'simon',n:0,total:SM.target,miss:0,say:'نسمع اللحن ونعيده'};")
rep("function startDots(){Q={id:'dots',n:0,total:3,miss:0};DT={};dotsNext()}",
    "function startDots(){LVLSTREAK=0;LVLHOLD=false;Q={id:'dots',n:0,total:3,miss:0};DT={};dotsNext()}")
rep("function startSpot(){Q={id:'spot',n:0,total:3,miss:0};SP={};spotNext()}",
    "function startSpot(){LVLSTREAK=0;LVLHOLD=false;Q={id:'spot',n:0,total:3,miss:0};SP={};spotNext()}")
rep("function startXO(){Q={id:'xo',n:0,total:3,miss:0,win:0};XO={};xoNext()}",
    "function startXO(){LVLSTREAK=0;LVLHOLD=false;Q={id:'xo',n:0,total:3,miss:0,win:0};XO={};xoNext()}")

rep("function startBalloons(){Q={id:'balloons',n:1,total:1,miss:0};",
    "function startBalloons(){LVLSTREAK=0;LVLHOLD=false;Q={id:'balloons',n:1,total:1,miss:0};")

# simon: soft wrong cue + spoken retry + level-hold from 2 misses
rep("""  else{SM.miss++;SND.no();b.classList.add('bad');setTimeout(()=>b.classList.remove('bad'),400);""",
    """  else{SM.miss++;if(SM.miss>=2)LVLHOLD=true;SND.nope();b.classList.add('bad');setTimeout(()=>b.classList.remove('bad'),400);say('قربنا! نسمعه تاني 💪');""")

# dots: wrong dot -> nope + level-hold on 2 in a row (the .nx pulse already guides to the next dot)
rep(""" if(i!==DT.i){Q.miss++;SND.no();g.classList.add('bad');setTimeout(()=>g.classList.remove('bad'),400);return}""",
    """ if(i!==DT.i){Q.miss++;if(++LVLSTREAK>=2)LVLHOLD=true;SND.nope();g.classList.add('bad');setTimeout(()=>g.classList.remove('bad'),400);return}
 LVLSTREAK=0;""")

# spot: wrong cell -> nope + level-hold on 2 in a row
rep(""" else{Q.miss++;SND.no();c.classList.add('bad');setTimeout(()=>c.classList.remove('bad'),400)}}

/* ---------- I spy ---------- */""",
    """ else{Q.miss++;if(++LVLSTREAK>=2)LVLHOLD=true;SND.nope();c.classList.add('bad');setTimeout(()=>c.classList.remove('bad'),400)}}

/* ---------- I spy ---------- */""")

# spot right cell resets the streak (SND.pop branch)
rep(""" if(SP.diff.has(i)){SP.found.add(i);c.classList.add('ok');SND.pop();""",
    """ if(SP.diff.has(i)){LVLSTREAK=0;SP.found.add(i);c.classList.add('ok');SND.pop();""")

# xo: losing a round gets the soft cue
rep("""}else if(r==='l'){SND.no();speak('نبتة كسبت المرة دي')}""",
    """}else if(r==='l'){SND.nope();speak('نبتة كسبت المرة دي')}""")

# balloons: wrong balloon -> nope + level-hold on 2 in a row
rep(""" else{Q.miss++;SND.no();b.classList.add('bad');setTimeout(()=>b.classList.remove('bad'),400)}}""",
    """ else{Q.miss++;if(++LVLSTREAK>=2)LVLHOLD=true;SND.nope();b.classList.add('bad');setTimeout(()=>b.classList.remove('bad'),400)}}""")

# balloons right pop resets the streak
rep("""function blTap(b){if(!BL||b.classList.contains('pop'))return;audio();if(b.dataset.ok==='1'){BL.score++;SND.pop();""",
    """function blTap(b){if(!BL||b.classList.contains('pop'))return;audio();if(b.dataset.ok==='1'){LVLSTREAK=0;BL.score++;SND.pop();""")

io.open(P, 'w', encoding='utf-8').write(s)
print('patched OK')
