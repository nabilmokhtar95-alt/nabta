p='src/nabta-garden.html';s=open(p).read()
a="""<div class="gbtns kbt"><button class="btn big again" data-game="${id}">🔁 تاني</button><button class="btn big ghost home" data-back>🎮 الألعاب</button></div>"""
b="""<div class="gbtns kbt"><button class="btn big red again nxt" data-game="${id}">${stars>=1?'▶ المستوى الجاي':'🔁 نجرّب تاني'}<i class="enbar"></i></button><button class="btn big ghost home" data-back>🎮 الألعاب</button></div>"""
assert a in s;s=s.replace(a,b,1)
a2="  if(stars)SND.level();else SND.no();confetti(stars*40);updateTop();save();"
b2="  if(stars)SND.level();else SND.no();confetti(stars*40);updateTop();save();\n  clearTimeout(ENX);ENX=setTimeout(()=>{ENX=0;const bt=document.querySelector('#stage .again');if(view==='play'&&curGame&&curGame.id===id&&bt&&!overlayOn)bt.click()},8000);"
assert a2 in s;s=s.replace(a2,b2,1)
s=s.replace("function stopVoice(){","let ENX=0;\nfunction stopVoice(){clearTimeout(ENX);",1) if False else s
s=s.replace("function openGame(id,skip){\n  stopVoice();","function openGame(id,skip){\n  clearTimeout(ENX);stopVoice();",1)
s=s.replace("let SPK={t:'',at:0};","let SPK={t:'',at:0},ENX=0;",1)
s=s.replace("if(t.closest('[data-back]')){stopVoice();","if(t.closest('[data-back]')){clearTimeout(ENX);stopVoice();",1)
css="""
.btn.nxt{position:relative;overflow:hidden;font-size:30px;padding:12px 36px;min-width:230px}
.btn.nxt .enbar{position:absolute;left:0;bottom:0;height:6px;width:100%;background:rgba(255,255,255,.75);transform-origin:right;animation:enbar 8s linear forwards}
@keyframes enbar{from{transform:scaleX(1)}to{transform:scaleX(0)}}
"""
s=s.replace("/* ===== R50 organised garden ===== */",css+"/* ===== R50 organised garden ===== */",1)
open(p,'w').write(s);print('ok',s.count('ENX'))
