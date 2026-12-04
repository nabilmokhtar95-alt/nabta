p='src/nabta-garden.html';s=open(p,encoding='utf-8').read()
def rep(a,b):
    global s
    if a not in s: return
    s=s.replace(a,b,1)
rep("body.ng:not(.gpar) .amb{display:none}","body.ng:not(.gpar) .amb{display:none}\n#v-garden{transition:opacity .45s ease}\nbody.ngwait:not(.gpar) #v-garden{opacity:0;pointer-events:none}")
# release helper + failure path
rep("async function ngStart(){if(NG.game||NG.starting)return;NG.starting=true;try{await loadPhaser()}catch(e){NG.starting=false;return}",
"""function ngWaitOn(){document.body.classList.add('ngwait');clearTimeout(ngWaitOn.t);ngWaitOn.t=setTimeout(ngWaitOff,9000)}
function ngWaitOff(){clearTimeout(ngWaitOn.t);document.body.classList.remove('ngwait')}
async function ngStart(){if(NG.game||NG.starting)return;ngWaitOn();NG.starting=true;try{await loadPhaser()}catch(e){NG.starting=false;ngWaitOff();return}""")
rep("scene:ngSceneClass()});NG.starting=false}","""scene:ngSceneClass()});NG.starting=false;
  {let n=0;const w=()=>{const sc=ngScene();if((sc&&sc.sys&&sc.sys.isActive()&&sc.nab&&sc.beds&&sc.beds.length&&sc.children&&sc.children.list.length>12)||++n>60){requestAnimationFrame(()=>requestAnimationFrame(ngWaitOff))}else setTimeout(w,100)};w()}}""")
rep("{const o=setTab;setTab=function(id){o(id);if(id==='garden'&&!document.body.classList.contains('gpar'))setTimeout(ngStart,30)","{const o=setTab;setTab=function(id){if(id==='garden'&&!document.body.classList.contains('gpar')&&!NG.game)ngWaitOn();o(id);if(id==='garden'&&!document.body.classList.contains('gpar'))setTimeout(ngStart,30)")
rep("closeTitle=function(tab){o(tab);","closeTitle=function(tab){if(tab==='garden'&&!NG.game)ngWaitOn();o(tab);")
open(p,'w',encoding='utf-8').write(s)
# also: warm Phaser during the title screen
s=open(p,encoding='utf-8').read()
a="  openTitle();document.documentElement.classList.remove('boot');"
if "loadPhaser().catch" not in s:
    s=s.replace(a,a+"\n  setTimeout(()=>{try{loadPhaser().catch(()=>{})}catch(e){}},400);",1)
    open(p,'w',encoding='utf-8').write(s)
# stabilise: hold the veil through the size-check restart, release with a token
s=open(p,encoding='utf-8').read()
a="{let n=0;const w=()=>{const sc=ngScene();if((sc&&sc.sys&&sc.sys.isActive()&&sc.nab&&sc.beds&&sc.beds.length&&sc.children&&sc.children.list.length>12)||++n>60){requestAnimationFrame(()=>requestAnimationFrame(ngWaitOff))}else setTimeout(w,100)};w()}}"
b="{let n=0;const tok=NG.wtok=(NG.wtok||0)+1;const w=()=>{if(tok!==NG.wtok)return;const sc=ngScene();if((sc&&sc.sys&&sc.sys.isActive()&&sc.nab&&sc.beds&&sc.beds.length&&sc.children&&sc.children.list.length>12)||++n>60){setTimeout(()=>{if(tok===NG.wtok)requestAnimationFrame(()=>requestAnimationFrame(ngWaitOff))},1200)}else setTimeout(w,100)};w()}}"
if a in s: s=s.replace(a,b,1)
a2="function ngRestart(){if(!NG.game||NG.starting)return;try"
if a2 in s and 'ngWaitOn();try' not in s: s=s.replace(a2,"function ngRestart(){if(!NG.game||NG.starting)return;ngWaitOn();try",1)
# veil is already up at boot if the garden is the landing view
a3="  setTimeout(()=>{try{loadPhaser().catch(()=>{})}catch(e){}},400);"
if "ngWaitOn();setTimeout(()=>{try{loadPhaser" not in s: s=s.replace(a3,"  ngWaitOn();"+a3.strip(),1)
open(p,'w',encoding='utf-8').write(s)
