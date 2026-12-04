p='src/nabta-garden.html';s=open(p).read()
a="function speak(t){if(S.voice===false||!t)return;"
b="let SPK={t:'',at:0};\nfunction speak(t,force){if(S.voice===false||!t)return;const nw=Date.now();if(!force&&t===SPK.t&&nw-SPK.at<2500)return;SPK.t=t;SPK.at=nw;"
c="if(t.closest('[data-say]')){audio();speak(Q&&Q.say||'');return}"
d="if(t.closest('[data-say]')){audio();speak(Q&&Q.say||'',true);return}"
if a in s and c in s:
    s=s.replace(a,b).replace(c,d);open(p,'w').write(s);print('ok')
else:print('missing',a in s,c in s)
