#!/usr/bin/env python3
# No native emoji on canvas: replace the three fillText emoji in the arcade games
# with the bundled twemoji art (twArt image cache).
#  - bubbles background swimming fish  🐠 -> tw/1f420.svg
#  - catch decorative butterflies      🦋 -> tw/1f98b.svg
#  - whack "don't tap" hand over lady  ✋ -> tw/270b.svg
import io
P = 'src/nabta-garden.html'
s = io.open(P, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count} of: {old[:90]!r} ... found {n}'
    s = s.replace(old, new)

rep("c.translate(fx,AH*.62+Math.sin(A.clock*2)*10);c.scale(-1,1);c.fillText('🐠',0,0);c.restore()}",
    "c.translate(fx,AH*.62+Math.sin(A.clock*2)*10);c.scale(-1,1);const fi=twArt('1f420');if(fi.complete&&fi.naturalWidth)c.drawImage(fi,-14,-14,28,28);c.restore()}")

rep("c.scale(Math.abs(Math.sin(A.clock*14+i))*.5+.5,1);c.font='20px sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText('🦋',0,0);c.restore()}",
    "c.scale(Math.abs(Math.sin(A.clock*14+i))*.5+.5,1);const bf=twArt('1f98b');if(bf.complete&&bf.naturalWidth)c.drawImage(bf,-11,-11,22,22);c.restore()}")

rep("c.fill();c.font='26px '+EF;c.fillStyle='#000';c.fillText('✋',h.x,sy+2);",
    "c.fill();const hd=twArt('270b'),hs=34*pu;if(hd.complete&&hd.naturalWidth)c.drawImage(hd,h.x-hs/2,sy-hs/2,hs,hs);")

io.open(P, 'w', encoding='utf-8').write(s)
print('patched OK')
