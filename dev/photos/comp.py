# comp.py — puts a transparent cut-out on the shared beige linen background (1000x1000), no shadow
import sys,os,numpy as np
from PIL import Image,ImageFilter
S=1000
def smooth(r,shape,scale):
    n=r.random((max(2,shape[0]//scale),max(2,shape[1]//scale)))
    return np.array(Image.fromarray((n*255).astype('uint8')).resize((shape[1],shape[0]),Image.BICUBIC).filter(ImageFilter.GaussianBlur(scale*.35))).astype(float)/255-.5
def satin(seed=11):
    # draped beige satin: long flowing diagonal folds, lit from the top left
    y,x=np.mgrid[0:S,0:S].astype(float);T=2*np.pi
    a=np.deg2rad(-58);u=(x*np.cos(a)+y*np.sin(a))/S;v=(-x*np.sin(a)+y*np.cos(a))/S
    ph=u*1.55+.24*np.sin(T*(v*.7+.15))+.1*np.sin(T*(v*1.4-u*.6+.55))
    h=np.sin(T*ph)+.32*np.sin(T*(ph*2.1+.2*v+.3))+.07*np.sin(T*(ph*4.2-.3*v))
    gy,gx=np.gradient(h*34)
    L=np.array([-.5,-.62,.6]);L=L/np.linalg.norm(L);nz=1/np.sqrt(gx**2+gy**2+1)
    d=(-gx*L[0]-gy*L[1]+L[2])*nz
    sp=np.clip(d,0,1)**24*.6                                       # satin sheen on the crests
    sh=np.clip((d-.2)/.8,0,1)**.8
    dark=np.array([219.,205.,185.]);lite=np.array([247.,242.,234.])
    g=dark+(lite-dark)*sh[...,None]+sp[...,None]*14+np.random.default_rng(seed).normal(0,.7,(S,S,1))
    return Image.fromarray(np.clip(g,0,255).astype('uint8'))
linen=satin
_BG=None
def clean(a):
    al=np.array(a.getchannel('A')).astype(float)
    al[al<28]=0;al=np.clip((al-28)/(255-28)*255,0,255)
    m=Image.fromarray(al.astype('uint8')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(.7))
    a=a.copy();a.putalpha(m);return a
def comp(src,out,fit=.84):
    global _BG
    if _BG is None:_BG=linen()
    a=clean(Image.open(src).convert('RGBA'));bb=a.getchannel('A').point(lambda v:255 if v>40 else 0).getbbox()
    a=a.crop(bb);w,h=a.size;k=min(S*fit/w,S*.80/h);a=a.resize((max(1,int(w*k)),max(1,int(h*k))),Image.LANCZOS);w,h=a.size
    B=_BG.convert('RGBA');B.alpha_composite(a,((S-w)//2,(S-h)//2+10))
    B.convert('RGB').save(out,'WEBP',quality=88,method=6)
if __name__=='__main__':comp(sys.argv[1],sys.argv[2])
