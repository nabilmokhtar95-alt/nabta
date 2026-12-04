p='src/nabta-garden.html';s=open(p).read()
s=s.replace("if((f==='forwards'||f==='both')&&an.playState==='finished')an.cancel()","if(f==='forwards'||f==='both')an.cancel()")
a="setTimeout(()=>{const st=$('#stage');if(!st||!Q)return;[...st.children]"
b="const qq=Q&&Q.n,q0=Q;setTimeout(()=>{const st=$('#stage');if(!st||!Q||Q!==q0||Q.n!==qq)return;[...st.children]"
if a in s:s=s.replace(a,b)
open(p,'w').write(s);print(a in open(p).read())
