"""Shared code-painted, seamless storybook textures (512 px WebP) -> shared/tex. Tinted ones are near white (vertex colour multiplies them)."""
import numpy as np, os, sys, math, random
from PIL import Image, ImageDraw, ImageFilter
S=512; OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
hx=lambda h:np.array([int(h[i:i+2],16)/255 for i in (1,3,5)])
yy,xx=np.mgrid[0:S,0:S]/S
def noise(f,seed=0,oct=3):
    r=np.random.default_rng(seed); out=np.zeros((S,S)); a=1; tot=0
    for o in range(oct):
        n=max(1,int(f*2**o)); g=r.random((n,n)); u=xx*n; v=yy*n; i=np.floor(u).astype(int); j=np.floor(v).astype(int); fu=u-i; fv=v-j; fu=fu*fu*(3-2*fu); fv=fv*fv*(3-2*fv)
        q=lambda a_,b_:g[b_%n,a_%n]; out+=a*((q(i,j)*(1-fu)+q(i+1,j)*fu)*(1-fv)+(q(i,j+1)*(1-fu)+q(i+1,j+1)*fu)*fv); tot+=a; a*=.5
    return out/tot
def ani(fx,fy,seed=0):
    r=np.random.default_rng(seed); g=r.random((fy,fx)); u=xx*fx; v=yy*fy; i=np.floor(u).astype(int); j=np.floor(v).astype(int); fu=u-i; fv=v-j; fu=fu*fu*(3-2*fu); fv=fv*fv*(3-2*fv)
    q=lambda a_,b_:g[b_%fy,a_%fx]; return (q(i,j)*(1-fu)+q(i+1,j)*fu)*(1-fv)+(q(i,j+1)*(1-fu)+q(i+1,j+1)*fu)*fv
ss=lambda x,a,b:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
mix=lambda a,b,t:np.asarray(a)*(1-t[...,None])+np.asarray(b)*t[...,None]
def save(n,c,q=80): im=Image.fromarray((np.clip(c,0,1)*255+.5).astype(np.uint8)); im.save(f'{OUT}/{n}.webp',quality=q,method=6); return im
def daubs(seed=1): return (noise(5,seed)-.5)*.10+(noise(24,seed+9,2)-.5)*.07+(ani(60,14,seed+3)-.5)*.05   # brushy
def flat(h,s): return np.tile(hx(h),(S,S,1))+s[...,None]
def cells(rows,cols,seed,gap=.05,stagger=.5,jit=.12,rnd=.18,vary=.07,aspect=1):
    """rounded bricks/tiles; returns mask(0 joint..1), per-cell random, local u,v"""
    r=np.random.default_rng(seed); v=yy*rows; j=np.floor(v).astype(int)%rows; fv=v-np.floor(v); u=xx*cols+(j%2)*stagger; i=np.floor(u).astype(int)%cols; fu=u-np.floor(u); rr=r.random((rows,cols)); rj=rr[j,i]
    w=(noise(20,seed+5,2)-.5)*jit*.35; ax=np.abs(fu-.5)*2+w; ay=np.abs(fv-.5)*2+w; gx=1-gap*rows/cols*2/aspect if False else 1-gap*1.4; gy=1-gap*2
    dx=np.maximum(0,ax-(gx-rnd)); dy=np.maximum(0,ay-(gy-rnd)); d=np.hypot(dx,dy); return 1-ss(d,rnd*.7,rnd*1.15),rj,fu,fv
# ── tinted (near white)
save('plaster',flat('#f7f5f1',daubs(1)*.9)-(ss(noise(7,77),.62,.75)*.035)[...,None])
b=8; v=yy*b; fv=v-np.floor(v); rj=np.random.default_rng(4).random(b)[np.floor(v).astype(int)%b]; c=flat('#f8f6f2',daubs(5)*.5+(rj-.5)*.06+(ani(6,128,6)-.5)*.05); c=c*(1-.30*ss(fv,.90,.99)-.10*ss(-fv,-.12,0))[...,None]+(.04*ss(fv,.1,.0))[...,None]; save('clapboard',c*np.array([1,1,1.0]))
m,rj,fu,fv=cells(10,5,3,gap=.06); c=mix(hx('#efe8e0')*.93,hx('#f4eeea')+0,m); c=c+((rj-.5)*.22*m+daubs(7)*.7)[...,None]; c=c*(1-.16*(1-m)-.10*ss(fv,.62,.95)*m+.06*ss(-fv,-.3,-.06)*m)[...,None]; save('brick',c)
m,rj,fu,fv=cells(6,4,12,gap=.05,rnd=.42,jit=.5); c=mix(hx('#b8b4b8'),hx('#f4f0ea'),m); c+=((rj-.5)*.20*m+daubs(17))[...,None]; c*=(1-.15*ss(fv,.55,1)*m+.05*ss(-fv,-.35,-.05)*m)[...,None]; save('stonewall',c)
def scale(n,rows,cols,seed,round_,h='#f6f2ee',shade=.34):
    r=np.random.default_rng(seed); c=np.zeros((S,S,3)); hh=np.full((S,S),-9.)
    for k in range(-1,rows+1):
        j=k%rows; u=xx*cols+(k%2)*.5; i=np.floor(u).astype(int)%cols; fu=u-np.floor(u); rr=r.random(cols) if False else np.random.default_rng(seed*31+j).random(cols); rj=rr[i]
        fv=yy*rows-k; bot=1.22-(round_*.42*(np.abs(fu-.5)*2)**2.2); ins=(fv>=0)&(fv<=bot)&(np.abs(fu-.5)<.485); d=bot-fv; sh=1-shade*ss(-d,-.10,.0)*.5-shade*.9*ss(-fv,-.30,.0)-shade*.4*ss(np.abs(fu-.5),.42,.49); col=(hx(h)+((rj-.5)*.18)[...,None])*sh[...,None]; c[ins]=col[ins]
    c[c.sum(2)==0]=hx('#8f8890'); save(n,c+daubs(seed)[...,None]*.7)
