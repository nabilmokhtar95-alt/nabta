#!/usr/bin/env python3
# Pilot rebuild of صياد السمك (fishing): the child casts the hook by tapping the water
# (real aiming), the right fish bites after a beat of anticipation, a wrong fish sniffs
# and swims away while the narrator restates the target. Idempotent.
import os, sys
D = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(D, 'src', 'nabta-garden.html')
s = open(SRC, encoding='utf-8').read()

if '/* pilot-fish2 */' in s:
    print('already patched')
    sys.exit(0)

# --- 1) dispatch ---
old_disp = "else if(g.type==='fishing')startFishing();"
assert old_disp in s, 'dispatch not found'
s = s.replace(old_disp, "else if(g.type==='fishing')startFishing2();", 1)

# --- 2) pilot functions, before the build section ---
anchor = "let BD=null,FS=null;"
assert anchor in s, 'FS anchor not found'
helpers = """let BD=null,FS=null;
/* pilot-fish2: cast the hook yourself. One decision per cast: where to drop it.
   Right fish -> anticipation bite -> catch. Wrong fish -> it sniffs and leaves,
   the narrator restates the target (spoken + the prompt pulses). */
function startFishing2(){Q={id:'fishing',n:0,total:6,miss:0};FS={};fs2Next()}
function fs2Next(){
  if(Q.n>=Q.total){const st=Q.miss===0?3:Q.miss<=2?2:1,m=Q.miss;FS=null;Q=null;finishGame('fishing',st,14+st*5,m?'غلطنا '+ar(m)+' مرات بس':'صياد ماهر!');return}
  const L=glv('fishing');Q.n++;qprog();
  const mode=L<=2?'color':L===3?'num':L===4?rnd(['shape','num']):rnd(['num','color','shape']);
  const cnt=[2,3,4,5,6][L-1],cols=shuffle(CLRS.slice()).slice(0,cnt),max=L>=5?9:5;
  const nums=shuffle([...Array(max).keys()].map(x=>x+1)).slice(0,cnt),shp=shuffle(FSHAPE.slice()).slice(0,cnt);
  const fish=Array.from({length:cnt},(_,k)=>({c:mode==='color'?cols[k].hex:rnd(CLRS).hex,lab:mode==='num'?ar(nums[k]):mode==='shape'?shp[k][0]:'',
    x:Math.random()*.8+.1,y:.22+(k/cnt)*.62+Math.random()*.05,v:(Math.random()<.5?-1:1)*(.04+Math.random()*.04)*(1+L*.16),ph:Math.random()*6}));
  const ti=Math.floor(Math.random()*cnt);
  let prompt,tsay;
  if(mode==='color'){prompt=`<span class="fsw" style="--c:${cols[ti].hex}"></span>`;tsay='السمكة اللي لونها '+cols[ti].name.replace(/^ال/,'')}
  else if(mode==='num'){prompt=`<b class="fbig">${ar(nums[ti])}</b>${L<=3?`<span class="fdots">${'●'.repeat(nums[ti])}</span>`:''}`;tsay='سمكة رقم '+ar(nums[ti])}
  else{prompt=`<b class="fbig">${shp[ti][0]}</b>`;tsay='السمكة اللي عليها '+shp[ti][1]}
  Q.say='نصطاد '+tsay;
  FS={fish,ti,busy:false,t:0,tsay,L};
  $('#stageIn').innerHTML=`<div class="qrow"><div class="q" id="fsq">نصطاد 🎣</div><span id="fsp">${prompt}</span>${sayBtn}</div>
   <div class="pond" id="pond"><div class="rod"></div><div class="line" id="fline"></div>${fish.map((f,k)=>`<button class="fishb" data-fish="${k}" style="--c:${f.c}"><svg viewBox="0 0 70 42"><path d="M10 21 Q26 3 46 12 L62 4 L59 21 L62 38 L46 30 Q26 39 10 21Z" fill="var(--c)" stroke="rgba(0,0,0,.35)" stroke-width="2"/><path d="M30 10 Q36 21 30 32" stroke="rgba(255,255,255,.55)" stroke-width="3" fill="none"/><circle cx="19" cy="18" r="4" fill="#fff"/><circle cx="18" cy="18" r="2.2" fill="#222"/></svg>${f.lab?`<i>${f.lab}</i>`:''}</button>`).join('')}<div class="weeds">🌿🪸🌿🐚🌿</div></div>
   <div class="how">لمس الميّة جنب السمكة عشان ترمي السنارة</div>`;
  speak(Q.say);
  $('#pond').addEventListener('pointerdown',fs2Cast);
  let last=performance.now();const me=FS;
  const step=t=>{if(FS!==me||!$('#pond'))return;const dt=Math.min(.05,(t-last)/1000);last=t;me.t+=dt;
    const els=document.querySelectorAll('.fishb');me.fish.forEach((f,k)=>{if(f.caught)return;
      if(!f.hold){f.x+=f.v*dt;if(f.x<.08){f.x=.08;f.v=Math.abs(f.v)}if(f.x>.92){f.x=.92;f.v=-Math.abs(f.v)}}
      const e=els[k];if(e){e.style.left=(f.x*100)+'%';e.style.top=((f.y+Math.sin(me.t*1.6+f.ph)*.025)*100)+'%';e.classList.toggle('r',f.v>0)}});
    requestAnimationFrame(step)};requestAnimationFrame(step);
}
function fs2Cast(e){
  if(!FS||FS.busy)return;
  const pond=$('#pond');if(!pond)return;
  const r=pond.getBoundingClientRect();
  const px=Math.min(.97,Math.max(.03,(e.clientX-r.left)/r.width)),py=Math.min(.97,Math.max(.06,(e.clientY-r.top)/r.height));
  audio();FS.busy=true;
  const ln=$('#fline');ln.classList.remove('on');ln.style.transition='none';ln.style.height='0';ln.style.left=(px*100)+'%';
  requestAnimationFrame(()=>{ln.style.transition='height .4s ease-in';ln.classList.add('on');ln.style.height=(py*100)+'%'});
  SND.water();
  setTimeout(()=>{
    if(!FS)return;
    const R=[.34,.30,.26,.22,.19][FS.L-1];
    let best=-1,bd=9;
    FS.fish.forEach((f,k)=>{if(f.caught)return;const d=Math.hypot(f.x-px,(f.y-py)*.8);if(d<bd){bd=d;best=k}});
    const els=document.querySelectorAll('.fishb');
    const retract=()=>{ln.style.transition='height .3s ease-out';ln.style.height='0';setTimeout(()=>ln.classList.remove('on'),320)};
    if(best<0||bd>R){speak('رمّي جنب السمك');retract();FS.busy=false;return}
    const f=FS.fish[best],el=els[best];f.hold=true;
    if(best===FS.ti){
      el.classList.add('bite');speak('خدّت!');
      setTimeout(()=>{
        if(!FS)return;
        f.caught=true;el.classList.remove('bite');el.classList.add('up');
        retract();SND.harvest();burst(center(el),[f.c,'#fff','#8fd6ff'],16);
        speak(rnd(['اصطدناها!','برافو!','صياد شاطر!']));
        setTimeout(()=>{if(FS){FS.busy=false;fs2Next()}},1000);
      },650);
    }else{
      Q.miss++;el.classList.add('nah');
      const q=$('#fsp');if(q){q.classList.add('fsPulse');setTimeout(()=>q.classList.remove('fsPulse'),1600)}
      speak('دي مش اللي عايزينها... عايزين '+FS.tsay);
      setTimeout(()=>{if(!FS)return;el.classList.remove('nah');f.hold=false;retract();FS.busy=false},1200);
    }
  },480);
}
"""
s = s.replace(anchor, helpers, 1)

