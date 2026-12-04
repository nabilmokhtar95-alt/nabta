p='src/nabta-garden.html';s=open(p).read()
o=".btn{background-image:linear-gradient(180deg,rgba(255,255,255,.4),rgba(255,255,255,0) 55%);text-shadow:0 2px 0 rgba(0,0,0,.18)}"
n=".btn{background-image:linear-gradient(180deg,rgba(255,255,255,.4),rgba(255,255,255,0) 55%),linear-gradient(180deg,#3fd3d5,var(--leaf));text-shadow:0 2px 0 rgba(0,0,0,.18)}\n.btn.red{background-image:linear-gradient(180deg,rgba(255,255,255,.4),rgba(255,255,255,0) 55%),linear-gradient(180deg,#ff63b3,var(--berry))}\n.btn.ghost{background-image:none;text-shadow:none}"
if o in s: s=s.replace(o,n);open(p,'w').write(s);print('patched')
else: print('already/absent')