scale('tiles',8,8,21,1.0); scale('slate',8,7,22,.12,'#f0f0f2',.30); scale('shingle',7,9,23,.0,'#f4efe8',.36)
u=xx*8; fu=u-np.floor(u); j=np.floor(yy*7); fv=yy*7-j; bow=np.sin(fu*math.pi); c=flat('#f4f2f0',daubs(31)*.6)*(.60+.42*bow**.8)[...,None]; c*=(1-.26*ss(fv,.88,.99)+.06*ss(-fv,-.2,0))[...,None]; save('curvedtile',c)
m,rj,fu,fv=cells(6,6,41,gap=.025,stagger=0,rnd=.08,jit=.03); chk=((np.floor(xx*6)+np.floor(yy*6))%2); c=mix(hx('#d0ccc8'),hx('#faf8f4'),m)-(chk*.09*m)[...,None]+((rj-.5)*.05*m+daubs(42)*.6)[...,None]; save('floortile',c)
m,rj,fu,fv=cells(5,4,44,gap=.035,rnd=.14,jit=.10); c=mix(hx('#b4aeb0'),hx('#f3efe8'),m)+((rj-.5)*.15*m+daubs(45))[...,None]; save('paving',c)
c=flat('#f6f4f0',((np.sin(xx*S*math.pi/4)*np.sin(yy*S*math.pi/4))*.05)+daubs(51)*.5); save('fabric',c)
# ── coloured
def boards(n,cols,h0,h1,dark,seed,vert=False):
    a,b_=(xx,yy) if vert else (yy,xx); r=np.random.default_rng(seed); u=a*cols; i=np.floor(u).astype(int)%cols; fu=u-np.floor(u); rj=r.random(cols)[i]; off=r.random(cols)[i]; g=ani(48,5,seed+2) if vert else ani(5,48,seed+2)
    fine=(ani(200,4,seed+3) if vert else ani(4,200,seed+3)); c=mix(hx(h0),hx(h1),np.clip(rj*.75+g*.35-.05,0,1)); c-=((ss(fine,.62,.8))*.055)[...,None]; e=np.abs(fu-.5)*2; c=c*(1-.42*ss(e,.90,.985)+.05*ss(-np.abs(e-.8),-.08,0))[...,None]
    q=np.abs(((b_+off)%1)-.5)*2; c=c*(1-.4*ss(q,.985,.997))[...,None]; kn=np.hypot((fu-.5)*.5,((b_+off*1.7)%1-.5)*cols*.5); c=c*(1-.22*ss(-kn,-.16,-.05)*(rj>.6))[...,None]; save(n,c+(daubs(seed)*.5)[...,None])
boards('deck',7,'#c49a72','#e4c096','#7a5a4c',61); boards('planks',8,'#c8a27a','#e2c49c','#7a5a4c',62,True)
c=mix(hx('#d8b98c'),hx('#ecd6b0'),ss(noise(5,71)+.4*(noise(22,72)-.5),.3,.7)); peb=ss(noise(46,73,1),.80,.88); c=mix(c,hx('#f6ead2'),peb*.8); c=mix(c,hx('#bf9c78'),ss(noise(38,74,1),.82,.9)*.6); save('dirt',c+(daubs(75)*.6)[...,None])
m,rj,fu,fv=cells(9,8,81,gap=.09,rnd=.62,jit=.7); c=mix(hx('#a89a8c'),mix(hx('#d4ccc4'),hx('#f4ece0'),rj),m)+(daubs(82))[...,None]; c*=(1-.12*ss(fv,.55,1)*m)[...,None]; save('cobble',c)
m,rj,fu,fv=cells(7,4,91,gap=.045,rnd=.16,jit=.25); c=mix(hx('#d0a878'),mix(hx('#e6bf8c'),hx('#f6dcb0'),rj),m)+(daubs(92))[...,None]; st=ani(90,60,93); c-=(ss(st,.8,.95)*.06)[...,None]; c*=(1-.10*ss(fv,.7,1)*m)[...,None]; save('mudbrick',c)
r=5; v=yy*r; fv=v-np.floor(v); g=ani(170,9,101)*.6+ani(70,5,102)*.4; c=mix(hx('#b88a4c'),hx('#f2d48c'),ss(g,.2,.8)); c*=(1-.34*ss(fv,.86,1)+.08*ss(-fv,-.3,0)-.14*ss(ani(110,14,103),.7,.95))[...,None]; save('thatch',c)
u=xx*9; i=np.floor(u).astype(int)%9; fu=u-np.floor(u); rj=np.random.default_rng(111).random(9)[i]; c=mix(hx('#c8b85c'),hx('#e2d486'),rj); c*=(.62+.42*np.sin(fu*math.pi)**.7)[...,None]; w=np.abs(((yy*2+rj*3.7)%1)-.5); c*=(1-.25*ss(-w,-.03,0))[...,None]+(.0); save('bamboo',c+(daubs(112)*.5)[...,None])
c=mix(hx('#eed09a'),hx('#fbe8c0'),ss(noise(4,121)+.25*np.sin((yy+.03*np.sin(xx*4*math.pi))*2*math.pi*9),.25,.85)); c-=(ss(noise(90,122,1),.86,.95)*.05)[...,None]; save('sand',c+(daubs(123)*.4)[...,None])
