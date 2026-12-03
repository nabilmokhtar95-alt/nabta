#!/usr/bin/env python3
# Fix round 2:
#  1) play-header h3 line-height 1.1 leaves tall Arabic ascenders (alef+hamza in الأشكال/الألوان)
#     flush against the pink card top -> reads as clipped. Give the play header title more air.
#  2) shapes scene: lone blue diamond floating on the wall reads as a stray piece -> group three
#     small shapes into a cluster so they read as decoration.
import io, sys
P = 'src/nabta-garden.html'
s = io.open(P, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count} of: {old[:90]!r} ... found {n}'
    s = s.replace(old, new)

# 1) breathing room for the play-header title (only the colored in-game header)
rep('.gtop[style] h3{color:#fff;text-shadow:0 2px 0 rgba(0,0,0,.2)}',
    '.gtop[style] h3{color:#fff;text-shadow:0 2px 0 rgba(0,0,0,.2);line-height:1.3;padding-top:3px}')

# 2) shapes props: lone diamond -> a small shapes garland; keep the yellow circle as the sun by the window
rep("shapes:{env:'room',rug:'#9fd8ef',props:[['🧸',.12,.9,52],['🪀',.9,.9,36],['🔷',.2,.28,34,1],['🟡',.82,.24,30,1]]},",
    "shapes:{env:'room',rug:'#9fd8ef',props:[['🧸',.12,.9,52],['🪀',.9,.9,36],['🔷',.15,.26,26,1],['🔺',.23,.3,22,1],['🟡',.82,.24,30,1]]},")

io.open(P, 'w', encoding='utf-8').write(s)
print('patched OK')
