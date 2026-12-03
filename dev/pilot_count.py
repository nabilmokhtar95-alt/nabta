#!/usr/bin/env python3
# Pilot rebuild of نعد سوا (count): tap-to-count mechanics, distinct neighbour options,
# teaching recount on a wrong answer. Idempotent: markers guard the injection.
import os, re, sys
D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(D, 'src', 'nabta-garden.html')
s = open(SRC, encoding='utf-8').read()

if '/* pilot-count2 */' in s:
    print('already patched')
    sys.exit(0)

# --- 1) replace QGEN.count body ---
old_count = """ count(){
  const L=glv('count'),p=deal('c',THINGS),add=L>=3&&Q.n>(L>=4?2:3);let total,basket;
  if(add){const mx=pickL([0,0,7,10,12]);let a,b;do{a=1+Math.floor(Math.random()*6);b=1+Math.floor(Math.random()*5)}while(a+b>mx);total=a+b;basket=emo(p.e).repeat(a)+'<span class="plus">+</span>'+emo(p.e).repeat(b)}
  else{const lo=pickL([1,2,3,4,5]),hi=pickL([5,7,9,10,10]);total=lo+Math.floor(Math.random()*(hi-lo+1));basket=emo(p.e).repeat(total)}
  const no=L>=4?4:3,opts=new Set([total]);while(opts.size<no){const o=total+Math.floor(Math.random()*(L>=4?3:5))-(L>=4?1:2);if(o>0&&o!==total)opts.add(o);else opts.add(total+opts.size)}
  Q.say=add?'كام '+p.n+' مع بعض؟':'كام '+p.n+' في السلة؟';
  $('#stageIn').innerHTML=`<div class="qrow"><div class="q">${Q.say}</div>${sayBtn}</div><div class="basket">${basket}</div><div class="answers">${shuffle([...opts]).map(o=>`<button class="ans" data-a="${o}" data-ok="${o===total?1:0}">${ar(o)}</button>`).join('')}</div>`;
 },"""
assert old_count in s, 'count body not found'
new_count = """ count(){
  const L=glv('count'),p=deal('c',THINGS);
  const hi=[4,6,8,10,12][Math.min(L,5)-1],lo=L<=2?2:3;
  const total=lo+Math.floor(Math.random()*(hi-lo+1));
  const add=L>=4&&Q.n>3&&total>=6;
  countPhase(p,total,add?Math.floor(total/2):0);
 },"""
s = s.replace(old_count, new_count, 1)

