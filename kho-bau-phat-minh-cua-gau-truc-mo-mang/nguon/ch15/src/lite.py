"""lighter versions of a few worldlib plants, so three rich zones stay under the world.glb size limit"""
from worldlib import *
def cyp(W, x, z, s=1.0, c=('#2f7264', '#86b878')):
    zs, W.zn = W.zn, 'all'; W.add([ell((x, 1.55*s, z), .36*s, 1.5*s, .36*s), ell((x+.05*s, .95*s, z+.04*s), .4*s, .8*s, .38*s)], lambda P, n: mix(c[0], c[1], ss(n[:,0]*.5+n[:,1]*.6+nz3(P,5)*.8, -.5, .9)), 'foliage', res=.42, bake=False); W.cyl((x, -.05, z), .07*s, .3*s, '#7a5c5c', prof='wood', res=.2); W.zn = zs; W.clear(x-.3*s, x+.3*s, z-.3*s, z+.3*s)
    if z > -3: W.block(x, z, .3*s)
def shr(W, x, z, s=.4, fl=None, c=('#3f9454', '#a8dc62'), n=7):
    r = W.rs; y = W.h(W.x0+x, z)
    for k in range(3): W.add(ell((x+(k-1)*.5*s, y+(.42 if k != 1 else .55)*s, z+(.12*s if k == 1 else 0)), .6*s, .52*s, .5*s), lambda P, nn: mix(c[0], c[1], ss(nn[:,1]+nz3(P,6)*.7, -.4, .9)), 'foliage', res=.3)
    if fl:
        for k in range(n): a = math.pi*(k+.5)/n; q = r.uniform(.45, .95); W.add(ell((x+math.cos(a)*q*s, y+(.45+.5*math.sin(a)*q+.12)*s, z+.42*s*r.uniform(.6, 1)), .07*s+.014), fl, 'prop', res=.16)
def pt(W, x, z, r=.2, h=.3, col='#4a88a6', fl=None, plant='#64b84a', y=None, dark='#3f9454'):
    y = W._floor(x, z) if y is None else y; W.add(lathe([(r*.65,0), (r,h*.85), (r*1.1,h*.86), (r*1.1,h), (r*.88,h), (0,h*.9)], (x,y,z)), col, res=.32)
    for k in range(4): a = k*1.57+.5; W.add(ell((x+math.cos(a)*r*.5, y+h+r*(.55+.25*(k%2)), z+math.sin(a)*r*.5), r*.68), lambda P, n: mix(dark, plant, ss(n[:,1], -.3, .8)), 'foliage', res=.28)
    if fl:
        for k in range(6): a = k*1.05; W.add(ell((x+math.cos(a)*r*.85, y+h+r*(.9+.35*(k%2)), z+math.sin(a)*r*.7+.03), .045), fl, res=.16)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def palm(W, x, z, s=1.0):   # coconut / date palm: curved trunk + 8 drooping leaves
    r = W.rs; zs, W.zn = W.zn, 'all'; y0 = W.h(W.x0+x, z); b = r.choice((-1, 1))*r.uniform(.25, .5); p = [(x+b*t*t*s, y0-.05+t*2.8*s, z) for t in np.linspace(0, 1, 6)]
    W.add([cyl(p[i], p[i+1], (.125-.009*i)*s, (.1-.009*i)*s) for i in range(5)], lambda P, n: mix('#a47c60', '#d8b488', ss(n[:,0]*.5+np.sin(P[:,1]*22/s)*.5, -.4, .6)), 'wood', res=.22, bake=False); T0 = p[-1]; V_, F_ = [], []
    for k in range(9):
        a = 2*math.pi*k/9+r.uniform(-.2, .2); L = r.uniform(1.1, 1.4)*s; dx, dz = math.cos(a), math.sin(a); o = len(V_)
        for i in range(6): t = i/5; q = L*t; yy = T0[1]+.32*s*math.sin(t*2.2)-.62*s*t*t; w = .21*s*math.sin(math.pi*min(1, .12+t*.88))**.7; V_ += [(T0[0]+dx*q-dz*w, yy-.07*s, T0[2]+dz*q+dx*w), (T0[0]+dx*q, yy+.05*s, T0[2]+dz*q), (T0[0]+dx*q+dz*w, yy-.07*s, T0[2]+dz*q-dx*w)]
        for i in range(5): c = o+i*3; F_ += [(c, c+1, c+4, c+3), (c+1, c+2, c+5, c+4)]
    W._two(V_, F_, lambda P, n: mix('#3f9c5c', '#a8dc6c', ss(np.hypot(P[:,0]-T0[0]-W.x0, P[:,2]-T0[2])/(1.3*s)+nz3(P, 4)*.2, 0, 1)))
    for k in range(3): W.ball((T0[0]+math.cos(k*2.1)*.13*s, T0[1]-.12*s, T0[2]+math.sin(k*2.1)*.13*s), .1*s, '#a87850', bake=False, res=.25)
    W.zn = zs; W.clear(x-.15, x+.15, z-.15, z+.15); W.block(x, z, .2*s)
