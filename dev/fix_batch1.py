#!/usr/bin/env python3
# Fix batch-1 visual defects flagged by parent:
#  1) star-landing FX ring (fxring at #qprog i.cur) was a huge pale ring over the header -> scale it down via --rs
#  2) color game: giant .splat target floating mid-scene -> small chip inside the question pill
#  3) shapes game: dashed .shtg target mid-wall read as missing asset -> filled chip inside the pill;
#     .ans.shp answer cards get solid white card styling; how-text updated
#  4) scene question pill read pink-on-pink -> opaque white background
import re, io, sys

P = 'src/nabta-garden.html'
s = io.open(P, encoding='utf-8').read()
orig = s

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count} of: {old[:90]!r} ... found {n}'
    s = s.replace(old, new)

# 1) fxring honours --rs (end scale), default 7
rep('@keyframes fxring{to{transform:scale(7);opacity:0;border-width:1px}}',
    '@keyframes fxring{to{transform:scale(var(--rs,7));opacity:0;border-width:1px}}')

# 2) FX.ring takes an optional end-scale
rep("r.className='fxring';r.style.cssText=`left:${c.x}px;top:${c.y}px;--c:${col||'#ffd23f'}`;document.body.appendChild(r);setTimeout(()=>r.remove(),700)};",
    "r.className='fxring';r.style.cssText=`left:${c.x}px;top:${c.y}px;--c:${col||'#ffd23f'}${rs?';--rs:'+rs:''}`;document.body.appendChild(r);setTimeout(()=>r.remove(),700)};")
rep("FX.ring=(el,col)=>{const c=center(el)", "FX.ring=(el,col,rs)=>{const c=center(el)")

# 3) star landing ring: tight around the star instead of a 140px halo over the header
rep("FX.ring(to,'#fff3a0')", "FX.ring(to,'#fff3a0',2.5)")

# 4) question pill: opaque white (no wall tint bleeding through)
rep('.stage.scn .qrow{background:rgba(255,255,255,.93);border-radius:22px;padding:6px 12px;box-shadow:0 4px 0 rgba(0,0,0,.08)}',
    '.stage.scn .qrow{background:#fff;border-radius:22px;padding:6px 12px;box-shadow:0 4px 0 rgba(0,0,0,.08)}')

# 5) color(): splat becomes a chip inside the question pill
rep('''<div class="qrow"><div class="q">${Q.say}</div>${sayBtn}</div><div class="splat" style="--c:${tg.hex}" aria-label="${tg.name}"></div><div class="answers">''',
    '''<div class="qrow"><span class="splat qsplat" style="--c:${tg.hex}" aria-label="${tg.name}"></span><div class="q">${Q.say}</div>${sayBtn}</div><div class="answers">''')

# 6) shapes(): dashed mid-wall target -> filled chip inside the pill; how-text no longer mentions the dotted drawing
rep('''<div class="qrow"><div class="q">${Q.say}</div>${sayBtn}</div><div class="shtg">${shapeSVG(tg.id)}</div><div class="answers">''',
    '''<div class="qrow"><span class="qchip">${shapeSVG(tg.id,same?col:'#0faeb0')}</span><div class="q">${Q.say}</div>${sayBtn}</div><div class="answers">''')
rep('<div class="how">نلمس الشكل اللي زي الرسمة المنقّطة</div>',
    '<div class="how">نلمس الشكل اللي زي ده</div>')

# 7) CSS: chip styles + solid white shape answer cards
rep('.ans .shp{width:78px;height:78px}',
    '.ans .shp{width:78px;height:78px}\n'
    '.qsplat{width:46px;height:40px;flex:none}\n'
    '.qsplat::before{width:10px;height:10px;top:-4px;inset-inline-end:-5px}\n'
    '.qsplat::after{width:7px;height:7px;bottom:-2px;inset-inline-start:-6px}\n'
    '.qchip{width:46px;height:46px;flex:none;display:grid;place-items:center}\n'
    '.qchip .shp{width:40px;height:40px;display:block}\n'
    '.ans.shp{background:linear-gradient(180deg,#fff 60%,#f6f9fb);border-radius:24px;box-shadow:0 6px 0 var(--ac,#e6d6b8),0 0 0 3px var(--ab,#f3e9d6)}')

if s == orig:
    sys.exit('no changes applied')
io.open(P, 'w', encoding='utf-8').write(s)
print('patched OK')
