p='src/nabta-garden.html';s=open(p).read()
code="""/* visible confirmation for the non-quiz games: a big tick or cross where the child just tapped, tied to the game's own success / fail sounds */
let LASTTAP={el:null,t:0},MKT=0;
function MARK(el,ok){if(!el||!el.isConnected||Date.now()-MKT<250)return;MKT=Date.now();const c=center(el),d=document.createElement('div');d.className='mk '+(ok?'ok':'no');
  d.innerHTML=ok?'<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#3fb84a" stroke="#fff" stroke-width="4"/><path d="M18 33l9 9 19-20" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>':'<svg viewBox="0 0 64 64"><circle cx="32" cy="32" r="30" fill="#ef3b3b" stroke="#fff" stroke-width="4"/><path d="M21 21l22 22M43 21L21 43" fill="none" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>';
  d.style.left=(c.x-34)+'px';d.style.top=(c.y-34)+'px';document.body.appendChild(d);setTimeout(()=>d.remove(),800)}
document.addEventListener('pointerdown',e=>{LASTTAP={el:e.target.closest('button,[data-sm],.cnItem,.lnode,.xoc,[data-xo],svg *')||e.target,t:Date.now()}},true);
['yes','pop','ready','harvest','win','level'].forEach(n=>{const o=SND[n];if(typeof o!=='function')return;SND[n]=function(){try{if(view==='play'&&curGame&&curGame.type!=='quiz'&&n!=='level'&&Date.now()-LASTTAP.t<700)MARK(LASTTAP.el,true)}catch(e){}return o.apply(this,arguments)}});
['nope','no'].forEach(n=>{const o=SND[n];if(typeof o!=='function')return;SND[n]=function(){try{if(view==='play'&&curGame&&curGame.type!=='quiz'&&Date.now()-LASTTAP.t<700)MARK(LASTTAP.el,false)}catch(e){}return o.apply(this,arguments)}});
"""
css=""".mk{position:fixed;width:68px;height:68px;z-index:99999;pointer-events:none;animation:mkpop .8s ease-out forwards;filter:drop-shadow(0 4px 4px rgba(0,0,0,.3))}.mk svg{width:100%;height:100%}
@keyframes mkpop{0%{transform:scale(.2);opacity:0}25%{transform:scale(1.3);opacity:1}55%{transform:scale(1)}100%{transform:translateY(-34px) scale(1);opacity:0}}
"""
a="/* mascot */\nFX.mel="
assert a in s and 'function MARK' not in s
s=s.replace(a,code+a,1)
s=s.replace("/* ===== R50 organised garden ===== */",css+"/* ===== R50 organised garden ===== */",1)
# balloons: guarantee target balloons + clear wrong-tap hint
a1="const c=Math.random()<.45?me.tg:rnd(me.cols),b=document.createElement('button')"
b1="me.k=(me.k||0)+1;const c=(me.k<=2||me.k%3===0||Math.random()<.4)?me.tg:rnd(me.cols),b=document.createElement('button')"
assert a1 in s;s=s.replace(a1,b1,1)
a2="else{Q.miss++;if(++LVLSTREAK>=2)LVLHOLD=true;SND.nope();b.classList.add('bad');setTimeout(()=>b.classList.remove('bad'),400)}}"
b2="else{Q.miss++;if(++LVLSTREAK>=2)LVLHOLD=true;SND.nope();b.classList.add('bad');setTimeout(()=>b.classList.remove('bad'),400);speak('مش دي، دوّر على '+BL.tg.name.replace(/^ال/,''))}}"
assert a2 in s;s=s.replace(a2,b2,1)
open(p,'w').write(s);print('ok')
