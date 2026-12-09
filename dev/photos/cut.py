import sys,os
from rembg import new_session,remove
from PIL import Image
f,o=sys.argv[1],sys.argv[2];s=new_session('birefnet-general')
remove(Image.open(f).convert('RGB'),session=s,post_process_mask=True).save(o)