# --- 2) helpers after QGEN closing ---
anchor = "};\n/* memory */"
assert anchor in s, 'QGEN end not found'
helpers = """};
/* pilot-count2: tap-to-count. One decision per screen: first count with your finger, then pick the number.
   A wrong pick re-runs the counting so the correction teaches, not just buzzes. */
const NUMW=['واحد','اتنين','تلاتة','أربعة','خمسة','ستة','سبعة','تمانية','تسعة','عشرة','حداشر','اتناشر'];
function countPhase(p,total,split){
  Q.cnt={counted:0};
  Q.say=split?'يلا نعدّهم كلهم مع بعض... لمس كل واحدة':'يلا نعدّ... لمس كل '+p.n;
  speak(Q.say);
  const it=(i)=>`<button class="cnItem" data-cn="${i}" aria-label="${p.n}">${emo(p.e,'cnBig')}</button>`;
  const field=split?`<div class="cnField"><div class="cnGrp">${Array.from({length:split},(_,i)=>it(i)).join('')}</div><span class="cnPlus">+</span><div class="cnGrp">${Array.from({length:total-split},(_,i)=>it(i+split)).join('')}</div></div>`
    :`<div class="cnField">${Array.from({length:total},(_,i)=>it(i)).join('')}</div>`;
  $('#stageIn').innerHTML=`<div class="qrow"><div class="q">${Q.say}</div>${sayBtn}</div>${field}<div class="cnHint">لمس كل واحدة وعدّ معايا</div>`;
  $('#stageIn').onclick=countTap(p,total,split);
}
function countTap(p,total,split){return e=>{
  const b=e.target.closest('[data-cn]');if(!b||!Q||!Q.cnt)return;
  if(b.classList.contains('cnDone')){audio();SND.tap();speak('دي اتعدّت');return}
  audio();b.classList.add('cnDone');Q.cnt.counted++;
  SND.pop();
  const bub=document.createElement('span');bub.className='cnBub';bub.textContent=ar(Q.cnt.counted);b.appendChild(bub);setTimeout(()=>bub.remove(),950);
  speak(NUMW[Q.cnt.counted-1]);
  if(Q.cnt.counted>=total)setTimeout(()=>{if(Q&&Q.cnt)countAsk(p,total,split)},1150);
}}
function countAsk(p,total,split){
  let a=total-1,b=total+1;if(a<1){a=total+1;b=total+2}
  const opts=shuffle([[total,1],[a,0],[b,0]]);
  Q.say=split?'كام مع بعض؟':'كام '+p.n+' عندنا؟';
  speak(Q.say);
  const still=Array.from({length:total},()=>`<span class="cnItem cnStatic cnDone">${emo(p.e,'cnBig')}</span>`).join('');
  $('#stageIn').innerHTML=`<div class="qrow"><div class="q">${Q.say}</div>${sayBtn}</div><div class="cnField cnSmall">${still}</div><div class="answers">${opts.map(([v,ok])=>`<button class="ans cnAns" data-cn="${v}" data-ok="${ok}">${ar(v)}</button>`).join('')}</div>`;
  $('#stageIn').onclick=e=>{
    const btn=e.target.closest('[data-cn]');if(!btn||!Q||Q.busy||!Q.cnt)return;
    audio();
    if(btn.dataset.ok==='1'){Q.busy=true;btn.classList.add('good');FX.good(btn);SND.harvest();burst(center(btn),['#ffe066','#7ad35b','#fff'],18);speak(rnd(['برافو! عديتها صح!','صح! '+NUMW[total-1]+'!','هايل!']));const id=Q.id;setTimeout(()=>{if(Q&&Q.id===id&&view==='play')nextQ()},1200)}
    else{Q.miss++;Q.cnt=null;btn.classList.add('bad');FX.bad(btn);SND.no();speak('دي '+NUMW[+btn.dataset.cn-1]+'... تعالى نعدّ تاني');setTimeout(()=>{if(Q&&Q.id==='count'&&view==='play')countPhase(p,total,split)},1500)}
  };
}
/* memory */"""
s = s.replace(anchor, helpers, 1)

# --- 3) CSS before the reduced-motion block ---
css_anchor = '@media (prefers-reduced-motion:reduce)'
assert css_anchor in s, 'css anchor not found'
css = """/* pilot-count2 */
.cnField{display:flex;flex-wrap:wrap;justify-content:center;align-content:center;gap:10px;padding:12px 6px;flex:1;width:100%}
.cnGrp{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;max-width:44%}
.cnPlus{font-size:40px;font-weight:800;color:#0b6f71;align-self:center}
.cnItem{position:relative;border:0;background:#fff;border-radius:22px;box-shadow:0 4px 0 rgba(0,0,0,.12);width:74px;height:74px;display:grid;place-items:center;cursor:pointer;transition:transform .18s,opacity .25s;-webkit-tap-highlight-color:transparent;touch-action:manipulation}
.cnItem:active{transform:scale(.88)}
.cnItem .emo{font-size:44px;line-height:1}
.cnItem .emo img{width:46px;height:46px}
.cnItem.cnDone{opacity:.42;transform:scale(.86)}
.cnItem.cnStatic{cursor:default}
.cnField.cnSmall .cnItem{width:52px;height:52px;border-radius:16px}
.cnField.cnSmall .cnItem .emo{font-size:30px}
.cnField.cnSmall .cnItem .emo img{width:32px;height:32px}
.cnBub{position:absolute;top:-14px;inset-inline-end:-10px;background:#ff178c;color:#fff;font-weight:800;font-size:17px;min-width:30px;height:30px;padding:0 4px;border-radius:999px;display:grid;place-items:center;animation:cnPop .55s ease-out;box-shadow:0 3px 8px rgba(0,0,0,.25);pointer-events:none;z-index:3}
@keyframes cnPop{0%{transform:scale(0) translateY(10px)}55%{transform:scale(1.3) translateY(-8px)}100%{transform:scale(1) translateY(-16px)}}
.cnAns{font-size:36px;font-weight:800;min-width:88px;min-height:76px}
.cnHint{text-align:center;font-size:14px;color:#5b6b7a;opacity:.85;padding-bottom:8px;width:100%}
""" + css_anchor
s = s.replace(css_anchor, css, 1)

open(SRC, 'w', encoding='utf-8').write(s)
print('patched ok', len(s))
