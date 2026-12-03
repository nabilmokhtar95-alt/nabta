#!/usr/bin/env python3
# Bring the sort game (tap-in-order) up to the pilot standard:
#  - right tap resets the miss streak
#  - wrong tap: level-hold on two misses in a row, softer SND.nope + encouraging line,
#    and a guided retry: the next size in the sequence gets the gold hint pulse
import io
P = 'src/nabta-garden.html'
s = io.open(P, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count} of: {old[:90]!r} ... found {n}'
    s = s.replace(old, new)

rep("""if(i===want){Q.sortNext++;b.classList.add('ok');b.querySelector('b').textContent=ar(Q.sortNext);SND.pop();""",
    """if(i===want){LVLSTREAK=0;Q.sortNext++;b.classList.add('ok');b.querySelector('b').textContent=ar(Q.sortNext);SND.pop();""")

rep("""else{Q.miss++;b.classList.add('bad');SND.no();setTimeout(()=>b.classList.remove('bad'),400)}}""",
    """else{Q.miss++;if(++LVLSTREAK>=2)LVLHOLD=true;b.classList.add('bad');SND.nope();say('قربنا! نجرب تاني 💪');setTimeout(()=>b.classList.remove('bad'),400);
    setTimeout(()=>{if(!Q||Q.busy)return;const right=document.querySelector('#stageIn [data-sz="'+want+'"]:not(.ok)');if(right){right.classList.add('hint');setTimeout(()=>right.classList.remove('hint'),1700)}},450)}}""")

rep(".sortb.bad{animation:shake .35s;box-shadow:0 5px 0 #f19aa6,0 0 0 3px var(--berry)}",
    ".sortb.bad{animation:shake .35s;box-shadow:0 5px 0 #f19aa6,0 0 0 3px var(--berry)}\n.sortb.hint{animation:ansHint 1.6s ease-in-out}")

io.open(P, 'w', encoding='utf-8').write(s)
print('patched OK')
