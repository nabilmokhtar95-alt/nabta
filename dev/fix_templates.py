import re
p='src/nabta-garden.html';s=open(p).read()
n0=s.count('\u0640')
s=s.replace("function QB(","const GF=(n,m,f)=>/[ةه]$/.test(String(n).trim())?f:m;\nfunction QB(",1) if "const GF=" not in s else s
s=s.replace("QB('الـ'+p[1]+' بيعيش فين؟'","QB('ال'+p[1]+' '+GF(p[1],'بيعيش','بتعيش')+' فين؟'")
s=s.replace("QB('الـ'+p[1]+' بتمشي فين؟'","QB('ال'+p[1]+' '+GF(p[1],'بيمشي','بتمشي')+' فين؟'")
s=s.replace("QB('الـ'+p[1]+' شكلها إيه؟'","QB('ال'+p[1]+' '+GF(p[1],'شكله','شكلها')+' إيه؟'")
s=s.replace("'الـ'+","'ال'+").replace("`الـ${","`ال${").replace("الـ","ال")
open(p,'w').write(s);print('tatweel before',n0,'after',s.count('\u0640'),'GF' ,'GF(' in s)
