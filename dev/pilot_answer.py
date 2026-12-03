#!/usr/bin/env python3
# Pilot rules for the whole quiz family, in one generic place (answer()):
# - anticipation: the picked option "locks in" with a quick pulse before the result lands
# - wrong answer teaches: the right answer pulses gold after a beat (guided retry)
# - level-hold: two misses in a row keep the level
# - sound pass: yes/nope cues instead of harvest/no
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(D, 'src', 'nabta-garden.html')
s = open(SRC, encoding='utf-8').read()

if '/* pilot-answer */' in s:
    print('already patched'); sys.exit(0)

old = """function answer(btn){
  if(!Q||Q.busy)return;
  if(btn.dataset.ok==='1'){Q.busy=true;btn.classList.add('good');FX.good(btn);SND.harvest();burst(center(btn),['#ffe066','#7ad35b','#fff'],18);
    const rv=$('#reveal');if(rv)rv.hidden=false;speak((Q.mix?Q.cur:Q.id)==='letter'?btn.dataset.a+'، '+(Q.word||''):rnd(['برافو!','صح!','تحفة!','هايل!']));
    const id=Q.id;setTimeout(()=>{if(Q&&Q.id===id&&view==='play')nextQ()},1000)}
  else{if(btn.classList.contains('bad'))return;Q.miss++;btn.classList.add('bad');FX.bad(btn);SND.no();say('قربنا! نجرب تاني 💪')}
}"""
assert old in s, 'answer() not found'

new = """/* pilot-answer: anticipation before the result, a wrong pick dims and then the right
   answer lights up so the retry is guided, and two misses in a row hold the level. */
function answer(btn){
  if(!Q||Q.busy)return;
  if(btn.dataset.ok==='1'){Q.busy=true;btn.classList.add('chk');SND.tap();
    setTimeout(()=>{if(!Q)return;btn.classList.remove('chk');btn.classList.add('good');FX.good(btn);LVLSTREAK=0;SND.yes();burst(center(btn),['#ffe066','#7ad35b','#fff'],18);
      const rv=$('#reveal');if(rv)rv.hidden=false;speak((Q.mix?Q.cur:Q.id)==='letter'?btn.dataset.a+'، '+(Q.word||''):rnd(['برافو!','صح!','تحفة!','هايل!']));
      const id=Q.id;setTimeout(()=>{if(Q&&Q.id===id&&view==='play')nextQ()},1000)},280)}
  else{if(btn.classList.contains('bad'))return;Q.miss++;if(++LVLSTREAK>=2)LVLHOLD=true;btn.classList.add('bad');FX.bad(btn);SND.nope();say('قربنا! نجرب تاني 💪');
    setTimeout(()=>{if(!Q||Q.busy)return;const right=document.querySelector('#stageIn [data-ok="1"]:not(.bad)');if(right){right.classList.add('hint');setTimeout(()=>right.classList.remove('hint'),1700)}},550)}
}"""
s = s.replace(old, new, 1)

css_anchor = '@media (prefers-reduced-motion:reduce)'
assert css_anchor in s
css = """/* pilot-answer */
.ans.chk{animation:ansChk .28s ease-out}
@keyframes ansChk{0%{transform:scale(1)}45%{transform:scale(1.07)}100%{transform:scale(1.04)}}
.ans.hint{animation:ansHint 1.6s ease-in-out}
@keyframes ansHint{0%,100%{box-shadow:0 0 0 0 rgba(255,206,61,0)}30%,70%{box-shadow:0 0 0 4px #ffce3d,0 0 18px 6px rgba(255,206,61,.6)}}
""" + css_anchor
s = s.replace(css_anchor, css, 1)

open(SRC, 'w', encoding='utf-8').write(s)
print('patched ok', len(s))
