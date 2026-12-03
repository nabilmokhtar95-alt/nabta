#!/usr/bin/env python3
# Pilot rebuild of البازل (puzzle): one piece at a time for young levels (one decision per
# screen, tap-to-place with a fly animation and a pulsing home slot), tray mode for older
# levels with a wrong-attempt that teaches (the right home lights up). Idempotent.
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(D, 'src', 'nabta-garden.html')
s = open(SRC, encoding='utf-8').read()

if '/* pilot-puzzle2 */' in s:
    print('already patched')
    sys.exit(0)

# --- 1) dispatch: route the puzzle type to the pilot ---
old_disp = "else if(g.type==='puzzle')startPuzzle();"
assert old_disp in s, 'dispatch not found'
s = s.replace(old_disp, "else if(g.type==='puzzle')startPuzzle2();", 1)

# --- 2) drag-drop lands on the teaching version ---
old_try = "if(slot)pzTry(el,slot);else pzReset(el)};"
assert old_try in s, 'pzDown drop not found'
s = s.replace(old_try, "if(slot)pzTry2(el,slot);else pzReset(el)};", 1)

# --- 3) new pilot functions, right before pzDown ---
anchor = "function pzDown(ev){"
assert anchor in s, 'pzDown not found'
helpers = """/* pilot-puzzle2: one piece at a time at young levels (one decision per screen, the home
   slot pulses, tap flies the piece home); older levels keep the tray but a wrong drop
   teaches by lighting the right home instead of just buzzing. */
function startPuzzle2(){PZ={round:0,miss:0,set:PZSETS[glv('puzzle')-1]};Q={id:'puzzle',n:0,total:3,miss:0};nextPuzzle2()}
function nextPuzzle2(){
  if(PZ.round>=3){const st=PZ.miss===0?3:PZ.miss<=2?2:1,m=PZ.miss;PZ=null;Q=null;finishGame('puzzle',st,14+st*5,m?'غلطنا '+ar(m)+' مرات بس':'ولا غلطة! 👏');return}
  PZ.round++;Q.n=PZ.round;qprog();
  const[cols,rows]=PZ.set[PZ.round-1],n=cols*rows,img=puzzleScene(PZ.round===2?'animal':rnd(['nabta','animal']));
  const L=glv('puzzle'),one=L<=2;
  let W=Math.min(one?300:280,innerWidth-96),sc=1;
  if(!one){sc=n>9?.5:n>6?.58:.68;const trayW=Math.min(innerWidth-48,420)-20,avail=innerHeight-330;
    for(;W>150;W-=10){const pw=W/cols,ph=W/rows,per=Math.max(1,Math.floor((trayW+8)/(pw*sc+8))),tr=Math.ceil(n/per);if(W+24+tr*(ph*sc+8)+16<=avail)break}}
  const pw=Math.floor(W/cols),ph=Math.floor(W/rows),BW=pw*cols,BH=ph*rows;
  Object.assign(PZ,{cols,rows,pw,ph,BW,BH,sc,img,left:n,sel:null,one,order:shuffle([...Array(n).keys()]),cur:0});
  Q.say=one?'فين مكان القطعة دي؟':'يلا نركّب الصورة';
  $('#stageIn').innerHTML=`<div class="qrow"><div class="q">${Q.say}</div>${sayBtn}</div>
   <div class="pzb" id="pzb" dir="ltr" style="width:${BW}px;height:${BH}px;grid-template-columns:repeat(${cols},${pw}px);grid-template-rows:repeat(${rows},${ph}px)"><div class="pzghost" style="background-image:url(${img});background-size:${BW}px ${BH}px;${L>=4?'opacity:.22':''}"></div>${Array.from({length:n},(_,i)=>`<div class="pzs" data-s="${i}"></div>`).join('')}</div>
   <div class="pztray" id="pzt"></div>
   ${one?'<div class="how">لمس القطعة وهي تركّب لوحدها</div>':'<div class="how">نسحب كل حتة لمكانها، أو نلمس الحتة وبعدين نلمس مكانها</div>'}`;
  try{$('#stage').scrollIntoView({block:'start'})}catch(e){}
  if(one)pz2Next();
  else{
    $('#pzt').innerHTML=PZ.order.map(i=>`<div class="pzp" data-p="${i}"></div>`).join('');
    document.querySelectorAll('#pzt .pzp').forEach(el=>pzStyle(el,false));
    $('#pzt').addEventListener('pointerdown',pzDown);
    $('#pzb').addEventListener('click',e=>{const sl=e.target.closest('.pzs');if(sl&&PZ&&PZ.sel){pzTry2(PZ.sel,sl)}});
  }
  speak(Q.say);
}
function pz2Next(){
  if(!PZ||!PZ.one)return;
  const i=PZ.order[PZ.cur];
  const t=$('#pzt');t.innerHTML='';
  const el=document.createElement('div');el.className='pzp pzBig';el.dataset.p=i;t.appendChild(el);
  pzStyle(el,true);
  document.querySelectorAll('#pzb .pzs').forEach(sl=>sl.classList.toggle('pzPulse',+sl.dataset.s===i&&!sl.firstChild));
  el.addEventListener('click',()=>pz2Place(el,i));
  $('#pzb').onclick=e=>{const sl=e.target.closest('.pzs');if(sl&&+sl.dataset.s===i)pz2Place(el,i)};
}
function pz2Place(el,i){
  if(!PZ||el._fly||el.classList.contains('done'))return;el._fly=1;
  const slot=document.querySelector(`#pzb .pzs[data-s="${i}"]`);if(!slot)return;
  audio();SND.tap();
  const r0=el.getBoundingClientRect(),r1=slot.getBoundingClientRect();
  const cl=document.createElement('div');cl.className='pzFly';
  Object.assign(cl.style,{position:'fixed',left:r0.left+'px',top:r0.top+'px',width:r0.width+'px',height:r0.height+'px',backgroundImage:el.style.backgroundImage,backgroundSize:el.style.backgroundSize,backgroundPosition:el.style.backgroundPosition,zIndex:60});
  document.body.appendChild(cl);el.style.visibility='hidden';
  const col=i%PZ.cols,row=Math.floor(i/PZ.cols);
  requestAnimationFrame(()=>requestAnimationFrame(()=>{Object.assign(cl.style,{transition:'all .55s cubic-bezier(.3,1.35,.5,1)',left:r1.left+'px',top:r1.top+'px',width:r1.width+'px',height:r1.height+'px',backgroundSize:`${PZ.BW}px ${PZ.BH}px`,backgroundPosition:`${-col*PZ.pw}px ${-row*PZ.ph}px`})}));
  setTimeout(()=>{
    cl.remove();el.style.visibility='';el._fly=0;
    slot.appendChild(el);pzStyle(el,true);el.classList.add('done');el.classList.remove('pzBig');
    document.querySelectorAll('#pzb .pzs').forEach(sl=>sl.classList.remove('pzPulse'));
    SND.pop();burst(center(slot),['#ffe066','#7ad35b','#fff'],10);
    if(!--PZ.left){SND.harvest();confetti(60);speak('برافو'+nm()+'! الصورة كملت');setTimeout(()=>{if(PZ)nextPuzzle2()},1500)}
    else{PZ.cur++;speak(rnd(['جميل!','كده صح!','تحفة!']));setTimeout(()=>{if(PZ&&PZ.one)pz2Next()},650)}
  },580);
}
function pzTry2(el,slot){
  if(!PZ)return;document.querySelectorAll('.pzp.sel').forEach(x=>x.classList.remove('sel'));PZ.sel=null;
  if(+slot.dataset.s===+el.dataset.p&&!slot.firstChild){if(el._ph){el._ph.remove();el._ph=null}el.classList.remove('drag');Object.assign(el.style,{position:'',left:'',top:'',zIndex:''});pzStyle(el,true);el.classList.add('done');slot.appendChild(el);SND.pop();burst(center(slot),['#ffe066','#7ad35b','#fff'],10);
    if(!--PZ.left){SND.harvest();confetti(60);speak('برافو'+nm()+'! الصورة كملت');setTimeout(()=>{if(PZ)nextPuzzle2()},1400)}}
  else{PZ.miss++;SND.no();pzReset(el);el.classList.add('bad');slot.classList.add('bad');setTimeout(()=>{el.classList.remove('bad');slot.classList.remove('bad')},450);
    const home=document.querySelector(`#pzb .pzs[data-s="${el.dataset.p}"]`);
    if(home&&!home.firstChild){home.classList.add('pzPulse');setTimeout(()=>home.classList.remove('pzPulse'),1800)}
    speak('مش هنا... بص النور فين')}
}
function pzDown(ev){"""
s = s.replace(anchor, helpers, 1)

# --- 4) CSS ---
css_anchor = '@media (prefers-reduced-motion:reduce)'
assert css_anchor in s, 'css anchor not found'
css = """/* pilot-puzzle2 */
.pzBig{margin:16px auto;border-radius:14px;box-shadow:0 6px 0 rgba(0,0,0,.14);cursor:pointer;animation:pzBob 1.6s ease-in-out infinite;touch-action:manipulation}
@keyframes pzBob{0%,100%{transform:translateY(0)}50%{transform:translateY(-9px)}}
.pzs.pzPulse{border-radius:8px;animation:pzGlow 1s ease-in-out infinite}
@keyframes pzGlow{0%,100%{box-shadow:0 0 0 3px #ffce3d,0 0 10px 3px rgba(255,206,61,.4)}50%{box-shadow:0 0 0 4px #ffb400,0 0 24px 9px rgba(255,206,61,.75)}}
.pzFly{border-radius:10px;box-shadow:0 10px 24px rgba(0,0,0,.3);pointer-events:none}
""" + css_anchor
s = s.replace(css_anchor, css, 1)

open(SRC, 'w', encoding='utf-8').write(s)
print('patched ok', len(s))
