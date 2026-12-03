#!/usr/bin/env python3
# Memory game pilot pass:
#  - question gets the family white pill + re-hear speaker button (needs a minimal Q so data-say speaks)
#  - mismatch: gentle nope sound, and at levels 1-2 the two cards stay up longer (1300ms)
#    so 3-4 year olds get their look-and-learn beat before the cards flip back
import io
P = 'src/nabta-garden.html'
s = io.open(P, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f'expected {count} of: {old[:90]!r} ... found {n}'
    s = s.replace(old, new)

rep("""  mem={cards:shuffle([...pick,...pick]),open:[],got:0,tries:0,pairs};
  $('#stageIn').innerHTML=`<div class="q">نلاقي كل اتنين شبه بعض</div><div class="mem">${mem.cards.map((e,i)=>`<button class="mcard" data-m="${i}" aria-label="كارت">${emo(e)}</button>`).join('')}</div><div class="streak" id="memInfo">محاولات: ٠</div>`;""",
    """  mem={cards:shuffle([...pick,...pick]),open:[],got:0,tries:0,pairs};
  Q={id:'memory',n:0,total:1,miss:0,busy:false,say:'نلاقي كل اتنين شبه بعض'};
  $('#stageIn').innerHTML=`<div class="qrow"><div class="q">نلاقي كل اتنين شبه بعض</div>${sayBtn}</div><div class="mem">${mem.cards.map((e,i)=>`<button class="mcard" data-m="${i}" aria-label="كارت">${emo(e)}</button>`).join('')}</div><div class="streak" id="memInfo">محاولات: ٠</div>`;""")

rep("}else setTimeout(()=>{ea.classList.remove('up');eb.classList.remove('up');if(mem)mem.open=[]},800);",
    "}else{SND.nope();setTimeout(()=>{ea.classList.remove('up');eb.classList.remove('up');if(mem)mem.open=[]},glv('memory')<=2?1300:800)}")

io.open(P, 'w', encoding='utf-8').write(s)
print('patched OK')
