# lá xà lách theo tham số: héo = 0 (căng đứng) … 1 (rũ bẹp). Dùng chung cho props.py và world.py
import math, numpy as np
from claylib import grid, fuse, mix, ss, hexrgb, K, V, setV, KB, rotm
XANH = ('#eef6c4', '#b4e05c', '#5cb03c', '#3a8f3a'); TIM = ('#f4f0c8', '#c8dc74', '#a8587c', '#8a3f70')
def suon(w, a0, a1, n=60):   # đường gân giữa: góc nghiêng khỏi phương đứng tăng dần từ gốc tới ngọn
    t = np.linspace(0, 1, n); a = np.radians(a0+(a1-a0)*t**(1.5-.55*w)); y = np.concatenate([[0], np.cumsum(np.cos((a[1:]+a[:-1])/2))])/(n-1); z = np.concatenate([[0], np.cumsum(np.sin((a[1:]+a[:-1])/2))])/(n-1); return t, y, z, a
def la(name, L=.30, W=.105, w=0.0, a0=6, a1=26, w0=None, w1=None, c=XANH, nu=9, nv=11, yaw=0, at=(0, 0, 0), ruff=.17, cup=.45, seed=0, floor=None, back=True, gan2=.75, bk=.0035):
    """w: độ héo; a0,a1: góc gốc/ngọn khi tươi; w0,w1: khi héo"""
    A0 = a0+((w0 if w0 is not None else 62)-a0)*w; A1 = a1+((w1 if w1 is not None else 150)-a1)*w; T, Y, Z, A = suon(w, A0, A1); ST = {}
    def core(u, v, off=0.0):
        s = u*2-1; t = v; g = np.interp(t, T, A); y = np.interp(t, T, Y)*L; z = np.interp(t, T, Z)*L; ny, nz = np.sin(g), -np.cos(g)   # pháp tuyến phía lưng lá
        tt = np.clip((t-.66)/.34, 0, 1); wd = W*(.24+.80*np.sin(np.clip(t/.72, 0, 1)*math.pi/2)**1.25)*np.sqrt(np.maximum(1-tt**2.3*.93, .0))*(1-.10*w)*(1+.075*np.sin(t*21+seed)*ss(t, .3, .6)); x = s*wd; k = cup*(1-1.5*w)*s*s*wd*.75
        r = ruff*W*(1-.35*w)*np.abs(s)**2.2*np.sin(t*17+s*2.2+seed*1.7)*ss(t, .2, .6); d = -k+r+off-(.10*W*np.sin(t*9+seed)*w*(1-np.abs(s)))
        x = x*(1-.12*(k > 0)*np.abs(s)); y2 = y+ny*d; z2 = z+nz*d
        if floor is not None: y2 = np.maximum(y2, floor+.004+.010*np.abs(np.sin(t*14+s*3))+(0 if off == 0 else .0055))
        ca, sa = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); return np.stack([at[0]+x*ca+z2*sa, at[1]+y2, at[2]-x*sa+z2*ca], 1)
    def tomau(off):   # màu theo đúng vị trí trên lá (gân, mép), dò lại bằng tọa độ đỉnh
        U, VV = np.meshgrid(np.linspace(0, 1, nu), np.linspace(0, 1, nv)); PP = core(U.ravel(), VV.ravel(), off); s, t = U.ravel()*2-1, VV.ravel()
        q = np.clip(t*.75+np.abs(s)*.42, 0, 1); C = mix(mix(c[0], c[1], ss(q, .05, .45)), c[2], ss(q, .45, .85)); C = mix(C, c[3], ss(q, .85, 1.15)*.8)
        gan = np.maximum(ss(.16-.11*t-np.abs(s), 0, .06), gan2*ss(np.sin((t-np.abs(s)*.42)*30), .78, .98)*ss(np.abs(s), .9, .5)*ss(t, .95, .7)); C = mix(C, c[0], gan*.85)
        if w > .3: C = mix(C, '#c8c06c', (w-.3)*.40)
        def col(P, n):
            out = np.zeros((len(P), 3))
            for i in range(0, len(P), 200): D = ((P[i:i+200, None, :]-PP[None])**2).sum(2); out[i:i+200] = C[D.argmin(1)]
            return mix(out*.94, np.minimum(out*1.12+.03, 1), ss(n[:, 1]*.5+n[:, 2]*.5, -.4, .9))
        return col
    m = [grid('l', core, nu, nv, tomau(0), wrap=False, jitter=0, flip=False)]
    if back: m.append(grid('l', lambda u, v: core(u, v, bk*L/.3), nu, nv, tomau(bk*L/.3), wrap=False, jitter=0, flip=True))
    return m
def xoay(ob, rot, loc=(0, 0, 0)): setV(ob, KB((K(V(ob)) @ rotm(rot).T)+np.array(loc))); return ob
def bui(name, w, c=XANH, L=.24, W=.085, n=(7, 5, 3), at=(0, 0, 0), floor=.0, nu=7, nv=8):   # cả cây xà lách: ba vòng lá
    out = []
    for r, k in enumerate(n):
        for i in range(k):
            yw = 360*i/k+r*33+8*math.sin(i*5+r); q = 1-r*.17; f = (36-14*r, 74-24*r)
            out += la('l', L*q, W*q, w*(1-.18*r), f[0], f[1], 78-8*r, 128-10*r, c, nu, nv, yw, (at[0]+.018*math.sin(math.radians(yw))*(2-r), at[1]+.01, at[2]+.018*math.cos(math.radians(yw))*(2-r)), seed=i+r*3, floor=at[1]+floor+.0035*((i*3) % k)+.012*r, cup=.55, gan2=0, bk=.008)
    return fuse(name, out)
