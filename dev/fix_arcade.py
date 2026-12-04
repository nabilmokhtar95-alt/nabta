#!/usr/bin/env python3
# Arcade + leftover pass:
#  - whack: hitting the friendly ladybug -> soft cue (spoken correction + vibrate stay)
#  - bubbles: out-of-order pop -> soft cue (it already shows which number is next)
#  - feed: pressing "خلاص كده" before the animal is full -> soft cue + counts toward level-hold
import io
P = 'src/nabta-garden.html'
s = io.open(P, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count} of: {old[:90]!r} ... found {n}'
    s = s.replace(old, new)

rep("if(o.k==='lady'){A.lives--;A.shake=.25;SND.no();arP(best.x,best.y-40,'#ef5a6f',8,'الدعسوقة صاحبتنا!');",
    "if(o.k==='lady'){A.lives--;A.shake=.25;SND.nope();arP(best.x,best.y-40,'#ef5a6f',8,'الدعسوقة صاحبتنا!');")

rep("else{hit.wob=.4;A.combo=0;SND.no();arP(hit.x,hit.y-30,'#ef5a6f',4,'الأول '+ar(A.next))}}",
    "else{hit.wob=.4;A.combo=0;SND.nope();arP(hit.x,hit.y-30,'#ef5a6f',4,'الأول '+ar(A.next))}}")

rep("if(FD.fed===FD.n)feedDone();else{FD.miss++;SND.no();say(FD.fed<FD.n?'لسه! '+FD.a.n+' '+FD.w+' '+ar(FD.n):'كتير!')}return}",
    "if(FD.fed===FD.n)feedDone();else{FD.miss++;if(FD.miss>=2)LVLHOLD=true;SND.nope();say(FD.fed<FD.n?'لسه! '+FD.a.n+' '+FD.w+' '+ar(FD.n):'كتير!')}return}")

io.open(P, 'w', encoding='utf-8').write(s)
print('patched OK')
