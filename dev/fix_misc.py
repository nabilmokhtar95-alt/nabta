p='src/nabta-garden.html';s=open(p).read();ch=[]
def rep(a,b,tag):
    global s
    if a in s: s=s.replace(a,b,1);ch.append(tag)
    else: print('MISSING',tag)
rep("\n   ${stars>=2&&Math.random()<.6?toyPromo(id):''}`;","`;","promo-end")
# rest sheet promo
import re
m=re.search(r'<button class="toypromo" data-toy="\$\{t\.id\}">.*?</button>',s)
if m: s=s.replace(m.group(0),'',1);ch.append('promo-rest')
else: print('MISSING promo-rest')
rep("if(view==='garden'&&!overlayOn&&txt&&!$('#scrim').classList.contains('open'))speak(txt);","if(txt&&((view==='garden'&&!overlayOn&&!$('#scrim').classList.contains('open'))||(view==='play'&&curGame&&!overlayOn)))speak(txt);","say-open")
rep("function openGame(id,skip){\n  stopArcade();","function stopVoice(){try{if(VP.cur){VP.cur.pause();VP.cur=null}}catch(e){}try{speechSynthesis.cancel()}catch(e){}SPK.t=''}\nfunction openGame(id,skip){\n  stopVoice();stopArcade();","stop-open")
rep("if(t.closest('[data-back]')){audio();SND.tap();","if(t.closest('[data-back]')){stopVoice();audio();SND.tap();","stop-back")
open(p,'w').write(s);print(ch)