def bam(W, x, z, s=1.0, n=5):   # small bamboo clump
    r = W.rs; zs, W.zn = W.zn, 'all'; y0 = W.h(W.x0+x, z); V_, F_ = [], []
    for k in range(n):
        ax, az = x+(k/(n-1)-.5)*.8*s, z+r.uniform(-.25, .25)*s; H = r.uniform(2.5, 3.5)*s; ln = r.uniform(-.2, .2)*s; p = [(ax+ln*t*t*2, y0-.05+H*t, az) for t in np.linspace(0, 1, 4)]
        W.add([cyl(p[i], p[i+1], .045*s, .04*s) for i in range(3)], lambda P, m: mix('#9ccc5c', '#4f9a48', ss(np.sin(P[:,1]*13/s), .7, .95)), 'foliage', res=.17, bake=False)
        for q in range(14):
            t = r.uniform(.4, 1); bx, by = ax+ln*t*t*2, y0+H*t; a = r.uniform(0, 6.28); L = r.uniform(.32, .56)*s; dx, dz = math.cos(a), math.sin(a)*.6; b = len(V_); V_ += [(bx,by,az), (bx+dx*L*.5-dz*.06*s,by-.02*s,az+dz*L*.5+dx*.06*s), (bx+dx*L,by-.2*s,az+dz*L), (bx+dx*L*.5+dz*.06*s,by+.05*s,az+dz*L*.5-dx*.06*s)]; F_.append((b, b+1, b+2, b+3))
    W._two(V_, F_, lambda P, m: mix('#4fa04c', '#b8e070', ss(nz3(P, 5), -.5, .6))); W.zn = zs; W.clear(x-.5*s, x+.5*s, z-.3*s, z+.3*s); W.block(x, z, .35*s)
def brl(W, x, z, r=.22, h=.46, col='#8a9cb0'):
    y = W._floor(x, z); W.add(lathe([(r*.82,0), (r*.97,h*.3), (r*.97,h*.7), (r*.82,h), (0,h)], (x,y,z)), col, res=.35)
    for t in (.2, .76): W.cyl((x, y+h*t, z), r*1.0, h*.07, '#6a7a94', res=.35)
    W.clear(x-r, x+r, z-r, z+r); W.block(x, z, r)
def rug(W, x, z, w=1.8, d=1.0, c0='#e88a7a', c1='#fff2dc', c2='#5a9cb4', y=None):   # woven rug: border, inner band, checks (colours follow the rug in every zone)
    y = (W._floor(x, z) if y is None else y)+.022; n, m = int(w*9), int(d*9); r = random.Random(7)
    for k, (inset, col) in enumerate(((0, c1), (.05, c2), (.11, c0))): W.mesh([(x+a*(w/2-inset), y+.004*k, z+b*(d/2-inset)) for a, b in ((-1,1),(1,1),(1,-1),(-1,-1))], [(0,1,2,3)], col, flip_to=(0,1,0))
    V_ = []; F_ = []; q = .105; nx = int((w-.3)/q/2); nz = max(1, int((d-.3)/q/2))
    for i in range(-nx, nx+1):
        for j in range(-nz, nz+1):
            if (i+j) % 2: continue
            b = len(V_); V_ += [(x+(i-.42)*q, y+.012, z+j*q), (x+i*q, y+.012, z+(j+.42)*q), (x+(i+.42)*q, y+.012, z+j*q), (x+i*q, y+.012, z+(j-.42)*q)]; F_.append((b, b+1, b+2, b+3))
    W.mesh(V_, F_, c1, flip_to=(0,1,0))
