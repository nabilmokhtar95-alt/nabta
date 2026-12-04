p='src/nabta-garden.html';s=open(p).read()
a="FX.bad=btn=>{FX.a(btn,[{translate:'0 0',rotate:'0deg'}"
add="""/* the exit fade of FX.good holds opacity 0 (fill:forwards) on the children of #stage; any new render must clear it, or the next question and the result screen stay invisible */
FX.stageReset=()=>{const st=document.getElementById('stage');if(!st)return;[...st.children].forEach(el=>{try{el.getAnimations().forEach(an=>{const f=an.effect&&an.effect.getTiming().fill;if((f==='forwards'||f==='both')&&an.playState==='finished')an.cancel()})}catch(e){}})};
{const st=document.getElementById('stage');if(st)new MutationObserver(FX.stageReset).observe(st,{childList:true,subtree:false});const si=document.getElementById('stageIn');if(si)new MutationObserver(FX.stageReset).observe(si,{childList:true})}
"""
if a in s and 'FX.stageReset' not in s:
    s=s.replace(a,add+a,1);open(p,'w').write(s);print('ok')
else:print('skip')