# --- 3) CSS ---
css_anchor = '@media (prefers-reduced-motion:reduce)'
assert css_anchor in s, 'css anchor not found'
css = """/* pilot-fish2 */
.fishb.bite{animation:fsBite .3s ease-in-out infinite}
@keyframes fsBite{0%,100%{transform:translate(-50%,-50%) rotate(0)}25%{transform:translate(-50%,-54%) rotate(-7deg)}75%{transform:translate(-50%,-46%) rotate(7deg)}}
.fishb.nah{animation:fsNah 1.1s ease-in-out}
@keyframes fsNah{0%{transform:translate(-50%,-50%)}30%{transform:translate(-50%,-50%) translateY(-10px) rotate(0)}45%{transform:translate(-50%,-50%) translateY(-10px) rotate(-9deg)}60%{transform:translate(-50%,-50%) translateY(-10px) rotate(9deg)}100%{transform:translate(-50%,-50%)}}
#fsp{transition:box-shadow .2s;border-radius:999px;display:inline-flex;align-items:center}
#fsp.fsPulse{animation:fsGlow 1s ease-in-out 2;border-radius:14px}
@keyframes fsGlow{0%,100%{box-shadow:0 0 0 0 rgba(255,206,61,0)}50%{box-shadow:0 0 0 4px #ffce3d,0 0 18px 6px rgba(255,206,61,.6)}}
""" + css_anchor
s = s.replace(css_anchor, css, 1)

open(SRC, 'w', encoding='utf-8').write(s)
print('patched ok', len(s))
