p='src/nabta-garden.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    assert a in s,a[:60]
    s=s.replace(a,b,1)
# one-mode: no tap-to-place, drag instead
rep("""  el.addEventListener('click',()=>pz2Place(el,i));
  $('#pzb').onclick=e=>{const sl=e.target.closest('.pzs');if(sl&&+sl.dataset.s===i)pz2Place(el,i)};""","""  if(!t._pzd){t._pzd=1;t.addEventListener('pointerdown',pzDown)}""")
rep("""if(one)pz2Next();
  else{""","""if(one)pz2Next();
  else{""")
rep("'<div class=\"how\">لمس القطعة وهي تركّب لوحدها</div>'","'<div class=\"how\">نسحب القطعة لمكانها</div>'")
# correct drop in one mode continues the round
rep("""el.classList.add('done');slot.appendChild(el);LVLSTREAK=0;SND.place();burst(center(slot),['#ffe066','#7ad35b','#fff'],10);
    if(!--PZ.left){SND.win();confetti(60);speak('برافو'+nm()+'! الصورة كملت');setTimeout(()=>{if(PZ)nextPuzzle2()},1400)}}""","""el.classList.add('done');el.classList.remove('pzBig');slot.appendChild(el);LVLSTREAK=0;SND.place();burst(center(slot),['#ffe066','#7ad35b','#fff'],10);
    document.querySelectorAll('#pzb .pzs').forEach(sl=>sl.classList.remove('pzPulse'));
    if(!--PZ.left){SND.win();confetti(60);speak('برافو'+nm()+'! الصورة كملت');setTimeout(()=>{if(PZ)nextPuzzle2()},1400)}
    else if(PZ.one){PZ.cur++;speak(rnd(['جميل!','كده صح!','تحفة!']));setTimeout(()=>{if(PZ&&PZ.one)pz2Next()},650)}}""")
rep("else{PZ.miss++;SND.no();pzReset(el);el.classList.add('bad')","else{PZ.miss++;SND.nope();pzReset(el);el.classList.add('bad')")
# tap without drag on the big piece: show where it goes, do not place it
rep("if(!moved){const was=el.classList.contains('sel');","if(!moved&&PZ.one){const home=document.querySelector(`#pzb .pzs[data-s=\"${el.dataset.p}\"]`);if(home){home.classList.add('pzPulse');setTimeout(()=>home.classList.remove('pzPulse'),1600)}speak('نسحبها لمكانها');return}\n    if(!moved){const was=el.classList.contains('sel');")
rep(".pzp.drag{pointer-events:none;",".pzp.drag{animation:none;margin:0;pointer-events:none;")
open(p,'w',encoding='utf-8').write(s)
